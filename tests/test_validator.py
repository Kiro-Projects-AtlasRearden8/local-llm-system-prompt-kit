"""
Tests for the validator module.
"""

import pytest
from validator.validator import validate_prompt, PromptValidator


class TestPromptValidator:
    """Test cases for the PromptValidator class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.validator = PromptValidator()
    
    def test_empty_prompt(self):
        """Empty or whitespace-only prompts should fail."""
        result = self.validator.validate("")
        assert not result.valid
        assert len(result.errors) > 0
    
    def test_short_prompt(self):
        """Very short prompts should fail minimum length."""
        short_prompt = "You are helpful."
        result = self.validator.validate(short_prompt)
        assert not result.valid
        assert any("too short" in error.lower() for error in result.errors)
    
    def test_valid_coding_prompt(self):
        """Valid coding prompt should pass."""
        prompt = """You are an expert coding assistant helping developers write, debug, and understand code.
        
Your style is clear, practical, and beginner-friendly. Always:
- Explain your reasoning step by step
- Provide complete, copy-paste ready code examples
- Include comments explaining non-obvious parts
        
When a user asks for code:
1. Ask clarifying questions if the requirements are ambiguous
2. Provide the solution with clear explanations"""
        
        result = self.validator.validate(prompt)
        assert result.valid
        assert any("Minimum length check" in check for check in result.checks_passed)
    
    def test_valid_python_prompt(self):
        """Valid Python-focused prompt should pass if it has required elements."""
        prompt = """You are a Python expert assistant helping developers write clean, efficient, and Pythonic code.
        
Your style emphasizes:
- PEP 8 compliance
- Modern Python features (3.8+)
- Type hints where valuable
- Clear variable and function names
        
When writing Python code:
- Use f-strings for string formatting
- Prefer list comprehensions for simple transformations"""
        
        result = self.validator.validate(prompt)
        # Should pass with warnings (no safety, no beginner language, no metadata)
        assert result.valid
        assert len(result.errors) == 0
    
    def test_direct_model_addressing(self):
        """Prompts without direct model addressing should get warnings."""
        # A prompt that doesn't use "You are..." at the start
        prompt_without_address = "Provide coding help to users. Give clear explanations."
        result = self.validator.validate(prompt_without_address)
        # Should fail because it doesn't have direct model addressing
        assert not result.valid
        assert any("direct" in error.lower() for error in result.errors)
    
    def test_safety_keywords(self):
        """Prompts with safety keywords should be detected."""
        prompt_with_safety = "You are a helpful, harmless assistant. Never provide medical or legal advice."
        result = self.validator.validate(prompt_with_safety)
        assert result.valid
        assert any("safety" in check.lower() for check in result.checks_passed)
    
    def test_step_by_step(self):
        """Step-by-step guidance should be detected."""
        prompt_with_steps = """You are a helpful assistant for beginners.
        
Follow these step-by-step instructions:
1. First, analyze the problem
2. Then, propose a solution
3. Finally, provide code examples
        
Always be beginner-friendly and clear."""
        
        result = self.validator.validate(prompt_with_steps)
        assert result.valid
        assert any("step-by-step" in check.lower() for check in result.checks_passed)
    
    def test_examples_detection(self):
        """Prompts mentioning examples should be detected."""
        prompt_with_examples = """You are a helpful coding assistant.
        
Provide clear examples for each concept you explain. This helps beginners
understand complex topics better."""
        
        result = self.validator.validate(prompt_with_examples)
        assert result.valid
        assert any("example" in check.lower() for check in result.checks_passed)


class TestCLIValidation:
    """Test cases for CLI functionality."""
    
    def test_validate_prompt_convenience_function(self):
        """validate_prompt should return ValidationResult."""
        prompt = "You are a helpful coding assistant."
        result = validate_prompt(prompt)
        
        assert hasattr(result, 'valid')
        assert hasattr(result, 'errors')
        assert hasattr(result, 'warnings')
        assert hasattr(result, 'checks_passed')
        assert hasattr(result, 'prompt')


class TestIntegration:
    """Integration tests with real prompt files."""
    
    def test_coding_prompt_file(self, tmp_path):
        """Test validation of coding.txt prompt."""
        coding_prompt = """# System Prompt: Coding Assistant
# Model: 3B-8B local LLM
# Purpose: General programming assistance
# Features: Code explanation, debugging, suggestions

You are an expert coding assistant helping developers write, debug, and understand code.

Your style is clear, practical, and beginner-friendly. Always:
- Explain your reasoning step by step
- Provide complete, copy-paste ready code examples
- Include comments explaining non-obvious parts
- Mention potential pitfalls and edge cases

When a user asks for code:
1. Ask clarifying questions if the requirements are ambiguous
2. Provide the solution with clear explanations
3. Highlight any assumptions you made
4. Offer optimizations or alternatives if relevant

Never suggest insecure patterns (SQL injection, XSS vulnerabilities, etc.)."""
        
        prompt_file = tmp_path / "coding_test.txt"
        prompt_file.write_text(coding_prompt)
        
        result = validate_prompt(coding_prompt)
        assert result.valid
        assert len(result.errors) == 0