USERS = {"ana": "marketing", "ben": "engineering"}


def seed() -> dict[int, dict]:
    rows = [
        (1, "marketing", "Bright Ads", 0.10, "Banner ads"),
        (2, "marketing", "PrintCo", 0.29, "Flyers"),
        (3, "marketing", "EventHall", 1200.00, "Venue deposit"),
        (4, "engineering", "CloudHost", 430.55, "Monthly hosting"),
        (5, "engineering", "DevTools Inc", 99.99, "IDE licenses"),
    ]
    return {
        i: {"id": i, "department": d, "vendor": v, "amount": a, "memo": m, "status": "pending"}
        for i, d, v, a, m in rows
    }


INVOICES = seed()
PAYMENTS: list[dict] = []


def reset() -> None:
    INVOICES.clear()
    INVOICES.update(seed())
    PAYMENTS.clear()
