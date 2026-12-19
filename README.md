# Local LLM System Prompt Kit

A collection of tested system prompts and a Python CLI validator for local 3B-8B models. All prompts are tested offline with no API keys required.

**Copyright (c) 2026 Asdale Dynamics, LLC**

Created by [Dylan Asdale](https://dylanasdale.github.io), founder of ASDALE DYNAMICS, LLC.
Author of *The Massive AI Manual*.

## Overview

This kit provides:

- **Curated prompts**: Real, tested system prompts for various use cases (coding, writing, analysis, safety)
- **CLI validator**: Command-line tool to validate prompts against structure, safety, and format requirements
- **Pytest test suite**: Automated testing framework for prompt quality and compliance
- **Local-first**: Works completely offline, no API keys or internet required

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/local-llm-system-prompt-kit.git
cd local-llm-system-prompt-kit

# Install dependencies
pip install -r requirements.txt
```

## Usage

### CLI Validator

Validate a single prompt:

```bash
python -m validator validate --prompt "You are a helpful coding assistant. Always provide tested code examples."
```

Validate a directory of prompts:

```bash
python -m validator validate-dir --dir prompts/
```

Run all built-in tests:

```bash
pytest tests/
```

Run with verbose output:

```bash
pytest tests/ -v
```

## Prompts Collection

See the `prompts/` directory for available prompts:

- `coding.txt`: General coding assistant
- `python-specific.txt`: Python-focused coding
- `writing.txt`: General writing assistant
- `analysis.txt`: Data analysis assistant
- `safety.txt`: Safety-focused assistant

Each prompt file includes metadata in comments at the top.

## Project Structure

```
.
├── prompts/           # System prompt templates
├── tests/             # Pytest test suite
├── validator/         # CLI validator module
├── README.md          # This file
├── LICENSE            # MIT License
├── requirements.txt   # Python dependencies
└── idea.md            # Project origin story
```

## Requirements

- Python 3.8+
- Pytest 7.0+

## License

MIT License - see [LICENSE](LICENSE) for details.

## Contributing

Contributions are welcome! Please ensure:
- Prompts are tested and working
- New prompts include appropriate test cases
- No API keys or secrets in commits