# Lab 30: Persistent authentication and bounded REST retries

Objectives 1.6 and 3.6 | 45 minutes | Python 3.9+ | Authored, synthetic execution pending.

## Theory
A persistent HTTP session reuses connections and may retain cookies or headers. Authentication is separate from transport reuse. A 401 may require renewing an expired credential; 403 normally indicates authorization failure. HTTP 429 indicates throttling and may include Retry-After (seconds or HTTP date). This exercise supports seconds only and deliberately rejects other formats. Retrying a GET is different from replaying a POST that might already have changed state.

## Prerequisites and guided exercise
Clone this repository, enter its root, and use Python 3.9 or newer. No packages, credentials, VPN or network devices are needed.

```sh
python3 labs/30/auth_retry.py -v
```

Read the six tests and trace the first scenario: old token receives 401, refresh once, new token receives 429, wait two simulated seconds, then succeed. The injected sleep function records delays instead of waiting. The token is retained across attempts; no actual HTTP session or token exchange is performed.

Expected illustrative output (not captured):
```
Ran 6 tests
OK
```

## Verification
Confirm the exact token sequence and delay list in the first test. Confirm the second 401 does not trigger another refresh, 403 fails immediately, excessive delay fails without sleeping, and the final attempt does not sleep. The maximum number of sends is five by default. The maximum cumulative simulated sleep is 120 seconds; a real adapter also needs per-request timeouts and a wall-clock deadline.

## Break/fix
In a disposable copy, remove the refreshed guard from the 401 branch. Run the second-401 test: it should fail because the code attempts another refresh or send. Restore the guard. Change the delay limit to 60 and run the excessive-delay test; restore 30 after observing the failure.

## Independent challenge
Add a cumulative sleep budget of 5 seconds. A sequence of 429 with delays 3 and 3 must fail before the second sleep. Preserve the existing attempt limit and one-refresh rule.

## Worked solution
Initialize total_delay = 0 before the loop. Before sleep, check if total_delay + delay > 5 and raise RuntimeError("cumulative delay budget exceeded") if true. Otherwise add delay to total_delay and sleep. Add a test with two 429 responses and assert delays == [3]. Existing attempt-budget test still passes because its cumulative delay is 2.

## Controller integration extension (not implemented or validated)
Use the target's documented authentication mechanism: Catalyst Center token acquisition differs from Meraki API-key authentication and Webex OAuth. Do not assume all controllers support refresh tokens. For a real requests.Session adapter, use a fixed authorized HTTPS origin, trusted CA, explicit connect/read timeout, redirects disabled, and scoped credentials from a secret store. Refresh only when the controller's documented mechanism permits it. Do not log tokens or raw authentication responses. Handle HTTP-date Retry-After separately using a trusted clock. Never automatically replay a non-idempotent write.

## Cleanup and evidence
Delete disposable copies, keep the original source unchanged, and record Python version, command, exit code and actual test output in a local artifact. No device rollback is needed. Live acceptance requires an authorized read-only endpoint and controlled expired-token/throttling fixtures; do not intentionally overload a shared sandbox.

References: https://www.rfc-editor.org/rfc/rfc9110.html (HTTP semantics), https://www.rfc-editor.org/rfc/rfc6585.html (429), https://requests.readthedocs.io/en/latest/user/advanced/ (sessions).
