# Review batch 06 — explained key

One point per exact answer. Author inspection only; runtime and independent review pending.

## Z048

**Answer: B** · Objectives 1.6

Source: [A025](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A prefix comparison accepts the lookalike hostname shown.
- **B. Correct.** Resolving against the response URL preserves query-only and path-relative pagination. The parsed origin check then authorizes the actual destination before attaching credentials.
- **C. Incorrect.** HTTPS encrypts a connection but does not authorize its destination.
- **D. Incorrect.** Page contents do not determine destination authorization.

Official references: https://docs.python.org/3.12/library/urllib.parse.html ; https://www.rfc-editor.org/rfc/rfc6454.html#section-4

Exhibit is illustrative; runtime validation pending.

---

## Z051

**Answer: A** · Objectives 2.1.c

Source: [A096](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Soft reset moves the branch pointer without changing index or working tree.
- **B. Incorrect.** Mixed reset also resets the index, leaving the changes unstaged.
- **C. Incorrect.** Hard reset discards the tracked differences from index and working tree.
- **D. Incorrect.** Revert adds an inverse commit rather than moving HEAD to its parent.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Exhibit is illustrative; runtime validation pending.

---

## Z052

**Answer: C** · Objectives 2.1.e

Source: [A100](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Force push rewrites shared history.
- **B. Incorrect.** Soft reset rewinds the branch and retains changes staged; a normal push cannot fast-forward remote main.
- **C. Correct.** Revert creates an inverse commit and preserves both historical commits.
- **D. Incorrect.** Checking out the old commit detaches HEAD without updating the main branch.

Official references: https://git-scm.com/docs/git-revert/2.43.0

Exhibit is illustrative; runtime validation pending.

---

## Z053

**Answer: B** · Objectives 2.5

Source: [A114](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Started does not guarantee health readiness.
- **B. Correct.** Compose waits for a dependency marked service_healthy to pass its health check.
- **C. Incorrect.** Redis is a long-running service, not a completed initialization job.
- **D. Incorrect.** A cache restart policy does not establish the required API startup condition.

Official references: https://docs.docker.com/compose/how-tos/startup-order/

Exhibit is illustrative; runtime validation pending.
