#!/usr/bin/env python3
"""
Vibe Coding Validator
Analyzes AI-generated code for security vulnerabilities and code quality issues.
Translates findings into plain English using Claude AI.
"""

import sys
import json
import subprocess
from pathlib import Path
from anthropic import Anthropic
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

def run_bandit_scan(file_path):
    """
    Run Bandit security scanner on the provided file.
    Returns JSON results.
    """
    try:
        result = subprocess.run(
            ['bandit', '-f', 'json', file_path],
            capture_output=True,
            text=True
        )
        return json.loads(result.stdout)
    except Exception as e:
        print(f"Error running Bandit: {e}")
        return None

def run_pylint_scan(file_path):
    """
    Run Pylint code quality checker on the provided file.
    Returns JSON results.
    """
    try:
        result = subprocess.run(
            ['pylint', '--output-format=json', file_path],
            capture_output=True,
            text=True
        )
        return json.loads(result.stdout)
    except Exception as e:
        print(f"Error running Pylint: {e}")
        return None

def calculate_safety_score(bandit_results, pylint_results):
    """
    Calculate a safety score from 0-100 based on findings.
    100 = perfect, 0 = critical issues
    """
    score = 100
    
    # Deduct points for security issues
    if bandit_results and 'results' in bandit_results:
        for issue in bandit_results['results']:
            severity = issue.get('issue_severity', 'LOW')
            if severity == 'HIGH':
                score -= 20
            elif severity == 'MEDIUM':
                score -= 10
            elif severity == 'LOW':
                score -= 5
    
    # Deduct points for code quality issues
    if pylint_results:
        for issue in pylint_results:
            msg_type = issue.get('type', 'info')
            if msg_type == 'error':
                score -= 10
            elif msg_type == 'warning':
                score -= 5
            elif msg_type == 'convention':
                score -= 2
    
    return max(0, score)

def explain_findings_with_claude(bandit_results, pylint_results, score):
    """
    Use Claude AI to translate technical findings into plain English.
    Returns a business-friendly explanation.
    """
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        return "⚠️  No API key found. Set ANTHROPIC_API_KEY in .env file."
    
    client = Anthropic(api_key=api_key)
    
    # Prepare findings summary
    security_issues = []
    if bandit_results and 'results' in bandit_results:
        for issue in bandit_results['results'][:5]:  # Top 5
            security_issues.append({
                'issue': issue['issue_text'],
                'severity': issue['issue_severity'],
                'line': issue['line_number']
            })
    
    quality_issues_count = len(pylint_results) if pylint_results else 0
    
    # Build prompt for Claude
    prompt = f"""You're explaining code analysis results to a business executive who isn't technical.

Safety Score: {score}/100

Security Issues Found: {len(security_issues)}
{json.dumps(security_issues, indent=2)}

Code Quality Issues: {quality_issues_count}

Explain in 2-3 sentences:
1. What the main risks are in plain English
2. What could happen to the business if this code was deployed
3. One specific action to fix it

Be direct. No jargon. Focus on business impact."""

    try:
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return message.content[0].text
    except Exception as e:
        return f"Error getting AI explanation: {e}"

def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python vibe_validator.py <python_file>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not Path(file_path).exists():
        print(f"Error: File '{file_path}' not found")
        sys.exit(1)
    
    print(f"\n🔍 Analyzing: {file_path}\n")
    
    # Run scans
    print("Running security scan...")
    bandit_results = run_bandit_scan(file_path)
    
    print("Running code quality scan...")
    pylint_results = run_pylint_scan(file_path)
    
    # Calculate score
    score = calculate_safety_score(bandit_results, pylint_results)
    
    # Display results
    print(f"\n{'='*50}")
    print(f"SAFETY SCORE: {score}/100")
    print(f"{'='*50}\n")
    
    # Show security issues
    if bandit_results and 'results' in bandit_results:
        print(f"🔒 Security Issues Found: {len(bandit_results['results'])}")
        for issue in bandit_results['results'][:5]:
            print(f"  - {issue['issue_text']} (Line {issue['line_number']})")
        print()
    
    # Show code quality issues
    if pylint_results:
        errors = [i for i in pylint_results if i['type'] == 'error']
        warnings = [i for i in pylint_results if i['type'] == 'warning']
        print(f"⚠️  Code Quality Issues:")
        print(f"  - Errors: {len(errors)}")
        print(f"  - Warnings: {len(warnings)}")
        print()
    
    # Get AI explanation
    print("🤖 Getting plain-English explanation...\n")
    explanation = explain_findings_with_claude(bandit_results, pylint_results, score)
    
    print(f"{'='*50}")
    print("BUSINESS IMPACT SUMMARY")
    print(f"{'='*50}\n")
    print(explanation)
    print()

if __name__ == "__main__":
    main()