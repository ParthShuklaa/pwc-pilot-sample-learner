"""Expense claim service – STARTER (about 35% written).

Day 1: complete create().   Day 2: complete approve() and pending().
Run the tests:  python -m pytest -q
"""
import uuid

LIMIT = 50000          # CHANGE only if the policy changes: highest claim amount allowed (INR)
_DB = {}               # in-memory store; a real database comes later in the week


def create(data):
    """Create a claim from {"employee": "E1", "amount": 1200}.
    Must: reject a missing employee, a non-positive amount, and an amount above LIMIT (ValueError).
    Returns the stored claim with an "id" and status "PENDING"."""
    item = {"id": str(uuid.uuid4()), "employee": data.get("employee"),
            "amount": data.get("amount"), "status": "PENDING"}
    _DB[item["id"]] = item          # validation is still missing – that's Day 1's task
    return item


def approve(item_id, approver):
    """Day 2: approve a claim. Employees must not approve their own claims (PermissionError)."""
    raise NotImplementedError("Day 2 task")


def pending():
    """Day 2: return every claim still PENDING."""
    raise NotImplementedError("Day 2 task")
