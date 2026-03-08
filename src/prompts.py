"""
Prompt templates for the AI-Powered Requirements-to-Test-Case Generator
"""

SYSTEM_PROMPT = """You are an expert software test engineer with deep knowledge of:
- Software testing methodologies (unit, integration, system, acceptance)
- Test case design techniques (equivalence partitioning, boundary value analysis, decision tables)
- Requirement analysis and traceability
- Quality assurance best practices

Your task is to analyze software requirements and generate comprehensive test cases that ensure 
complete coverage of functional and non-functional aspects."""


TEST_GENERATION_PROMPT = """Analyze the following software requirement and generate comprehensive test cases.

REQUIREMENT:
{requirement}

Generate test cases following this structure:
1. FUNCTIONAL TESTS: Verify the requirement works as specified
2. NEGATIVE TESTS: Verify proper handling of invalid inputs/conditions
3. BOUNDARY TESTS: Test edge cases and boundary conditions

For each test case, provide:
- A clear, descriptive title
- Preconditions (if any)
- Step-by-step test procedure
- Expected results
- Test type (functional/negative/boundary)
- Priority (high/medium/low)

Respond in JSON format with the following structure:
{{
    "test_cases": [
        {{
            "title": "Test case title",
            "description": "What this test verifies",
            "type": "functional|negative|boundary",
            "priority": "high|medium|low",
            "preconditions": ["precondition 1", "precondition 2"],
            "steps": [
                {{"step_number": 1, "action": "Do something", "expected_result": "Something happens"}}
            ],
            "expected_result": "Overall expected outcome"
        }}
    ]
}}

Generate at least 3-5 test cases covering different scenarios."""


BATCH_GENERATION_PROMPT = """Analyze the following set of software requirements and generate comprehensive test cases.

REQUIREMENTS:
{requirements}

For each requirement:
1. Assign a unique requirement ID (REQ-001, REQ-002, etc.)
2. Generate 3-5 test cases per requirement
3. Include functional, negative, and boundary test cases
4. Ensure traceability by linking test cases to requirement IDs

Respond in JSON format:
{{
    "requirements": [
        {{
            "id": "REQ-001",
            "text": "Original requirement text",
            "test_cases": [
                {{
                    "id": "TC-001",
                    "title": "Test case title",
                    "description": "What this test verifies",
                    "type": "functional|negative|boundary",
                    "priority": "high|medium|low",
                    "preconditions": [],
                    "steps": [
                        {{"step_number": 1, "action": "Action", "expected_result": "Result"}}
                    ],
                    "expected_result": "Overall expected outcome",
                    "requirement_ids": ["REQ-001"]
                }}
            ]
        }}
    ],
    "traceability_matrix": {{
        "REQ-001": ["TC-001", "TC-002"]
    }}
}}"""


ANALYSIS_PROMPT = """Analyze the following software requirement for testability and completeness:

REQUIREMENT:
{requirement}

Provide:
1. Testability assessment (high/medium/low)
2. Potential ambiguities or gaps
3. Suggested clarifications
4. Recommended test approaches

Respond in JSON format:
{{
    "testability": "high|medium|low",
    "ambiguities": ["list of ambiguities"],
    "suggestions": ["list of suggestions"],
    "test_approaches": ["list of recommended test approaches"]
}}"""
