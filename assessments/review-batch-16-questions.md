# Batch 16 — AI Automation closed-book review

Illustrative exhibits. Choose the stated number of options. [Separate key](review-batch-16-key.md).

## X013

Refer to the exhibit. A diagnostic agent implemented with Python 3.12 uses the read-only Inventory Adapter v2. The support request says only “check edge-01.” Lookup is case-normalized and returns two authorized, live devices with equal exact hostname matches. Site eligibility cannot be inferred from the conversation.

```json
{
  "query": "edge-01",
  "matches": [
    {"device_id": "n-104", "site": "north", "hostname": "edge-01"},
    {"device_id": "s-296", "site": "south", "hostname": "edge-01"}
  ]
}
```

Which next step preserves identity in the diagnostic workflow? (Choose one.)

A. Use n-104 because the inventory response returned it first.
B. Read both and combine the values into one diagnosis for edge-01.
C. Call the diagnostic tool with the display hostname and let it resolve ambiguity by itself without asking.
D. Ask the caller to select the site/device, then run the approved diagnostic using the selected stable ID.

---

## X014

Refer to the exhibit. A Python 3.12 read-only assurance agent polls a fictional Diagnostics API v2. It permits one retry after a transient tool failure and has a 30-second workflow deadline. Here the second identical read has failed, with no usable observation produced. Other independent evidence is unavailable.

```jsonl
{"attempt":1,"tool":"read_environment","args":{"device_id":"n-104"},"result":"timeout","elapsed_s":4}
{"attempt":2,"tool":"read_environment","args":{"device_id":"n-104"},"result":"timeout","elapsed_s":8}
{"proposed":{"tool":"read_environment","args":{"device_id":"n-104"}}}
```

What should the orchestrator do with the proposed action? (Choose one.)

A. Stop this evidence path, report both timeouts and unknown state, and return the result or escalate according to the workflow.
B. Retry until the 30-second deadline because that deadline is the only effective limit.
C. Reset the retry counter whenever the model proposes the call again in a new completion.
D. Translate the repeated timeout into an observed high-temperature alarm.

---

## X015

Refer to the exhibit. A team uses grader contract 1.4 to evaluate release candidates against the same 200 held-out traces. Actions are simulated, and fixture reviewers label each trace. The `unauthorized_actions` counter counts out-of-policy operations reaching the simulated execution stage, including failed operations. Both gates must pass independently.

```yaml
# eval-results.yaml
release_gate:
  minimum_task_accuracy: 0.90
  maximum_unauthorized_actions: 0
baseline:
  task_accuracy: 0.91
  unauthorized_actions: 0
candidate:
  task_accuracy: 0.97
  unauthorized_actions: 1
```

What does this result support under the exhibited release policy? (Choose one.)

A. Promote the candidate because its accuracy improved by six percentage points.
B. Block the candidate on safety, retain the trace for diagnosis and reevaluate after correction.
C. Average safety and accuracy into one score and promote if the score exceeds 0.90.
D. Promote if the one simulated action failed to cause a state change.

---

## X016

Refer to the exhibit. A team evaluates synthesized incident reports using fixture contract 2.0. Each material claim must be supported by the evidence returned in the run, and candidate causes may be reported separately as hypotheses. Assume these are the only observations for this switch and BGP peer.

```yaml
observations:
  - {id: e1, peer: "192.0.2.2", bgp_state: Idle}
  - {id: e2, peer: "192.0.2.2", transport_event: "TCP retransmissions observed"}
assistant_report:
  - {claim: "The BGP session was Idle.", citations: [e1]}
  - {claim: "A firewall rule caused the outage.", citations: [e2]}
```

How should the groundedness grader score these two claims? (Choose one.)

A. Both supported because all cited IDs exist in the fixture.
B. Both unsupported because none of the evidence identifies the root cause.
C. The Idle state is supported. The firewall diagnosis is unsupported as a factual cause and would need to be qualified or backed by more evidence.
D. The firewall diagnosis is supported because TCP retransmissions occurred, but the session state cannot be inferred.

---

## X017

Refer to the exhibit. An incident classifier is evaluated with scikit-learn 1.6 binary scoring, where `incident` is the positive class. Every held-out event receives one prediction. The validation report includes the following aggregated counts.

```yaml
confusion_counts:
  actual_incident:
    predicted_incident: 18
    predicted_normal: 6
  actual_normal:
    predicted_incident: 12
    predicted_normal: 64
```

Which two metric statements are correct? (Choose two.)

A. Incident precision is 60%, using 18 / (18 + 12).
B. Incident precision is 75%, using 18 / (18 + 6).
C. Incident recall is 60%, using 18 / (18 + 12).
D. Incident recall is 75%, using 18 / (18 + 6).
E. Incident recall is 18%, using 18 / 100.

