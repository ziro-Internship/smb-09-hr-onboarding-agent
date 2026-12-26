from fastapi.testclient import TestClient

from app import api
from app.graph import build_graph
from app.llm import OfflineLLM

client = TestClient(api.app)


def test_health():
    assert client.get("/health").json() == {"ok": True}


def test_chat_and_approve(monkeypatch):
    monkeypatch.setattr(api, "graph", build_graph(OfflineLLM()))

    r = client.post(
        "/chat",
        json={
            "thread_id": "api1",
            "message": "send Asha: meeting at 5",
        },
    ).json()

    assert r["pending_action"]["name"] == "send_message"

    r = client.post(
        "/approve",
        json={
            "thread_id": "api1",
            "approve": True,
        },
    ).json()

    assert "(demo) message to Asha" in r["reply"]