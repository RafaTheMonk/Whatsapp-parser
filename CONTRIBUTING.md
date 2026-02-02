# Contributing to WhatsApp Parser

> Created by **Rafael Brito** | [GitHub](https://github.com/RafaTheMonk)

First off, thank you for considering contributing to WhatsApp Parser! 🎉

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Project Structure](#project-structure)
- [Adding New Tags](#adding-new-tags)
- [Submitting Changes](#submitting-changes)
- [Style Guide](#style-guide)

---

## Code of Conduct

This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

---

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title** describing the issue
- **Steps to reproduce** the behavior
- **Expected behavior** vs what actually happened
- **Sample input** (anonymized chat export if possible)
- **Python version** and OS

### 💡 Suggesting Features

Feature requests are welcome! Please include:

- **Use case** - Why do you need this feature?
- **Proposed solution** - How should it work?
- **Alternatives considered** - Other ways to solve this

### 🔧 Pull Requests

1. Fork the repo
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## Development Setup

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/Whatsapp-parser.git
cd Whatsapp-parser

# No dependencies needed! Just Python 3.8+

# Test with the example file
python parser.py example_chat.txt --output all

# Show available tags
python parser.py --tags
```

### Running Tests

```bash
# Basic functionality test
python parser.py example_chat.txt

# Test all output formats
python parser.py example_chat.txt --output all

# Test without auto-detection
python parser.py example_chat.txt --no-auto-detect
```

---

## Project Structure

```
Whatsapp-parser/
├── parser.py              # Main script (all logic here)
├── README.md              # Documentation (Portuguese)
├── README_EN.md           # Documentation (English)
├── TAGS_GUIA_RAPIDO.md    # Quick reference (Portuguese)
├── TAGS_QUICK_GUIDE.md    # Quick reference (English)
├── example_chat.txt       # Example chat for testing
├── CONTRIBUTING.md        # This file
├── CODE_OF_CONDUCT.md     # Community guidelines
├── LICENSE                # MIT License
└── .gitignore             # Git ignore rules
```

### Key Components in parser.py

| Section | Description |
|---------|-------------|
| `TAGS_CONFIG` | Dictionary with all tags, emojis, and aliases |
| `ALIAS_MAP` | Auto-generated map from aliases to main tags |
| `ParsedItem` | Dataclass for a single parsed item |
| `ParseResult` | Dataclass for complete parsing result |
| `WhatsAppParser` | Main parser class |
| `export_*` | Export functions (JSON, CSV, Markdown) |
| `main()` | CLI entry point |

---

## Adding New Tags

### Step 1: Add to TAGS_CONFIG

```python
TAGS_CONFIG = {
    # ... existing tags ...

    # Add your new tag
    "newtag": {
        "emoji": "🆕",
        "description": "Description of what this tag is for",
        "aliases": ["alias1", "alias2", "alias3"]
    },
}
```

### Step 2: Update Documentation

Add the new tag to:
- `README.md` (Portuguese table)
- `README_EN.md` (English table)
- `TAGS_GUIA_RAPIDO.md` (Portuguese quick guide)
- `TAGS_QUICK_GUIDE.md` (English quick guide)

### Step 3: Update print_tags_help()

If your tag belongs to a new category, add it to the `categories` dict in `print_tags_help()`.

### Step 4: Test

```bash
# Create a test message
echo "28/01/2026 10:00 - You: newtag: test content" > test.txt
python parser.py test.txt
rm test.txt
```

---

## Adding Auto-Detection

To add automatic content detection, modify `auto_detect_content()`:

```python
def auto_detect_content(self, text: str) -> tuple[Optional[str], dict]:
    metadata = {}

    # Add your detection logic
    if 'your_pattern' in text.lower():
        return 'your_tag', metadata

    # ... rest of the method
```

---

## Submitting Changes

### Commit Messages

Use clear, descriptive commit messages:

```
feat: Add new tag for recipes
fix: Handle edge case in date parsing
docs: Update README with new examples
refactor: Simplify export_json function
```

### Pull Request Checklist

- [ ] Code follows the project style
- [ ] Self-review completed
- [ ] Documentation updated (if needed)
- [ ] Tested with example_chat.txt
- [ ] All output formats work (JSON, CSV, MD)

---

## Style Guide

### Python Style

- Follow PEP 8
- Use descriptive variable names
- Add comments for complex logic
- Keep functions focused and small

### Documentation Style

- Use clear, simple language
- Include examples
- Keep both PT and EN versions in sync

---

## Questions?

Feel free to open an issue with the `question` label!

---

**Thank you for contributing!** 🚀

*Created by Rafael Brito*
