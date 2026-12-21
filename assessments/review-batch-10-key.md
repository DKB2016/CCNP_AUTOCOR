# Review batch 10 — explained key

Author review only; independent and vendor runtime validation pending.

## O001

**Answer: C** · Objectives 3.1

Source: [A184](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** Capabilities list models, encodings, and the service version. They do not establish implementation of every model path.
- **B. Incorrect.** The encoding establishes a representation the device supports. Sample-interval and path support are separate requirements.
- **C. Correct.** A real update identifies the tested interface and counter and shows the requested subscription was accepted. Separately measure timing if the application also has a delivery-cadence requirement.
- **D. Incorrect.** A read of `state/name` verifies a different path and operation. It does not exercise this subscription or sample interval.

Official references

- [OpenConfig gNMI, capability discovery](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#32-capability-discovery)
- [OpenConfig gNMI, SubscribeResponse behavior](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#3524-subscriberesponse-behavior-table)

---

## O002

**Answer: A, D** · Objectives 3.1

Source: [A182](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** The known restart makes the cross-lifetime difference invalid. Retaining poll 3 gives the new lifetime a valid first sample.
- **B. Incorrect.** Zero would be an invented measurement. The interval is unknown because it spans a discontinuity.
- **C. Incorrect.** Width describes the representation and possible wrap. The independently observed reboot identifies this decrease as a discontinuity.
- **D. Correct.** The increase after reboot is 10 million octets in 10 seconds, or 8 million bits per second.
- **E. Incorrect.** The readings in a single new lifetime may be differenced without waiting for the cumulative total to exceed the old value.

Official references

- [RFC 2863, IF-MIB counter discontinuity and `ifHCInOctets`](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

---

## O003

**Answer: B** · Objectives 3.1

Source: [A189](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The SYN in the exhibit originates on the device. Dial-in would require the opposite direction and a different subscription setup.
- **B. Correct.** A configured dial-out subscription opens the transport from the publisher to the receiver. The observed SYN and listening socket identify the addresses and destination port.
- **C. Incorrect.** The capture shows an ephemeral source port, 45368. The receiver listens on destination port 50000.
- **D. Incorrect.** The rejected segment is a TCP SYN. Opening UDP does not admit the new TCP flow.

Official references

- [RFC 8639 §2.5, configured subscriptions](https://www.rfc-editor.org/rfc/rfc8639.html#section-2.5)
- [RFC 9293 §3.5, establishing a TCP connection](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.5)

---

## O004

**Answer: D** · Objectives 3.2

Source: [A191](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** PRI combines facility and severity. Comparing the complete value misclassifies errors from facilities with nonzero codes.
- **B. Incorrect.** Division by eight extracts the facility code. It does not determine urgency.
- **C. Incorrect.** This decodes the severity but selects values in the wrong direction. It includes Information at severity 6.
- **D. Correct.** Subtracting the facility multiple of eight leaves the severity. The remainders are 3 (Error) and 6 (Informational), and lower codes are more urgent.

Official references

- [RFC 5424 §6.2.1, PRI](https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1)

---

## O005

**Answer: B** · Objectives 3.2

Source: [A198](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The overlap makes device identity insufficient to disambiguate the changes.
- **B. Correct.** The rollout and verifier have the same trace ID. The controller response shown belongs to another trace, even though the target matches.
- **C. Incorrect.** Each service operation can have its own span ID within the shared trace. Requiring equal span IDs misses cross-operation relationships.
- **D. Incorrect.** An HTTP status is the outcome of a request and is reusable across changes. It has no deployment identity.

Official references

- [W3C Trace Context, trace-id and parent-id](https://www.w3.org/TR/trace-context/#traceparent-header)
- [OpenTelemetry logs data model, trace context fields](https://opentelemetry.io/docs/specs/otel/logs/data-model/#trace-context-fields)

---

## O006

**Answer: A** · Objectives 3.2

Source: [A200](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Correct.** HMAC must cover the original byte sequence. The raw buffer retains the original key order, spacing, and final newline.
- **B. Incorrect.** Compact JSON changes whitespace and removes the trailing newline. A matching JSON object can still have different bytes.
- **C. Incorrect.** Preserving insertion order does not preserve whitespace and the trailing newline from the HTTP request.
- **D. Incorrect.** The sender signs bytes before any such normalization. The receiver cannot normalize the input without departing from the contract.

Official references

- [GitHub's official webhook guide, validating the raw payload](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [Python 3.12 hmac, digest and timing-safe comparison](https://docs.python.org/3.12/library/hmac.html)

---

## O007

**Answer: C** · Objectives 3.3

Source: [A203](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The retained pre-policy view already shows the /25. The distinction is between what the peer sent and what inbound policy accepted.
- **B. Incorrect.** Outbound policy controls advertisements from this router. The suspect decision is on the inbound route map.
- **C. Correct.** Without `ge` or `le`, the /24 prefix-list term requires an exact prefix length. The /25 misses the only permit term, so the inbound policy should be corrected for approved intent and reapplied.
- **D. Incorrect.** Administrative distance affects route selection and installation across protocols. The route is visible in received-routes, and the inbound policy provides a concrete rejection mechanism.

Official references

- [FRRouting 10.2 filtering, IP prefix list behavior](https://docs.frrouting.org/en/stable-10.2/filter.html#ip-prefix-list)
- [FRRouting 10.2 BGP, route policy and inspection](https://docs.frrouting.org/en/stable-10.2/bgp.html)

---

## O008

**Answer: B** · Objectives 3.3

Source: [A202](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** A five-minute mean hides bursts. Slower polling would further obscure their timing.
- **B. Correct.** The high-water mark and tail drops support egress queue pressure. Finer-grained per-class evidence tests burst timing and separates possible causes without changing policy.
- **C. Incorrect.** IF-MIB distinguishes discarded outbound packets from transmissions that fail with errors. The explicit queue tail drops are stronger evidence for queue pressure.
- **D. Incorrect.** The queue reached its limit within the window. That observation does not establish a memory leak or the effect of a larger buffer.

Official references

- [RFC 2863, definitions for `ifOutDiscards`, `ifOutErrors`, and high-capacity counters](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)
