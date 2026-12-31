import asyncio

import pytest

from app.categorize import suggest_category

INVOICE = {"vendor": "DevTools Inc", "memo": "IDE licenses"}


async def good_model(prompt):
    return " Software. "


async def made_up_model(prompt):
    return "travel"


async def chatty_model(prompt):
    return "Sure! I think this is probably software."


async def slow_model(prompt):
    await asyncio.sleep(1)
    return "software"


async def broken_model(prompt):
    raise RuntimeError("service down")


async def empty_model(prompt):
    return None


@pytest.mark.parametrize(
    "model, expected",
    [
        (good_model, "software"),
        (made_up_model, "needs_review"),
        (chatty_model, "needs_review"),
        (slow_model, "needs_review"),
        (broken_model, "needs_review"),
        (empty_model, "needs_review"),
    ],
)
def test_suggest_category(model, expected):
    result = asyncio.run(suggest_category(INVOICE, model, timeout=0.1))
    assert result == expected