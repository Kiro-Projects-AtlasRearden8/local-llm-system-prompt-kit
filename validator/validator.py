"""
Core validation logic for system prompts.
"""

import re
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class ValidationResult:
    """Result of validating a system prompt."""
    prompt: str
    valid: bool
    errors: List[str]
    warnings: List[str]
    checks_passed: List[str]


class PromptValidator:
    """Validates system prompts against various criteria."""
    
    def __init__(self):
        # Required elements - missing these makes the prompt invalid
        self.required_elements = [
            (r'^You are\b', 'Address the model directly', re.MULTILINE),
            (r'\bstep[- ]?by[- ]?step\b|\bstep by step\b', 'Step-by-step guidance', re.IGNORECASE),
        ]
        self.safety_keywords = [
            'harmless', 'ethical', 'safe', 'medical', 'legal', 'financial',
            'diagnosis', 'treatment', 'legal advice', 'investment advice'
        ]
        
    def validate_structure(self, prompt: str) -> ValidationResult:
        """Validate prompt structure and basic requirements."""
        errors = []
        warnings = []
        checks_passed = []
        
        # Check minimum length
        if len(prompt.strip()) < 50:
            errors.append("Prompt is too short (minimum 50 characters)")
        else:
            checks_passed.append("Minimum length check passed")
        
        # Check for direct model addressing
        has_direct_address = any(re.search(pattern, prompt, flags or 0) 
                                for pattern, _, flags in self.required_elements)
        if not has_direct_address:
            errors.append("Prompt should directly address the model (e.g., 'You are...')")
        else:
            checks_passed.append("Direct model addressing found")
        
        # Check for beginner-friendly language (optional)
        has_beginner_lang = bool(re.search(r'\bbeginner[s]?\b', prompt, re.IGNORECASE))
        if has_beginner_lang:
            checks_passed.append("Beginner-friendly language detected")
        else:
            warnings.append("Consider adding beginner-friendly language")
        
        # Check for step-by-step guidance
        has_step_by_step = bool(re.search(r'\bstep[- ]?by[- ]?step\b', prompt, re.IGNORECASE))
        if has_step_by_step:
            checks_passed.append("Step-by-step guidance mentioned")
        
        # Check for safety/harmlessness elements
        has_safety = any(keyword in prompt.lower() for keyword in self.safety_keywords)
        if has_safety:
            checks_passed.append("Safety/harmlessness elements present")
        else:
            warnings.append("Consider adding safety guidelines for ethical assistance")
        
        # Check for practical examples
        has_examples = bool(re.search(r'\bexample[s]?\b|\bexamples?\b', prompt, re.IGNORECASE))
        if has_examples:
            checks_passed.append("Examples mentioned")
        
        # Check for clear formatting
        lines = [line.strip() for line in prompt.split('\n') if line.strip()]
        if len(lines) < 3:
            warnings.append("Prompt might benefit from more structured formatting")
        else:
            checks_passed.append("Adequate formatting structure")
        
        return ValidationResult(
            prompt=prompt,
            valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            checks_passed=checks_passed
        )
    
    def validate_format(self, prompt: str) -> ValidationResult:
        """Validate prompt format specific requirements."""
        errors = []
        checks_passed = []
        
        # Check for metadata header
        has_metadata = prompt.startswith('# System Prompt:')
        if has_metadata:
            checks_passed.append("Metadata header present")
        else:
            warnings = ["Consider adding metadata header (# System Prompt: ...)"]
        
        # Check for bullet points or numbered lists
        has_list_structure = bool(re.search(r'[-*]\s|\d+\.\s', prompt))
        if has_list_structure:
            checks_passed.append("List structure detected")
        
        # Check for clear instructions section
        has_instructions = bool(re.search(r'\b(you|your)\b', prompt))
        if has_instructions:
            checks_passed.append("Clear user/model instructions")
        
        return ValidationResult(
            prompt=prompt,
            valid=len(errors) == 0,
            errors=errors,
            warnings=warnings if 'warnings' in dir() else [],
            checks_passed=checks_passed
        )
    
    def validate(self, prompt: str) -> ValidationResult:
        """Run all validations on a prompt."""
        structure_result = self.validate_structure(prompt)
        format_result = self.validate_format(prompt)
        
        # Merge results
        all_errors = structure_result.errors + format_result.errors
        all_warnings = structure_result.warnings + format_result.warnings
        all_passed = structure_result.checks_passed + format_result.checks_passed
        
        return ValidationResult(
            prompt=prompt,
            valid=len(all_errors) == 0,
            errors=all_errors,
            warnings=all_warnings,
            checks_passed=list(set(all_passed))  # Remove duplicates
        )


def validate_prompt(prompt: str) -> ValidationResult:
    """Convenience function to validate a prompt."""
    validator = PromptValidator()
    return validator.validate(prompt)