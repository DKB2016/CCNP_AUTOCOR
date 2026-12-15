# Operations exhibit bank — explained key

Source IDs refer to the original short-answer items. The objective numbers correspond to the [Cisco AUTOCOR v2 blueprint](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf).

## O001 — C (3.1)

Source: [A184](operations-a.md).

- **A. Incorrect.** Capabilities list models, encodings, and the service version. They do not establish implementation of every model path.
- **B. Incorrect.** The encoding establishes a representation the device supports. Sample-interval and path support are separate requirements.
- **C. Correct.** A real update identifies the tested interface and counter and shows the requested subscription was accepted. Separately measure timing if the application also has a delivery-cadence requirement.
- **D. Incorrect.** A read of `state/name` verifies a different path and operation. It does not exercise this subscription or sample interval.

Official references

- [OpenConfig gNMI, capability discovery](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#32-capability-discovery)
- [OpenConfig gNMI, SubscribeResponse behavior](https://github.com/openconfig/reference/blob/master/rpc/gnmi/gnmi-specification.md#3524-subscriberesponse-behavior-table)

## O002 — A, D (3.1)

Source: [A182](operations-a.md).

- **A. Correct.** The known restart makes the cross-lifetime difference invalid. Retaining poll 3 gives the new lifetime a valid first sample.
- **B. Incorrect.** Zero would be an invented measurement. The interval is unknown because it spans a discontinuity.
- **C. Incorrect.** Width describes the representation and possible wrap. The independently observed reboot identifies this decrease as a discontinuity.
- **D. Correct.** The increase after reboot is 10 million octets in 10 seconds, or 8 million bits per second.
- **E. Incorrect.** The readings in a single new lifetime may be differenced without waiting for the cumulative total to exceed the old value.

Official references

- [RFC 2863, IF-MIB counter discontinuity and `ifHCInOctets`](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## O003 — B (3.1)

Source: [A189](operations-a.md).

- **A. Incorrect.** The SYN in the exhibit originates on the device. Dial-in would require the opposite direction and a different subscription setup.
- **B. Correct.** A configured dial-out subscription opens the transport from the publisher to the receiver. The observed SYN and listening socket identify the addresses and destination port.
- **C. Incorrect.** The capture shows an ephemeral source port, 45368. The receiver listens on destination port 50000.
- **D. Incorrect.** The rejected segment is a TCP SYN. Opening UDP does not admit the new TCP flow.

Official references

- [RFC 8639 §2.5, configured subscriptions](https://www.rfc-editor.org/rfc/rfc8639.html#section-2.5)
- [RFC 9293 §3.5, establishing a TCP connection](https://www.rfc-editor.org/rfc/rfc9293.html#section-3.5)

## O004 — D (3.2)

Source: [A191](operations-a.md).

- **A. Incorrect.** PRI combines facility and severity. Comparing the complete value misclassifies errors from facilities with nonzero codes.
- **B. Incorrect.** Division by eight extracts the facility code. It does not determine urgency.
- **C. Incorrect.** This decodes the severity but selects values in the wrong direction. It includes Information at severity 6.
- **D. Correct.** Subtracting the facility multiple of eight leaves the severity. The remainders are 3 (Error) and 6 (Informational), and lower codes are more urgent.

Official references

- [RFC 5424 §6.2.1, PRI](https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1)

## O005 — B (3.2)

Source: [A198](operations-a.md).

- **A. Incorrect.** The overlap makes device identity insufficient to disambiguate the changes.
- **B. Correct.** The rollout and verifier have the same trace ID. The controller response shown belongs to another trace, even though the target matches.
- **C. Incorrect.** Each service operation can have its own span ID within the shared trace. Requiring equal span IDs misses cross-operation relationships.
- **D. Incorrect.** An HTTP status is the outcome of a request and is reusable across changes. It has no deployment identity.

Official references

- [W3C Trace Context, trace-id and parent-id](https://www.w3.org/TR/trace-context/#traceparent-header)
- [OpenTelemetry logs data model, trace context fields](https://opentelemetry.io/docs/specs/otel/logs/data-model/#trace-context-fields)

## O006 — A (3.2)

Source: [A200](operations-a.md).

- **A. Correct.** HMAC must cover the original byte sequence. The raw buffer retains the original key order, spacing, and final newline.
- **B. Incorrect.** Compact JSON changes whitespace and removes the trailing newline. A matching JSON object can still have different bytes.
- **C. Incorrect.** Preserving insertion order does not preserve whitespace and the trailing newline from the HTTP request.
- **D. Incorrect.** The sender signs bytes before any such normalization. The receiver cannot normalize the input without departing from the contract.

Official references

- [GitHub's official webhook guide, validating the raw payload](https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries)
- [Python 3.12 hmac, digest and timing-safe comparison](https://docs.python.org/3.12/library/hmac.html)

## O007 — C (3.3)

Source: [A203](operations-a.md).

- **A. Incorrect.** The retained pre-policy view already shows the /25. The distinction is between what the peer sent and what inbound policy accepted.
- **B. Incorrect.** Outbound policy controls advertisements from this router. The suspect decision is on the inbound route map.
- **C. Correct.** Without `ge` or `le`, the /24 prefix-list term requires an exact prefix length. The /25 misses the only permit term, so the inbound policy should be corrected for approved intent and reapplied.
- **D. Incorrect.** Administrative distance affects route selection and installation across protocols. The route is visible in received-routes, and the inbound policy provides a concrete rejection mechanism.

Official references

- [FRRouting 10.2 filtering, IP prefix list behavior](https://docs.frrouting.org/en/stable-10.2/filter.html#ip-prefix-list)
- [FRRouting 10.2 BGP, route policy and inspection](https://docs.frrouting.org/en/stable-10.2/bgp.html)

## O008 — B (3.3)

Source: [A202](operations-a.md).

- **A. Incorrect.** A five-minute mean hides bursts. Slower polling would further obscure their timing.
- **B. Correct.** The high-water mark and tail drops support egress queue pressure. Finer-grained per-class evidence tests burst timing and separates possible causes without changing policy.
- **C. Incorrect.** IF-MIB distinguishes discarded outbound packets from transmissions that fail with errors. The explicit queue tail drops are stronger evidence for queue pressure.
- **D. Incorrect.** The queue reached its limit within the window. That observation does not establish a memory leak or the effect of a larger buffer.

Official references

- [RFC 2863, definitions for `ifOutDiscards`, `ifOutErrors`, and high-capacity counters](https://www.rfc-editor.org/rfc/rfc2863.html#section-6)

## O009 — D (3.3)

Source: [A207](operations-a.md).

- **A. Incorrect.** The session is paused for input at the pager. Waiting longer does not collect the rest of the command output.
- **B. Incorrect.** The pager is a continuation prompt. Treating it as end-of-command silently makes the snapshot incomplete.
- **C. Incorrect.** The trace shows the parser never began. The failure is in CLI collection.
- **D. Correct.** The session-local terminal setting disables paginated pauses. Waiting for the final prompt after the command distinguishes completion from a read timeout.

Official references

- [Cisco IOS XE command reference, terminal length](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/Cisco_IOS_Configuration_Fundamentals_Command_Reference/T_through_Z.html)

## O010 — A (3.4)

Source: [A215](operations-b.md).

- **A. Correct.** The result API marks the subsection failed and directs execution to CommonCleanup, bypassing the testcases.
- **B. Incorrect.** Skipped describes a subsection that did not run its check. It neither records the baseline failure nor requests a direct branch to CommonCleanup.
- **C. Incorrect.** `exit` terminates the run without executing the required CommonCleanup section.
- **D. Incorrect.** This jumps to cleanup but records success for a failed mandatory prerequisite.

Official references

- [Cisco pyATS documentation, AEtest flow control and goto targets](https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/control.html#goto)

## O011 — C (3.4)

Source: [A213](operations-b.md).

- **A. Incorrect.** The exception reports that parsing did not produce structured data. It does not certify zero neighbors.
- **B. Incorrect.** The raw CLI response denies access. It supplies no OSPF neighbor state.
- **C. Correct.** A blocked observation cannot satisfy the release condition. Authorized output and supported parsing are needed to distinguish no neighbors from no evidence.
- **D. Incorrect.** Converting the exception to an empty dictionary would erase the failure distinction before the release decision.

Official references

- [Cisco pyATS, parsing device output](https://developer.cisco.com/docs/pyats/parsing-device-output/)
- [Cisco Genie parser project](https://github.com/CiscoTestAutomation/genieparser)

## O012 — D (3.4)

Source: [A217](operations-b.md).

- **A. Incorrect.** Polling a fixed value cannot observe progression from Init to Full.
- **B. Incorrect.** Those states indicate progress. Neither fulfills the required protocol state.
- **C. Incorrect.** An unbounded poll violates the maintenance deadline and may hang the run.
- **D. Correct.** A monotonic clock measures elapsed time independently of wall-clock adjustments. Fresh bounded observations permit legitimate convergence and fail consistently if it never happens in time.

Official references

- [Python 3.12, monotonic clocks](https://docs.python.org/3.12/library/time.html#time.monotonic)
- [RFC 2328 §10.1, OSPF neighbor states](https://www.rfc-editor.org/rfc/rfc2328.html#section-10.1)

## O013 — B (3.5)

Source: [A225](operations-b.md).

- **A. Incorrect.** The root is a trust anchor, not the endpoint identity certificate. The server must present the matching leaf and prove possession of its key.
- **B. Correct.** The chain builder can link the server leaf to the intermediate sent by the server, and then to the local trust anchor. The second command demonstrates that path.
- **C. Incorrect.** Sending the root cannot fill the missing intermediate. The leaf's issuer is the intermediate.
- **D. Incorrect.** The missing issuer remains. Changing the hostname may add a separate identity mismatch.

Official references

- [OpenSSL 3.0 verify, trusted and untrusted certificate inputs](https://docs.openssl.org/3.0/man1/openssl-verify/)
- [RFC 8446 §4.4.2, TLS certificate chain order](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.2)

## O014 — A (3.5)

Source: [A224](operations-b.md).

- **A. Correct.** This requests and verifies a client certificate. NGINX rejects API requests when the required certificate is missing or unacceptable. The client's server verification remains separate.
- **B. Incorrect.** Optional client authentication allows sessions without a client certificate. Session lifetime does not impose client authentication.
- **C. Incorrect.** `ssl_certificate` supplies the server's own identity chain. The client trust store is configured separately.
- **D. Incorrect.** That setting asks for a certificate without requiring a certificate signed by a trusted CA. It is unsuitable for this mandatory verification contract.

Official references

- [NGINX SSL module, ssl_verify_client](https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_verify_client)
- [RFC 8446 §4.3.2, CertificateRequest](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2)

## O015 — D (3.5)

Source: [A228](operations-b.md).

- **A. Incorrect.** Runners still on the old bundle cannot authenticate the new chain during the rolling transition.
- **B. Incorrect.** The first runner updated this way would stop trusting the still-active old chain.
- **C. Incorrect.** A DNS change cannot make the new certificate path terminate at the old trusted anchor and may break hostname verification too.
- **D. Correct.** Overlapping trust keeps both server chains verifiable during cutover. Verification at each pool confirms it can use the new chain before retiring the old trust anchor.

Official references

- [RFC 5280 §6.1.1, trust anchor inputs to certification path validation](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
- [Python 3.12 ssl, load_verify_locations](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.load_verify_locations)

## O016 — A, C (3.6)

Source: [A233](operations-b.md).

- **A. Correct.** `iter_content` decodes gzip for the caller. Counting those bytes before extending a buffer gates the payload size that would reach the parser.
- **B. Incorrect.** Chunked responses can omit Content-Length. Compressed length would also be the wrong quantity for the decoded limit.
- **C. Correct.** Requests distinguishes the connect timeout from the wait for response bytes. The bounded read loop must complete before parsing. A read timeout bounds inactivity rather than aggregate transfer duration.
- **D. Incorrect.** Fetching `content` loads the entire decoded payload. Checking afterward permits the memory use the gate is meant to prevent.
- **E. Incorrect.** Compression can change byte size substantially. A small wire payload can exceed the decoded budget.

Official references

- [Requests, raw and decoded response content](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content)
- [Requests, timeout behavior](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts)

## O017 — C (3.6)

Source: [A234](operations-b.md).

- **A. Incorrect.** The authority granted to the credential would remain. Code paths do not constrain what the credential holder could request from the authorization server.
- **B. Incorrect.** Changing scope names does not remove write authority if the API still accepts the scope on PATCH.
- **C. Correct.** The account can receive the scope required for GET while writes remain outside its authorized scope. This constrains the credential rather than relying on callers to limit themselves.
- **D. Incorrect.** A shorter token lifetime limits the time available for use. It does not restrict the permitted operations while the token is valid.

Official references

- [RFC 6749 §§3.3 and 4.4, scope and client credentials](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)
- [OpenAPI 3.1.0, Security Requirement Object](https://spec.openapis.org/oas/v3.1.0#security-requirement-object)

## O018 — B (3.1)

Source: [A187](operations-a.md).

- **A. Incorrect.** A changed label set creates a different time series regardless of a counter reset.
- **B. Correct.** Stable labels preserve series identity; separate metadata can change independently.
- **C. Incorrect.** Descriptions are mutable and may not uniquely identify devices.
- **D. Incorrect.** A new timestamp label creates a distinct series at every scrape.

Official reference: https://prometheus.io/docs/practices/naming/#labels

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O019 — C (3.1)

Source: [A188](operations-a.md).

- **A. Incorrect.** Missing evidence is not an observed zero rate.
- **B. Incorrect.** An older measurement cannot establish current behavior.
- **C. Correct.** The sample is 75 seconds old, outside the stated freshness limit.
- **D. Incorrect.** Missing samples do not establish saturation.

Official reference: https://prometheus.io/docs/prometheus/latest/querying/basics/#staleness

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O020 — D (3.2)

Source: [A197](operations-a.md).

- **A. Incorrect.** Severity does not establish event ordering.
- **B. Incorrect.** r1's source clock appears ahead of the collector; its reported time is not reliable yet.
- **C. Incorrect.** Ingestion time is useful independent evidence under the stated delay bound.
- **D. Correct.** The timestamps conflict with the delivery assumption, so clock or timestamp validation is necessary.

Official reference: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O021 — A (3.5)

Source: [A226](operations-b.md).

- **A. Correct.** The CSR carries the public key, requested subject and proof-of-possession signature; the private key stays local.
- **B. Incorrect.** The CA needs the request and must not be given the client private key.
- **C. Incorrect.** The CA signs using its own signing key, not the requester's private key.
- **D. Incorrect.** The command creates a certificate request, not a root certificate.

Official reference: https://docs.openssl.org/3.0/man1/openssl-req/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O022 — B (3.6)

Source: [A231](operations-b.md).

- **A. Incorrect.** Quoting a complete interpolated command is not a reliable argument-validation strategy.
- **B. Correct.** The allowlist validates scope and the argument array with default shell=False avoids shell interpretation.
- **C. Incorrect.** check controls exception behavior, not command parsing.
- **D. Incorrect.** Space replacement does not prevent shell metacharacters or establish authorization.

Official reference: https://docs.python.org/3.12/library/subprocess.html#security-considerations

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O023 — B (3.1)

Source: [A183](operations-a.md).

- **A. Incorrect.** Polling status may delay a transition for up to an interval.
- **B. Correct.** It uses the supported event mode for state and periodic counter observations.
- **C. Incorrect.** The target does not support that counter mode in this scenario.
- **D. Incorrect.** ONCE does not provide ongoing updates.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O024 — C (3.1)

Source: [A186](operations-a.md).

- **A. Incorrect.** Using arrival 3 as the baseline would revisit a finalized interval and actually yield about 133.3 octets/s.
- **B. Incorrect.** The previous interval does not establish the new rate.
- **C. Correct.** (3500-2000)/10 = 150; source time 15 is stale under the stated policy.
- **D. Incorrect.** Reordering does not prove a reset.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O025 — D (3.1)

Source: [A190](operations-a.md).

- **A. Incorrect.** Unbounded growth risks exhausting memory.
- **B. Incorrect.** Resetting evidence hides loss rather than reducing it.
- **C. Incorrect.** More updates increase offered load.
- **D. Correct.** The action exposes incomplete data while correcting the capacity mismatch.

Official reference: https://docs.python.org/3.12/library/queue.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O026 — A (3.2)

Source: [A194](operations-a.md).

- **A. Correct.** The unique constraint arbitrates concurrent inserts; a duplicate cannot add another row.
- **B. Incorrect.** Both workers can observe absence before either inserts.
- **C. Incorrect.** Changing the identifier destroys deduplication.
- **D. Incorrect.** Worker-local memory cannot coordinate concurrent workers or survive restarts.

Official reference: https://www.postgresql.org/docs/16/sql-insert.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O027 — B (3.2)

Source: [A196](operations-a.md).

- **A. Incorrect.** Port number does not change UDP reliability.
- **B. Correct.** TCP provides ordered reliable byte delivery while a connection is healthy; application loss/replay monitoring is still needed.
- **C. Incorrect.** The missing 102 contradicts the inference.
- **D. Incorrect.** Name resolution is unrelated to delivery guarantees.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O028 — C (3.3)

Source: [A201](operations-a.md).

- **A. Incorrect.** Low CPU and rising CRC do not point to CPU scheduling.
- **B. Incorrect.** The egress drop counter is unchanged.
- **C. Correct.** CRC errors indicate corrupted received frames; physical and peer evidence can isolate the link fault.
- **D. Incorrect.** Clearing counters discards evidence without fixing the cause.

Official reference: https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O029 — D (3.3)

Source: [A204](operations-a.md).

- **A. Incorrect.** The connection was established.
- **B. Incorrect.** The failure occurred before an HTTP response.
- **C. Incorrect.** The ping succeeded.
- **D. Correct.** The trace isolates the observed failure to certificate verification; application status is still unknown.

Official reference: https://curl.se/docs/sslcerts.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O030 — A (3.3)

Source: [A206](operations-a.md).

- **A. Correct.** The common expired credential explains the observed authorization failure; independent samples also contradict a universal outage claim.
- **B. Incorrect.** Reloads are unsupported and disruptive.
- **C. Incorrect.** There is no hardware failure evidence.
- **D. Incorrect.** Unknown is a measurement failure, not a verified device state.

Official reference: https://www.rfc-editor.org/rfc/rfc6750.html#section-3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O031 — B (3.4)

Source: [A211](operations-b.md).

- **A. Incorrect.** It defines a device rather than command results.
- **B. Correct.** The testbed supplies platform and connectivity metadata; tests still must be written and run.
- **C. Incorrect.** A connection definition contains no neighbor assertion.
- **D. Incorrect.** This is pyATS testbed configuration, not a YANG schema.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/topology/schema.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O032 — C (3.4)

Source: [A212](operations-b.md).

- **A. Incorrect.** connect establishes the device session.
- **B. Incorrect.** Converting CLI text to a string does not parse it.
- **C. Correct.** The Genie parse method invokes a supported parser and returns structured data.
- **D. Incorrect.** The device names are inventory, not operational interface data.

Official reference: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O033 — D (3.4)

Source: [A218](operations-b.md).

- **A. Incorrect.** The policy demands positive evidence, not just absence of failure.
- **B. Incorrect.** Cleanup does not test BGP.
- **C. Incorrect.** Other invariants do not imply this one.
- **D. Correct.** Skipped means the required check was not evaluated.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/results.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O034 — A (3.6)

Source: [A232](operations-b.md).

- **A. Correct.** SafeLoader restricts construction to supported safe tags; schema validation separately checks application semantics.
- **B. Incorrect.** Size limits do not prevent unsafe object construction.
- **C. Incorrect.** Serialization is not a reliable substitute for using a safe loader.
- **D. Incorrect.** Side effects may already have occurred before an exception.

Official reference: https://pyyaml.org/wiki/PyYAMLDocumentation

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O035 — A, C (3.2)

Source: [A199](operations-a.md).

- **A. Correct.** Filtering at emission prevents the credential entering downstream logs.
- **B. Incorrect.** The failure itself is logged at ERROR.
- **C. Correct.** Revocation limits reuse of the already exposed token.
- **D. Incorrect.** The request ID is not the exposed credential.
- **E. Incorrect.** Encryption does not remove credentials from authorized log readers.

Official reference: https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O036 — B (3.3)

Source: [A209](operations-a.md).

- **A. Incorrect.** Both probes use the same destination port successfully from one source.
- **B. Correct.** The isolated counter delta identifies the relevant policy decision.
- **C. Incorrect.** The stated route is common to both probes.
- **D. Incorrect.** The denied packet has not reached SSH authentication.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O037 — A (3.4)

Source: [A214](operations-b.md).

- **A. Correct.** The required fields are preserved and state differs.
- **B. Incorrect.** Identity alone misses the state regression.
- **C. Incorrect.** This would reject permitted uptime changes.
- **D. Incorrect.** Uptime is explicitly not an invariant.

Official reference: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O038 — C (3.5)

Source: [A227](operations-b.md).

- **A. Incorrect.** A trust anchor does not change the validity interval.
- **B. Incorrect.** Disabling checks bypasses the protection.
- **C. Correct.** A's reported time precedes the validity interval; verify its clock first.
- **D. Incorrect.** A later start would worsen the observed mismatch.

Official reference: https://www.rfc-editor.org/rfc/rfc5280.html#section-4.1.2.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O039 — D (3.6)

Source: [A235](operations-b.md).

- **A. Incorrect.** Method preservation does not extend credential authorization.
- **B. Incorrect.** TLS does not establish that a destination is authorized for this token.
- **C. Incorrect.** Certificate validity is not an authorization policy.
- **D. Correct.** Explicit origin policy preserves the credential boundary.

Official reference: https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#custom-headers

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O040 — A, B (3.6)

Source: [A237](operations-b.md).

- **A. Correct.** A full match rejects separators and traversal tokens.
- **B. Correct.** Resolved path containment verifies the destination boundary.
- **C. Incorrect.** A suffix does not constrain parent directories.
- **D. Incorrect.** String prefixes can match sibling directories.
- **E. Incorrect.** Directory existence does not constrain the target.

Official reference: https://docs.python.org/3.12/library/pathlib.html#pathlib.PurePath.is_relative_to

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O041 — A, C (3.6)

Source: [A240](operations-b.md).

- **A. Correct.** Revocation invalidates the exposed credential.
- **B. Incorrect.** Earlier commits remain accessible.
- **C. Correct.** History cleanup and clone coordination reduce retained copies but do not replace revocation.
- **D. Incorrect.** Local garbage collection cannot remove remote or colleague copies.
- **E. Incorrect.** Ignore rules do not remove historical tracked content.

Official reference: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O042 — A, C (3.2)

Source: [A192](operations-a.md).

- **A. Correct.** local7 matches the audit rule.
- **B. Incorrect.** This event meets the alert rule but not the local7 audit rule.
- **C. Correct.** local7 matches independently of severity.
- **D. Incorrect.** Neither condition for the audit index is met.

Official references: https://www.rfc-editor.org/rfc/rfc5424.html#section-6.2.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O043 — D (3.2)

Source: [A193](operations-a.md).

- **A. Incorrect.** Includes the failed discovery.
- **B. Incorrect.** Includes device 18 and relies on message wording.
- **C. Incorrect.** Includes the successful deployment.
- **D. Correct.** Matches all three required structured fields.

Official references: https://docs.python.org/3.12/tutorial/datastructures.html#list-comprehensions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O044 — B (3.3)

Source: [A205](operations-a.md).

- **A. Incorrect.** Temporal adjacency and rollback alone do not establish causation.
- **B. Correct.** Both sites lost the same remote prefixes and share the failed upstream dependency.
- **C. Incorrect.** No evidence shows a deployment at site B.
- **D. Incorrect.** The evidence supports an alternative hypothesis, not a universal guarantee of irrelevance.

Official references: https://developer.cisco.com/docs/pyats/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O045 — B, D (3.3)

Source: [A208](operations-a.md).

- **A. Incorrect.** Clearing counters is a write and can erase useful history.
- **B. Correct.** Correlated deltas and transitions help identify the direction and timing of the fault.
- **C. Incorrect.** Changing the timer can mask symptoms and violates read-only scope.
- **D. Correct.** Peer logs and change history distinguish shared link events from local or periodic configuration effects.
- **E. Incorrect.** A coarse average can hide short recurrent drops.

Official references: https://www.rfc-editor.org/rfc/rfc2863.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O046 — A (3.4)

Source: [A216](operations-b.md).

- **A. Correct.** Each owned session gets an attempt, and failures remain visible.
- **B. Incorrect.** An exception exits the loop and skips later devices.
- **C. Incorrect.** A failed testcase can bypass the successful final path.
- **D. Incorrect.** A result call terminates the current section; it does not guarantee cleanup.

Official references: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/objects.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O047 — C (3.4)

Source: [A219](operations-b.md).

- **A. Incorrect.** A different peer could contain the desired string.
- **B. Incorrect.** The default manufactures successful evidence when data is missing.
- **C. Correct.** Versioned normalization preserves peer attribution and required state while detecting unsupported schema changes.
- **D. Incorrect.** Identity alone cannot establish operational readiness.

Official references: https://developer.cisco.com/docs/pyats/parsing-device-output/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O048 — B (3.5)

Source: [A223](operations-b.md).

- **A. Incorrect.** cert configures client authentication, not server trust; verification remains disabled.
- **B. Correct.** A CA bundle enables chain validation, while the matching hostname supports identity validation.
- **C. Incorrect.** Warning suppression does not restore verification.
- **D. Incorrect.** The new URL identity would not match the stated certificate.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O049 — B, C, D (3.5)

Source: [A230](operations-b.md).

- **A. Incorrect.** The stated chain, name and time checks all succeed.
- **B. Correct.** The identity mismatch fails verification.
- **C. Correct.** An untrusted anchor fails chain validation.
- **D. Correct.** An expired or not-yet-valid certificate fails time validation.

Official references: https://requests.readthedocs.io/en/stable/user/advanced/#ssl-cert-verification ; https://www.rfc-editor.org/rfc/rfc5280.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O050 — D (3.6)

Source: [A239](operations-b.md).

- **A. Incorrect.** The nonempty string 'false' is truthy in Python.
- **B. Incorrect.** Converting before validation hides the contract violation and yields True.
- **C. Incorrect.** Both 'true' and 'false' are nonempty strings.
- **D. Correct.** A JSON string does not satisfy type boolean; the invalid observation must not pass.

Official references: https://json-schema.org/understanding-json-schema/reference/boolean

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## O051 — A (3.1)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The heartbeat interval requests refreshed values even when unchanged.
- **B. Incorrect.** An initial update becomes stale under the stated policy.
- **C. Incorrect.** A heartbeat is not merely reconnect behavior.
- **D. Incorrect.** The gNMI subscription supports heartbeat intervals for ON_CHANGE.

Official references: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O052 — B (3.2)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** TLS reads may split or coalesce application frames.
- **B. Correct.** The octet-counted format establishes boundaries independently of transport reads.
- **C. Incorrect.** PRI-like strings can occur inside message content; this is not a framing rule.
- **D. Incorrect.** Octet-counted framing does not require newline terminators.

Official reference: https://www.rfc-editor.org/rfc/rfc5425.html#section-4.3.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O053 — C (3.4)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Suppressing the assertion can hide failure evidence and does not guarantee resumption inside the try block.
- **B. Incorrect.** Reporting a pass before executing the check is not a valid assertion.
- **C. Correct.** AEtest allows later steps to run after a failed step when continue_ is enabled; the failure still contributes to the section result.
- **D. Incorrect.** The first failed step stops the section before the BGP step is reached by default.

Official reference: https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/steps.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

## O054 — C, D (3.1)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A delete is not an update carrying the DOWN value.
- **B. Incorrect.** Retaining the subtree misrepresents the current observed data.
- **C. Correct.** The delete applies to the specified path and its descendants.
- **D. Correct.** Absence of the data and an explicit operational DOWN value are different observations.

Official reference: https://www.openconfig.net/docs/gnmi/gnmi-specification/#subscriptions

Illustrative exhibit; author-reviewed, independent and runtime validation pending.
