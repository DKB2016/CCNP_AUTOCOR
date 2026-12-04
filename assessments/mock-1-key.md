# Mock 1 answer key

Award one point only when the essential reasoning is present; equivalent wording accepted. Record domain scores out of 30, 30, 20, 20 and revisit missed objectives.

1. **A001 (1.1)** It is preserved; merged adds or updates specified resources rather than replacing the entire resource set.
2. **A002 (1.1)** rendered; it transforms structured intent into platform commands.
3. **A003 (1.1)** Unspecified resources can be removed; incomplete intent becomes destructive.
4. **A004 (1.1)** Run the same play again and require no change, then independently read the address. A successful first run alone proves neither.
5. **A005 (1.1)** parsed; gathered instead retrieves resource state from a device.
6. **A006 (1.2)** A managed remote object and tracked attributes; it is not merely a copy of HCL.
7. **A007 (1.2)** Replacement and resulting disruption, including dependencies and provider schema; do not assume an in-place update.
8. **A008 (1.2)** To associate the existing object with the Terraform resource address and avoid unintended duplicate creation; matching configuration is still needed.
9. **A009 (1.2)** A backend supporting state locking, plus serialized approved changes. Locking does not prevent unrelated out-of-band device edits.
10. **A010 (1.2)** It records selected provider versions and checksums, improving repeatability; it does not lock every external system version.
11. **A011 (1.3)** GET; use the advertised model path and appropriate Accept header.
12. **A012 (1.3)** application/yang-data+json, as defined for RESTCONF.
13. **A013 (1.3)** Percent-encode the slash within the key value; do not treat it as a path separator.
14. **A014 (1.3)** PATCH can modify selected data while preserving unrelated siblings; PUT replaces the target resource representation.
15. **A015 (1.3)** Re-read, reconcile and seek approval for a new plan. Blind retry defeats concurrency protection.
16. **A016 (1.4)** Failed discovery is indistinguishable from zero devices, potentially causing destructive reconciliation. Fail closed.
17. **A017 (1.4)** Use ip_address and ip_network from ipaddress with membership testing; avoid string-prefix matching.
18. **A018 (1.4)** The earlier deny for matching traffic; ACL processing is first-match, not longest-prefix routing.
19. **A019 (1.4)** Different representations may identify the same interface. Use platform-aware normalization, not arbitrary string truncation.
20. **A020 (1.4)** Compare expected neighbors, state and routes against independent post-change observations; command success alone is insufficient.
21. **A021 (1.5)** Structured intent, reusable inventory and convergence reduce custom orchestration burden; verify platform support first.
22. **A022 (1.5)** When complex state, specialized validation or integration requirements exceed the workflow platform; weigh maintenance cost.
23. **A023 (1.5)** Versioned intent, reviewed plans, controlled deployment and independent evidence.
24. **A024 (1.6)** Connection pooling and persistent cookies/headers, useful for multi-step authentication; it does not refresh tokens automatically.
25. **A025 (1.6)** Reject or explicitly validate against an authorized origin before sending credentials, preventing token leakage.
26. **A026 (1.6)** Respect the delay within bounded retries and an overall deadline; avoid immediate retry storms.
27. **A027 (1.6)** Authentication succeeded but authorization for the resource may be absent; check roles/scopes rather than endlessly refreshing.
28. **A028 (1.6)** The server may have applied the request before the response was lost. Reconcile state or use documented idempotency support.
29. **A029 (1.6)** Class queries retrieve instances of a class; MO queries address an object by distinguished name, optionally including related data.
30. **A030 (1.6)** A login page or proxy error may return HTTP 200; validate content and schema before treating it as successful discovery.
31. **A091 (2.1.a)** Stages the combined changes without creating a merge commit; commit them explicitly. Feature ancestry is not recorded as a merge.
32. **A092 (2.1.a)** Inspect both intents, edit the conflicted file, remove markers, validate the result, stage it and complete the merge.
33. **A093 (2.1.a)** Restore the pre-merge state; preexisting uncommitted changes may complicate recovery. Start with a clean tree.
34. **A094 (2.1.b)** Cherry-pick the fix commit onto release, resolve conflicts and test dependencies; it creates a new commit.
35. **A095 (2.1.b)** Git resolves textual changes, not semantic dependencies. Include prerequisites or adapt the fix and test.
36. **A096 (2.1.c)** The removed commit's changes remain in the index; HEAD moves while index and working tree stay unchanged.
37. **A097 (2.1.c)** Index and tracked working-tree changes are reset to HEAD; uncommitted tracked edits can be lost.
38. **A098 (2.1.d)** The working-tree copy from the index, not necessarily HEAD; unstaged changes are discarded.
39. **A099 (2.1.d)** A named branch keeps the new commits reachable when switching away.
40. **A100 (2.1.e)** Revert records an inverse change in a new commit without rewriting shared history.
41. **A101 (2.2)** Job image, interpreter, installation logs and declared dependencies; local packages are not automatically available in CI.
42. **A102 (2.2)** Compare installed collection versions and module schema against the known-good lock and release notes.
43. **A103 (2.2)** Failure status was masked; propagate the test exit code and avoid shell constructs that suppress failure.
44. **A104 (2.2)** No. Check eligible runners, tags, protected-ref rules and capacity; execution may not have started.
45. **A105 (2.3.a)** A reproducible, versioned artifact such as rendered intent and its digest, with no embedded secrets.
46. **A106 (2.3.b)** No if it violates declared invariants; stop, reconcile and regenerate the approved artifact.
47. **A107 (2.3.c)** Re-rendering from mutable inputs introduces an unreviewed change; verify artifact identity before deployment.
48. **A108 (2.3.d)** Post-validation comparing operational invariants with baseline; report failure and invoke approved recovery.
49. **A109 (2.4)** Node started is not necessarily OS or management readiness; poll readiness and reachability with a deadline.
50. **A110 (2.4)** Topology alone does not guarantee reproducible platform capabilities or behavior.
51. **A111 (2.4)** Use isolated virtual links and controlled management connectivity; avoid unintended external connectors.
52. **A112 (2.5)** The service DNS name and container port, rather than localhost or an ephemeral container IP.
53. **A113 (2.5)** Named volumes normally remain; containers and project networks are removed. External resources have separate lifecycle.
54. **A114 (2.5)** No. Use healthchecks and a supported service_healthy condition or bounded client readiness checks.
55. **A115 (2.6)** Filter by approved status and scope, validate stable IDs and fail closed on missing required attributes.
56. **A116 (2.6)** Not by default. Separate intended and observed state; review drift under an explicit ownership policy.
57. **A117 (2.6)** Incomplete inventory may be mistaken for authoritative absence; follow pagination and require completeness.
58. **A118 (2.7)** No. uint16 is encoded as a JSON number; validate against the schema.
59. **A119 (2.7)** Use an array of objects each containing its unique name key and other valid children.
60. **A120 (2.7)** Not necessarily. YAML syntax validation is distinct from schema validation; reject unknown leaves using the target model.
61. **A181 (3.1)** 100 Mb/s: delta times eight divided by elapsed seconds.
62. **A182 (3.1)** No; detect discontinuity and establish a new baseline.
63. **A183 (3.1)** For supported state transitions where periodic repetition is wasteful; counters generally need sampling.
64. **A184 (3.1)** Supported models, encodings and protocol version; not support for every individual path.
65. **A185 (3.1)** Initial synchronization completed; it does not mean all values are permanently current.
66. **A186 (3.1)** Use source timestamps per series, reject stale samples and handle resets.
67. **A187 (3.1)** Mutable or unbounded labels increase cardinality and fragment time series.
68. **A188 (3.1)** No; distinguish missing or stale data from measured zero.
69. **A189 (3.1)** Collector initiates dial-in; device initiates dial-out, subject to platform support.
70. **A190 (3.1)** Queue depth, dropped updates and ingestion lag; bound buffers and tune subscriptions.
71. **A191 (3.2)** 3 is error; 6 is informational. Lower numerical severity is more urgent.
72. **A192 (3.2)** A locally defined message category, not severity.
73. **A193 (3.2)** Stable fields permit reliable filtering, correlation and machine parsing.
74. **A194 (3.2)** Deduplicate using a stable event ID with durable storage and atomic processing.
75. **A195 (3.2)** Early acknowledgement can lose events if the receiver crashes before persisting them.
76. **A196 (3.2)** Loss, reordering and lack of delivery acknowledgement; select reliable transport when required.
77. **A197 (3.2)** Clock synchronization, timezone and source versus ingestion timestamps.
78. **A198 (3.2)** Pipeline run, target, change artifact, API calls and verification events.
79. **A199 (3.2)** Redact sensitive headers before logging and rotate any exposed credential.
80. **A200 (3.2)** Re-serialization can change bytes and invalidate the signature; use the documented signing scheme.
81. **A241 (4.1)** Check installed ansible-doc and versioned documentation, then syntax and behavior tests.
82. **A242 (4.1)** Platform, software version, intended state, supported APIs, constraints and sanitized examples.
83. **A243 (4.1)** A schema enables deterministic validation and separates proposals from execution.
84. **A244 (4.1)** Run twice against controlled state and assert the second run converges without changes.
85. **A245 (4.1)** Derive independent expected behavior from requirements and add human-reviewed negative cases.
86. **A246 (4.1)** Target-version API documentation and controlled compatibility tests.
87. **A247 (4.1)** Reduce irrelevant context, cost and exposure of secrets while preserving necessary interfaces.
88. **A248 (4.1)** Supplying relevant external evidence at inference time; retrieved content still needs verification.
89. **A249 (4.1)** Evidence-backed hypotheses, missing data and specific diagnostic checks.
90. **A250 (4.1)** Recovery depends on prior state and platform behavior; review feasibility before approval.
91. **A251 (4.1)** Assess correctness, maintainability, repeatability and tests; use deterministic rendering for stable known transformations.
92. **A252 (4.1)** Nothing; it may reduce variation but cannot establish factual accuracy.
93. **A253 (4.2)** Indirect prompt injection; treat device output as untrusted data.
94. **A254 (4.2)** Model instructions are not a reliable security boundary; deterministic policy must check every action.
95. **A255 (4.2)** Expose only necessary tools, scope credentials and require explicit approval for writes.
96. **A256 (4.2)** Avoid transmitting or reproducing it, restrict access and follow secret rotation procedures.
97. **A257 (4.2)** Sending protected information to an unauthorized destination; enforce destination and data policies.
98. **A258 (4.2)** No; approval must bind exact targets and operation, with new approval for expansion.
99. **A259 (4.2)** It may expose topology, identities or secrets; follow classification and data-handling rules.
100. **A260 (4.2)** No; local hosting changes data exposure but untrusted instructions and unsafe tool use remain risks.
