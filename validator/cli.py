"""
Command-line interface for the prompt validator.
"""

import argparse
import sys
from pathlib import Path

from .validator import validate_prompt, PromptValidator


def validate_single_prompt(prompt_text: str, verbose: bool = False) -> int:
    """Validate a single prompt string."""
    validator = PromptValidator()
    result = validator.validate(prompt_text)
    
    # Output results
    if result.valid:
        print(f"✅ VALID")
        print(f"Checks passed: {len(result.checks_passed)}")
        for check in result.checks_passed:
            print(f"  ✓ {check}")
    else:
        print(f"❌ INVALID")
        print(f"Errors ({len(result.errors)}):")
        for error in result.errors:
            print(f"  ✗ {error}")
    
    if result.warnings:
        print(f"\nWarnings ({len(result.warnings)}):")
        for warning in result.warnings:
            print(f"  ⚠ {warning}")
    
    if verbose and not result.valid:
        print(f"\nPrompt preview:\n{prompt_text[:200]}...")
    
    return 0 if result.valid else 1


def validate_file(file_path: Path, verbose: bool = False) -> int:
    """Validate a prompt from a file."""
    try:
        prompt_text = file_path.read_text()
        print(f"Validating: {file_path}")
        return validate_single_prompt(prompt_text, verbose)
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        return 1


def validate_directory(dir_path: Path, verbose: bool = False) -> int:
    """Validate all prompt files in a directory."""
    prompt_files = list(dir_path.glob("*.txt")) + list(dir_path.glob("*.md"))
    
    if not prompt_files:
        print(f"No prompt files found in {dir_path}")
        return 0
    
    print(f"Found {len(prompt_files)} prompt file(s) to validate\n")
    
    failures = 0
    for prompt_file in sorted(prompt_files):
        result = validate_file(prompt_file, verbose)
        if result != 0:
            failures += 1
        print()  # Blank line between files
    
    if failures > 0:
        print(f"❌ {failures} prompt(s) failed validation")
        return 1
    
    print(f"✅ All {len(prompt_files)} prompt(s) validated successfully")
    return 0


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="Validate system prompts for local LLMs",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m validator validate --prompt "You are a helpful assistant..."
  python -m validator validate --file prompts/coding.txt
  python -m validator validate-dir --dir prompts/
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Single prompt validation
    prompt_parser = subparsers.add_parser("validate", help="Validate a prompt")
    prompt_group = prompt_parser.add_mutually_exclusive_group(required=True)
    prompt_group.add_argument("--prompt", "-p", help="Prompt text to validate")
    prompt_group.add_argument("--file", "-f", type=Path, help="File containing prompt")
    prompt_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    # Directory validation
    dir_parser = subparsers.add_parser("validate-dir", help="Validate all prompts in directory")
    dir_parser.add_argument("--dir", "-d", type=Path, required=True, help="Directory containing prompts")
    dir_parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")
    
    args = parser.parse_args()
    
    if args.command == "validate":
        if args.prompt:
            return validate_single_prompt(args.prompt, args.verbose)
        elif args.file:
            return validate_file(args.file, args.verbose)
    elif args.command == "validate-dir":
        return validate_directory(args.dir, args.verbose)
    else:
        parser.print_help()
        return 1


if __name__ == "__main__":
    sys.exit(main())