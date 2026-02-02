#!/usr/bin/env python3
"""Analyze requirements for biased language patterns."""
import sys
import json
import re

def analyze_text(text):
    issues = []
    
    # Protected class patterns
    patterns = [
        (r'\byoung\b', 'Age bias: "young"'),
        (r'\benergetic\b', 'Potential age bias: "energetic"'),
        (r'\bdigital native\b', 'Age bias: "digital native"'),
        (r'\bnative speaker\b', 'National origin bias'),
        (r'\brockstar|ninja|guru\b', 'Unprofessional terminology'),
    ]
    
    for pattern, issue in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            issues.append(issue)
    
    return issues

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: analyze-requirements.py <intake-file.json>")
        sys.exit(1)
    
    with open(sys.argv[1]) as f:
        data = json.load(f)
    
    text = json.dumps(data)
    issues = analyze_text(text)
    
    if issues:
        print("⚠️  Potential issues found:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("✅ No obvious biased language detected")
