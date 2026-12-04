# Mock 2 answer key

Award one point only when the essential reasoning is present; equivalent wording accepted. Record domain scores out of 30, 30, 20, 20 and revisit missed objectives.

1. **A031 (1.1)** gathered; it retrieves structured resource configuration, unlike merged which can modify it.
2. **A032 (1.1)** Its scope may include other resources; use a narrowly scoped deletion supported by the module and review rendered commands.
3. **A033 (1.1)** An incorrect desired state can converge too; compare independent operational and configuration invariants.
4. **A034 (1.1)** Use reviewed platform-specific configuration with explicit pre/post checks and document the loss of structured resource semantics.
5. **A035 (1.1)** Previously captured native configuration text; it converts it into structured data without connecting to a device.
6. **A036 (1.2)** Import using the provider's documented ID and reconcile configuration with state before applying.
7. **A037 (1.2)** It may contain sensitive values and encodes a specific proposed change; restrict access and apply only the reviewed plan.
8. **A038 (1.2)** Lockfile diff, migration notes, refreshed state and plan actions; version changes can alter behavior.
9. **A039 (1.2)** Stable resource addresses when inventory ordering changes, reducing unintended replacement.
10. **A040 (1.2)** It suppresses certain displays, not stored values; secure the backend separately.
11. **A041 (1.3)** Percent-encode the key value according to RFC 8040 rather than treating the slash as a path separator.
12. **A042 (1.3)** application/yang-data+json; ordinary JSON syntax alone does not establish YANG conformance.
13. **A043 (1.3)** Operational config-false data is not writable configuration.
14. **A044 (1.3)** Retrieve current state and validator, reconcile intent, and reapprove if needed; do not blindly overwrite.
15. **A045 (1.3)** Replacement semantics can remove omitted children; scope the target carefully.
16. **A046 (1.4)** It validates address and prefix and retains both host address and network semantics.
17. **A047 (1.4)** Record the failed device separately and mark discovery incomplete; do not infer absence from failure.
18. **A048 (1.4)** Pure intent functions can be tested without devices, and transport failures can be isolated.
19. **A049 (1.4)** Lexical ordering places 100 before 20; parse integer sequence values before sorting.
20. **A050 (1.4)** Reject or quarantine the record rather than guessing identity and risking a wrong-device change.
21. **A051 (1.5)** Low-code workflow, if authentication, audit, error handling and portability meet requirements.
22. **A052 (1.5)** Common intent schema with explicit platform adapters and capability validation; avoid pretending every feature is universal.
23. **A053 (1.5)** Maintenance, skills, support and incident response costs can outweigh initial implementation speed.
24. **A054 (1.6)** Detect the cycle and fail with incomplete-discovery status; bound page count as a second safeguard.
25. **A055 (1.6)** Connection establishment versus waiting for response data; neither proves a write was not applied.
26. **A056 (1.6)** No; successful no-content responses have no JSON body. Verify absence separately.
27. **A057 (1.6)** A valid signature alone does not establish that the token is intended for this service or still valid.
28. **A058 (1.6)** Follow the documented next relation and validate its origin; cursor-based pagination need not be numeric.
29. **A059 (1.6)** 401 may justify a documented authentication refresh; 403 usually requires permission correction, not repeated refresh.
30. **A060 (1.6)** Follow documented per-resource retrieval using IDs and validated origin, with bounded concurrency and error reporting.
31. **A121 (2.1.a)** Main was an ancestor of the feature tip; Git only moved the branch pointer. Use --no-ff when a merge commit is required.
32. **A122 (2.1.a)** git diff --cached compares the index to HEAD; ordinary git diff compares working tree to index.
33. **A123 (2.1.b)** Resolve files, git add the resolutions, then git cherry-pick --continue. Use --abort to abandon the operation.
34. **A124 (2.1.c)** Moves HEAD and resets the index to the parent while preserving working-tree content; the removed changes become unstaged.
35. **A125 (2.1.d)** git checkout COMMIT -- path restores that version into index and working tree; inspect before committing.
36. **A126 (2.1.e)** The inverse change must be computed relative to a chosen parent. Inspect parent order before using git revert -m.
37. **A127 (2.2)** Artifact publication, expiration and download dependencies; jobs need not share a filesystem.
38. **A128 (2.2)** Workflow rules and job rules, including CI_COMMIT_TAG conditions; runner health is irrelevant if no job was created.
39. **A129 (2.2)** Declare all dependencies explicitly and test clean installation. Cache is an optimization, not a dependency contract.
40. **A130 (2.2)** Restrict exposed logs, revoke or rotate the credential, remove unsafe logging and investigate transformations that bypass masking.
41. **A131 (2.3.a)** They bind the artifact to reviewed source and allow later integrity checks; a digest alone does not authenticate the publisher.
42. **A132 (2.3.b)** Cross-device semantic validation for address uniqueness and scope; syntax checks cannot enforce fleet-wide invariants.
43. **A133 (2.3.c)** Serialize by device or environment using a deployment lock or GitLab resource_group; recheck state after obtaining the lock.
44. **A134 (2.3.d)** Stop further rollout, identify actual changed resources, evaluate rollback safety and execute approved recovery against captured pre-state.
45. **A135 (2.4)** Isolation reduces cross-run state contamination; tag ownership and ensure cleanup even on failure.
46. **A136 (2.4)** Stopping ends execution; wiping resets node state according to platform behavior. Export required evidence before destructive reset.
47. **A137 (2.4)** Install or select a compatible licensed image definition; topology YAML does not bundle every virtual machine image.
48. **A138 (2.4)** Check interface operational state, addressing, neighbor formation and traffic reachability against expected topology.
49. **A139 (2.5)** 80 on the service DNS name; 8080 is the published host port.
50. **A140 (2.5)** Mounting over a directory obscures its original contents. Correct the mount source or destination.
51. **A141 (2.5)** Its main process ended; run the service in foreground or use an appropriate entrypoint.
52. **A142 (2.5)** Declare a pre-created external network in both projects and attach only the required services.
53. **A143 (2.6)** Use stable device IDs and explicit site scope rather than assuming globally unique names.
54. **A144 (2.6)** No. Reject or quarantine the record and report missing required intent.
55. **A145 (2.6)** Inventory artifacts may be widely readable; inject secrets at runtime through approved credential storage.
56. **A146 (2.6)** No. Establish discovery completeness, ownership and approved reconciliation policy before destructive changes.
57. **A147 (2.7)** As a JSON string representing the integer, unlike uint16 or uint32; this avoids precision loss in common JSON implementations.
58. **A148 (2.7)** As [null], not a bare null or boolean; presence represents the empty type.
59. **A149 (2.7)** Schema validation fails when the leaf is required in the applicable context; syntactically valid JSON is insufficient.
60. **A150 (2.7)** Parsers may silently overwrite one value, losing intent. Enforce unique keys and then validate the converted instance against the schema.
61. **A201 (3.3)** Physical interface counters, optics and peer-side link evidence; CPU alone cannot explain CRC errors.
62. **A202 (3.3)** Microbursts or queue contention; inspect queue counters and finer-grained telemetry.
63. **A203 (3.3)** Address-family activation, received and advertised routes, policy and next-hop resolution.
64. **A204 (3.3)** TCP port reachability, TLS negotiation and application response separately.
65. **A205 (3.3)** No; compare affected scope, changed state, baseline and alternative causes.
66. **A206 (3.3)** Shared collector, network path and authentication dependencies before declaring fleet outage.
67. **A207 (3.3)** Prompt handling, command duration, pagination and parser compatibility.
68. **A208 (3.3)** Timestamped transitions, peer logs, physical counters and configuration history.
69. **A209 (3.3)** Compare source address, VRF, route and ACL hit counters with an unaffected approved path.
70. **A210 (3.3)** Evidence may be incomplete; separate observations from hypotheses and identify discriminating tests.
71. **A211 (3.4)** Devices, connection parameters, platform metadata and optionally topology; keep secrets external.
72. **A212 (3.4)** Execute returns command output; parse transforms supported output into structured data.
73. **A213 (3.4)** No; inspect raw output and command context before interpreting absence.
74. **A214 (3.4)** Remove irrelevant volatile fields while preserving operational invariants.
75. **A215 (3.4)** Shared prerequisites such as connecting devices and capturing baseline; failures should gate dependent tests.
76. **A216 (3.4)** Release connections and restore owned temporary resources; report cleanup failures.
77. **A217 (3.4)** Poll the invariant with a bounded deadline rather than one immediate assertion.
78. **A218 (3.4)** Skipped means not evaluated; never count it as successful verification.
79. **A219 (3.4)** Pin compatible versions, test captured fixtures and adapt normalization explicitly.
80. **A220 (3.4)** Assert required baseline prefix set is a subset of post-state, with approved exceptions.
81. **A261 (4.2)** No; schema validity is distinct from authorization.
82. **A262 (4.2)** Set step, time, token and tool-call budgets and terminate safely.
83. **A263 (4.2)** Denials reveal attempted policy violations and support incident investigation.
84. **A264 (4.2)** Return the minimum necessary aggregate and enforce access at the tool boundary.
85. **A265 (4.3)** It manages model interaction and client connections to MCP servers.
86. **A266 (4.3)** Through tools/list after protocol initialization and capability negotiation.
87. **A267 (4.3)** Invokes a named server tool with arguments according to its schema.
88. **A268 (4.3)** Resources expose contextual data; tools perform callable operations.
89. **A269 (4.3)** A server-provided reusable prompt template, not an authorization mechanism.
90. **A270 (4.3)** Protocol messages use stdout; send diagnostics to stderr to avoid corrupting the stream.
91. **A271 (4.3)** For network-accessible MCP services; enforce transport security and appropriate authentication.
92. **A272 (4.3)** Client and server need compatible message semantics and capabilities.
93. **A273 (4.3)** No; validate arguments and authorization on the server regardless of client checks.
94. **A274 (4.3)** Register it using the framework tool decorator and typed parameters; run a compatible transport.
95. **A275 (4.3)** The call reached the server but tool execution failed; handle it separately from transport failure.
96. **A276 (4.3)** Annotations are descriptive hints; enforce actual permissions independently.
97. **A277 (4.4)** An agent iteratively selects actions, observes results and pursues a bounded goal.
98. **A278 (4.4)** Expose read-only counters and logs, correlate evidence, return hypotheses and stop before writes.
99. **A279 (4.4)** Read actual state and reconcile before any retry; the write may have succeeded.
100. **A280 (4.4)** They enforce ordered transitions such as plan, validate, approve, execute and verify.
