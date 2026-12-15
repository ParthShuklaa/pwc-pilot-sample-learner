"""Day 1 acceptance tests – written by the trainer. Do not edit; make them pass."""
import pytest
from app import claims as svc


def test_creates_valid_item():
    r = svc.create({"employee": "E1", "amount": 1200})
    assert r["status"] == "PENDING" and r["id"]


def test_rejects_missing_employee():
    with pytest.raises(ValueError):
        svc.create({"amount": 1200})


def test_accepts_amount_at_limit():
    r = svc.create({"employee": "E1", "amount": 50000})
    assert r["amount"] == 50000
    assert r["status"] == "PENDING" and r["id"]


def test_rejects_non_positive_amount():
    with pytest.raises(ValueError):
        svc.create({"employee": "E1", "amount": 0})


def test_rejects_amount_over_limit():
    with pytest.raises(ValueError):
        svc.create({"employee": "E1", "amount": 50001})

""
# Finding the gap in the test cases for the acceptance tests for Day 1.


