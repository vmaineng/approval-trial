from fastapi.testclient import TestClient

from app import store
from app.main import app

client = TestClient(app)


def test_paging_shows_every_invoice_once():
    store.reset()
    seen = []

    for page in (1, 2):
        res = client.get(f"/invoices?page={page}&size=2", headers={"X-User-Id": "ana"})
        seen += [invoice["id"] for invoice in res.json()["items"]]

    assert seen == [1, 2, 3]