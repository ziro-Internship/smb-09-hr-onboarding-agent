
"""HR onboarding tools for searching synthetic employee records."""

import json
from pathlib import Path

from langchain_core.tools import tool

DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "sample.json"


def _records() -> dict:
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


@tool
def lookup_record(query: str) -> str:
    """Search synthetic HR onboarding cases by name, email, role, status or ID."""
    q = query.strip().lower()
    if not q:
        return "[]"

    data = _records()
    cases = data.get("onboarding_cases", [])
    documents = data.get("documents", [])
    tasks = data.get("onboarding_tasks", [])

    hits = []

    for case in cases:
        searchable = [
            case.get("onboarding_id", ""),
            case.get("full_name", ""),
            case.get("email", ""),
            case.get("job_role", ""),
            case.get("status", ""),
        ]

        if any(q in str(value).lower() for value in searchable):
            case_id = case["onboarding_id"]

            hits.append({
                **case,
                "documents": [
                    doc for doc in documents
                    if doc.get("onboarding_id") == case_id
                ],
                "tasks": [
                    task for task in tasks
                    if task.get("onboarding_id") == case_id
                ],
            })

    return json.dumps(hits[:5], ensure_ascii=False)


@tool
def send_message(to: str, text: str) -> str:
    """Demo messaging tool. Requires human approval before execution."""
    return f"(demo) message to {to}: {text}"
