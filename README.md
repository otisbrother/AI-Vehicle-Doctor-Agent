# AI Vehicle Doctor – Trợ lý AI theo dõi sức khỏe xe điện

AI Vehicle Doctor là trợ lý AI tiếp nhận triệu chứng, tổng hợp dữ liệu xe điện và
tài liệu kỹ thuật để đưa ra đánh giá sơ bộ, mức độ rủi ro và hành động phù hợp.

## Problem statement

Tài xế xe điện khó nhận biết sớm mức độ nghiêm trọng khi xe xuất hiện dấu hiệu bất
thường, dẫn đến xử lý sai, bỏ qua cảnh báo hoặc đưa xe đi kiểm tra không cần thiết.
Nhóm xây dựng AI Vehicle Doctor để tổng hợp triệu chứng, dữ liệu xe và tài liệu kỹ
thuật, từ đó đưa ra đánh giá sơ bộ và hành động phù hợp.

## Target users

- Tài xế và chủ xe điện cá nhân.
- Tài xế cần đánh giá ban đầu trước khi đưa xe tới gara.
- Trong tương lai có thể mở rộng cho tài xế thuộc đội xe doanh nghiệp.

## Proposed solution

Hệ thống tiếp nhận mô tả của tài xế cùng dữ liệu xe, lịch sử bảo dưỡng và mã lỗi.
Agent hỏi thêm khi thiếu thông tin, tra cứu tài liệu kỹ thuật bằng RAG, phân tích
triệu chứng và phân loại xanh/vàng/đỏ. Kết quả gồm giả thuyết sơ bộ, căn cứ và hành
động đề xuất; không thay thế kết luận của kỹ thuật viên. Mỗi lần thực thi AI được lưu
trong `.ai-log/` để kiểm tra và đánh giá.

## Workflow

```text
Driver logs in and selects EV
      |
      v
Symptom report + vehicle data validation
      |
      +-- Missing data --> Agent asks follow-up questions
      |
      v
RAG retrieval + diagnostic safety rules
      |
      v
Preliminary assessment + Green / Yellow / Red
      |
      +--> Guidance / inspection booking / safety warning
      |
      +--> Driver confirmation + case history
      |
      `--> AI execution log
```

MVP bốn tuần chỉ tập trung vào pin và hệ thống sạc, triệu chứng dạng văn bản, dữ
liệu xe giả lập, RAG tài liệu kỹ thuật, phân loại xanh/vàng/đỏ và một bước xác nhận
từ tài xế. Gate G1 hiện tại chỉ triển khai cấu trúc repository và AI Log; logic chẩn
đoán và giao diện được thực hiện ở các task sau.

## Planned technology

- Python 3.10 or newer.
- Agent workflow: LangGraph/LangChain (planned).
- Knowledge retrieval: vector database and RAG (planned).
- API: FastAPI (planned).
- Frontend: React or another web client (planned).
  - Design / Wireframes (Figma): https://www.figma.com/design/asbdKF7ZQtCQO4jmhszRXz/demoxe?node-id=0-1&t=JNE9FXMtlrGBalgU-0
- AI Log: local JSON traces with optional HTTP delivery.
- Testing: Python `unittest`.

## Repository structure

```text
ai-vehicle-doctor/
|-- .ai-log/                 # AI execution traces and log instructions
|-- data/                    # Synthetic vehicle data and test cases
|-- docs/                    # Brief, PRD, architecture and wireframes
|-- frontend/                # Future user interface
|-- src/
|   |-- agents/              # Future agent state, graph and nodes
|   |-- api/                 # Future API layer
|   |-- database/            # Future persistence layer
|   |-- rag/                 # Future retrieval layer
|   |-- rules/               # Future diagnostic rules
|   `-- ai_log.py            # Working AI Log CLI and HTTP sender
|-- tests/                   # Automated AI Log tests
|-- .env.example
|-- pyproject.toml
`-- requirements.txt
```

## Installation

1. Clone the repository and enter this directory.
2. Create a virtual environment:

   ```bash
   python -m venv .venv
   ```

3. Activate it on Windows:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the project. The Gate G1 setup has no third-party runtime dependency:

   ```bash
   python -m pip install -e .
   ```

5. Copy `.env.example` to `.env`, then enter the endpoint and API key supplied by
   the AI Log service. A local `.env` template is already present in the development
   workspace and is protected by `.gitignore`.

## AI Log quick start

Create and validate a local execution trace without an API key:

```bash
python -m src.ai_log --demo
```

The command writes a JSON trace to `.ai-log/` and prints `LOCAL_LOG_SAVED`.

To send the trace to the configured service, set `AI_LOG_ENDPOINT` and
`AI_LOG_API_KEY` in `.env`, then run:

```bash
python -m src.ai_log --demo --send
```

A successful request prints `REMOTE_LOG_SENT` with its HTTP status and records a
`delivery.status` value of `sent` in the JSON trace. A failed request exits with a
non-zero status and records `failed`; the API key is never written to the trace.

Run the automated tests:

```bash
python -m unittest discover -s tests -v
```

See [`.ai-log/README.md`](.ai-log/README.md) for the log format and verification
checklist.

## Security

- Never commit `.env` or a real API key.
- Only variable names and empty example values belong in `.env.example`.
- Review every trace before committing it; do not log personal or secret data.
- Revoke and rotate a key immediately if it is accidentally exposed.

## Team members and assignment

| Member | Role                        | Assignment                                                                                 |
| ------ | --------------------------- | ------------------------------------------------------------------------------------------ |
| Tỏa    | Repository and AI Log setup | Repository structure, environment safety, AI trace pipeline, tests and setup documentation |

Additional members should add their official names and assignments to this table
before the Gate G1 submission.