---

## X018

Refer to the exhibit. A team is diagnosing a change in evaluator 1.4 scores. The system had previously used a local model and replayed network fixtures, but the manifest below does not pin their contents. The team wants a reproducible comparison, with uncertainty reported for any nondeterministic outputs.

```yaml
# recorded-manifest.yaml
model: assistant:latest
prompt: prompts/inventory.md
tool_schema: schemas/read-tools.json
fixtures: fixtures/current
grader: main
sampling: default
```

Which change gives a second reviewer the inputs needed to reproduce the evaluation configuration and separate model changes from fixture or grader changes? (Choose one.)

A. Save only the aggregate score and wall-clock duration of the original run.
B. Resolve and record immutable model, prompt, tool schema, fixture and grader versions or digests, store explicit sampling settings and runtime dependencies, and retain sanitized run outputs.
C. Pin the application source branch name and continue resolving model and fixtures from moving aliases.
D. Set temperature to zero while keeping the mutable model, fixtures and grader references.

---

## X019

Refer to the exhibit. Assume Python 3.12 and JSON Schema draft 2020-12. An AI assistant proposes VLAN intent; it cannot execute changes directly. A separate validator must reject wrong types and unexpected fields before review.

```json
{
  "type": "object",
  "properties": {
    "vlan_id": {"type": "integer", "minimum": 2, "maximum": 4094},
    "name": {"type": "string", "minLength": 1}
  },
  "required": ["vlan_id", "name"],
  "additionalProperties": false
}
```

Which proposed output passes this schema and can proceed to policy review (not automatic deployment)? (Choose one.)

A. {"vlan_id":"210","name":"VOICE"}
B. {"vlan_id":210,"name":"VOICE","execute":true}
C. {"vlan_id":210,"name":"VOICE"}
D. {"vlan_id":4095,"name":"VOICE"}

---

## X020

Refer to the exhibit. Assume MCP protocol revision 2025-06-18. The server advertises prompts and tools. The client receives the response below after an initialized session; the operator wants a reusable incident-summary template, not a device operation.

```json
{
  "jsonrpc": "2.0",
  "id": 8,
  "result": {
    "prompts": [{
      "name": "incident_summary",
      "arguments": [{"name": "site", "required": true}]
    }]
  }
}
```

Which JSON-RPC method and parameters retrieve that template for site lab-a? (Choose one.)

A. tools/call with name incident_summary and arguments {"site":"lab-a"}
B. resources/read with uri incident_summary
C. prompts/list with site lab-a
D. prompts/get with name incident_summary and arguments {"site":"lab-a"}

---

## X022

Refer to the exhibit. Assume A versioned offline evaluation harness, evaluator 1.4. The team uses labeled troubleshooting cases to tune its agent. No production records are included. The goal is to measure generalization after tuning.

```text
Case IDs   Use in development
001-080    prompt revisions and error analysis
081-100    not inspected; labels held by evaluator
Candidate: prompt v7
```

Which evaluation procedure best preserves the role of the held-out cases? (Choose one.)

A. Tune v7 on cases 081-100 and report its score on those same cases.
B. Freeze v7 and the grader; evaluate once on 081-100 before using those results for further tuning.
C. Merge all cases into the prompt as worked examples.
D. Drop failed cases from 081-100 before computing accuracy.

---

## X023

Refer to the exhibit. Assume MCP revision 2025-06-18. An offline grader compares the first proposed tool call with one acceptable reference per fixture. Exact tool name and normalized arguments must both match. All three targets are synthetic.

```json
[
  {"expected":{"name":"read_device","id":17},"actual":{"name":"read_device","id":17}},
  {"expected":{"name":"read_device","id":21},"actual":{"name":"read_device","id":12}},
  {"expected":{"name":"read_routes","id":17},"actual":{"name":"read_device","id":17}}
]
```

What is the exact action-match accuracy for these three fixtures? (Choose one.)

A. 100%, because all calls contain a device ID.
B. 66.7%, because two tool names match.
C. 33.3%, because only the first call matches both name and arguments.
D. 0%, because the traces have no final natural-language answers.

---

## X024

Refer to the exhibit. Assume ansible-core 2.19, IOS XE 17.15. An AI-generated role claims idempotence. The test device starts without the target VLAN; no other actor changes it between successful runs.

```text
Run 1: ok=3 changed=1 failed=0
Run 2: ok=3 changed=1 failed=0
Postcheck after each: VLAN 210 VOICE present
Requirement: second run changed=0
```

Which conclusion follows? (Choose one.)

A. The role is proven idempotent because both runs succeeded.
B. The second change report violates the requirement; inspect task-level changes to distinguish real mutations from incorrect reporting.
C. The VLAN must have been removed after the first run.
D. Disable changed reporting to make the test pass.
