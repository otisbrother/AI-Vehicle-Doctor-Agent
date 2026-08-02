# AI Log

This directory stores auditable AI Agent execution traces as UTF-8 JSON.

## Required trace fields

- `schema_version`, `project`, `session_id` and `created_at`
- `user_input` and non-sensitive `vehicle_data`
- `agent_action` and `tool_calls`
- `risk_level` and `response`
- `delivery`, which reports `local_only`, `sent` or `failed`

## Create a log

From the repository root:

```bash
python -m src.ai_log --demo
```

## Send and verify a log

1. Copy `.env.example` to `.env` if `.env` does not exist.
2. Add the real `AI_LOG_ENDPOINT` and `AI_LOG_API_KEY` values to `.env`.
3. Run `python -m src.ai_log --demo --send`.
4. Confirm that the command prints `REMOTE_LOG_SENT`.
5. Open the generated JSON and confirm that `delivery.status` is `sent`, with an
   HTTP status and timestamp.

## Security checklist

- Do not store API keys, authorization headers or credentials in a trace.
- Do not log personal data, VINs or other sensitive vehicle identifiers.
- Keep `.env` ignored and commit only `.env.example`.
- Review `git diff --cached` before every push.
