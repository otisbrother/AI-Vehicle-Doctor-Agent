"""Local and HTTP AI execution logging for the Gate G1 repository setup."""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping


class AILogConfigurationError(ValueError):
    """Raised when remote delivery configuration is incomplete or invalid."""


@dataclass(frozen=True)
class AILogConfig:
    """Runtime configuration loaded from environment variables."""

    project: str = "ai-vehicle-doctor"
    log_dir: Path = Path(".ai-log")
    endpoint: str = ""
    api_key: str = ""
    timeout_seconds: float = 10.0
    auth_header: str = "Authorization"
    auth_scheme: str = "Bearer"

    @classmethod
    def from_environment(cls) -> "AILogConfig":
        timeout_value = os.getenv("AI_LOG_TIMEOUT_SECONDS", "10")
        try:
            timeout_seconds = float(timeout_value)
        except ValueError as exc:
            raise AILogConfigurationError(
                "AI_LOG_TIMEOUT_SECONDS must be a number."
            ) from exc

        if timeout_seconds <= 0:
            raise AILogConfigurationError(
                "AI_LOG_TIMEOUT_SECONDS must be greater than zero."
            )

        return cls(
            project=os.getenv("AI_LOG_PROJECT", "ai-vehicle-doctor").strip()
            or "ai-vehicle-doctor",
            log_dir=Path(os.getenv("AI_LOG_DIR", ".ai-log")),
            endpoint=os.getenv("AI_LOG_ENDPOINT", "").strip(),
            api_key=os.getenv("AI_LOG_API_KEY", "").strip(),
            timeout_seconds=timeout_seconds,
            auth_header=os.getenv("AI_LOG_AUTH_HEADER", "Authorization").strip()
            or "Authorization",
            auth_scheme=os.getenv("AI_LOG_AUTH_SCHEME", "Bearer").strip(),
        )

    def validate_remote(self) -> None:
        """Validate values required by an HTTP delivery attempt."""
        if not self.endpoint:
            raise AILogConfigurationError("AI_LOG_ENDPOINT is required with --send.")
        if not self.endpoint.startswith(("http://", "https://")):
            raise AILogConfigurationError(
                "AI_LOG_ENDPOINT must start with http:// or https://."
            )
        if not self.api_key:
            raise AILogConfigurationError("AI_LOG_API_KEY is required with --send.")


def load_env_file(path: Path) -> None:
    """Load a small, dependency-free subset of dotenv syntax."""
    if not path.exists():
        return

    for line_number, raw_line in enumerate(
        path.read_text(encoding="utf-8-sig").splitlines(), start=1
    ):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("export "):
            line = line[7:].lstrip()
        if "=" not in line:
            raise AILogConfigurationError(
                f"Invalid environment entry at {path}:{line_number}."
            )
        name, value = line.split("=", 1)
        name = name.strip()
        value = value.strip()
        if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
            raise AILogConfigurationError(
                f"Invalid variable name at {path}:{line_number}."
            )
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        os.environ.setdefault(name, value)


def utc_now() -> str:
    """Return an ISO-8601 UTC timestamp with a Z suffix."""
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace(
        "+00:00", "Z"
    )


def create_trace(
    *,
    project: str,
    user_input: str,
    vehicle_data: Mapping[str, Any],
    agent_action: str,
    tool_calls: list[Mapping[str, Any]],
    risk_level: str,
    response: str,
    session_id: str | None = None,
    created_at: str | None = None,
) -> dict[str, Any]:
    """Create a serialisable AI execution trace without secret configuration."""
    return {
        "schema_version": "1.0",
        "project": project,
        "session_id": session_id or f"demo-{uuid.uuid4().hex[:12]}",
        "created_at": created_at or utc_now(),
        "user_input": user_input,
        "vehicle_data": dict(vehicle_data),
        "agent_action": agent_action,
        "tool_calls": [dict(tool_call) for tool_call in tool_calls],
        "risk_level": risk_level,
        "response": response,
        "delivery": {"status": "local_only"},
    }


def trace_path(trace: Mapping[str, Any], log_dir: Path) -> Path:
    """Build a safe, deterministic filename for a trace."""
    session_id = str(trace.get("session_id", "unknown"))
    safe_session = re.sub(r"[^A-Za-z0-9_.-]+", "-", session_id).strip("-.")
    safe_session = safe_session or "unknown"
    return log_dir / f"trace-{safe_session}.json"


