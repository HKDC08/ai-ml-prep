from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_health() -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}

def test_score_tx_high_amount() -> None:
    res = client.post(
        "/score-tx",
        json={"tx_id": "t1", "account_id": "a1", "amount": 15000, "channel": "wire"},
    )
    assert res.status_code == 200
    assert res.json()["flagged"] is True

def test_score_tx_rejects_negative_amount() -> None:
    res = client.post(
        "/score-tx",
        json={"tx_id": "t2", "account_id": "a2", "amount": -5, "channel": "ach"},
    )
    assert res.status_code == 422

