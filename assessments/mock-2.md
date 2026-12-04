# Timed practice exam 2

120 minutes; 100 short-answer items, one point each. Closed book, no lab access. This is a partition of the existing practice bank, not an independent unseen exam or a replica of Cisco's format. Suggested practice target: 80/100 and at least 70% per domain; not a Cisco passing score. Stop at 120 minutes. Spend 90 minutes answering, 25 reviewing, 5 recording results. Score only after finishing using the separate key.

1. (1.1) A gathered VLAN has a name different from intent. Which state reads without changing it?
2. (1.1) A role must remove one ACL entry but preserve other entries. Why avoid overridden?
3. (1.1) Why is a second changed=false result insufficient to prove correctness?
4. (1.1) An OSPF resource module is absent for the target release. What is a safe fallback?
5. (1.1) What does parsed state consume?
6. (1.2) A VLAN exists before Terraform adoption. What must happen before managing it?
7. (1.2) Why protect a saved Terraform plan?
8. (1.2) A provider upgrade changes a resource schema. What should be reviewed?
9. (1.2) What does for_each keyed by device ID improve over positional count?
10. (1.2) Why does sensitive=true not encrypt state?
11. (1.3) A RESTCONF list key contains a slash. How should it appear in a URI?
12. (1.3) Which media type identifies JSON YANG data?
13. (1.3) Why inspect the YANG config property before writing an interface counter?
14. (1.3) A conditional PATCH receives 412. What next?
15. (1.3) What is the risk of PUT on a parent container?
16. (1.4) Why use ipaddress.ip_interface rather than splitting on slash?
17. (1.4) A threaded inventory collector raises one exception. How should results represent it?
18. (1.4) Why separate transport from intent calculation?
19. (1.4) An ACL generator sorts sequence numbers as strings. What fails?
20. (1.4) What is a safe default when an asset lacks a stable ID?
21. (1.5) A simple daily report uses one supported connector and no complex state. Which approach is worth evaluating first?
22. (1.5) A multivendor team wants a single abstraction but features differ. What design is appropriate?
23. (1.5) Why include operational ownership in automation selection?
24. (1.6) A paginated API repeats the same next link. What should happen?
25. (1.6) What distinguishes a connect timeout from a read timeout?
26. (1.6) A server returns 204 after DELETE. Should the client call json()?
27. (1.6) Why validate token audience and expiry when using JWTs?
28. (1.6) A Meraki response supplies a Link header. Why not infer page numbers?
29. (1.6) Why distinguish 401 from 403 in retry logic?
30. (1.6) An ISE ERS inventory response contains summaries only. How retrieve full details?
31. (2.1.a) A merge fast-forwards main. Why is there no merge commit?
32. (2.1.a) After resolving a conflict, git diff shows no output but git status shows staged changes. Where inspect the resolution?
33. (2.1.b) A cherry-pick stops on a conflict. What commands complete it?
34. (2.1.c) What does git reset --mixed HEAD~1 do to a clean branch with one new commit?
35. (2.1.d) How restore a file from a specific commit without switching branches?
36. (2.1.e) Why does reverting a merge require selecting a mainline parent?
37. (2.2) A CI job cannot find a file created by an earlier job. What should you inspect?
38. (2.2) A pipeline runs on feature branches but not tags. Where investigate?
39. (2.2) A job fails only on a clean runner because it previously used cached packages. What fix?
40. (2.2) A job prints a secret despite masked variables. What immediate response?
41. (2.3.a) Why attach a Git commit SHA and digest to a rendered configuration artifact?
42. (2.3.b) A syntax check passes but two devices have the same intended management IP. What additional check is needed?
43. (2.3.c) Two approved pipelines target the same device simultaneously. How prevent conflicting deployment?
44. (2.3.d) A postcheck fails after a partial rollout. What should happen before rollback?
45. (2.4) Why use a fresh CML topology for each CI run?
46. (2.4) A CML lab has stopped nodes but still retains startup configuration. Why distinguish stop from wipe?
47. (2.4) A topology imports but a node cannot boot because its image is missing. What fix?
48. (2.4) How verify a virtual link test beyond checking that both nodes started?
49. (2.5) Compose maps 8080:80. Which port does a peer container use on the shared network?
50. (2.5) A bind mount hides files shipped in a container image. Why?
51. (2.5) A container exits immediately after launching a background process. Why?
52. (2.5) Two Compose projects need a shared network without sharing all other services. How?
53. (2.6) NetBox returns two devices named edge01 at different sites. How identify the correct target?
54. (2.6) A device has no primary IP in NetBox. Should inventory generation guess its management address?
55. (2.6) Why keep API credentials outside generated Ansible inventory artifacts?
56. (2.6) An interface discovered on a device is absent from intended inventory. Is deletion automatically justified?
57. (2.7) How does RFC 7951 encode a YANG uint64 value in JSON?
58. (2.7) How encode a YANG empty leaf in RFC 7951 JSON?
59. (2.7) A YANG leaf has mandatory true and no applicable default. What happens if required data is omitted?
60. (2.7) A YAML document contains duplicate mapping keys. Why reject it before converting to YANG JSON?
61. (3.3) CRC errors rise while CPU is normal. Which evidence next?
62. (3.3) Output drops increase during bursts but average utilization is low. Hypothesis?
63. (3.3) BGP session is established but prefixes vanish. What inspect?
64. (3.3) Ping succeeds but HTTPS fails. What isolate?
65. (3.3) An incident begins after a deployment. Does timing prove causation?
66. (3.3) One collector reports every device down simultaneously. What check first?
67. (3.3) A device responds to SSH but automation times out parsing output. What inspect?
68. (3.3) A link flaps every minute. What evidence preserve?
69. (3.3) An ACL change blocks management only from the runner. How narrow cause?
70. (3.3) Why record uncertainty in an automated incident diagnosis?
71. (3.4) What does a pyATS testbed describe?
72. (3.4) Difference between execute and parse in Genie-enabled connections?
73. (3.4) A parser raises SchemaEmptyParserError. Does that prove zero neighbors?
74. (3.4) Why normalize pre/post snapshots before comparing?
75. (3.4) What belongs in AEtest CommonSetup?
76. (3.4) Why use CommonCleanup even after a failed test?
77. (3.4) A neighbor takes 20 seconds to converge. How test reliably?
78. (3.4) What distinguishes skipped from passed checks?
79. (3.4) A parser changes dictionary keys after upgrade. How protect tests?
80. (3.4) How detect unexpected route loss while allowing new routes?
81. (4.2) A model returns valid JSON requesting an unauthorized operation. Execute?
82. (4.2) How prevent unbounded agent loops from consuming resources?
83. (4.2) Why audit denied tool requests as well as allowed ones?
84. (4.2) A tool returns sensitive data to an agent that only needs a count. What design?
85. (4.3) What is the role of an MCP host?
86. (4.3) How does an MCP client discover server tools?
87. (4.3) What does tools/call do?
88. (4.3) Distinguish MCP resources from tools.
89. (4.3) What is an MCP prompt?
90. (4.3) Why keep stdout clean in a stdio MCP server?
91. (4.3) When use Streamable HTTP rather than stdio?
92. (4.3) Why negotiate MCP protocol versions?
93. (4.3) A tool declares an input schema. Does that replace server validation?
94. (4.3) How expose a Python function with FastMCP?
95. (4.3) A tool reports isError in a successful protocol response. What means?
96. (4.3) Why avoid trusting tool annotations as security policy?
97. (4.4) What distinguishes an agent from a single model completion?
98. (4.4) Design an agent to diagnose interface errors without configuration changes.
99. (4.4) An agent receives a timeout after a write. What next?
100. (4.4) Why use explicit workflow states for change agents?
