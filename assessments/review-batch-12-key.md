# Review batch 12 — explained key

Author review only; independent and vendor runtime validation pending.

## O019

**Answer: C** · Objectives 3.1

Source: [A188](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Missing evidence is not an observed zero rate.
- **B. Incorrect.** An older measurement cannot establish current behavior.
- **C. Correct.** The sample is 75 seconds old, outside the stated freshness limit.
- **D. Incorrect.** Missing samples do not establish saturation.

Official reference: https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O020

**Answer: D** · Objectives 3.2

Source: [A197](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Severity does not establish event ordering.
- **B. Incorrect.** r1's source clock appears ahead of the collector; its reported time is not reliable yet.
- **C. Incorrect.** Ingestion time is useful independent evidence under the stated delay bound.
- **D. Correct.** The timestamps conflict with the delivery assumption, so clock or timestamp validation is necessary.

Official reference: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O021

**Answer: A** · Objectives 3.5

Source: [A226](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The CSR carries the public key, requested subject and proof-of-possession signature; the private key stays local.
- **B. Incorrect.** The CA needs the request and must not be given the client private key.
- **C. Incorrect.** The CA signs using its own signing key, not the requester's private key.
- **D. Incorrect.** The command creates a certificate request, not a root certificate.

Official reference: https://docs.openssl.org/3.0/man1/openssl-req/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O022

**Answer: B** · Objectives 3.6

Source: [A231](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Quoting a complete interpolated command is not a reliable argument-validation strategy.
- **B. Correct.** The allowlist validates scope and the argument array with default shell=False avoids shell interpretation.
- **C. Incorrect.** check controls exception behavior, not command parsing.
- **D. Incorrect.** Space replacement does not prevent shell metacharacters or establish authorization.

Official reference: https://docs.python.org/3.12/library/subprocess.html#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O023

**Answer: B** · Objectives 3.1

Source: [A183](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Polling status may delay a transition for up to an interval.
- **B. Correct.** It uses the supported event mode for state and periodic counter observations.
- **C. Incorrect.** The target does not support that counter mode in this scenario.
- **D. Incorrect.** ONCE does not provide ongoing updates.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O024

**Answer: C** · Objectives 3.1

Source: [A186](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Using arrival 3 as the baseline would revisit a finalized interval and actually yield about 133.3 octets/s.
- **B. Incorrect.** The previous interval does not establish the new rate.
- **C. Correct.** (3500-2000)/10 = 150; source time 15 is stale under the stated policy.
- **D. Incorrect.** Reordering does not prove a reset.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O025

**Answer: D** · Objectives 3.1

Source: [A190](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Unbounded growth risks exhausting memory.
- **B. Incorrect.** Resetting evidence hides loss rather than reducing it.
- **C. Incorrect.** More updates increase offered load.
- **D. Correct.** The action exposes incomplete data while correcting the capacity mismatch.

Official reference: https://docs.python.org/3.12/library/queue.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O027

**Answer: B** · Objectives 3.2

Source: [A196](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Port number does not change UDP reliability.
- **B. Correct.** TCP provides ordered reliable byte delivery while a connection is healthy; application loss/replay monitoring is still needed.
- **C. Incorrect.** The missing 102 contradicts the inference.
- **D. Incorrect.** Name resolution is unrelated to delivery guarantees.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O028

**Answer: C** · Objectives 3.3

Source: [A201](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Low CPU and rising CRC do not point to CPU scheduling.
- **B. Incorrect.** The egress drop counter is unchanged.
- **C. Correct.** CRC errors indicate corrupted received frames; physical and peer evidence can isolate the link fault.
- **D. Incorrect.** Clearing counters discards evidence without fixing the cause.

Official reference: https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O030

**Answer: A** · Objectives 3.3

Source: [A206](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The common expired credential explains the observed authorization failure; independent samples also contradict a universal outage claim.
- **B. Incorrect.** Reloads are unsupported and disruptive.
- **C. Incorrect.** There is no hardware failure evidence.
- **D. Incorrect.** Unknown is a measurement failure, not a verified device state.

Official reference: https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

