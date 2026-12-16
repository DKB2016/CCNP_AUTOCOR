# Domain 1 interactive coverage and acceptance

Blueprint: [Cisco 350-901 AUTOCOR v2]( https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf ). Cross-checked against official exam description and page 1 on 2026-12-16. Network Automation is 30%. The blueprint is a guide, not a guarantee of item coverage or passing.

| Objective | Construction missions | Existing interactive drills | Topics |
|---|---:|---:|---|
| 1.1 | 8 | 18 | VLANs, OSPF, Assets, Interfaces, ACLs, Execution, Variables, Validation |
| 1.2 | 8 | 16 | VLANs, OSPF, Assets, Interfaces, ACLs, State, Lifecycle, Drift |
| 1.3 | 8 | 11 | VLANs, OSPF, Assets, Interfaces, ACLs, CRUD, YANG, Errors |
| 1.4 | 8 | 18 | VLANs, OSPF, Assets, Interfaces, ACLs, Concurrency, Mutation, Safety |
| 1.5 | 4 | 6 | Architecture |
| 1.6 | 14 | 21 | Pagination, Rate limit, Authentication, Error handling, Async jobs, ACI, Meraki, Catalyst Center, SD-WAN, ISE, Webex, HTTP, Transport |

## Mission inventory

- D1-001 · 1.1 · VLANs: VLAN surgical change
- D1-002 · 1.1 · OSPF: OSPF process repair
- D1-003 · 1.1 · Assets: Inventory sweep
- D1-004 · 1.1 · Interfaces: Description without collateral damage
- D1-005 · 1.1 · ACLs: ACL definition versus attachment
- D1-006 · 1.1 · Execution: Offline preview
- D1-007 · 1.1 · Variables: Precedence machine
- D1-008 · 1.1 · Validation: Stop a failed rollout
- D1-009 · 1.2 · VLANs: Terraform VLAN intent
- D1-010 · 1.2 · OSPF: OSPF resource construction
- D1-011 · 1.2 · Assets: Read-only Terraform inventory
- D1-012 · 1.2 · Interfaces: Interface change review
- D1-013 · 1.2 · ACLs: Dependency-aware ACL attachment
- D1-014 · 1.2 · State: Import and converge
- D1-015 · 1.2 · Lifecycle: Plan and apply safely
- D1-016 · 1.2 · Drift: Replacement trap
- D1-017 · 1.3 · VLANs: RESTCONF create
- D1-018 · 1.3 · OSPF: Scoped OSPF update
- D1-019 · 1.3 · Assets: Read operational inventory
- D1-020 · 1.3 · Interfaces: URI encoding
- D1-021 · 1.3 · ACLs: Composite keys
- D1-022 · 1.3 · CRUD: Replace or merge
- D1-023 · 1.3 · YANG: Configuration typing
- D1-024 · 1.3 · Errors: Conflict recovery
- D1-025 · 1.4 · VLANs: Build an idempotent diff
- D1-026 · 1.4 · OSPF: Peer readiness gate
- D1-027 · 1.4 · Assets: Normalize asset identity
- D1-028 · 1.4 · Interfaces: IP address validation
- D1-029 · 1.4 · ACLs: First-match policy
- D1-030 · 1.4 · Concurrency: Keep device attribution
- D1-031 · 1.4 · Mutation: Independent per-device templates
- D1-032 · 1.4 · Safety: Validate command input
- D1-033 · 1.5 · Architecture: Choose declarative IaC
- D1-034 · 1.5 · Architecture: Low-code decision
- D1-035 · 1.5 · Architecture: Custom integration
- D1-036 · 1.5 · Architecture: Hybrid ownership
- D1-037 · 1.6 · Pagination: Opaque next links
- D1-038 · 1.6 · Rate limit: 429 backpressure
- D1-039 · 1.6 · Authentication: Persistent session
- D1-040 · 1.6 · Authentication: Refresh exactly once
- D1-041 · 1.6 · Error handling: Timeout after POST
- D1-042 · 1.6 · Async jobs: 202 is not success
- D1-043 · 1.6 · ACI: APIC cookie flow
- D1-044 · 1.6 · Meraki: Meraki pagination
- D1-045 · 1.6 · Catalyst Center: Controller token workflow
- D1-046 · 1.6 · SD-WAN: Session and CSRF
- D1-047 · 1.6 · ISE: ERS API read
- D1-048 · 1.6 · Webex: Messaging API workflow
- D1-049 · 1.6 · HTTP: Decode correct response
- D1-050 · 1.6 · Transport: TLS trust and timeouts

## Evidence and limits

- 50 new guided construction missions; 90 existing Z-series question exhibits with preserved answer sets and explanations. Not added to the 300-question original bank count.
- 749 automated JavaScript grading, substitution and answer-set checks executed during generation; all passed. Unique drill IDs, six primary objectives and five configuration categories for each of 1.1–1.4 checked.
- Provider-specific and YANG exercises explicitly use supplied schemas/fixtures where exact platform implementations differ. Real syntax, provider schema, Ansible convergence, live API and browser acceptance have not been executed. Official references are supplied per mission; selected platform auth contracts were cross-checked against vendor documentation, not every source-bank rationale independently re-reviewed.
- Suggested readiness: complete every mission without hints on retry, ≥90% first-attempt accuracy on fresh independent practice, explain why alternatives fail, and construct equivalent solutions outside the guided UI. This is a study recommendation, not an official Cisco threshold or exam pass guarantee.
- User acceptance pending; do not begin Domain 2 until review.

## Interactive behavior verification (second pass)

- Exact committed application script executed using a minimal DOM double: 10 checks passed for initial render, incomplete-input guard, correct/incorrect mission feedback, progress persistence, missed-item filtering, quiz navigation and grading, objective filtering, reset. Not a real browser.
- Added six separate state simulators, one per objective: VLAN resource effects, Terraform state/plan, conditional RESTCONF edits, first-match ACL evaluation, architecture trade-offs, REST API authentication/rate-limit/pagination recovery.
- 19 expected-outcome assertions passed; 53 possible input combinations enumerated and checked for well-formed results. These models are not additional scored items and do not execute vendor software.
- Manual real-browser acceptance, independent technical review and live device/provider verification remain open. Do not interpret coverage as proof of exam readiness.
