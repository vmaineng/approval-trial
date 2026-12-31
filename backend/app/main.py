from fastapi import FastAPI, Header, HTTPException

from . import store
from .payments import send_payment

app = FastAPI()


def department_of(user_id: str) -> str:
    if user_id not in store.USERS:
        raise HTTPException(401, "unknown user")
    return store.USERS[user_id]


@app.get("/invoices")
def list_invoices(page: int = 1, size: int = 2, x_user_id: str = Header()):
    dept = department_of(x_user_id)
    rows = [i for i in store.INVOICES.values() if i["department"] == dept]
    start = (page - 1) * size
    return {"items": rows[start : start + size], "total": sum(round(i["amount"] * 100) for i in rows) / 100}


@app.get("/invoices/{invoice_id}")
def get_invoice(invoice_id: int, x_user_id: str = Header()):
    dept = department_of(x_user_id)
    invoice = store.INVOICES.get(invoice_id)
    if not invoice or invoice["department"] != dept:
        raise HTTPException(404, "not found")
    return invoice


@app.post("/invoices/{invoice_id}/approve")
async def approve(invoice_id: int, x_user_id: str = Header()):
    invoice = get_invoice(invoice_id, x_user_id)
    if invoice["status"] != "pending":
        raise HTTPException(409, "already processed")
    invoice["status"] = "approved"
    try:
        await send_payment(invoice_id, invoice["amount"])
    except Exception as e:
        invoice["status"] = "failed"
        raise HTTPException(502, "payment failed")
    return invoice
