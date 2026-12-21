# Review batch 08 — explained key

Author review only; independent and vendor runtime validation pending.

## Z054

**Answer: D** · Objectives 1.6

Source: [A026](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A read timeout limits waiting for response bytes. It does not delay the start of the request.
- **B. Incorrect.** Five seconds is less than the 12-second retry delay.
- **C. Incorrect.** The wait honors the server’s delay. An unbounded final attempt breaches the caller’s deadline.
- **D. Correct.** The earliest retry time is 27 + 12 = 39. One retry fits the attempt limit and must finish by t=45.

Official references

- [Meraki Dashboard API rate limits](https://developer.cisco.com/meraki/api-v1/rate-limit/)
- [RFC 9110 §10.2.3, Retry-After](https://www.rfc-editor.org/rfc/rfc9110.html#section-10.2.3)

---

## Z056

**Answer: C** · Objectives 1.6

Source: [A029](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** A class query for bridge domains is not scoped to this tenant and does not return the tenant itself.
- **B. Incorrect.** `query-target=children` changes which objects are targeted. The selected bridge domains can be returned without the tenant object the audit requires.
- **C. Correct.** The managed-object path selects the tenant. Response-subtree options attach immediate children of the bridge-domain class to that selected object.
- **D. Incorrect.** The response filter requests application profiles, which are the wrong class for the audit.

Official references

- [Cisco APIC REST API Configuration Guide, managed objects and query options](https://developer.cisco.com/docs/apic-rest-api-configuration-guide/)

---

## Z058

**Answer: A** · Objectives 1.6

Source: [A056](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Correct.** 204 signals successful fulfillment and has no response content. The message ID is already available from the requested operation.
- **B. Incorrect.** An empty byte sequence is not JSON. Even an empty object would contain no ID.
- **C. Incorrect.** The server already reported success. Another DELETE is unnecessary and may find the message absent.
- **D. Incorrect.** Accept expresses a representation preference, but it does not turn a 204 into a response with a body.

Official references

- [Webex API v1, Delete a Message](https://developer.webex.com/docs/api/v1/messages/delete-a-message)
- [Requests 2.32.3 Quickstart, JSON response content](https://requests.readthedocs.io/en/v2.32.3/user/quickstart/#json-response-content)
- [RFC 9110 §15.3.5, 204 No Content](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.5)

---

## Z059

**Answer: C** · Objectives 1.6

Source: [A057](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** The audience is checked, but an expired token can pass because expiry verification is disabled.
- **B. Incorrect.** Merely requiring `aud` establishes presence. Disabling audience verification allows a token intended for weekly reporting.
- **C. Correct.** PyJWT with signature verification enabled checks the configured audience and the expiry value. Requiring `exp` also rejects a token with no expiry claim. The fixture is unexpired but fails its audience check.
- **D. Incorrect.** The decoder’s expected audience must come from local policy. Reading it from the token makes the audience check meaningless.

Official references

- [PyJWT 2.10.1 API reference, decode](https://pyjwt.readthedocs.io/en/2.10.1/api.html#jwt.decode)
- [RFC 7519 §4.1.3–4.1.4, audience and expiration time](https://www.rfc-editor.org/rfc/rfc7519.html#section-4.1.3)

---

## Z062

**Answer: B** · Objectives 1.6

Source: [A060](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-b.md).

- **A. Incorrect.** Changing list page size affects how many summaries arrive. It does not convert summary records into full representations.
- **B. Correct.** The versioned API supports Get by ID on that path. The collector can construct the path from the validated ID on the configured origin and check that the detail yields the expected record.
- **C. Incorrect.** The bare resource segment expects the ERS ID. The separate documented lookup by name has a `/name/` segment.
- **D. Incorrect.** POST to this collection is a creation operation. The objective calls for a read of an existing record.

Official references

- [Cisco ISE 3.3 Patch 1 SDK, NetworkDevice list and get-by-ID](https://github.com/CiscoISE/ciscoisesdk/blob/main/ciscoisesdk/api/v3_3_patch_1/network_device.py)

---

## Z063

**Answer: C** · Objectives 1.6

Source: [A084](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Page size controls the visibility window within the accessible result set. It does not add membership.
- **B. Incorrect.** The human token changes the acting identity and grants the workflow that user’s permissions.
- **C. Correct.** Space membership grants the bot the necessary relationship to that space. Verifying the ID and membership keeps the posting target tied to the approved space.
- **D. Incorrect.** Knowing a room ID does not authorize an unjoined bot to post to a private group space.

Official references

- [Webex bot documentation, adding bots to spaces](https://developer.webex.com/docs/bots)
- [Webex API v1, List Rooms](https://developer.webex.com/docs/api/v1/rooms/list-rooms)

---

