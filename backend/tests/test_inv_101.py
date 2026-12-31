from fastapi.testclient import TestClient

from app import store
from app.main import app

client = TestClient(app)


def test_cannot_see_other_departments_invoice():
    store.reset()

    res = client.get("/invoices/4", headers={"X-User-Id": "ana"})

    assert res.status_code == 404


def test_cannot_approve_other_departments_invoice():
    store.reset()

    res = client.post("/invoices/4/approve", headers={"X-User-Id": "ana"})

    assert res.status_code == 404
    assert store.PAYMENTS == []