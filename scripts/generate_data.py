
"""Day 4: Generate synthetic HR onboarding data using Faker and an LLM."""

import argparse
import json
import os
import random
import re
from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from faker import Faker

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
DATA_FILE = ROOT / "data" / "sample.json"

DOCUMENT_TYPES = [
    "Aadhaar",
    "PAN Card",
    "Degree Certificate",
    "Bank Proof",
]

TASK_NAMES = [
    "Complete joining formalities",
    "Share Day-1 checklist",
    "Prepare employee onboarding folder",
]

FALLBACK_TEXT = [
    "Document details checked against the submitted record.",
    "HR review is in progress.",
    "The submitted information requires standard verification.",
    "Document review completed by the HR team.",
    "Please follow the standard onboarding procedure.",
    "Pending items will be reviewed before final approval.",
    "The employee onboarding record has been reviewed.",
    "HR documentation requirements have been checked.",
    "The verification result has been recorded.",
    "Further action will follow the onboarding checklist.",
    "The record is maintained for HR review.",
    "Please ensure all required documents are available.",
]


def generate_hr_text(seed: int) -> list[str]:
    """Ask the configured LLM for reusable synthetic HR remarks."""
    load_dotenv(ROOT / ".env")

    try:
        from app.llm import get_llm

        llm = get_llm()
        if llm.__class__.__name__ == "OfflineLLM":
            raise RuntimeError("No LLM model configured")

        prompt = """
Generate exactly 12 short, professional HR onboarding remarks.
They will be used as synthetic verification remarks and HR comments.
Return ONLY a valid JSON array of 12 strings.
Do not include employee names, personal information, or real data.
Keep each remark under 20 words.
"""
        response = llm.invoke(prompt)
        content = response.content
        if isinstance(content, list):
            content = " ".join(
                item.get("text", "") if isinstance(item, dict) else str(item)
                for item in content
            )

        match = re.search(r"\[.*\]", str(content), re.S)
        if match:
            remarks = json.loads(match.group())
            if (
                isinstance(remarks, list)
                and len(remarks) >= 6
                and all(isinstance(item, str) and item.strip() for item in remarks)
            ):
                print("LLM-generated HR remarks loaded successfully.")
                return [item.strip() for item in remarks[:12]]

        raise ValueError("LLM response was not a valid JSON array")

    except Exception as exc:
        print(f"LLM text generation unavailable; using fallback remarks: {exc}")
        return FALLBACK_TEXT.copy()


