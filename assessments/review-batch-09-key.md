# Review batch 09 — explained key

Author review only; independent and vendor runtime validation pending.

## Z035

**Answer: B** · Objectives 3.1

Source: [A185](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The marker carries no counter value or source timestamp. A rate needs two timestamped counter samples.
- **B. Correct.** The marker indicates the initial data set has been sent. This is a streaming subscription, so subsequent counter notifications supply the second sample and then refresh the series.
- **C. Incorrect.** Initial synchronization says nothing about later freshness or gaps. The receiver still needs ordinary freshness handling.
- **D. Incorrect.** That would replace the live streaming session. A stream continues carrying updates after initial synchronization.

Official references

- [OpenConfig gNMI specification §3.5.1.5.2, STREAM subscriptions](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#35152-stream-subscriptions)

---

## Z036

**Answer: D** · Objectives 3.5

Source: [A222](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Chain validation establishes trust in the certificate. The default client context separately checks the requested hostname.
- **B. Incorrect.** Sharing an address does not make two DNS names interchangeable in certificate identity checks.
- **C. Incorrect.** With a presented DNS SAN, a common name cannot override the mismatching DNS identity in the SAN.
- **D. Correct.** The default client context uses certificate and hostname verification. OpenSSL checks `server_hostname` against the leaf's DNS identity and the example fails that check.

Official references

- [Python 3.12 ssl, TLS client context and hostname checking](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.check_hostname)
- [RFC 9525 §6.3, DNS identity matching](https://www.rfc-editor.org/rfc/rfc9525.html#section-6.3)

---

## Z037

**Answer: A** · Objectives 3.4

Source: [A220](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The difference computes required pre-change prefixes and the subset test checks that each still exists. `10.20.0.0/24` is missing, so this fails. An added route does not affect the gate.
- **B. Incorrect.** Both sides contain two entries after the allowed withdrawal is accounted for. Equal cardinality masks the substitution of one route for another.
- **C. Incorrect.** The subset test is reversed. It disallows additions and can still pass when required routes are missing.
- **D. Incorrect.** The symmetric difference contains both additions and removals. Comparing it to the withdrawal list rejects permitted new prefixes and treats listed withdrawals as mandatory.

Official references

- [Python 3.12 set operations](https://docs.python.org/3.12/library/stdtypes.html#set-types-set-frozenset)

---

## Z038

**Answer: C** · Objectives 3.2

Source: [A195](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Signature verification establishes authenticity. A faster memory handoff still disappears in a process crash.
- **B. Incorrect.** Reading the message into another thread does not survive process termination. The success response would still precede a durable handoff.
- **C. Correct.** Committing first ensures a terminal success corresponds to durable acceptance. If the response is lost after commit, the event ID allows the retry to be acknowledged without enqueuing it twice.
- **D. Incorrect.** A retryable response after success creates avoidable retries and does not define how an event is preserved across a crash before processing.

Official references

- [RFC 9110 §15.3.3, 202 Accepted](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.3)
- [SQLite transactional durability and atomic commit (example durable implementation)](https://sqlite.org/atomiccommit.html)

---

## Z039

**Answer: B** · Objectives 3.6

Source: [A238](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** A per-requirement hash activates hash-checking mode even without the flag. The missing hash remains a failure.
- **B. Correct.** Hash-checking mode requires pinned requirements and approved hashes for the artifacts to be installed. The `certifi` version pin supplies a version constraint but does not verify artifact bytes.
- **C. Incorrect.** An open-ended requirement and a logged version do not provide a pinned, verified distribution.
- **D. Incorrect.** The option skips dependency discovery. `certifi` is explicitly requested and still needs its own hash.

Official references

- [pip 24.3.1 secure installs, hash-checking mode](https://pip.pypa.io/en/24.3.1/topics/secure-installs/#hash-checking-mode)

---

## Z040

**Answer: D** · Objectives 3.1

Source: [A181](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The result is 12.5 million octets per second. The display unit is megabits per second, which requires multiplying by eight.
- **B. Incorrect.** Dividing by the unconverted nanosecond delta yields bits per nanosecond. Scaling that as if it were bits per second gives the wrong rate by a factor of one billion.
- **C. Incorrect.** The reading is cumulative and includes traffic sent before the measurement window. The rate uses the counter difference.
- **D. Correct.** The change is 125,000,000 octets over ten seconds. Multiplying by eight and dividing by ten yields 100,000,000 bits per second, or 100 Mb/s.

Official references

- [RFC 2863, IF-MIB ifHCOutOctets object definition](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)
