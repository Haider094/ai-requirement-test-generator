"""
FastAPI REST API for the AI-Powered Requirements-to-Test-Case Generator
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
from typing import List, Optional
from pydantic import BaseModel, Field

from .generator import TestCaseGenerator
from .models import GenerationRequest, GenerationResponse, TestCase


# Initialize FastAPI app
app = FastAPI(
    title="AI Requirements-to-Test-Case Generator",
    description="An AI-powered tool that automatically generates test cases from software requirements",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize generator
generator = TestCaseGenerator()


class RequirementsInput(BaseModel):
    """Input model for requirements"""
    requirements: List[str] = Field(
        ...,
        description="List of software requirements to generate test cases for",
        example=[
            "The system shall allow users to login with email and password",
            "The system shall lock account after 3 failed login attempts"
        ]
    )
    include_negative_tests: bool = Field(
        default=True,
        description="Include negative test cases"
    )
    include_boundary_tests: bool = Field(
        default=True,
        description="Include boundary test cases"
    )


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str


@app.get("/", response_model=HealthResponse)
async def root():
    """Health check endpoint"""
    return HealthResponse(status="healthy", version="1.0.0")


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(status="healthy", version="1.0.0")


@app.post("/generate", response_model=GenerationResponse)
async def generate_test_cases(input_data: RequirementsInput):
    """
    Generate test cases from software requirements.
    
    This endpoint accepts a list of software requirements and returns
    comprehensive test cases including functional, negative, and boundary tests.
    """
    if not input_data.requirements:
        raise HTTPException(status_code=400, detail="At least one requirement is required")
    
    try:
        response = generator.generate(input_data.requirements)
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating test cases: {str(e)}")


@app.post("/generate/markdown", response_class=PlainTextResponse)
async def generate_test_cases_markdown(input_data: RequirementsInput):
    """
    Generate test cases and return as Markdown format.
    
    Useful for documentation and reports.
    """
    if not input_data.requirements:
        raise HTTPException(status_code=400, detail="At least one requirement is required")
    
    try:
        response = generator.generate(input_data.requirements)
        markdown = generator.export_markdown(response)
        return markdown
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating test cases: {str(e)}")


@app.post("/analyze")
async def analyze_requirement(requirement: str):
    """
    Analyze a single requirement for testability.
    
    Returns testability assessment, potential ambiguities, and recommendations.
    """
    if not requirement:
        raise HTTPException(status_code=400, detail="Requirement text is required")
    
    # For now, return basic analysis
    # In full implementation, this would use LLM for analysis
    return {
        "requirement": requirement,
        "testability": "high" if len(requirement) > 20 else "medium",
        "word_count": len(requirement.split()),
        "has_measurable_criteria": any(word in requirement.lower() for word in ["shall", "must", "should"]),
        "recommendations": [
            "Consider adding specific acceptance criteria",
            "Include measurable outcomes where possible"
        ]
    }


# Run with: uvicorn src.api:app --reload --port 8000
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
