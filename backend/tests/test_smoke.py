import pytest
from fastapi.testclient import TestClient

from app import store
from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def fresh_data():
    store.reset()


def test_lists_invoices():
    res = client.get("/invoices", headers={"X-User-Id": "ana"})
    assert res.status_code == 200
    assert len(res.json()["items"]) == 2


def test_approves_invoice():
    res = client.post("/invoices/1/approve", headers={"X-User-Id": "ana"})
    assert res.json()["status"] == "approved"
