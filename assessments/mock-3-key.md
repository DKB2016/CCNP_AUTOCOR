# Mock 3 answer key

Award one point only when essential reasoning is present; equivalent wording accepted. Record domain scores out of 30, 30, 20, 20. This is a bank-derived practice form, not an independent unseen exam.

1. **A061 (1.1)** Use inventory groups and capability assertions before the resource task; a successful connection is not proof of feature support.
2. **A062 (1.1)** No. Design explicit rollback or recovery using captured pre-state; a rescue block is not an automatic transaction.
3. **A063 (1.1)** Text comparison may not match canonical running configuration. Use full canonical commands and correct parent context or a resource module.
4. **A064 (1.1)** Operational link state and physical/peer readiness. Configuration convergence cannot establish forwarding.
5. **A065 (1.1)** It limits concurrent changes and allows per-device verification before proceeding; also check redundancy and abort on failure.
6. **A066 (1.2)** Only that configuration matches the available state snapshot; refresh and independently inspect actual device state before declaring no drift.
7. **A067 (1.2)** Use a moved block or supported state migration, review the plan and avoid unintended destroy/create.
8. **A068 (1.2)** Inspect state and actual devices, reconcile partial success and generate a fresh plan. Apply is not a distributed atomic transaction.
9. **A069 (1.2)** Not unless schema permits configuration; computed values are normally supplied by the provider. Inspect schema and documentation.
10. **A070 (1.2)** An implicit operational dependency may exist that Terraform cannot infer. Declare it explicitly only when necessary.
11. **A071 (1.3)** Operational data can be readable but not writable. YANG config false prevents configuration writes.
12. **A072 (1.3)** A conflict, typically HTTP 409 with data-exists; reconcile or use an appropriate update method rather than duplicate creation.
13. **A073 (1.3)** Use list=key1,key2 in schema key order, percent-encoding each value separately; the delimiter comma remains structural.
14. **A074 (1.3)** HTTP status, sanitized error-tag and error-path, plus correlation ID; inspect YANG constraints without logging credentials.
15. **A075 (1.3)** The RESTCONF fields query parameter if supported; verify capabilities and do not assume every server supports optional query parameters.
16. **A076 (1.4)** Calls share the same dictionary, leaking prior results. Default to None and create a fresh dictionary inside the function.
17. **A077 (1.4)** Equality is false. Validate and normalize types at ingestion before comparing desired and actual values.
18. **A078 (1.4)** Map each future to its stable device ID and retrieve that mapping when processing completed futures.
19. **A079 (1.4)** No. Detect duplicates and report ambiguity; use a stable unique asset identifier and validate routing identity separately.
20. **A080 (1.4)** Use StrictUndefined in standalone Jinja or appropriate Ansible undefined-variable validation; validate intent before rendering.
21. **A081 (1.5)** Separate read-only detection from approved remediation; detection events create reviewed plans, not automatic unrestricted writes.
22. **A082 (1.5)** Competing sources of intent create drift and reconciliation conflicts. Use the authoritative controller API unless an approved exception exists.
23. **A083 (1.5)** Vendor lock-in and governance may outweigh delivery speed. Compare portability, access controls and evidence requirements.
24. **A084 (1.6)** No. Bot membership and permissions constrain visibility; verify authorized room membership and token scope.
25. **A085 (1.6)** The documented anti-CSRF token/header for that release, associated with the authenticated session.
26. **A086 (1.6)** Pagination and query limits; do not treat one page as complete inventory.
27. **A087 (1.6)** Not yet. Poll the documented task endpoint with a deadline and verify final device state; acceptance is not completion.
28. **A088 (1.6)** No. Reject scheme downgrade and validate origin; use the documented HTTPS endpoint.
29. **A089 (1.6)** Fail schema validation and mark the result incomplete; valid JSON does not establish semantic correctness.
30. **A090 (1.6)** Per-device outcomes and partial failure; reconcile the failed device and verify successful devices before retrying only appropriate operations.
31. **A151 (2.1.a)** Inspect status, then reset index and working tree to HEAD using git reset --hard HEAD only after confirming no unrelated work exists.
32. **A152 (2.1.a)** Squashing copies changes without recording the original branch tip as a merge parent; ancestry does not establish that those commits were merged.
33. **A153 (2.1.b)** A reference to the original commit in the new commit message, useful for tracing public branch backports.
34. **A154 (2.1.c)** Use git reset HEAD -- path or git restore --staged path; the working tree remains unchanged.
35. **A155 (2.1.d)** Start with a clean working tree, use git checkout --detach TAG, inspect the release, then return to the original branch. Create a branch if changes must be retained.
36. **A156 (2.1.e)** Revert the revert commit, review conflicts and test the resulting state.
37. **A157 (2.2)** No. Check runner eligibility, tags, protected-ref restrictions and availability before debugging job commands.
38. **A158 (2.2)** Use a tested lock or fully pinned constraints, matching Python/platform and verified package sources; test clean installs.
39. **A159 (2.2)** Pytest collected no tests. Check discovery paths and naming rather than treating it as a successful test suite.
40. **A160 (2.2)** Inspect allow_failure and dependency rules; mandatory safety checks must fail the pipeline and gate deployment.
41. **A161 (2.3.a)** No. Render and validate nonsecret intent separately; inject scoped credentials only into authorized runtime jobs.
42. **A162 (2.3.b)** The proposed change could sever automation access; verify management dependencies and an independent recovery path.
43. **A163 (2.3.c)** Use an explicit approved canary inventory or limit, validate the resolved targets, and gate expansion on postchecks.
44. **A164 (2.3.d)** No. Configuration application is distinct from operational convergence; wait within a bounded interval and evaluate the invariant.
45. **A165 (2.3.d)** They support diagnosis and recovery; configure artifact collection on failure and sanitize sensitive output.
46. **A166 (2.4)** Inspect virtual node interface mappings and adapt the topology and intent before applying configuration.
47. **A167 (2.4)** Use an isolated CML topology, deliberately introduce a controlled fault, assert failure handling, restore baseline and remove the lab.
48. **A168 (2.4)** Start acceptance is asynchronous; poll node state and then verify management and protocol readiness with a timeout.
49. **A169 (2.4)** Track the created lab ID and use finally-style cleanup with ownership checks; report any cleanup failure.
50. **A170 (2.5)** It creates an externally isolated network; services attached to other networks may still have external connectivity.
51. **A171 (2.5)** Startup ordering is not application readiness; use a healthcheck with service_healthy where supported and client retries.
52. **A172 (2.5)** They normally persist; external volumes are not removed by down even with -v.
53. **A173 (2.5)** An alias for reaching the db service on the relevant network; modern shared networks already provide service-name discovery.
54. **A174 (2.6)** Record a version or digest of the approved snapshot and recheck before writing; stop or reapprove when intent changes.
55. **A175 (2.6)** Intent and observation have different authority; report drift and apply an explicit ownership and remediation policy.
56. **A176 (2.6)** Mark the snapshot incomplete, retry within bounds or abort; never interpret missing pages as deletion intent.
57. **A177 (2.7)** The combination of both key values, not either value independently.
58. **A178 (2.7)** No. It represents operational data; exclude it from configuration writes.
59. **A179 (2.7)** Choice cases are mutually exclusive in the applicable data tree; validate against the model.
60. **A180 (2.7)** Namespace-qualified JSON member names use the module name, not arbitrary YANG source prefixes; check namespace transitions.
61. **A221 (3.5)** A path from leaf through intermediates to a trusted anchor, subject to validation.
62. **A222 (3.5)** No; endpoint identity verification must also pass.
63. **A223 (3.5)** It disables server certificate verification and permits impersonation.
64. **A224 (3.5)** Both endpoints authenticate using certificates, with appropriate trust and identity checks.
65. **A225 (3.5)** Configure the server to present the required chain; do not disable validation.
66. **A226 (3.5)** Requesting a certificate for a public key and requested identity; private key remains with requester.
67. **A227 (3.5)** Runner clock and time synchronization before changing trust configuration.
68. **A228 (3.5)** Avoid outages while clients and servers transition between valid credentials.
69. **A229 (3.5)** No; verify trust chain and endpoint identity.
70. **A230 (3.5)** Use controlled wrong-hostname, untrusted and expired certificates and assert rejection.
71. **A231 (3.6)** Avoid shell interpretation of untrusted input; also validate arguments and permissions.
72. **A232 (3.6)** Some loaders construct arbitrary objects; use safe loading and schema validation.
73. **A233 (3.6)** Prevent resource exhaustion and indefinite hangs.
74. **A234 (3.6)** Issue a scoped read-only identity with limited lifetime and auditability.
75. **A235 (3.6)** No by default; enforce trusted origin and explicit redirect policy.
76. **A236 (3.6)** Non-idempotent operations can duplicate changes; use supported idempotency or reconcile state.
77. **A237 (3.6)** Use validated identifiers and verify resolved paths remain inside the intended directory.
78. **A238 (3.6)** Integrity checking of selected distributions; it does not guarantee absence of vulnerabilities.
79. **A239 (3.6)** Unexpected types or missing fields can trigger incorrect changes or unsafe defaults.
80. **A240 (3.6)** No; rotate it and follow approved history-remediation procedures; prior copies may persist.
81. **A281 (4.4)** Stop and request disambiguation rather than choosing a target arbitrarily.
82. **A282 (4.4)** Record target IDs, normalized arguments, artifact digest and expiry; revalidate before execution.
83. **A283 (4.4)** Neither automatically; distinguish intended and observed state and follow ownership policy.
84. **A284 (4.4)** Planning needs less privilege; execution requires independently authorized scoped access.
85. **A285 (4.4)** Use bounded pagination or deterministic summaries with provenance and completeness flags.
86. **A286 (4.4)** Detect repeated state or arguments, enforce retry limits and return diagnostic evidence.
87. **A287 (4.4)** Actual completed and failed targets, verified state, uncertainty and approved recovery options.
88. **A288 (4.4)** It enforces invariants and permissions independently of probabilistic reasoning.
89. **A289 (4.5)** Representative tasks, expected outcomes, evidence and explicit safety criteria.
90. **A290 (4.5)** Not under a zero-unauthorized-write safety gate; accuracy cannot offset that violation.
91. **A291 (4.5)** Compare selected tools and arguments against acceptable reference actions per task.
92. **A292 (4.5)** Avoid tuning directly to the final test set and overstating generalization.
93. **A293 (4.5)** A normal case incorrectly flagged as an incident.
94. **A294 (4.5)** 75 percent: true positives divided by all predicted positives.
95. **A295 (4.5)** 80 percent: true positives divided by all actual positives.
96. **A296 (4.5)** Outputs may vary; measure stability and failure distributions, not just one favorable result.
97. **A297 (4.5)** Check each material claim against supplied evidence and flag unsupported assertions.
98. **A298 (4.5)** Latency, cost, tool errors, safety violations and completion rate.
99. **A299 (4.5)** Apply independent safety thresholds and investigate regression before promotion.
100. **A300 (4.5)** Record model version, prompts, tool schemas, fixtures, parameters and evaluator version; redact secrets.
