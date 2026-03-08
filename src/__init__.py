"""
AI-Powered Requirements-to-Test-Case Generator

An AI-driven tool that automatically analyzes software requirements 
and generates comprehensive test cases.
"""

from .generator import TestCaseGenerator
from .models import TestCase, TestStep, GenerationRequest, GenerationResponse

__version__ = "1.0.0"
__all__ = ["TestCaseGenerator", "TestCase", "TestStep", "GenerationRequest", "GenerationResponse"]