def make_dataset(rows: int, seed: int = 42) -> dict:
    fake = Faker("en_IN")
    fake.seed_instance(seed)
    rng = random.Random(seed)

    hr_text = generate_hr_text(seed)

    dataset = {
        "onboarding_cases": [],
        "documents": [],
        "verification_checks": [],
        "hr_approvals": [],
        "onboarding_tasks": [],
    }

    document_number = 1
    check_number = 1
    approval_number = 1
    task_number = 1

    for i in range(1, rows + 1):
        onboarding_id = f"ONB{i:04d}"

        scenario = rng.choices(
            ["approved", "pending", "rejected"],
            weights=[45, 40, 15],
            k=1,
        )[0]

        joining_date = fake.date_between(
            start_date="+7d",
            end_date="+90d",
        )

        full_name = fake.name()
        email = f"employee{i:04d}@example.com"

        document_statuses = []

        if scenario == "approved":
            document_statuses = ["verified"] * len(DOCUMENT_TYPES)

        elif scenario == "rejected":
            document_statuses = ["verified"] * len(DOCUMENT_TYPES)
            document_statuses[rng.randrange(len(DOCUMENT_TYPES))] = "rejected"

        else:
            document_statuses = [
                rng.choice(["verified", "submitted", "missing"])
                for _ in DOCUMENT_TYPES
            ]
            if all(status == "verified" for status in document_statuses):
                document_statuses[rng.randrange(len(DOCUMENT_TYPES))] = "submitted"

        case_status = {
            "approved": "approved",
            "pending": "pending_review",
            "rejected": "rejected",
        }[scenario]

        dataset["onboarding_cases"].append({
            "onboarding_id": onboarding_id,
            "full_name": full_name,
            "email": email,
            "job_role": rng.choice([
                "Data Analyst",
                "HR Executive",
                "Business Analyst",
                "Software Engineer",
                "Operations Associate",
            ]),
            "joining_date": joining_date.isoformat(),
            "status": case_status,
        })

        for document_type, status in zip(DOCUMENT_TYPES, document_statuses):
            document_id = f"DOC{document_number:05d}"
            document_number += 1

            submitted_at = None
            if status != "missing":
                submitted_at = fake.date_between(
                    start_date="-20d",
                    end_date="today",
                )

            dataset["documents"].append({
                "document_id": document_id,
                "onboarding_id": onboarding_id,
                "document_type": document_type,
                "file_name": (
                    f"{document_type.lower().replace(' ', '_')}.pdf"
                ),
                "submitted_at": (
                    submitted_at.isoformat() if submitted_at else None
                ),
                "status": status,
            })

            if status != "missing":
                checked_at = fake.date_between(
                    start_date=submitted_at,
                    end_date="today",
                )

                result = {
                    "verified": "verified",
                    "rejected": "rejected",
                    "submitted": "pending",
                }[status]

                dataset["verification_checks"].append({
                    "check_id": f"VER{check_number:05d}",
                    "document_id": document_id,
                    "checked_by": f"HR{rng.randint(1, 5):03d}",
                    "result": result,
                    "remarks": rng.choice(hr_text),
                    "checked_at": checked_at.isoformat(),
                })
                check_number += 1

        approval_decision = {
            "approved": "approved",
            "pending": "pending",
            "rejected": "rejected",
        }[scenario]

        dataset["hr_approvals"].append({
            "approval_id": f"APR{approval_number:05d}",
            "onboarding_id": onboarding_id,
            "reviewer_id": f"HR{rng.randint(1, 5):03d}",
            "decision": approval_decision,
            "comments": rng.choice(hr_text),
            "decided_at": date.today().isoformat(),
        })
        approval_number += 1

        for task_name in TASK_NAMES:
            task_status = (
                "completed"
                if scenario == "approved" and rng.random() < 0.5
                else "pending"
            )

            dataset["onboarding_tasks"].append({
                "task_id": f"TASK{task_number:05d}",
                "onboarding_id": onboarding_id,
                "task_name": task_name,
                "due_date": joining_date.isoformat(),
                "status": task_status,
            })
            task_number += 1

    return dataset


def validate_dataset(data: dict) -> None:
    """Validate IDs, relationships and approval consistency."""

    tables = data.keys()

    primary_keys = {
        "onboarding_cases": "onboarding_id",
        "documents": "document_id",
        "verification_checks": "check_id",
        "hr_approvals": "approval_id",
        "onboarding_tasks": "task_id",
    }

    for table, key in primary_keys.items():
        values = [row[key] for row in data[table]]
        assert len(values) == len(set(values)), f"Duplicate key in {table}"

    case_ids = {r["onboarding_id"] for r in data["onboarding_cases"]}
    document_ids = {r["document_id"] for r in data["documents"]}

    assert all(r["onboarding_id"] in case_ids for r in data["documents"])
    assert all(r["document_id"] in document_ids for r in data["verification_checks"])
    assert all(r["onboarding_id"] in case_ids for r in data["hr_approvals"])
    assert all(r["onboarding_id"] in case_ids for r in data["onboarding_tasks"])

    checks_by_document = {
        r["document_id"]: r["result"]
        for r in data["verification_checks"]
    }

    documents_by_case = {}
    for doc in data["documents"]:
        documents_by_case.setdefault(doc["onboarding_id"], []).append(doc)

    for approval in data["hr_approvals"]:
        docs = documents_by_case[approval["onboarding_id"]]
        decision = approval["decision"]

        if decision == "approved":
            assert all(doc["status"] == "verified" for doc in docs)
            assert all(
                checks_by_document.get(doc["document_id"]) == "verified"
                for doc in docs
            )

        if decision == "rejected":
            assert any(doc["status"] == "rejected" for doc in docs)

        if decision == "pending":
            assert any(
                doc["status"] in ("submitted", "missing")
                for doc in docs
            )

    print("Dataset validation passed.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", type=int, default=50)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    if args.rows < 1:
        parser.error("--rows must be at least 1")

    data = make_dataset(args.rows, args.seed)
    validate_dataset(data)

    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Generated {args.rows} synthetic onboarding cases.")
    for table, records in data.items():
        print(f"{table}: {len(records)} records")

    print(f"Saved dataset to: {DATA_FILE}")


if __name__ == "__main__":
    main()
