# ReqForge

Paste in your software requirements, get test cases back.

ReqForge uses an LLM under the hood to read your requirements and spit out functional, edge case, and negative tests — complete with steps, expected results, and a traceability matrix linking each test back to its source requirement.

---

## Features

- Parses requirements written in plain natural language
- Generates functional, negative, and boundary test cases
- Builds a traceability matrix (test ↔ requirement)
- Supports OpenAI, Anthropic Claude, or local models
- CLI, REST API, and Python SDK
- Export to JSON, Markdown, or CSV

---

## Getting Started

```bash
git clone https://github.com/Haider094/ai-requirement-test-generator.git
cd ai-requirement-test-generator

python -m venv venv
source venv/bin/activate       # Windows: venv\Scripts\activate

pip install -r requirements.txt

cp .env.example .env           # then add your API key
```

`.env` setup:

```env
OPENAI_API_KEY=your_key_here
MODEL_NAME=gpt-4
MAX_TOKENS=2000
```

---

## Usage

### CLI

```bash
python src/main.py --input requirements.txt --output tests.md

# or export as JSON
python src/main.py --input requirements.txt --output tests.json --format json
```

### REST API

```bash
uvicorn src.api:app --reload --port 8000
```

```bash
curl -X POST "http://localhost:8000/generate" \
  -H "Content-Type: application/json" \
  -d '{
    "requirements": [
      "The system shall allow users to login with email and password",
      "The system shall lock account after 3 failed login attempts"
    ]
  }'
```

### Python

```python
from src.generator import TestCaseGenerator

gen = TestCaseGenerator()

requirements = [
    "The system shall allow users to login with email and password",
    "The system shall lock account after 3 failed login attempts"
]

for tc in gen.generate(requirements):
    print(tc.title)
    print(tc.steps)
    print(tc.expected_result)
```

---

## Example

**Input:** *"The system shall allow users to login with email and password"*

| ID | Test Case | Type | Expected Result |
|----|-----------|------|-----------------|
| TC-001 | Valid login | Functional | Redirected to dashboard |
| TC-002 | Invalid email format | Negative | "Invalid email format" error |
| TC-003 | Empty password field | Boundary | "Password is required" error |

---

## Project Structure

```
ai-requirement-test-generator/
├── src/
│   ├── main.py          # CLI entry point
│   ├── api.py           # REST API
│   ├── generator.py     # Core AI logic
│   ├── models.py        # Data models
│   └── prompts.py       # LLM prompt templates
├── tests/
├── requirements.txt
├── Dockerfile
└── .env.example
```

---

## Running Tests

```bash
pytest tests/ -v
```

## Docker

```bash
docker build -t reqforge .
docker run -p 8000:8000 --env-file .env reqforge
```

---

## Stack

Python · FastAPI · LangChain · OpenAI / Anthropic Claude

---
