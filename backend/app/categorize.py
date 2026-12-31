from collections.abc import Awaitable, Callable

CATEGORIES = {"advertising", "software", "hosting", "events", "office"}
Model = Callable[[str], Awaitable[str]]


async def suggest_category(invoice: dict, model: Model, timeout: float = 2.0) -> str:
    """Return a category from CATEGORIES, or "needs_review"."""
    raise NotImplementedError
