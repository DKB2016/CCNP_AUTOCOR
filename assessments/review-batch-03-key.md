# Review batch 03 — explained key

Author inspection only; no independent or live acceptance.

## Z025

**Answer: B** · Objectives 1.2

- **A. Incorrect.** Creation ordering does not eliminate destruction and creation caused by changed instance addresses.
- **B. Correct.** The moved block maps the old state address to the new configuration address before planning. With unchanged input, expect a move annotation and zero additions, changes or destructions. The second switch retains its address.
- **C. Incorrect.** The direction is reversed: the existing object is at access-a, not access-east.
- **D. Incorrect.** Ignoring an input attribute does not preserve an instance whose for_each key has disappeared.

Official references

- [Terraform module refactoring](https://developer.hashicorp.com/terraform/language/modules/develop/refactoring)
- [Terraform for_each](https://developer.hashicorp.com/terraform/language/meta-arguments/for_each)

Author reasoning using the built-in resource; illustrative plan, not captured execution. Provider-specific behavior is outside the exhibit.

---

## Z026

**Answer: C** · Objectives 1.3

Source: [A073](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** The URI orders the key values by the YANG `key` statement. Putting the port second also puts a nonnumeric string in the `uint16` slot.
- **B. Incorrect.** The literal slash splits the request into path segments inside what should be one list instance identifier.
- **C. Correct.** The port occupies the first slot and its slash is encoded inside the value. The literal comma is the structural key separator, followed by the unit.
- **D. Incorrect.** Encoding the separator hides the boundary between the two key values. Encode each key value separately.

Official references

- [RFC 8040 §3.5.3, encoding data resource identifiers](https://www.rfc-editor.org/rfc/rfc8040.html#section-3.5.3)

---

## Z027

**Answer: A** · Objectives 1.3

Source: [A072](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** POST on the parent creates a child. A collision with an existing data resource yields 409 and `data-exists`; the client can retrieve that entry and decide whether a separate update is needed.
- **B. Incorrect.** Creation via POST does not merge into an existing child. A scoped update uses a separate request.
- **C. Incorrect.** The list key `name` identifies a single instance. A duplicate entry cannot be created under the same parent.
- **D. Incorrect.** There is no conditional request header in this exchange. The existing key triggers a creation conflict.

Official references

- [RFC 8040 §4.4.1, create data resources](https://www.rfc-editor.org/rfc/rfc8040.html#section-4.4.1)
- [RFC 8343 §5, interface data model](https://www.rfc-editor.org/rfc/rfc8343.html#section-5)

---

## Z028

**Answer: D** · Objectives 1.1

Source: [A063](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** Disabling comparison allows the task to send commands even when the same configuration already exists.
- **B. Incorrect.** Block replacement controls what gets sent when a difference is detected. The abbreviated candidate still differs from canonical device text.
- **C. Incorrect.** This overrides reporting. It leaves the comparison and possible command transmission intact.
- **D. Correct.** Matching the canonical running-config text in the correct parent gives the module an existing line to match on the second run.

Official references

- [Cisco IOS collection, ios_config notes and match/replace parameters](https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_config_module.html)
- [Cisco IOS collection v11.4.1 ios_config source and option documentation](https://github.com/ansible-collections/cisco.ios/blob/v11.4.1/plugins/modules/ios_config.py)

---

## Z029

**Answer: B** · Objectives 1.2

Source: [A066](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Incorrect.** There is no saved plan to apply from the command shown. The refresh-disabled result supplies no comparison against the live description.
- **B. Correct.** Normal planning refreshes managed objects before calculating changes. Given the stated provider behavior and current CLI evidence, the plan should identify the differing description.
- **C. Incorrect.** The flag changes how Terraform reports the plan result via its exit code. The plan would still use stale state.
- **D. Incorrect.** `terraform show` displays recorded state or plan data. It does not perform a live provider read.

Official references

- [HashiCorp Terraform plan, planning options](https://developer.hashicorp.com/terraform/cli/commands/plan#planning-options)

---

## Z030

**Answer: A** · Objectives 1.2

Source: [A070](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/network-automation-c.md).

- **A. Correct.** The edge requires Terraform to complete the prerequisite module's actions before operating on the dependent module. A module-wide dependency fits the stated scenario because there is no narrower data dependency shown.
- **B. Incorrect.** Terraform evaluates dependencies from the graph. File and declaration order do not guarantee operation order.
- **C. Incorrect.** This edge would make creation of the prerequisite wait on the profile, reversing the required sequence.
- **D. Incorrect.** A common local supplies the same name to both modules. It gives both modules a common input without an edge between them.

Official references

- [HashiCorp Terraform depends_on reference](https://developer.hashicorp.com/terraform/language/meta-arguments/depends_on)

---

