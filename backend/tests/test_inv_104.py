from fastapi.testclient import TestClient

from app import store
from app.main import app

client = TestClient(app)


def test_total_is_correct_to_the_penny():
    store.reset()

    res = client.get("/invoices", headers={"X-User-Id": "ana"})

    # 0.10 + 0.29 + 1200.00
    assert res.json()["total"] == 1200.39