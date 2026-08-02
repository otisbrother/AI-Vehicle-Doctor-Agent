# Architecture

## High-level components

```text
Frontend -> API -> Agent graph -> RAG / Rules / Database
                         |
                         v
                    AI Log module
                    /           \
             local JSON      HTTP endpoint
```

The product components are placeholders for later milestones. Gate G1 implements
the AI Log module and its repository integration.

## AI Log lifecycle

1. The caller creates a trace containing session metadata, user input, vehicle data,
   agent action, tool calls, risk level and final response.
2. The trace is written to `.ai-log/` before any network request.
3. If remote delivery is requested, the module reads endpoint and authentication
   configuration from `.env` or process environment variables.
4. The module sends UTF-8 JSON via HTTP POST.
5. Delivery status and non-secret response metadata are written back to the trace.

## Security boundary

`.env` is a local secret file and is excluded by `.gitignore`. Only the empty
`.env.example` template is committed. The logger adds the API key to the HTTP header
at request time and never adds it to the JSON payload.
