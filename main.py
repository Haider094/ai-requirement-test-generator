#!/usr/bin/env python3
"""
CLI entry point for the AI-Powered Requirements-to-Test-Case Generator
"""

import argparse
import json
import sys
from pathlib import Path

from src.generator import TestCaseGenerator


def main():
    parser = argparse.ArgumentParser(
        description="AI-Powered Requirements-to-Test-Case Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Generate test cases from a requirements file
  python main.py --input requirements.txt --output tests.md

  # Generate with JSON output
  python main.py --input requirements.txt --output tests.json --format json

  # Generate from command line requirement
  python main.py --requirement "The system shall allow users to login"
        """
    )
    
    parser.add_argument(
        "--input", "-i",
        type=str,
        help="Path to requirements file (one requirement per line)"
    )
    
    parser.add_argument(
        "--output", "-o",
        type=str,
        help="Output file path"
    )
    
    parser.add_argument(
        "--format", "-f",
        type=str,
        choices=["json", "markdown", "md"],
        default="markdown",
        help="Output format (default: markdown)"
    )
    
    parser.add_argument(
        "--requirement", "-r",
        type=str,
        help="Single requirement to generate tests for"
    )
    
    parser.add_argument(
        "--api-key",
        type=str,
        help="OpenAI API key (or set OPENAI_API_KEY env var)"
    )
    
    args = parser.parse_args()
    
    # Validate arguments
    if not args.input and not args.requirement:
        parser.error("Either --input or --requirement is required")
    
    # Initialize generator
    generator = TestCaseGenerator(api_key=args.api_key)
    
    # Get requirements
    requirements = []
    
    if args.requirement:
        requirements = [args.requirement]
    elif args.input:
        input_path = Path(args.input)
        if not input_path.exists():
            print(f"Error: Input file '{args.input}' not found", file=sys.stderr)
            sys.exit(1)
        
        with open(input_path, 'r') as f:
            requirements = [line.strip() for line in f if line.strip()]
    
    if not requirements:
        print("Error: No requirements found", file=sys.stderr)
        sys.exit(1)
    
    print(f"Generating test cases for {len(requirements)} requirement(s)...")
    
    # Generate test cases
    response = generator.generate(requirements)
    
    # Format output
    if args.format == "json":
        output = response.model_dump_json(indent=2)
    else:
        output = generator.export_markdown(response)
    
    # Write or print output
    if args.output:
        output_path = Path(args.output)
        with open(output_path, 'w') as f:
            f.write(output)
        print(f"Test cases written to: {args.output}")
    else:
        print(output)
    
    # Print summary
    print(f"\nSummary:")
    print(f"  Total Requirements: {response.summary['total_requirements']}")
    print(f"  Total Test Cases: {response.summary['total_test_cases']}")
    print(f"  By Type: {response.summary['by_type']}")


if __name__ == "__main__":
    main()
