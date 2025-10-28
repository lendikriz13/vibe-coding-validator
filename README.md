# Vibe Coding Validator

Analyzes AI-generated Python code for security vulnerabilities and code quality issues. Translates technical findings into plain-English business impact.

## The Problem

AI tools like ChatGPT and Claude can generate code fast. But how do you know it's actually safe to deploy?

This validator scans your code and explains risks in language business leaders understand.

## What It Does

- **Security Scan**: Uses Bandit to find vulnerabilities (hardcoded passwords, SQL injection, command injection, etc.)
- **Quality Check**: Uses Pylint to find bugs, bad patterns, and maintainability issues
- **Safety Score**: Calculates 0-100 score based on findings
- **Plain-English Explanation**: Uses Claude AI to translate technical jargon into business impact

## Example Output

### Unsafe Code (11/100)
```
🔒 Security Issues Found: 7
  - Possible hardcoded password: 'admin123' (Line 7)
  - subprocess call with shell=True identified, security issue. (Line 16)
  
BUSINESS IMPACT SUMMARY
Your code has serious security holes - it's like leaving your office doors 
unlocked with the keys on the desk. If deployed, this could lead to a complete 
system breach where attackers steal customer data, delete files, or shut down 
your operations entirely.
```

### Clean Code (76/100)
```
🔒 Security Issues Found: 0

BUSINESS IMPACT SUMMARY
Your code has 9 quality issues that make it harder to maintain and more prone 
to future bugs, but no immediate security threats. The software will likely 
work now but could become expensive to fix later.
```

## Installation

1. **Clone this repo:**
```bash
git clone https://github.com/yourusername/vibe-coding-validator.git
cd vibe-coding-validator
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# source venv/bin/activate    # Mac/Linux
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up API key:**

Create a `.env` file:
```
ANTHROPIC_API_KEY=your_key_here
```

Get your API key at: https://console.anthropic.com/settings/keys

## Usage
```bash
python vibe_validator.py path/to/your/code.py
```

**Example:**
```bash
python vibe_validator.py examples/sample_code.py
```

## What Gets Checked

**Security Issues:**
- Hardcoded passwords and API keys
- SQL injection vulnerabilities
- Command injection risks
- Unsafe deserialization
- Path traversal vulnerabilities
- Use of unsafe cryptographic functions

**Code Quality:**
- Errors (bugs that will crash)
- Warnings (bad patterns)
- Convention violations
- Complexity issues

## Built With

- **Bandit** - Security vulnerability scanner
- **Pylint** - Code quality analyzer
- **Claude AI** - Plain-English translation
- **Python 3.12+**

## Use Cases

**For Developers:**
- Validate AI-generated code before deployment
- Learn secure coding patterns
- Catch vulnerabilities early

**For Businesses:**
- Understand technical risk in plain English
- Avoid costly security breaches
- Make informed decisions about AI-generated code

**For Consultants:**
- Demo tool for code review engagements
- Educational tool for security training
- Starting point for custom validation pipelines

## Project Background

Part of #52WeeksOfAI challenge - building 52 AI automation systems in 52 weeks.

**Week 3 Focus:** Responsible vibe coding with validation.

## License

MIT License - use freely, attribution appreciated.

## Author

Lendi Krizogono  
Building AI systems that solve real problems.  
[LinkedIn](https://linkedin.com/in/lendikrizogono)

---

**Vibe coding is powerful. Validation makes it professional.**