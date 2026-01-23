---
name: health-check
description: Run comprehensive team health diagnostics
argument-hint: "[optional: team name]"
allowed-tools: [Read, Write, Bash, AskUserQuestion, Skill]
---

# Team Health Check

Run diagnostics on team performance, burnout risk, and overall health.

## Process

1. **Collect data**:
   - Git activity analysis (commits, PR patterns)
   - On-call metrics (incident load, after-hours pages)
   - Velocity trends (story points, PR throughput)
   - Feedback/sentiment data

2. **Analyze burnout indicators** using developer-burnout-diagnose skill:
   - After-hours work patterns
   - Weekend commits
   - On-call load distribution
   - Meeting overload

3. **Assess performance** using developer-performance-diagnostic skill:
   - Individual vs. systemic issues
   - Velocity trends
   - Quality metrics (bugs, incidents)
   - Delivery consistency

4. **Identify skill gaps** using developer-skills-inventory skill:
   - Current capabilities
   - Roadmap requirements
   - Critical gaps

5. **Generate health report**:
   - Overall health score
   - Key findings (red/yellow/green)
   - Root cause analysis
   - Recommended interventions

## Metrics Analyzed

- Git commits by hour/day
- PR review latency
- On-call incident frequency
- Velocity trends (last 6 months)
- Team survey responses (if available)

## Tips

- Run quarterly for trend detection
- Compare to historical baselines
- Focus on actionable insights
- Share findings with team
