from __future__ import annotations

import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory

from src.ai_log import (
    AILogConfig,
    AILogConfigurationError,
    create_trace,
    save_trace,
    send_trace,
)


def make_trace() -> dict[str, object]:
    return create_trace(
        project="ai-vehicle-doctor-test",
        session_id="unit-test-001",
        created_at="2026-08-02T00:00:00Z",
        user_input="Synthetic symptom",
        vehicle_data={"vehicle_id": "DEMO-001"},
        agent_action="test logging",
        tool_calls=[],
        risk_level="green",
        response="Synthetic response",
    )


class CaptureHandler(BaseHTTPRequestHandler):
    request_body = b""
    authorization = ""

    def do_POST(self) -> None:  # noqa: N802 - required by BaseHTTPRequestHandler
        length = int(self.headers.get("Content-Length", "0"))
        type(self).request_body = self.rfile.read(length)
        type(self).authorization = self.headers.get("Authorization", "")
        response = json.dumps({"id": "remote-log-001"}).encode("utf-8")
        self.send_response(201)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()
        self.wfile.write(response)

    def log_message(self, format: str, *args: object) -> None:
        return


class AIlogTests(unittest.TestCase):
    def test_trace_is_saved_as_valid_utf8_json(self) -> None:
        trace = make_trace()
        with TemporaryDirectory() as directory:
            path = save_trace(trace, Path(directory))
            stored = json.loads(path.read_text(encoding="utf-8"))

        self.assertEqual(stored["session_id"], "unit-test-001")
        self.assertEqual(stored["delivery"]["status"], "local_only")

    def test_remote_send_uses_header_without_putting_key_in_payload(self) -> None:
        secret = "test-secret-that-must-not-enter-payload"
        server = ThreadingHTTPServer(("127.0.0.1", 0), CaptureHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            config = AILogConfig(
                endpoint=f"http://127.0.0.1:{server.server_port}/logs",
                api_key=secret,
            )
            delivery = send_trace(make_trace(), config)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=2)

        self.assertEqual(delivery["status"], "sent")
        self.assertEqual(delivery["http_status"], 201)
        self.assertEqual(delivery["remote_id"], "remote-log-001")
        self.assertEqual(CaptureHandler.authorization, f"Bearer {secret}")
        self.assertNotIn(secret.encode("utf-8"), CaptureHandler.request_body)

    def test_remote_send_requires_endpoint_and_key(self) -> None:
        with self.assertRaises(AILogConfigurationError):
            send_trace(make_trace(), AILogConfig())


if __name__ == "__main__":
    unittest.main()
