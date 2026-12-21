# Batch 14 — explained key

Author review only; no independent or live acceptance.

## O011

**Answer: C** · Objectives 3.4

Source: [A213](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The exception reports that parsing did not produce structured data. It does not certify zero neighbors.
- **B. Incorrect.** The raw CLI response denies access. It supplies no OSPF neighbor state.
- **C. Correct.** A blocked observation cannot satisfy the release condition. Authorized output and supported parsing are needed to distinguish no neighbors from no evidence.
- **D. Incorrect.** Converting the exception to an empty dictionary would erase the failure distinction before the release decision.

Official references

- [Cisco pyATS, parsing device output](https://developer.cisco.com/docs/pyats/parsing-device-output/)
- [Cisco Genie parser project](https://github.com/CiscoTestAutomation/genieparser)

---

## O012

**Answer: D** · Objectives 3.4

Source: [A217](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Polling a fixed value cannot observe progression from Init to Full.
- **B. Incorrect.** Those states indicate progress. Neither fulfills the required protocol state.
- **C. Incorrect.** An unbounded poll violates the maintenance deadline and may hang the run.
- **D. Correct.** A monotonic clock measures elapsed time independently of wall-clock adjustments. Fresh bounded observations permit legitimate convergence and fail consistently if it never happens in time.

Official references

- [Python 3.12, monotonic clocks](https://docs.python.org/3.12/library/time.html#time.monotonic)
- [RFC 2328 §10.1, OSPF neighbor states](https://www.rfc-editor.org/rfc/rfc2328.html#section-10.1)

---

## O031

**Answer: B** · Objectives 3.4

Source: [A211](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** It defines a device rather than command results.
- **B. Correct.** The testbed supplies platform and connectivity metadata; tests still must be written and run.
- **C. Incorrect.** A connection definition contains no neighbor assertion.
- **D. Incorrect.** This is pyATS testbed configuration, not a YANG schema.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/topology/schema.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O032

**Answer: C** · Objectives 3.4

Source: [A212](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** connect establishes the device session.
- **B. Incorrect.** Converting CLI text to a string does not parse it.
- **C. Correct.** The Genie parse method invokes a supported parser and returns structured data.
- **D. Incorrect.** The device names are inventory, not operational interface data.

Official reference: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O033

**Answer: D** · Objectives 3.4

Source: [A218](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The policy demands positive evidence, not just absence of failure.
- **B. Incorrect.** Cleanup does not test BGP.
- **C. Incorrect.** Other invariants do not imply this one.
- **D. Correct.** Skipped means the required check was not evaluated.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/results.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O034

**Answer: A** · Objectives 3.6

Source: [A232](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** SafeLoader restricts construction to supported safe tags; schema validation separately checks application semantics.
- **B. Incorrect.** Size limits do not prevent unsafe object construction.
- **C. Incorrect.** Serialization is not a reliable substitute for using a safe loader.
- **D. Incorrect.** Side effects may already have occurred before an exception.

Official reference: https://pyyaml.org/wiki/PyYAMLDocumentation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O036

**Answer: B** · Objectives 3.3

Source: [A209](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Both probes use the same destination port successfully from one source.
- **B. Correct.** The isolated counter delta identifies the relevant policy decision.
- **C. Incorrect.** The stated route is common to both probes.
- **D. Incorrect.** The denied packet has not reached SSH authentication.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O039

**Answer: D** · Objectives 3.6

Source: [A235](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Method preservation does not extend credential authorization.
- **B. Incorrect.** TLS does not establish that a destination is authorized for this token.
- **C. Incorrect.** Certificate validity is not an authorization policy.
- **D. Correct.** Explicit origin policy preserves the credential boundary.

Official reference: https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#custom-headers

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O040

**Answer: A, B** · Objectives 3.6

Source: [A237](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** A full match rejects separators and traversal tokens.
- **B. Correct.** Resolved path containment verifies the destination boundary.
- **C. Incorrect.** A suffix does not constrain parent directories.
- **D. Incorrect.** String prefixes can match sibling directories.
- **E. Incorrect.** Directory existence does not constrain the target.

Official reference: https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O052

**Answer: B** · Objectives 3.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** TLS reads may split or coalesce application frames.
- **B. Correct.** The octet-counted format establishes boundaries independently of transport reads.
- **C. Incorrect.** PRI-like strings can occur inside message content; this is not a framing rule.
- **D. Incorrect.** Octet-counted framing does not require newline terminators.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html#section-4.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

## O053

**Answer: C** · Objectives 3.4

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Suppressing the assertion can hide failure evidence and does not guarantee resumption inside the try block.
- **B. Incorrect.** Reporting a pass before executing the check is not a valid assertion.
- **C. Correct.** AEtest allows later steps to run after a failed step when continue_ is enabled; the failure still contributes to the section result.
- **D. Incorrect.** The first failed step stops the section before the BGP step is reached by default.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/steps.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.