def save_trace(trace: Mapping[str, Any], log_dir: Path) -> Path:
    """Persist a trace atomically as UTF-8 JSON."""
    log_dir.mkdir(parents=True, exist_ok=True)
    destination = trace_path(trace, log_dir)
    temporary = destination.with_suffix(".json.tmp")
    temporary.write_text(
        json.dumps(trace, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    temporary.replace(destination)
    return destination


def send_trace(trace: Mapping[str, Any], config: AILogConfig) -> dict[str, Any]:
    """POST a trace and return non-secret delivery evidence."""
    config.validate_remote()
    payload = json.dumps(trace, ensure_ascii=False).encode("utf-8")
    headers = {
        "Accept": "application/json",
        "Content-Type": "application/json; charset=utf-8",
        "User-Agent": "ai-vehicle-doctor/0.1",
    }
    credential = f"{config.auth_scheme} {config.api_key}".strip()
    headers[config.auth_header] = credential
    request = urllib.request.Request(
        config.endpoint, data=payload, headers=headers, method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=config.timeout_seconds) as response:
            body = response.read(64_000)
            http_status = response.status
            response_request_id = response.headers.get("X-Request-ID", "")
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"AI Log service returned HTTP {exc.code}.") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Could not reach AI Log service: {exc.reason}") from exc

    remote_id = response_request_id
    if body:
        try:
            response_data = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            response_data = {}
        if isinstance(response_data, dict):
            remote_id = str(
                response_data.get("request_id")
                or response_data.get("log_id")
                or response_data.get("id")
                or remote_id
            )

    evidence: dict[str, Any] = {
        "status": "sent",
        "http_status": http_status,
        "sent_at": utc_now(),
    }
    if remote_id:
        evidence["remote_id"] = remote_id
    return evidence


def demo_trace(project: str, session_id: str | None = None) -> dict[str, Any]:
    """Return a safe synthetic trace for setup verification."""
    return create_trace(
        project=project,
        session_id=session_id,
        user_input="Xe điện sạc chậm và pin nóng",
        vehicle_data={
            "vehicle_id": "EV-DEMO-001",
            "battery_temperature_c": 52,
            "state_of_health_percent": 78,
            "charging_status": "slow",
        },
        agent_action="retrieve battery maintenance document",
        tool_calls=[
            {
                "tool": "technical_document_search",
                "status": "simulated",
                "result": "battery-maintenance-guide",
            }
        ],
        risk_level="yellow",
        response="Cần kiểm tra hệ thống pin và hạn chế sạc nhanh.",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Create and optionally send an AI Vehicle Doctor execution log."
    )
    parser.add_argument(
        "--demo", action="store_true", help="create a synthetic Gate G1 trace"
    )
    parser.add_argument(
        "--send", action="store_true", help="send the trace to AI_LOG_ENDPOINT"
    )
    parser.add_argument(
        "--env-file", default=".env", help="dotenv file to load (default: .env)"
    )
    parser.add_argument("--session-id", help="optional trace session identifier")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.demo:
        parser.error("--demo is required until the product agent is implemented.")

    try:
        load_env_file(Path(args.env_file))
        config = AILogConfig.from_environment()
        trace = demo_trace(config.project, args.session_id)
        path = save_trace(trace, config.log_dir)
        print(f"LOCAL_LOG_SAVED path={path}")

        if not args.send:
            print("REMOTE_SEND_SKIPPED reason=--send-not-requested")
            return 0

        try:
            trace["delivery"] = send_trace(trace, config)
        except (AILogConfigurationError, RuntimeError) as exc:
            trace["delivery"] = {
                "status": "failed",
                "failed_at": utc_now(),
                "error": str(exc),
            }
            save_trace(trace, config.log_dir)
            print(f"REMOTE_LOG_FAILED error={exc}", file=sys.stderr)
            return 1

        save_trace(trace, config.log_dir)
        print(
            "REMOTE_LOG_SENT "
            f"http_status={trace['delivery']['http_status']} "
            f"remote_id={trace['delivery'].get('remote_id', 'not-provided')}"
        )
        return 0
    except AILogConfigurationError as exc:
        print(f"CONFIGURATION_ERROR error={exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
