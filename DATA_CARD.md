# Data Card – Day 4

## Dataset Overview
- **What:** Synthetic employee onboarding dataset for an HR Onboarding Agent.
- **Purpose:** Testing employee onboarding, document verification, HR approvals and onboarding task workflows.

## How the Data Was Created
- **Python Faker:** Generated synthetic Indian employee names, email addresses and dates using the `en_IN` locale.
- **Random seed:** 42
- **LLM:** Groq – `openai/gpt-oss-120b`
- **LLM usage:** Generated contextual HR remarks and verification/approval comments.
- **Script:** `scripts/generate_data.py`

## Dataset Size

| Table | Records |
|---|---:|
| onboarding_cases | 50 |
| documents | 200 |
| verification_checks | 174 |
| hr_approvals | 50 |
| onboarding_tasks | 150 |
| **Total** | **574** |

## Privacy
- **Real data:** No.
- All employee names, email addresses and records are synthetic.
- No real employee or customer information is included.

## Validation
- Unique IDs checked.
- Foreign-key relationships checked.
- Document and approval status consistency checked.
- Dataset validation passed.

## Known Limitations
- This dataset does not represent real employee records.
- HR policies and verification procedures are simplified.
- LLM-generated remarks may not reflect actual company policies.
- Additional scenarios and document types may be required for production use.