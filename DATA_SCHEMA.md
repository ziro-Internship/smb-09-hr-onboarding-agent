# Data Schema (Day 3)

## Project: HR Onboarding Agent

All data used in this schema is synthetic. No real employee information is included.

## 1. Tables

### Table 1: onboarding_cases

Stores the basic information of new employees undergoing onboarding.

| Field | Type | Example | Notes |
|---|---|---|---|
| onboarding_id | text | ONB001 | Primary key |
| full_name | text | Ananya Rao | Synthetic name |
| email | text | ananya@example.com | Employee email |
| job_role | text | Data Analyst | Joining role |
| joining_date | date | 2026-12-30 | Expected joining date |
| status | text | pending_review | pending_review, approved, rejected |

### Table 2: documents

Stores information about documents submitted by new employees.

| Field | Type | Example | Notes |
|---|---|---|---|
| document_id | text | DOC001 | Primary key |
| onboarding_id | text | ONB001 | Foreign key |
| document_type | text | Aadhaar | Document category |
| file_name | text | aadhaar.pdf | Synthetic file name |
| submitted_at | date | 2026-12-20 | Submission date |
| status | text | submitted | submitted, missing, verified, rejected |

### Table 3: verification_checks

Tracks document verification results.

| Field | Type | Example | Notes |
|---|---|---|---|
| check_id | text | VER001 | Primary key |
| document_id | text | DOC001 | Foreign key |
| checked_by | text | HR001 | HR reviewer ID |
| result | text | verified | verified, rejected, pending |
| remarks | text | Details match | Verification notes |
| checked_at | date | 2026-12-21 | Verification date |

### Table 4: hr_approvals

Stores human review and approval decisions.

| Field | Type | Example | Notes |
|---|---|---|---|
| approval_id | text | APR001 | Primary key |
| onboarding_id | text | ONB001 | Foreign key |
| reviewer_id | text | HR001 | HR manager ID |
| decision | text | approved | approved, rejected, pending |
| comments | text | Documents reviewed | HR comments |
| decided_at | date | 2026-12-22 | Decision date |

### Table 5: onboarding_tasks

Stores onboarding activities and Day-1 checklist tasks.

| Field | Type | Example | Notes |
|---|---|---|---|
| task_id | text | TASK001 | Primary key |
| onboarding_id | text | ONB001 | Foreign key |
| task_name | text | Complete joining formalities | Task description |
| due_date | date | 2026-12-30 | Task deadline |
| status | text | pending | pending, completed |

## 2. Sample Rows

### onboarding_cases

| onboarding_id | full_name | job_role | status |
|---|---|---|---|
| ONB001 | Ananya Rao | Data Analyst | approved |
| ONB002 | Rahul Sharma | HR Executive | pending_review |
| ONB003 | Priya Reddy | Business Analyst | pending_review |

### documents

| document_id | onboarding_id | document_type | status |
|---|---|---|---|
| DOC001 | ONB001 | Aadhaar | verified |
| DOC002 | ONB001 | PAN Card | verified |
| DOC003 | ONB002 | Aadhaar | submitted |
| DOC004 | ONB003 | Degree Certificate | missing |

### verification_checks

| check_id | document_id | checked_by | result |
|---|---|---|---|
| VER001 | DOC001 | HR001 | verified |
| VER002 | DOC002 | HR001 | verified |
| VER003 | DOC003 | HR001 | pending |

### hr_approvals

| approval_id | onboarding_id | reviewer_id | decision |
|---|---|---|---|
| APR001 | ONB001 | HR001 | approved |
| APR002 | ONB002 | HR001 | pending |
| APR003 | ONB003 | HR001 | pending |

### onboarding_tasks

| task_id | onboarding_id | task_name | status |
|---|---|---|---|
| TASK001 | ONB001 | Complete joining formalities | pending |
| TASK002 | ONB001 | Share Day-1 checklist | pending |

## 3. How Tables Connect

The tables are connected using primary keys and foreign keys.

- onboarding_cases.onboarding_id -> documents.onboarding_id
- documents.document_id -> verification_checks.document_id
- onboarding_cases.onboarding_id -> hr_approvals.onboarding_id
- onboarding_cases.onboarding_id -> onboarding_tasks.onboarding_id

## 4. Data Relationships

1. One onboarding case can have multiple documents.
2. One document can have multiple verification checks.
3. One onboarding case can have HR approval records.
4. One onboarding case can have multiple onboarding tasks.
5. HR approval is required before finalizing employee onboarding.

## 5. Data Validation Rules

- Every record must have a unique primary key.
- Foreign keys must reference existing records.
- Document status must follow the defined status values.
- Missing documents must be identified before final approval.
- Employee onboarding must not be finalized without human approval.
- All sample data must remain synthetic.

## 6. Purpose of the Schema

This schema provides the data structure required for the HR Onboarding Agent to collect employee information, track documents, verify submissions, manage HR approvals, and generate Day-1 onboarding checklists.
