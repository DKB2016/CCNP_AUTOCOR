# Lab 07: Choose an automation architecture (1.5)

Time: 45 minutes. Prerequisites: Python 3.9+, basic Git and configuration management. No network access or credentials needed.

## Theory
Ansible converges configuration through modules; Terraform tracks resource ownership and lifecycle in state; custom Python is useful for heterogeneous orchestration and transformations; low-code tools can provide approval and notification workflows. None automatically guarantees rollback, idempotence or auditability. Choose based on resource ownership, supported APIs, staff skills and failure domains, not popularity.

## Guided exercise
Create a disposable directory with `mktemp -d`, enter it, and save this as decision.py. This is an illustrative policy for a fictional organization, not a universal ranking.

```python
import unittest

def choose(task, supported, existing_owner=None):
    if existing_owner not in (None, "ansible", "terraform", "python"):
        raise ValueError("unknown owner")
    if task == "approval":
        return "low-code"
    if task == "inventory":
        return "python"
    if task not in ("configuration", "lifecycle"):
        raise ValueError("unknown task")
    if existing_owner:
        if existing_owner not in supported:
            raise ValueError("owner migration required")
        return existing_owner
    preference = ("ansible", "terraform") if task == "configuration" else ("terraform", "ansible")
    for tool in preference:
        if tool in supported:
            return tool
    raise ValueError("no supported declarative owner")

class Tests(unittest.TestCase):
    def test_configuration(self):
        self.assertEqual(choose("configuration", {"ansible", "terraform"}), "ansible")
    def test_lifecycle(self):
        self.assertEqual(choose("lifecycle", {"ansible", "terraform"}), "terraform")
    def test_owner(self):
        self.assertEqual(choose("configuration", {"ansible", "terraform"}, "terraform"), "terraform")
    def test_migration(self):
        with self.assertRaises(ValueError):
            choose("configuration", {"ansible"}, "terraform")
    def test_no_owner(self):
        with self.assertRaises(ValueError):
            choose("configuration", {"python"})
    def test_workflows(self):
        self.assertEqual(choose("approval", set()), "low-code")
        self.assertEqual(choose("inventory", set()), "python")

if __name__ == "__main__":
    unittest.main()
```

Run `python3 decision.py -v`. Expected (illustrative, not captured): six tests pass. The policy intentionally refuses to assign a new owner if no supported declarative implementation exists; a human must design and review a custom solution.

## Worked architecture
For 500 switches, use read-only Python discovery to normalize inventory, NetBox for approved intent, Git for review, Ansible for existing switch configuration, Terraform for supported newly provisioned resources with disjoint ownership, and a low-code approval workflow that cannot bypass CI. Build and validate before deployment; deploy to a canary, compare pyATS pre/post invariants, then progress in bounded batches. Stop on failure; restore only the affected baseline using a reviewed reverse change. Keep secrets in a secret manager, not Git or Terraform output.

## Break/fix
Remove the existing-owner branch and rerun. The ownership and migration tests should fail. Restore the branch and rerun. Explain why two writers can oscillate even if each is individually idempotent.

## Independent challenge
A team owns VLANs with Terraform, but the provider cannot manage ACLs on its installed platform. Ansible supports ACLs. Inventory must merge two controllers and a manager must approve changes. Select owners and define an acceptance gate before a 500-switch rollout.

### Worked solution
Keep VLANs with Terraform, assign ACLs to Ansible after checking no overlapping resource ownership, use Python for read-only inventory normalization and low-code for approval. Require complete inventory, reviewed plans/diffs, canary ACL reachability tests and no unexpected changes on repeat runs. Do not transfer VLAN ownership merely because Ansible is available. Add a test asserting choose("configuration", {"ansible"}) returns "ansible" for the separately scoped ACL resource.

## Verification and cleanup
Record interpreter version, test output, failing regression and restored pass in a sanitized local evidence file. Score one point each for ownership, API support, audit, canary, rollback and secret handling; require all six. No live deployment is part of this lab. Remove only the disposable directory after retaining evidence.

Validation status: authored; execution evidence pending.
