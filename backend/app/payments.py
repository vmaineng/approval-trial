import asyncio

from . import store


async def send_payment(invoice_id: int, amount: float) -> None:
    await asyncio.sleep(0.05)  # stands in for the bank API
    store.PAYMENTS.append({"invoice_id": invoice_id, "amount": amount})
