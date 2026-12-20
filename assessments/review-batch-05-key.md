# Review batch 05 — explained key

## Z041

**Answer: B** · Objectives 1.1

Source: [A003](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Execution mode does not narrow resource ownership.
- **B. Correct.** Merged updates supplied VLAN attributes without removing omitted VLANs.
- **C. Incorrect.** Rendering is offline and does not change the switch.
- **D. Incorrect.** Reporting does not prevent configuration commands.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Exhibit is illustrative; runtime validation pending.

---

## Z042

**Answer: D** · Objectives 1.2

Source: [A009](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The lock owner is active; removing its lock is unsafe.
- **B. Incorrect.** Disabling locking allows competing state operations.
- **C. Incorrect.** Separate state does not prevent two writers managing one object.
- **D. Correct.** Waiting preserves serialization; a new plan accounts for the first change.

Official references: https://developer.hashicorp.com/terraform/language/state/locking

Exhibit is illustrative; runtime validation pending.

---

## Z043

**Answer: C** · Objectives 1.2

Source: [A010](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** Normal init honors the compatible recorded selection.
- **B. Incorrect.** The dependency lock does not pin the CLI executable.
- **C. Correct.** The locked provider selection and checksum verification apply under the stated conditions.
- **D. Incorrect.** Provider dependency metadata is not remote resource state.

Official references: https://developer.hashicorp.com/terraform/language/files/dependency-lock

Exhibit is illustrative; runtime validation pending.

---

## Z044

**Answer: A** · Objectives 1.3

Source: [A012](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Accept specifies acceptable response media types.
- **B. Incorrect.** Content-Type describes the request representation; it does not fix the incompatible Accept.
- **C. Incorrect.** Accept-Encoding negotiates content coding rather than media type.
- **D. Incorrect.** PUT changes method semantics and does not correct response negotiation.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-3.4.1

Exhibit is illustrative; runtime validation pending.

---

## Z045

**Answer: B, E** · Objectives 1.3

Source: [A014](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** PUT on the entry replaces its representation, risking omitted attributes or rejection.
- **B. Correct.** Plain PATCH merges the supplied entry attributes.
- **C. Incorrect.** Deletion removes existing configuration and is not a scoped leaf update.
- **D. Incorrect.** GET retrieves data and is not an edit method.
- **E. Correct.** PUT on the leaf replaces only that leaf.

Official references: https://www.rfc-editor.org/rfc/rfc8040.html#section-4.5 ; https://www.rfc-editor.org/rfc/rfc8040.html#section-4.6

Exhibit is illustrative; runtime validation pending.

---

## Z046

**Answer: D** · Objectives 1.4

Source: [A018](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Incorrect.** The explicit host permit still wins incorrectly before the default is reached.
- **B. Incorrect.** An ACL does not aggregate matches with permit precedence.
- **C. Incorrect.** Descending sequence evaluates rule 20 before rule 10.
- **D. Correct.** Ascending sequence evaluates rule 10 first and returns deny.

Official references: https://docs.python.org/3.12/library/ipaddress.html ; https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Exhibit is illustrative; runtime validation pending.

---

## Z047

**Answer: A, C** · Objectives 1.6

Source: [A024](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-a.md).

- **A. Correct.** Connection pooling can reuse an available connection; reuse is not guaranteed.
- **B. Incorrect.** No refresh logic exists in this exhibit.
- **C. Correct.** Session headers are inherited by requests unless overridden.
- **D. Incorrect.** The server can still return error statuses.
- **E. Incorrect.** Requests verifies certificates by default.

Official references: https://requests.readthedocs.io/en/latest/user/advanced/#session-objects

Exhibit is illustrative; runtime validation pending.

---

