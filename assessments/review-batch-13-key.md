# Review batch 13 — explained key

Author review only; independent and live acceptance pending.

## O041

**Answer: A, C** · Objectives 3.6

Source: [A240](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Revocation invalidates the exposed credential.
- **B. Incorrect.** Earlier commits remain accessible.
- **C. Correct.** History cleanup and clone coordination reduce retained copies but do not replace revocation.
- **D. Incorrect.** Local garbage collection cannot remove remote or colleague copies.
- **E. Incorrect.** Ignore rules do not remove historical tracked content.

Official reference: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O043

**Answer: D** · Objectives 3.2

Source: [A193](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Includes the failed discovery.
- **B. Incorrect.** Includes device 18 and relies on message wording.
- **C. Incorrect.** Includes the successful deployment.
- **D. Correct.** Matches all three required structured fields.

Official references: https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O044

**Answer: B** · Objectives 3.3

Source: [A205](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Temporal adjacency and rollback alone do not establish causation.
- **B. Correct.** Both sites lost the same remote prefixes and share the failed upstream dependency.
- **C. Incorrect.** No evidence shows a deployment at site B.
- **D. Incorrect.** The evidence supports an alternative hypothesis, not a universal guarantee of irrelevance.

Official references: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O045

**Answer: B, D** · Objectives 3.3

Source: [A208](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Clearing counters is a write and can erase useful history.
- **B. Correct.** Correlated deltas and transitions help identify the direction and timing of the fault.
- **C. Incorrect.** Changing the timer can mask symptoms and violates read-only scope.
- **D. Correct.** Peer logs and change history distinguish shared link events from local or periodic configuration effects.
- **E. Incorrect.** A coarse average can hide short recurrent drops.

Official references: https://www.rfc-editor.org/rfc/rfc2863.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O046

**Answer: A** · Objectives 3.4

Source: [A216](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** Each owned session gets an attempt, and failures remain visible.
- **B. Incorrect.** An exception exits the loop and skips later devices.
- **C. Incorrect.** A failed testcase can bypass the successful final path.
- **D. Incorrect.** A result call terminates the current section; it does not guarantee cleanup.

Official references: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/objects.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O047

**Answer: C** · Objectives 3.4

Source: [A219](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A different peer could contain the desired string.
- **B. Incorrect.** The default manufactures successful evidence when data is missing.
- **C. Correct.** Versioned normalization preserves peer attribution and required state while detecting unsupported schema changes.
- **D. Incorrect.** Identity alone cannot establish operational readiness.

Official references: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O050

**Answer: D** · Objectives 3.6

Source: [A239](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The nonempty string 'false' is truthy in Python.
- **B. Incorrect.** Converting before validation hides the contract violation and yields True.
- **C. Incorrect.** Both 'true' and 'false' are nonempty strings.
- **D. Correct.** A JSON string does not satisfy type boolean; the invalid observation must not pass.

Official references: https://json-schema.org/understanding-json-schema/reference/boolean

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O054

**Answer: C, D** · Objectives 3.1

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A delete is not an update carrying the DOWN value.
- **B. Incorrect.** Retaining the subtree misrepresents the current observed data.
- **C. Correct.** The delete applies to the specified path and its descendants.
- **D. Correct.** Absence of the data and an explicit operational DOWN value are different observations.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---
