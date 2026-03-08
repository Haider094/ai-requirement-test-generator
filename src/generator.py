"""
Core AI logic for the Requirements-to-Test-Case Generator
"""

import os
import json
from typing import List, Optional
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Try to import OpenAI, handle gracefully if not installed
try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False

from .models import (
    TestCase, TestStep, TestCaseType, TestCasePriority,
    GenerationRequest, GenerationResponse, Requirement
)
from .prompts import SYSTEM_PROMPT, TEST_GENERATION_PROMPT, BATCH_GENERATION_PROMPT


class TestCaseGenerator:
    """
    AI-powered test case generator that uses LLMs to analyze requirements
    and generate comprehensive test cases.
    """
    
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: str = "gpt-4",
        max_tokens: int = 2000
    ):
        """
        Initialize the test case generator.
        
        Args:
            api_key: OpenAI API key (defaults to env variable)
            model: Model to use for generation
            max_tokens: Maximum tokens for response
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.max_tokens = max_tokens
        
        if OPENAI_AVAILABLE and self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None
            
        self._test_counter = 0
        self._req_counter = 0
    
    def _generate_test_id(self) -> str:
        """Generate unique test case ID"""
        self._test_counter += 1
        return f"TC-{self._test_counter:03d}"
    
    def _generate_req_id(self) -> str:
        """Generate unique requirement ID"""
        self._req_counter += 1
        return f"REQ-{self._req_counter:03d}"
    
    def _call_llm(self, prompt: str) -> str:
        """
        Call the LLM with the given prompt.
        
        Args:
            prompt: The prompt to send to the LLM
            
        Returns:
            The LLM response text
        """
        if not self.client:
            # Return mock response for demo/testing without API key
            return self._mock_response(prompt)
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    def _mock_response(self, prompt: str) -> str:
        """
        Generate a mock response for demonstration purposes.
        Used when API key is not available.
        """
        # Extract requirement from prompt
        if "login" in prompt.lower():
            return json.dumps({
                "test_cases": [
                    {
                        "title": "Valid Login with Correct Credentials",
                        "description": "Verify user can login with valid email and password",
                        "type": "functional",
                        "priority": "high",
                        "preconditions": ["User account exists", "User is on login page"],
                        "steps": [
                            {"step_number": 1, "action": "Navigate to login page", "expected_result": "Login form displayed"},
                            {"step_number": 2, "action": "Enter valid email address", "expected_result": "Email accepted"},
                            {"step_number": 3, "action": "Enter correct password", "expected_result": "Password field masked"},
                            {"step_number": 4, "action": "Click Login button", "expected_result": "User authenticated"}
                        ],
                        "expected_result": "User is logged in and redirected to dashboard"
                    },
                    {
                        "title": "Login with Invalid Email Format",
                        "description": "Verify system rejects invalid email format",
                        "type": "negative",
                        "priority": "high",
                        "preconditions": ["User is on login page"],
                        "steps": [
                            {"step_number": 1, "action": "Enter 'invalid-email' in email field", "expected_result": "Email entered"},
                            {"step_number": 2, "action": "Enter any password", "expected_result": "Password entered"},
                            {"step_number": 3, "action": "Click Login button", "expected_result": "Validation triggered"}
                        ],
                        "expected_result": "Error message: 'Please enter a valid email address'"
                    },
                    {
                        "title": "Login with Empty Password",
                        "description": "Verify system requires password field",
                        "type": "boundary",
                        "priority": "medium",
                        "preconditions": ["User is on login page"],
                        "steps": [
                            {"step_number": 1, "action": "Enter valid email address", "expected_result": "Email accepted"},
                            {"step_number": 2, "action": "Leave password field empty", "expected_result": "Password empty"},
                            {"step_number": 3, "action": "Click Login button", "expected_result": "Validation triggered"}
                        ],
                        "expected_result": "Error message: 'Password is required'"
                    }
                ]
            })
        else:
            # Generic response for other requirements
            return json.dumps({
                "test_cases": [
                    {
                        "title": "Functional Test - Verify Basic Functionality",
                        "description": "Verify the requirement works as specified",
                        "type": "functional",
                        "priority": "high",
                        "preconditions": ["System is operational"],
                        "steps": [
                            {"step_number": 1, "action": "Perform the main action", "expected_result": "Action completed"},
                            {"step_number": 2, "action": "Verify the result", "expected_result": "Expected outcome achieved"}
                        ],
                        "expected_result": "System behaves as specified in requirement"
                    },
                    {
                        "title": "Negative Test - Invalid Input Handling",
                        "description": "Verify system handles invalid input gracefully",
                        "type": "negative",
                        "priority": "medium",
                        "preconditions": ["System is operational"],
                        "steps": [
                            {"step_number": 1, "action": "Provide invalid input", "expected_result": "Input received"},
                            {"step_number": 2, "action": "Attempt to process", "expected_result": "Validation triggered"}
                        ],
                        "expected_result": "Appropriate error message displayed"
                    }
                ]
            })
    
    def generate_for_requirement(self, requirement: str) -> List[TestCase]:
        """
        Generate test cases for a single requirement.
        
        Args:
            requirement: The requirement text
            
        Returns:
            List of generated test cases
        """
        prompt = TEST_GENERATION_PROMPT.format(requirement=requirement)
        response = self._call_llm(prompt)
        
        # Parse the JSON response
        try:
            data = json.loads(response)
            test_cases = []
            
            req_id = self._generate_req_id()
            
            for tc_data in data.get("test_cases", []):
                tc_id = self._generate_test_id()
                
                steps = [
                    TestStep(
                        step_number=s["step_number"],
                        action=s["action"],
                        expected_result=s.get("expected_result")
                    )
                    for s in tc_data.get("steps", [])
                ]
                
                test_case = TestCase(
                    id=tc_id,
                    title=tc_data["title"],
                    description=tc_data.get("description", ""),
                    type=TestCaseType(tc_data.get("type", "functional")),
                    priority=TestCasePriority(tc_data.get("priority", "medium")),
                    preconditions=tc_data.get("preconditions", []),
                    steps=steps,
                    expected_result=tc_data["expected_result"],
                    requirement_ids=[req_id]
                )
                test_cases.append(test_case)
            
            return test_cases
            
        except json.JSONDecodeError as e:
            print(f"Error parsing LLM response: {e}")
            return []
    
    def generate(self, requirements: List[str]) -> GenerationResponse:
        """
        Generate test cases for multiple requirements.
        
        Args:
            requirements: List of requirement texts
            
        Returns:
            GenerationResponse with test cases and traceability matrix
        """
        all_test_cases = []
        traceability_matrix = {}
        
        for i, req in enumerate(requirements):
            req_id = f"REQ-{i+1:03d}"
            test_cases = self.generate_for_requirement(req)
            
            # Update requirement IDs
            for tc in test_cases:
                tc.requirement_ids = [req_id]
            
            all_test_cases.extend(test_cases)
            traceability_matrix[req_id] = {
                "requirement": req,
                "test_cases": [tc.id for tc in test_cases]
            }
        
        # Generate summary
        summary = {
            "total_requirements": len(requirements),
            "total_test_cases": len(all_test_cases),
            "by_type": {
                "functional": sum(1 for tc in all_test_cases if tc.type == TestCaseType.FUNCTIONAL),
                "negative": sum(1 for tc in all_test_cases if tc.type == TestCaseType.NEGATIVE),
                "boundary": sum(1 for tc in all_test_cases if tc.type == TestCaseType.BOUNDARY)
            },
            "by_priority": {
                "high": sum(1 for tc in all_test_cases if tc.priority == TestCasePriority.HIGH),
                "medium": sum(1 for tc in all_test_cases if tc.priority == TestCasePriority.MEDIUM),
                "low": sum(1 for tc in all_test_cases if tc.priority == TestCasePriority.LOW)
            }
        }
        
        return GenerationResponse(
            test_cases=all_test_cases,
            traceability_matrix=traceability_matrix,
            summary=summary
        )
    
    def export_markdown(self, response: GenerationResponse) -> str:
        """
        Export test cases to Markdown format.
        
        Args:
            response: The generation response
            
        Returns:
            Markdown formatted string
        """
        lines = ["# Generated Test Cases\n"]
        lines.append(f"**Total Requirements:** {response.summary['total_requirements']}\n")
        lines.append(f"**Total Test Cases:** {response.summary['total_test_cases']}\n\n")
        
        lines.append("## Test Cases\n")
        
        for tc in response.test_cases:
            lines.append(f"### {tc.id}: {tc.title}\n")
            lines.append(f"**Type:** {tc.type.value} | **Priority:** {tc.priority.value}\n")
            lines.append(f"**Description:** {tc.description}\n\n")
            
            if tc.preconditions:
                lines.append("**Preconditions:**\n")
                for pre in tc.preconditions:
                    lines.append(f"- {pre}\n")
                lines.append("\n")
            
            lines.append("**Steps:**\n")
            lines.append("| Step | Action | Expected Result |\n")
            lines.append("|------|--------|----------------|\n")
            for step in tc.steps:
                lines.append(f"| {step.step_number} | {step.action} | {step.expected_result or '-'} |\n")
            
            lines.append(f"\n**Expected Result:** {tc.expected_result}\n\n")
            lines.append("---\n\n")
        
        # Traceability Matrix
        lines.append("## Traceability Matrix\n\n")
        lines.append("| Requirement ID | Requirement | Test Cases |\n")
        lines.append("|----------------|-------------|------------|\n")
        for req_id, data in response.traceability_matrix.items():
            tc_ids = ", ".join(data["test_cases"])
            req_text = data["requirement"][:50] + "..." if len(data["requirement"]) > 50 else data["requirement"]
            lines.append(f"| {req_id} | {req_text} | {tc_ids} |\n")
        
        return "".join(lines)


# Example usage
if __name__ == "__main__":
    generator = TestCaseGenerator()
    
    requirements = [
        "The system shall allow users to login with email and password",
        "The system shall lock account after 3 failed login attempts"
    ]
    
    response = generator.generate(requirements)
    
    print("Generated Test Cases:")
    print(generator.export_markdown(response))
