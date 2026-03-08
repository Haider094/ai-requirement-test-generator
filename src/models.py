"""
Data models for the AI-Powered Requirements-to-Test-Case Generator
"""

from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class TestCaseType(str, Enum):
    """Types of test cases that can be generated"""
    FUNCTIONAL = "functional"
    NEGATIVE = "negative"
    BOUNDARY = "boundary"
    EDGE_CASE = "edge_case"
    INTEGRATION = "integration"


class TestCasePriority(str, Enum):
    """Priority levels for test cases"""
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class Requirement(BaseModel):
    """Model for a software requirement"""
    id: str = Field(..., description="Unique identifier for the requirement")
    text: str = Field(..., description="The requirement text")
    category: Optional[str] = Field(None, description="Category of the requirement")
    priority: Optional[str] = Field(None, description="Priority level")


class TestStep(BaseModel):
    """Model for a single test step"""
    step_number: int = Field(..., description="Step number in sequence")
    action: str = Field(..., description="Action to perform")
    expected_result: Optional[str] = Field(None, description="Expected result for this step")


class TestCase(BaseModel):
    """Model for a generated test case"""
    id: str = Field(..., description="Unique test case identifier")
    title: str = Field(..., description="Test case title")
    description: str = Field(..., description="Detailed description")
    type: TestCaseType = Field(..., description="Type of test case")
    priority: TestCasePriority = Field(default=TestCasePriority.MEDIUM)
    preconditions: List[str] = Field(default_factory=list, description="Preconditions for the test")
    steps: List[TestStep] = Field(..., description="Test steps")
    expected_result: str = Field(..., description="Overall expected result")
    requirement_ids: List[str] = Field(..., description="IDs of requirements this test covers")


class GenerationRequest(BaseModel):
    """Request model for test case generation"""
    requirements: List[str] = Field(..., description="List of requirements to generate tests for")
    include_negative_tests: bool = Field(default=True, description="Include negative test cases")
    include_boundary_tests: bool = Field(default=True, description="Include boundary test cases")
    output_format: str = Field(default="json", description="Output format: json, markdown, csv")


class GenerationResponse(BaseModel):
    """Response model for test case generation"""
    test_cases: List[TestCase] = Field(..., description="Generated test cases")
    traceability_matrix: dict = Field(..., description="Mapping of requirements to test cases")
    summary: dict = Field(..., description="Summary statistics")


class TraceabilityEntry(BaseModel):
    """Model for traceability matrix entry"""
    requirement_id: str
    requirement_text: str
    test_case_ids: List[str]
    coverage_status: str = Field(default="covered")
