# 🧪 AI-Powered Requirements-to-Test-Case Generator

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-orange.svg)](https://langchain.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An AI-driven tool that automatically analyzes software requirements and generates comprehensive test cases, improving testing efficiency and requirement traceability.

## 🎯 Overview

This tool addresses a critical challenge in software development: **bridging the gap between requirements and testing**. By leveraging Large Language Models (LLMs), it automatically:

- Parses and understands software requirements
- Generates relevant test cases with clear steps
- Maps test cases back to requirements for traceability
- Identifies edge cases and boundary conditions
- Supports multiple output formats (Markdown, JSON, CSV)

## 🏗️ Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│   Requirements  │────▶│   AI Processing  │────▶│   Test Cases    │
│   (Input)       │     │   (LLM Engine)   │     │   (Output)      │
└─────────────────┘     └──────────────────┘     └─────────────────┘
        │                        │                        │
        ▼                        ▼                        ▼
   • Plain text            • Parsing            • Test descriptions
   • JSON format           • Analysis           • Test steps
   • Markdown              • Generation         • Expected results
                           • Validation         • Traceability matrix
```

## 🚀 Features

- **Intelligent Parsing**: Understands requirements in natural language
- **Comprehensive Test Generation**: Creates functional, edge case, and negative tests
- **Traceability Matrix**: Maps each test case to source requirements
- **Multiple LLM Support**: Works with OpenAI, Anthropic Claude, or local models
- **REST API**: Easy integration with existing tools
- **Export Options**: JSON, Markdown, CSV formats

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/Haider094/ai-requirement-test-generator.git
cd ai-requirement-test-generator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

## ⚙️ Configuration

Create a `.env` file with your configuration:

```env
OPENAI_API_KEY=your_openai_api_key_here
MODEL_NAME=gpt-4
MAX_TOKENS=2000
```

## 🔧 Usage

### Command Line

```bash
# Generate test cases from a requirements file
python src/main.py --input requirements.txt --output tests.md

# Generate with specific format
python src/main.py --input requirements.txt --output tests.json --format json
```

### REST API

Start the server:

```bash
uvicorn src.api:app --reload --port 8000
```

Make a request:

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

### Python SDK

```python
from src.generator import TestCaseGenerator

generator = TestCaseGenerator()

requirements = [
    "The system shall allow users to login with email and password",
    "The system shall lock account after 3 failed login attempts"
]

test_cases = generator.generate(requirements)
for tc in test_cases:
    print(f"Test: {tc.title}")
    print(f"Steps: {tc.steps}")
    print(f"Expected: {tc.expected_result}")
```

## 📋 Example Output

**Input Requirement:**
> "The system shall allow users to login with email and password"

**Generated Test Cases:**

| ID | Test Case | Type | Steps | Expected Result |
|----|-----------|------|-------|-----------------|
| TC-001 | Valid Login | Functional | 1. Navigate to login page<br>2. Enter valid email<br>3. Enter valid password<br>4. Click Login | User is authenticated and redirected to dashboard |
| TC-002 | Invalid Email Format | Negative | 1. Navigate to login page<br>2. Enter "invalid-email"<br>3. Enter password<br>4. Click Login | Error message: "Invalid email format" |
| TC-003 | Empty Password | Boundary | 1. Navigate to login page<br>2. Enter valid email<br>3. Leave password empty<br>4. Click Login | Error message: "Password is required" |

## 🗂️ Project Structure

```
ai-requirement-test-generator/
├── src/
│   ├── __init__.py
│   ├── main.py           # CLI entry point
│   ├── api.py            # FastAPI REST API
│   ├── generator.py      # Core AI logic
│   ├── models.py         # Data models
│   └── prompts.py        # LLM prompt templates
├── tests/
│   ├── test_generator.py
│   └── test_api.py
├── docs/
│   └── examples/
├── requirements.txt
├── Dockerfile
├── .env.example
└── README.md
```

## 🧪 Running Tests

```bash
pytest tests/ -v
```

## 🐳 Docker

```bash
# Build image
docker build -t ai-test-generator .

# Run container
docker run -p 8000:8000 --env-file .env ai-test-generator
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Wajahat Haider**
- LinkedIn: [wajahat-haider89](https://linkedin.com/in/wajahat-haider89)
- GitHub: [Haider094](https://github.com/Haider094)

---

*This project demonstrates AI-driven automation of software testing workflows, showcasing practical applications of LLMs in engineering processes.*
