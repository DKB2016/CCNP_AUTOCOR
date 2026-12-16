# Domain 2 interactive coverage and acceptance

Cisco official [AUTOCOR v2 blueprint](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf), both pages inspected 2026-12-16; Domain 2 weight 30%. Seven parent objectives, 14 leaf objectives (five Git operations, four pipeline stages, five other objectives). The approved Domain 1 UI is reused. The existing 90 drills preserve source IDs, questions, options and explanations; new missions are supplemental, not added to the 300-bank count.

| Objective | Missions | Existing drills | Mission coverage |
|---|---:|---:|---|
| 2.1.a | 4 | 6 | Merge without rewriting; Squash the noisy branch; Conflict surgeon; Abort safely |
| 2.1.b | 3 | 5 | Backport one fix; Semantic dependency trap; Cherry-pick conflict |
| 2.1.c | 3 | 5 | Soft reset; Mixed reset; Unstage one file |
| 2.1.d | 2 | 4 | Restore a tagged file; Rescue detached HEAD |
| 2.1.e | 2 | 3 | Undo shared change; Revert a merge |
| 2.2 | 4 | 13 | Dependency missing; Version mismatch; Failed assertion; Runner versus script |
| 2.3.a | 2 | 2 | Build reproducible artifact; Pinned build environment |
| 2.3.b | 2 | 4 | Preflight gate; DAG bypass |
| 2.3.c | 2 | 3 | Deploy only approved artifact; Manual production gate |
| 2.3.d | 2 | 3 | Postchange evidence; Failure evidence retention |
| 2.4 | 5 | 9 | Topology designer; Bootstrap before test; Lab isolation; Failed readiness diagnosis; Repeatable baseline |
| 2.5 | 5 | 12 | Service DNS; Network segmentation; Persistent storage; Startup readiness; Legacy links and aliases |
| 2.6 | 5 | 8 | Authoritative inventory; Retrieve every page; Desired versus observed; Prevent stale intent; Webhook reconciliation |
| 2.7 | 7 | 13 | Container and list shape; Scalar encoding; Empty leaf; YANG constraints; YAML versus schema; Cross-field intent; Namespace boundary |

## Verification

- 48 missions, 90 unique existing drills, 7 state simulators. Every blueprint leaf has at least one mission; explicit Git merge/squash/conflict, missing dependency/version/test failure, four pipeline stages, CML, Compose services/networks/volumes/links, source-of-truth and YANG YAML/JSON coverage.
- 729 grading and substitution checks, 14 state assertions, 75 enumerated model combinations and 24 DOM-double application checks passed before commit. No real browser or vendor runtime used.
- Reference check: official Cisco PDF, GitLab YAML/needs/artifacts, Docker networking/startup/services, NetBox REST/filtering, RFC7951 and Cisco CML lifecycle docs consulted. Git commands use documented Git 2.43 semantics. References are attached to missions; not every existing drill reference independently audited.
- Construction missions are guided candidate assembly, not free-form execution. CML and pipeline outcomes are deliberately simplified fixtures. Real GitLab/CML/Docker/NetBox and YANG tooling checks, independent acceptance, and user review remain open. A suggested readiness target is 90% first-attempt fresh practice and ability to reproduce solutions unaided; no exam pass guarantee.

## Next domain

Wait for user review of Domain 2 before starting Domain 3.
