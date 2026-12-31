# Sprint ticket: Invoice Approval Queue

**From:** your engineering manager
**Timebox:** 90 minutes. Not finishing is fine. Tell me what you cut and why.
**AI tools:** expected. You own every line you ship.

Customers approve invoices here before they are paid. We launch to a second
department Monday. CI is green, but support disagrees.

## Part 1: Triage (10 min, no code changes)
Read the code. In NOTES.md, rank the tickets by business risk and say why.

## Part 2: Fix the tickets (45 min)
For each: reproduce it with a failing test, then fix it.

- **INV-101** "I can see an invoice that belongs to another department."
- **INV-102** "A vendor was paid twice. The approver says they may have double-clicked."
- **INV-103** "Some invoices never show up when I page through the list."
- **INV-104** "The total on my queue is off by a penny sometimes."
- **INV-105** "I switched approvers and saw the previous person's invoices."

## Part 3: Ship an AI feature (25 min)
Implement `suggest_category` in `backend/app/categorize.py`.
`model` is any async function that takes a prompt string and returns a string.
Use a fake one in tests (no API key needed).

- Return only a category from `CATEGORIES`, otherwise `needs_review`.
- The model may be slow, fail, or return junk. The request must still succeed.
- Vendors write the memo field. Treat it as untrusted.
- A suggestion must never approve or pay anything.

## Part 4: PR description (10 min)
What changed, how you verified it, what you did not fix, and what worries you.

## AI log (required, in NOTES.md)
For your 3 most important prompts: what you asked, what you accepted, what you
rejected or corrected, and how you checked it. Include at least one time the AI
was wrong or incomplete (if it never was, say how you tried to catch it).

## Scoring (100)
| Area | Pts |
|---|---|
| Bugs reproduced and fixed at the root | 30 |
| Verification: tests that fail before and pass after | 20 |
| Judgment with AI: context given, output challenged | 20 |
| AI feature: safe failure, untrusted input | 20 |
| Communication: triage and PR | 10 |

75+ is a hire signal. Be ready to explain any line without the AI.

## Setup
    cd backend
    python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    pytest

    cd ../frontend
    npm install && npm test

Identity comes from the `X-User-Id` header. Assume it is already authenticated.
