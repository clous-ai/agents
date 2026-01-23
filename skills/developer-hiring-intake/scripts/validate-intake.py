#!/usr/bin/env python3
"""
Validate engineering hiring intake documents for schema compliance,
legal issues, and best practices.

Usage:
    python validate-intake.py intake-file.json
"""

import sys
import json
import re
from datetime import datetime
from typing import Dict, List, Tuple

# Protected classes and biased language patterns
PROTECTED_CLASS_PATTERNS = [
    (r'\byoung\b', 'age'),
    (r'\benergetic\b', 'age (can imply young)'),
    (r'\bdigital native\b', 'age'),
    (r'\brecent grad', 'age'),
    (r'\bnative speaker\b', 'national origin'),
    (r'\bnative english\b', 'national origin'),
    (r'\bculture fit\b', 'potentially discriminatory'),
    (r'\bagile\b', 'disability (can imply physical ability)'),
    (r'\bhigh energy\b', 'potentially ableist'),
]

BIASED_LANGUAGE_PATTERNS = [
    (r'\bninjas?\b', 'use professional titles'),
    (r'\brock ?stars?\b', 'use professional titles'),
    (r'\bgurus?\b', 'use professional titles'),
    (r'\bcode wizards?\b', 'use professional titles'),
]


def load_json(filepath: str) -> Dict:
    """Load and parse JSON file."""
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"❌ Error: File not found: {filepath}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Error: Invalid JSON: {e}")
        sys.exit(1)


def validate_schema(data: Dict) -> List[str]:
    """Validate required fields and structure."""
    errors = []

    # Required top-level keys
    required_keys = ['role', 'business_context', 'requirements',
                     'competencies', 'compensation', 'timeline']

    for key in required_keys:
        if key not in data:
            errors.append(f"Missing required section: {key}")

    # Validate role section
    if 'role' in data:
        role_required = ['title', 'level', 'team', 'reports_to', 'location']
        for key in role_required:
            if key not in data['role']:
                errors.append(f"Missing required field: role.{key}")

    # Validate competencies sum to 1.0
    if 'competencies' in data:
        comp = data['competencies']
        if all(k in comp for k in ['technical', 'leadership', 'collaboration']):
            total_weight = sum([
                comp.get('technical', {}).get('weight', 0),
                comp.get('leadership', {}).get('weight', 0),
                comp.get('collaboration', {}).get('weight', 0)
            ])
            if abs(total_weight - 1.0) > 0.01:
                errors.append(f"Competency weights must sum to 1.0 (found {total_weight:.2f})")

    return errors


def check_biased_language(data: Dict) -> List[Tuple[str, str]]:
    """Check for biased or problematic language."""
    issues = []

    # Convert entire document to searchable text
    text = json.dumps(data, indent=2).lower()

    # Check protected class patterns
    for pattern, issue in PROTECTED_CLASS_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            issues.append((pattern, f"Protected class reference: {issue}"))

    # Check biased language
    for pattern, issue in BIASED_LANGUAGE_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            issues.append((pattern, issue))

    return issues


def validate_compensation(data: Dict) -> List[str]:
    """Validate compensation structure."""
    warnings = []

    if 'compensation' not in data:
        return warnings

    comp = data['compensation']
    base_range = comp.get('base_range', '')

    # Parse salary range
    match = re.search(r'\$?([\d,]+)k?-\$?([\d,]+)k?', base_range)
    if match:
        low = int(match.group(1).replace(',', '').replace('k', '000'))
        high = int(match.group(2).replace(',', '').replace('k', '000'))

        # Check spread
        spread_pct = (high - low) / low * 100
        if spread_pct < 15:
            warnings.append(f"Compensation range too narrow ({spread_pct:.0f}%). Recommend 15-25% spread.")
        elif spread_pct > 30:
            warnings.append(f"Compensation range very wide ({spread_pct:.0f}%). Consider narrowing to 15-25%.")

    return warnings


def validate_timeline(data: Dict) -> List[str]:
    """Validate timeline realism."""
    warnings = []

    if 'timeline' not in data:
        return warnings

    timeline = data['timeline']

    # Check interview capacity
    slots = timeline.get('interview_slots_per_week', 0)
    if slots < 3:
        warnings.append(f"Only {slots} interview slots/week may slow hiring process")

    # Check time to offer
    weeks = timeline.get('estimated_weeks_to_offer', 0)
    if weeks < 2:
        warnings.append("Estimated time to offer (<2 weeks) may be unrealistic")
    elif weeks > 8:
        warnings.append(f"Estimated time to offer ({weeks} weeks) is quite long - may lose candidates")

    return warnings


def validate_requirements(data: Dict) -> List[str]:
    """Validate requirements section."""
    warnings = []

    if 'requirements' not in data:
        return warnings

    reqs = data['requirements']

    # Check must-haves
    must_have = reqs.get('must_have', [])
    if len(must_have) < 3:
        warnings.append("Fewer than 3 must-have requirements may be too vague")
    elif len(must_have) > 10:
        warnings.append(f"{len(must_have)} must-have requirements may be too restrictive")

    # Check nice-to-haves
    nice_to_have = reqs.get('nice_to_have', [])
    if len(nice_to_have) > 8:
        warnings.append(f"{len(nice_to_have)} nice-to-have requirements may dilute focus")

    return warnings


def main():
    if len(sys.argv) != 2:
        print("Usage: python validate-intake.py intake-file.json")
        sys.exit(1)

    filepath = sys.argv[1]
    print(f"🔍 Validating: {filepath}\n")

    # Load data
    data = load_json(filepath)

    # Run validations
    schema_errors = validate_schema(data)
    biased_language = check_biased_language(data)
    comp_warnings = validate_compensation(data)
    timeline_warnings = validate_timeline(data)
    req_warnings = validate_requirements(data)

    # Report results
    has_errors = False

    if schema_errors:
        has_errors = True
        print("❌ SCHEMA ERRORS:")
        for error in schema_errors:
            print(f"   • {error}")
        print()

    if biased_language:
        has_errors = True
        print("⚠️  BIASED/PROBLEMATIC LANGUAGE:")
        for pattern, issue in biased_language:
            print(f"   • {issue}")
            print(f"     Pattern: '{pattern}'")
        print()

    if comp_warnings:
        print("💡 COMPENSATION WARNINGS:")
        for warning in comp_warnings:
            print(f"   • {warning}")
        print()

    if timeline_warnings:
        print("💡 TIMELINE WARNINGS:")
        for warning in timeline_warnings:
            print(f"   • {warning}")
        print()

    if req_warnings:
        print("💡 REQUIREMENTS WARNINGS:")
        for warning in req_warnings:
            print(f"   • {warning}")
        print()

    # Final summary
    if has_errors:
        print("❌ VALIDATION FAILED - Critical issues found")
        print("   Fix errors above before proceeding")
        sys.exit(1)
    elif any([comp_warnings, timeline_warnings, req_warnings]):
        print("⚠️  VALIDATION PASSED with warnings")
        print("   Review warnings above and adjust if needed")
        sys.exit(0)
    else:
        print("✅ VALIDATION PASSED - No issues found")
        print("   Intake document is ready for review")
        sys.exit(0)


if __name__ == '__main__':
    main()
