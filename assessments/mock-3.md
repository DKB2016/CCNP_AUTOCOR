# Timed practice exam 3

120 minutes; 100 short-answer items, one point each. Closed book, no lab access. This is a partition of the existing practice bank, not an independent unseen exam or a replica of Cisco's format. Suggested practice target: 80/100 and at least 70% per domain; not a Cisco passing score. Stop at 120 minutes. Spend 90 minutes answering, 25 reviewing, 5 recording results. Score only after finishing using the separate key.

1. (1.1) A play targets all switches but only access switches support the intended VLAN. How constrain execution?
2. (1.1) A registered task result is changed=true but a subsequent task fails. Does Ansible automatically undo the first task?
3. (1.1) An ios_config task uses abbreviated commands and reports changes on every run. Why?
4. (1.1) An interface is administratively enabled but remains down/down after convergence. What evidence is missing?
5. (1.1) Why set serial: 1 when changing redundant distribution switches?
6. (1.2) A plan shows no changes with refresh disabled after an operator edits the device. What can you conclude?
7. (1.2) A resource moves from a root module into a child module. How preserve its identity?
8. (1.2) A Terraform apply fails halfway through a multi-device change. What is the next step?
9. (1.2) A provider marks an attribute computed. Should you hardcode its observed value in desired configuration?
10. (1.2) Why might depends_on be needed even when two resources share no expression references?
11. (1.3) A RESTCONF GET succeeds with content=nonconfig but the same leaf cannot be PATCHed. Explain.
12. (1.3) A POST to a list parent attempts to create an existing keyed entry. What should the client expect?
13. (1.3) An interface list has two keys. How construct its RESTCONF instance path?
14. (1.3) A RESTCONF response returns an error body with error-tag invalid-value. What should be logged?
15. (1.3) A client wants only selected fields from a large subtree. What mechanism may help?
16. (1.4) A Python script uses a mutable default argument cache={} for inventory. What bug can occur?
17. (1.4) A script receives interface MTU as string '1500' and compares it with integer 1500. What happens?
18. (1.4) A thread pool returns futures in completion order. How avoid assigning output to the wrong device?
19. (1.4) Two devices advertise the same router ID. Should a reconciliation dictionary keyed only by router ID overwrite one?
20. (1.4) A Jinja template silently renders an undefined VLAN variable. How make failure explicit?
21. (1.5) An organization needs continuous drift detection but changes require approval. How divide responsibilities?
22. (1.5) A controller already owns policy for managed switches. Why avoid parallel direct CLI changes?
23. (1.5) A low-code platform cannot export workflows or provide audit logs. What tradeoff matters?
24. (1.6) A Webex bot token cannot list a private room it never joined. Is this necessarily an API outage?
25. (1.6) An SD-WAN manager returns a session cookie but rejects a configuration request with a CSRF error. What is missing?
26. (1.6) An APIC query returns totalCount larger than the number of imdata entries. What should the client investigate?
27. (1.6) A controller accepts a request with HTTP 202. Can the workflow report configuration success?
28. (1.6) A redirect from an HTTPS API points to HTTP on the same hostname. Should a credentialed client follow it?
29. (1.6) A JSON response is valid but lacks a required inventory field. How handle it?
30. (1.6) A controller reports success for 9 of 10 devices in a bulk operation. What should automation report?
31. (2.1.a) A squash merge is staged but not committed. How abandon it on an initially clean branch?
32. (2.1.a) Why can a later merge from a previously squash-merged branch revisit conflicts?
33. (2.1.b) What does cherry-pick -x add to a backport?
34. (2.1.c) How unstage one file without discarding its edits?
35. (2.1.d) You need to inspect an older release without modifying the current branch. How use checkout safely?
36. (2.1.e) A revert itself was incorrect. How undo it without rewriting shared history?
37. (2.2) A GitLab job reports no matching runner. Is this a Python dependency failure?
38. (2.2) pip resolves different transitive versions on two runners. How stabilize?
39. (2.2) A pytest job exits 5. What does that imply?
40. (2.2) A deploy job starts despite a failed optional test. What configuration may explain it?
41. (2.3.a) Should build retrieve live device passwords to render static intent?
42. (2.3.b) Why check reachability of the management path before applying an ACL?
43. (2.3.c) How constrain an initial production deployment to one device?
44. (2.3.d) A deploy task reports changed but the routing neighbor remains down. Is the release successful?
45. (2.3.d) Why retain postcheck artifacts even on failure?
46. (2.4) A CML test assumes interface names from physical hardware. What should be verified?
47. (2.4) How test automation failure recovery without affecting production?
48. (2.4) Why distinguish API lab-start success from readiness?
49. (2.4) A test creates a CML lab then fails before cleanup. How avoid leaks?
50. (2.5) What does a Compose network marked internal do?
51. (2.5) Why does depends_on alone not guarantee database readiness?
52. (2.5) What happens to named volumes after docker compose down without -v?
53. (2.5) A legacy links entry specifies db:database. What is database?
54. (2.6) A source-of-truth record changes during deployment. How avoid applying stale intent?
55. (2.6) Why distinguish NetBox desired VLANs from discovered VLANs?
56. (2.6) How handle a paginated inventory request that fails halfway?
57. (2.7) A YANG list uses two key leaves. What makes an entry unique?
58. (2.7) A YANG leaf is config false. Can it appear in a configuration payload?
59. (2.7) A YANG choice permits either static or DHCP addressing. Why reject both in one instance?
60. (2.7) A JSON instance uses a module prefix from the YANG import statement instead of the module name. Is that RFC 7951 compliant?
61. (3.5) What does a TLS certificate chain establish?
62. (3.5) A trusted certificate has the wrong SAN. Should connection succeed?
63. (3.5) Why is verify=False unsafe even on an internal network?
64. (3.5) What is mutual TLS?
65. (3.5) A server omits its intermediate certificate. What fix?
66. (3.5) What is a CSR used for?
67. (3.5) A certificate is not yet valid on one runner only. What check?
68. (3.5) Why stage certificate rotation with overlapping trust?
69. (3.5) Does encryption alone prove the peer is the intended controller?
70. (3.5) How test TLS negative cases?
71. (3.6) Why use subprocess argument arrays instead of shell interpolation?
72. (3.6) What is the risk of unsafe YAML loading?
73. (3.6) Why bound HTTP response sizes and timeouts?
74. (3.6) An API token grants global admin for read-only inventory. What improve?
75. (3.6) A redirect points to another host. Should a client forward bearer credentials?
76. (3.6) Why avoid retrying every POST automatically?
77. (3.6) How prevent path traversal in generated artifact filenames?
78. (3.6) What does dependency hash verification add to version pinning?
79. (3.6) Why validate API response schemas before acting?
80. (3.6) A secret was committed then deleted in a later commit. Is it safe?
81. (4.4) What should happen when an agent cannot identify a unique device?
82. (4.4) How bind human approval to a proposed change?
83. (4.4) An agent sees conflicting NetBox and live state. Which wins?
84. (4.4) Why separate planning and execution credentials?
85. (4.4) A tool result exceeds context budget. How preserve reliability?
86. (4.4) How handle an agent that repeats the same failing tool call?
87. (4.4) What should an agent report after a partial deployment?
88. (4.4) Why use a deterministic policy engine alongside an LLM planner?
89. (4.5) What belongs in a golden evaluation dataset?
90. (4.5) An agent solves 90 of 100 tasks but performs one unauthorized write. Pass?
91. (4.5) How measure tool selection accuracy?
92. (4.5) Why separate development and held-out evaluation cases?
93. (4.5) What is a false positive in automated incident classification?
94. (4.5) Of 20 flagged incidents, 15 are real. Precision?
95. (4.5) Of 30 actual incidents, 24 are detected. Recall?
96. (4.5) Why repeat evaluations across multiple model runs?
97. (4.5) How evaluate groundedness of an incident explanation?
98. (4.5) What metrics matter besides task accuracy?
99. (4.5) A model upgrade improves accuracy but doubles unauthorized requests. What decision?
100. (4.5) How reproduce an AI evaluation later?
