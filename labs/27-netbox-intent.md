# Lab 27: Source-of-truth VLAN intent (2.6, 1.4)

Status: authored; execution pending. Requires Python 3.9+ and Bash; no devices. NetBox stores intended state, not proof of observed configuration. Scope selection prevents mixing unrelated sites. Deterministic ordering makes diffs meaningful; rejecting duplicate IDs avoids ambiguous ownership.

## Guided steps
From repository root:
```bash
python3 labs/27/netbox_transform.py labs/27/vlans.json lab
(cd labs/27 && python3 -m unittest -v)
```
Expected illustrative output: VLAN 10 USERS followed by VLAN 20 SERVERS in a JSON object named vlans; two test methods pass. The remote VLAN is excluded. Capture actual output and exit codes separately.

## Break/fix
Copy fixture to a temporary directory, change VLAN 20 to 10 and rerun. Expect nonzero exit, no generated intent. Restore ID 20. Try an embedded newline in a name; expect rejection before rendering CLI. A duplicate may be valid across different NetBox VLAN groups; this exercise intentionally models one group per site. In production scope by group as well.

## Independent challenge
Add a third site and VLAN 30 VOICE to lab. Predict the output and add a test for an unknown site. Solution: append {"vid":30,"name":"VOICE","site":{"slug":"lab"}} and another row with a different slug; only the former appears, after VLAN 20. Assert ValueError for transform(rows, "unknown"). Do not silently generate an empty desired state.

## Optional live extension
Consult https://netbox.readthedocs.io/en/stable/integrations/rest-api/ and the installed instance OpenAPI schema. Use a read-only scoped token, trusted CA and GET /api/ipam/vlans/ with version-appropriate site/group filters. Modern NetBox versions may represent scope through VLAN groups rather than a direct site field; adapt the response explicitly to the fixture contract. Follow pagination only on the same trusted origin with a page limit; reject incomplete results. Compare generated intent with a read-only device inventory before any deployment. This extension is not implemented or validated here.

## Acceptance and cleanup
All tests pass; sorted output is identical across reordered input; invalid data produces no intent. Record Python version, commands and actual outputs. Remove only temporary fixture copies; no remote changes were made. Live acceptance requires matching the real scoped NetBox records and rejecting incomplete pagination.
