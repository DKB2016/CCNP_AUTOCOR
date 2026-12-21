# Review batch 11 — explained key

Author review only; independent and vendor runtime validation pending.

## O009

**Answer: D** · Objectives 3.3

Source: [A207](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** The session is paused for input at the pager. Waiting longer does not collect the rest of the command output.
- **B. Incorrect.** The pager is a continuation prompt. Treating it as end-of-command silently makes the snapshot incomplete.
- **C. Incorrect.** The trace shows the parser never began. The failure is in CLI collection.
- **D. Correct.** The session-local terminal setting disables paginated pauses. Waiting for the final prompt after the command distinguishes completion from a read timeout.

Official references

- [Cisco IOS XE command reference, terminal length](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fundamentals/command/Cisco_IOS_Configuration_Fundamentals_Command_Reference/T_through_Z.html)

---

## O010

**Answer: A** · Objectives 3.4

Source: [A215](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** The result API marks the subsection failed and directs execution to CommonCleanup, bypassing the testcases.
- **B. Incorrect.** Skipped describes a subsection that did not run its check. It neither records the baseline failure nor requests a direct branch to CommonCleanup.
- **C. Incorrect.** `exit` terminates the run without executing the required CommonCleanup section.
- **D. Incorrect.** This jumps to cleanup but records success for a failed mandatory prerequisite.

Official references

- [Cisco pyATS documentation, AEtest flow control and goto targets](https://devnet-pubhub-site.s3.amazonaws.com/media/pyats/docs/aetest/control.html#goto)

---

## O013

**Answer: B** · Objectives 3.5

Source: [A225](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The root is a trust anchor, not the endpoint identity certificate. The server must present the matching leaf and prove possession of its key.
- **B. Correct.** The chain builder can link the server leaf to the intermediate sent by the server, and then to the local trust anchor. The second command demonstrates that path.
- **C. Incorrect.** Sending the root cannot fill the missing intermediate. The leaf's issuer is the intermediate.
- **D. Incorrect.** The missing issuer remains. Changing the hostname may add a separate identity mismatch.

Official references

- [OpenSSL 3.0 verify, trusted and untrusted certificate inputs](https://docs.openssl.org/3.0/man1/openssl-verify/)
- [RFC 8446 §4.4.2, TLS certificate chain order](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.4.2)

---

## O014

**Answer: A** · Objectives 3.5

Source: [A224](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** This requests and verifies a client certificate. NGINX rejects API requests when the required certificate is missing or unacceptable. The client's server verification remains separate.
- **B. Incorrect.** Optional client authentication allows sessions without a client certificate. Session lifetime does not impose client authentication.
- **C. Incorrect.** `ssl_certificate` supplies the server's own identity chain. The client trust store is configured separately.
- **D. Incorrect.** That setting asks for a certificate without requiring a certificate signed by a trusted CA. It is unsuitable for this mandatory verification contract.

Official references

- [NGINX SSL module, ssl_verify_client](https://nginx.org/en/docs/http/ngx_http_ssl_module.html#ssl_verify_client)
- [RFC 8446 §4.3.2, CertificateRequest](https://www.rfc-editor.org/rfc/rfc8446.html#section-4.3.2)

---

## O015

**Answer: D** · Objectives 3.5

Source: [A228](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** Runners still on the old bundle cannot authenticate the new chain during the rolling transition.
- **B. Incorrect.** The first runner updated this way would stop trusting the still-active old chain.
- **C. Incorrect.** A DNS change cannot make the new certificate path terminate at the old trusted anchor and may break hostname verification too.
- **D. Correct.** Overlapping trust keeps both server chains verifiable during cutover. Verification at each pool confirms it can use the new chain before retiring the old trust anchor.

Official references

- [RFC 5280 §6.1.1, trust anchor inputs to certification path validation](https://www.rfc-editor.org/rfc/rfc5280.html#section-6.1.1)
- [Python 3.12 ssl, load_verify_locations](https://docs.python.org/3.12/library/ssl.html#ssl.SSLContext.load_verify_locations)

---

## O016

**Answer: A, C** · Objectives 3.6

Source: [A233](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Correct.** `iter_content` decodes gzip for the caller. Counting those bytes before extending a buffer gates the payload size that would reach the parser.
- **B. Incorrect.** Chunked responses can omit Content-Length. Compressed length would also be the wrong quantity for the decoded limit.
- **C. Correct.** Requests distinguishes the connect timeout from the wait for response bytes. The bounded read loop must complete before parsing. A read timeout bounds inactivity rather than aggregate transfer duration.
- **D. Incorrect.** Fetching `content` loads the entire decoded payload. Checking afterward permits the memory use the gate is meant to prevent.
- **E. Incorrect.** Compression can change byte size substantially. A small wire payload can exceed the decoded budget.

Official references

- [Requests, raw and decoded response content](https://requests.readthedocs.io/en/latest/user/quickstart/#raw-response-content)
- [Requests, timeout behavior](https://requests.readthedocs.io/en/latest/user/advanced/#timeouts)

---

## O017

**Answer: C** · Objectives 3.6

Source: [A234](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-b.md).

- **A. Incorrect.** The authority granted to the credential would remain. Code paths do not constrain what the credential holder could request from the authorization server.
- **B. Incorrect.** Changing scope names does not remove write authority if the API still accepts the scope on PATCH.
- **C. Correct.** The account can receive the scope required for GET while writes remain outside its authorized scope. This constrains the credential rather than relying on callers to limit themselves.
- **D. Incorrect.** A shorter token lifetime limits the time available for use. It does not restrict the permitted operations while the token is valid.

Official references

- [RFC 6749 §§3.3 and 4.4, scope and client credentials](https://www.rfc-editor.org/rfc/rfc6749.html#section-3.3)
- [OpenAPI 3.1.0, Security Requirement Object](https://spec.openapis.org/oas/v3.1.0#security-requirement-object)

---

## O018

**Answer: B** · Objectives 3.1

Source: [A187](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/operations-a.md).

- **A. Incorrect.** A changed label set creates a different time series regardless of a counter reset.
- **B. Correct.** Stable labels preserve series identity; separate metadata can change independently.
- **C. Incorrect.** Descriptions are mutable and may not uniquely identify devices.
- **D. Incorrect.** A new timestamp label creates a distinct series at every scrape.

Official reference: https://prometheus.io/docs/practices/naming/#labels

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

---

