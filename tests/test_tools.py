import json

from app.tools.example_tool import lookup_record, send_message


def test_lookup_finds_employee_by_role(tmp_path, monkeypatch):
    from app.tools import example_tool

    sample_data = {
        "onboarding_cases": [
            {
                "onboarding_id": "ONB0001",
                "full_name": "Ravi Kumar",
                "email": "employee0001@example.com",
                "job_role": "Data Analyst",
                "status": "approved",
            }
        ],
        "documents": [],
        "onboarding_tasks": [],
    }

    data_file = tmp_path / "sample.json"
    data_file.write_text(json.dumps(sample_data), encoding="utf-8")
    monkeypatch.setattr(example_tool, "DATA_FILE", data_file)

    hits = json.loads(lookup_record.invoke({"query": "Data Analyst"}))

    assert hits
    assert hits[0]["full_name"] == "Ravi Kumar"
    assert hits[0]["job_role"] == "Data Analyst"


def test_lookup_empty_query_returns_nothing():
    assert lookup_record.invoke({"query": "  "}) == "[]"


def test_send_message_is_demo_only():
    result = send_message.invoke({"to": "Ravi", "text": "hello"})
    assert "(demo)" in result