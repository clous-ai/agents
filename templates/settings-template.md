# Clous Engineering Management Plugin - Team Settings Template

Copy this file to `.claude/clous-eng-mgmt.local.md` in your project root and customize for your team.

```markdown
---
# ═══════════════════════════════════════════════════════════════
# Team Configuration
# ═══════════════════════════════════════════════════════════════

team_name: "Your Team Name"
company_name: "Your Company"
company_stage: "scaleup"  # Options: startup, scaleup, enterprise
team_size: 30
department: "Engineering"

# ═══════════════════════════════════════════════════════════════
# Engineering Levels & Career Ladder
# ═══════════════════════════════════════════════════════════════

engineering_levels:
  - name: "Junior Engineer"
    level_code: "L3"
    years_exp: "0-2"
    description: "Early career, learning fundamentals"

  - name: "Engineer"
    level_code: "L4"
    years_exp: "2-4"
    description: "Solid fundamentals, independent execution"

  - name: "Senior Engineer"
    level_code: "L5"
    years_exp: "4-7"
    description: "Technical expertise, mentoring junior engineers"

  - name: "Staff Engineer"
    level_code: "L6"
    years_exp: "7-10"
    description: "Technical leadership across multiple teams"

  - name: "Senior Staff Engineer"
    level_code: "L7"
    years_exp: "10-15"
    description: "Organizational technical leadership"

  - name: "Principal Engineer"
    level_code: "L8"
    years_exp: "15+"
    description: "Company-wide technical vision and strategy"

# ═══════════════════════════════════════════════════════════════
# Performance Management
# ═══════════════════════════════════════════════════════════════

performance_cycle: "biannual"  # Options: quarterly, biannual, annual
performance_review_month: [3, 9]  # March and September

feedback_culture: "continuous"  # Options: continuous, structured
feedback_frequency: "monthly"  # How often 1:1s include formal feedback

# Performance ratings
performance_ratings:
  - "Exceeds Expectations"
  - "Meets Expectations"
  - "Needs Improvement"
  - "Does Not Meet Expectations"

# PIP configuration
pip_duration_days: 90
pip_checkpoint_frequency: "biweekly"

# ═══════════════════════════════════════════════════════════════
# Compensation & Benefits
# ═══════════════════════════════════════════════════════════════

compensation_philosophy: "market-rate"  # market-rate, above-market, cost-effective

# Salary bands (optional - used for benchmarking)
compensation_bands:
  junior: "$100k-140k"
  engineer: "$140k-180k"
  senior: "$180k-240k"
  staff: "$240k-320k"
  senior_staff: "$320k-400k"
  principal: "$400k+"

# Equity structure
equity_structure:
  type: "stock_options"  # stock_options, rsu, none
  cliff_months: 12
  vesting_years: 4
  refresh_cycle: "annual"

# ═══════════════════════════════════════════════════════════════
# Hiring & Recruiting
# ═══════════════════════════════════════════════════════════════

hiring_locations:
  - "Remote (US)"
  - "San Francisco, CA"
  - "New York, NY"

standard_interview_loop:
  - stage: "Recruiter Screen"
    duration_minutes: 30
  - stage: "Technical Screen"
    duration_minutes: 60
  - stage: "Coding Interview"
    duration_minutes: 90
  - stage: "System Design"
    duration_minutes: 60
  - stage: "Behavioral Interview"
    duration_minutes: 45
  - stage: "Hiring Manager"
    duration_minutes: 45

target_time_to_hire_days: 30
interview_slots_per_week: 10

# ═══════════════════════════════════════════════════════════════
# Onboarding
# ═══════════════════════════════════════════════════════════════

onboarding_duration_days: 90
onboarding_buddy_program: true
onboarding_checkpoints: [7, 30, 60, 90]  # Days

# ═══════════════════════════════════════════════════════════════
# Team Culture & Values
# ═══════════════════════════════════════════════════════════════

core_values:
  - "Customer obsession"
  - "Technical excellence"
  - "Ownership and accountability"
  - "Continuous learning"

work_environment:
  remote_policy: "hybrid"  # remote, hybrid, in-office
  core_hours: "10am-4pm PT"
  timezone_span: "US timezones"
  meeting_free_days: ["Wednesday"]

# ═══════════════════════════════════════════════════════════════
# Technical & Operations
# ═══════════════════════════════════════════════════════════════

tech_stack:
  - "Python"
  - "React"
  - "TypeScript"
  - "PostgreSQL"
  - "Kubernetes"

development_practices:
  - "Agile/Scrum"
  - "Code reviews required"
  - "CI/CD"
  - "Test-driven development"

on_call_rotation:
  enabled: true
  rotation_duration: "1 week"
  frequency_per_engineer: "quarterly"
  compensation: "time off"

# Git repositories for burnout analysis
git_repos:
  - "/path/to/main-app"
  - "/path/to/infrastructure"

# ═══════════════════════════════════════════════════════════════
# Legal & Compliance
# ═══════════════════════════════════════════════════════════════

jurisdiction: "US-California"  # Affects legal guidance
legal_review_required: true
hr_approval_required:
  - "PIPs"
  - "Terminations"
  - "Promotions above Senior"

# EEOC compliance
eeoc_compliance_enabled: true
bias_training_required: true

# ═══════════════════════════════════════════════════════════════
# Integrations (Future)
# ═══════════════════════════════════════════════════════════════

integrations:
  hris: "none"  # bamboo, workday, rippling, none
  ats: "none"   # greenhouse, lever, ashby, none
  communication: "slack"  # slack, teams, none
---

## Additional Team Context

### Team Mission
[Describe your team's mission and objectives]

### Recent Changes
- [Any recent org changes, pivots, or initiatives]

### Key Challenges
- [Current challenges the team is facing]

### Success Metrics
- [How you measure team success]
```
