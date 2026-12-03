"""The private proof must reject unsupported plans before any fixture write."""
from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "check_private_merge_queue_entitlement.py"
PROOF = SCRIPT.with_name("prove_merge_queue.sh")
TRUSTED_GUARD = SCRIPT.with_name("check_publish_guard_trusted.py")


class EntitlementPreflightTests(unittest.TestCase):
    def run_check(self, payload: object, expected_code: int) -> str:
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "veritykernel"],
            input=json.dumps(payload),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, expected_code)
        self.assertEqual(result.stdout, "")
        return result.stderr

    def test_team_private_org_is_rejected_before_fixture_write(self) -> None:
        error = self.run_check({"login": "veritykernel", "plan": {"name": "team"}}, 1)
        self.assertIn("no fixture write attempted", error)

    def test_enterprise_cloud_plan_passes_preliminary_check(self) -> None:
        self.assertEqual(
            self.run_check({"login": "veritykernel", "plan": {"name": "business_plus"}}, 0),
            "",
        )

    def test_missing_or_wrong_org_plan_fails_closed(self) -> None:
        for payload in ({"login": "veritykernel"},
                        {"login": "another-org", "plan": {"name": "enterprise"}},
                        {"login": "veritykernel", "plan": {"name": "unknown"}}):
            with self.subTest(payload=payload):
                self.run_check(payload, 1)

    def test_preflight_precedes_first_remote_write_and_is_frozen(self) -> None:
        proof = PROOF.read_text()
        self.assertLess(
            proof.index('gh api "orgs/veritykernel"'),
            proof.index('git -C "$WORK_DIR" push mq HEAD:main'),
        )
        self.assertIn('"scripts/check_private_merge_queue_entitlement.py"',
                      TRUSTED_GUARD.read_text())


if __name__ == "__main__":
    unittest.main()
