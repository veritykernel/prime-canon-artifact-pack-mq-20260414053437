#!/usr/bin/env python3
"""Fail before fixture writes when private merge-queue entitlement is absent."""
from __future__ import annotations

import json
import sys


# The REST plan label is a provider readback, not a grant. Only known
# Enterprise Cloud labels pass this preliminary check; the ruleset API still
# makes the final admission decision.
ENTERPRISE_CLOUD_PLANS = frozenset({"business_plus", "enterprise"})


def check(org: object, expected_login: str) -> bool:
    if not isinstance(org, dict) or org.get("login") != expected_login:
        return False
    plan = org.get("plan")
    if not isinstance(plan, dict):
        return False
    name = plan.get("name")
    return isinstance(name, str) and name.lower() in ENTERPRISE_CLOUD_PLANS


def main() -> None:
    if len(sys.argv) != 2 or sys.argv[1] != "veritykernel":
        raise SystemExit("usage: check_private_merge_queue_entitlement.py veritykernel")
    try:
        org = json.load(sys.stdin)
    except (json.JSONDecodeError, UnicodeError):
        org = None
    if not check(org, sys.argv[1]):
        raise SystemExit(
            "private merge-queue proof requires a verified GitHub Enterprise "
            "Cloud organization plan; no fixture write attempted"
        )


if __name__ == "__main__":
    main()
