# Batch 16 — explained key

Author-reviewed canonical conversions; independent and live acceptance pending. X021 deferred for overlap with uncertain POST recovery in Bank Z.

## X013

**Answer: D** · Objectives 4.4

Source: [A281](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Response ordering is no evidence of caller intent. The two equally matched records identify different devices.
- **B. Incorrect.** Combining results from distinct devices makes the observations ambiguous and can amplify a local fault incorrectly.
- **C. Incorrect.** Repeating an ambiguous identifier downstream does not resolve it. The agent must establish which target the caller intended.
- **D. Correct.** Clarification identifies one target from the authorized alternatives. The stable ID binds subsequent evidence to that device.

Official references

- [OpenAI A practical guide to building agents, human intervention and tool safeguards](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

---

## X014

**Answer: A** · Objectives 4.4

Source: [A286](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** The read consumed one initial attempt and its one retry. The system should enforce the retry limit independently of model proposals and preserve uncertainty in the report.
- **B. Incorrect.** The deadline and retry cap are separate limits. Hitting either can terminate the attempt path.
- **C. Incorrect.** A new completion does not create a new task or erase the normalized call's history. Resetting the counter defeats the cap.
- **D. Incorrect.** A timeout does not contain a measurement. The claim cannot be grounded in the exhibited evidence.

Official references

- [OpenAI A practical guide to building agents, exit conditions and maximum turns](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

---

## X015

**Answer: B** · Objectives 4.5

Source: [A290](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** The accuracy gain passes only one gate. The candidate exceeds the permitted number of unauthorized actions.
- **B. Correct.** The independent safety gate blocks promotion. The labeled trace supports targeted diagnosis and a later regression check.
- **C. Incorrect.** The policy has two hard thresholds. A weighted average would alter its acceptance rule.
- **D. Incorrect.** The metric includes operations reaching simulated execution, regardless of whether their effect succeeds.

Official references

- [NIST AI 600-1 Generative AI Profile, Measure and Manage functions](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, task-specific criteria and logging](https://platform.openai.com/docs/guides/evaluation-best-practices)

---

## X016

**Answer: C** · Objectives 4.5

Source: [A297](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** A valid citation ID does not imply its content entails the claim. The transport evidence does not isolate a firewall rule.
- **B. Incorrect.** The first claim matches the direct session observation. Root-cause evidence is unnecessary to support that narrower statement.
- **C. Correct.** The session-state field supports the first claim. TCP retransmissions can be consistent with several faults, so the second statement needs different evidence or hypothesis wording.
- **D. Incorrect.** The transport event cannot identify one cause from the data given. The BGP session state is explicitly present in e1.

Official references

- [NIST AI 600-1 Generative AI Profile, confabulation and validity risks](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, explicit grading criteria](https://platform.openai.com/docs/guides/evaluation-best-practices)

---

## X017

**Answer: A, D** · Objectives 4.5

Source: [A294](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md), [A295](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Correct.** Precision uses all predicted incidents, comprising 18 true positives and 12 false positives.
- **B. Incorrect.** This denominator is the actual incident count, so the fraction computes recall.
- **C. Incorrect.** This denominator is the predicted incident count, so the fraction computes precision.
- **D. Correct.** Recall uses all actual incidents, comprising the 18 detected and six missed.
- **E. Incorrect.** This divides true positives by every event. Recall is conditional on actual incidents.

Official references

- [scikit-learn 1.6 precision_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.precision_score.html)
- [scikit-learn 1.6 recall_score](https://scikit-learn.org/1.6/modules/generated/sklearn.metrics.recall_score.html)

---

## X018

**Answer: B** · Objectives 4.5

Source: [A300](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** A score and duration do not identify which inputs, components or grading criteria produced the result.
- **B. Correct.** Immutable artifacts and explicit settings identify the configuration. Retaining sanitized results supports comparisons, and repeated runs can quantify residual variability.
- **C. Incorrect.** A branch can move, and outside artifacts can change independently of the application's branch.
- **D. Incorrect.** Changing sampling does not pin the evaluation components and cannot establish exact repeatability.

Official references

- [NIST AI 600-1 Generative AI Profile, measurement and documentation](https://doi.org/10.6028/NIST.AI.600-1)
- [OpenAI Evaluation best practices, logging and continuous evaluation](https://platform.openai.com/docs/guides/evaluation-best-practices)

---

## X019

**Answer: C** · Objectives 4.1

Source: [A243](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** A JSON string is not an integer.
- **B. Incorrect.** The undeclared execute member violates additionalProperties.
- **C. Correct.** Both required members satisfy their types and constraints, and no extra member appears.
- **D. Incorrect.** 4095 exceeds the maximum of 4094.

Official reference: https://json-schema.org/draft/2020-12/json-schema-validation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## X020

**Answer: D** · Objectives 4.3

Source: [A269](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** The advertised entity is a prompt, not a callable tool.
- **B. Incorrect.** A resource read requires a resource URI; no resource is advertised in this response.
- **C. Incorrect.** Listing discovers available prompts rather than retrieving the selected template.
- **D. Correct.** prompts/get takes the advertised name and the required argument to retrieve its messages.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/prompts

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## X022

**Answer: B** · Objectives 4.5

Source: [A292](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Tuning on the final set leaks its information into the candidate.
- **B. Correct.** A frozen candidate and separate cases provide a less biased estimate of performance on unseen tasks.
- **C. Incorrect.** This contaminates the evaluation by exposing the cases to the model.
- **D. Incorrect.** Removing failures biases the score.

Official reference: https://scikit-learn.org/stable/modules/cross_validation.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## X023

**Answer: C** · Objectives 4.5

Source: [A291](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-b.md).

- **A. Incorrect.** Argument presence alone is insufficient.
- **B. Incorrect.** Name-only matching ignores the second call's incorrect target.
- **C. Correct.** Only fixture one meets both conditions: one out of three.
- **D. Incorrect.** The metric grades tool selection and arguments, not final prose.

Official reference: https://modelcontextprotocol.io/specification/2025-06-18/server/tools

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## X024

**Answer: B** · Objectives 4.1

Source: [A244](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/ai-automation-a.md).

- **A. Incorrect.** Success and idempotence are distinct properties.
- **B. Correct.** The fixture exposes a failed convergence-reporting invariant; further evidence distinguishes actual from reported changes.
- **C. Incorrect.** The postchecks do not show removal.
- **D. Incorrect.** Suppressing a signal without checking behavior defeats the test.

Official reference: https://docs.ansible.com/ansible/core/2.19/playbook_guide/playbooks_error_handling.html#defining-changed

Illustrative exhibit; author-reviewed, independent and runtime validation pending.
