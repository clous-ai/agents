# Intake Output Schema (Detailed)

## Required JSON Keys
- role
  - title
  - level
  - track
  - team
  - manager
  - location
- business_context
  - reason
  - impact_of_delay
  - target_start_date
- responsibilities
- requirements
  - must_have
  - nice_to_have
- competencies
  - technical_weight
  - collaboration_weight
  - leadership_weight
- compensation
  - base_range
  - equity_or_bonus
  - notes
- timeline
  - urgency
  - interview_capacity

## Validation Rules
- Competency weights sum to 100
- Must-have list length between 4 and 7
- Base range includes min and max
