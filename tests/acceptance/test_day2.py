"""Day 2 acceptance tests – written by the trainer. Do not edit; make them pass."""
import pytest
from app import claims as svc


def test_approve_moves_to_approved():
    r = svc.create({"employee": "E2", "amount": 300})
    assert svc.approve(r["id"], "M1")["status"] == "APPROVED"


def test_cannot_self_approve():
    r = svc.create({"employee": "E3", "amount": 300})
    with pytest.raises(PermissionError):
        svc.approve(r["id"], "E3")


def test_pending_lists_only_pending():
    a = svc.create({"employee": "E4", "amount": 10})
    svc.approve(a["id"], "M1")
    assert all(x["status"] == "PENDING" for x in svc.pending())
