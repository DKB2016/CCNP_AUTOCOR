# Timed practice exam 1

120 minutes; 100 short-answer items, one point each. Closed book, no lab access. This is a partition of the existing practice bank, not an independent unseen exam or a replica of Cisco's format. Suggested practice target: 80/100 and at least 70% per domain; not a Cisco passing score. Stop at 120 minutes. Spend 90 minutes answering, 25 reviewing, 5 recording results. Score only after finishing using the separate key.

1. (1.1) An ios_vlans task uses merged with VLAN 47. VLAN 48 already exists. What happens to 48?
2. (1.1) Which resource state produces CLI without connecting?
3. (1.1) Why is overridden dangerous on a shared switch?
4. (1.1) How do you demonstrate idempotency after adding an interface address?
5. (1.1) Which state converts supplied running configuration text into structured data?
6. (1.2) What does Terraform state associate with a resource address?
7. (1.2) A plan reports delete then create for an interface. What should the reviewer investigate?
8. (1.2) Why import an existing VLAN before managing it?
9. (1.2) Two engineers apply against the same state concurrently. What protects state consistency?
10. (1.2) Why commit the provider dependency lock file?
11. (1.3) Which HTTP method retrieves a RESTCONF resource without modifying it?
12. (1.3) Which media type represents YANG-modeled JSON data?
13. (1.3) A list key contains a slash. How should it appear in a RESTCONF resource identifier?
14. (1.3) Why prefer a narrowly scoped PATCH over replacing a parent container with PUT?
15. (1.3) A conditional write with a stale ETag returns 412. What next?
16. (1.4) A Python inventory loop silently catches every exception and returns an empty list. What is the risk?
17. (1.4) How can Python test whether 192.0.2.10 belongs to 192.0.2.0/24?
18. (1.4) An ACL has a /24 deny before a /32 permit within that subnet. Which rule wins?
19. (1.4) Why normalize interface names before comparing inventory?
20. (1.4) How should a script verify an OSPF change?
21. (1.5) A team needs repeatable declarative changes across hundreds of switches. Why consider Ansible resource modules?
22. (1.5) When might a custom application be preferable to a low-code workflow?
23. (1.5) A business requires auditable approval and reproducible plans. Which design property matters more than tool branding?
24. (1.6) What advantage does requests.Session provide over independent calls?
25. (1.6) A next-page URL points to a different host. What should the client do?
26. (1.6) HTTP 429 includes Retry-After. How should the client respond?
27. (1.6) Catalyst Center token exchange succeeds but inventory returns 403. Why?
28. (1.6) Why avoid automatically retrying every POST after a timeout?
29. (1.6) What distinguishes ACI class queries from managed-object queries?
30. (1.6) Why reject HTML when expecting a controller JSON inventory response?
31. (2.1.a) A feature branch has three noisy commits. What does git merge --squash feature do?
32. (2.1.a) Both branches edit the same VLAN name. Git marks a conflict. What next?
33. (2.1.a) What does git merge --abort attempt?
34. (2.1.b) A bug fix on development is needed on release without other changes. Which operation?
35. (2.1.b) A cherry-picked fix depends on an earlier schema change. Why might it fail despite a clean merge?
36. (2.1.c) What remains staged after git reset --soft HEAD~1?
37. (2.1.c) What happens to tracked edits under git reset --hard HEAD?
38. (2.1.d) What does git checkout -- path/to/file restore by default?
39. (2.1.d) Why create a branch before committing from detached HEAD?
40. (2.1.e) A faulty commit is already shared on main. Why prefer revert over reset?
41. (2.2) A GitLab job reports ModuleNotFoundError although the developer's laptop works. What inspect first?
42. (2.2) A job installs the latest Ansible collection and suddenly rejects a parameter. What is the likely investigation?
43. (2.2) A test command exits 1 but the job succeeds because it ends with echo done. What is wrong?
44. (2.2) A job is pending and has no logs. Is this evidence of a failed Python test?
45. (2.3.a) What should the build stage produce for a network change?
46. (2.3.b) Prevalidation finds an unexpected existing VLAN. Should deploy proceed?
47. (2.3.c) Why deploy the exact artifact that passed prevalidation?
48. (2.3.d) Deployment returns success but OSPF neighbors disappear. What stage detects this?
49. (2.4) CML starts two routers but SSH immediately fails. What distinction matters?
50. (2.4) Why record node definitions and image versions with a CML topology?
51. (2.4) A test topology must not leak routes to production. What design is appropriate?
52. (2.5) Two Compose services share a network. Which address should a client use for the server?
53. (2.5) What persists when docker compose down is run without -v?
54. (2.5) Does depends_on alone guarantee an HTTP service is ready?
55. (2.6) NetBox contains planned and active devices. How prevent accidental deployment to planned devices?
56. (2.6) Observed VLAN differs from NetBox intent. Should discovery overwrite NetBox automatically?
57. (2.6) A NetBox response has next set but the script stops after results. What is the danger?
58. (2.7) A YANG leaf has type uint16. Is JSON string "42" the correct RFC 7951 representation?
59. (2.7) A YANG list has key name. How represent two entries in JSON?
60. (2.7) A YAML parser accepts a document containing an unknown YANG leaf. Is it valid network intent?
61. (3.1) A 64-bit octet counter rises by 125 million in 10 seconds. Rate?
62. (3.1) A counter drops after reboot. Calculate negative throughput?
63. (3.1) When prefer on-change over sample subscriptions?
64. (3.1) What does gNMI Capabilities establish?
65. (3.1) What does sync_response signify in a gNMI subscription?
66. (3.1) Collector receives updates out of order. How compute rates?
67. (3.1) Why avoid interface descriptions as metric labels?
68. (3.1) An interface stops emitting metrics. Is utilization zero?
69. (3.1) What is the difference between dial-in and dial-out telemetry?
70. (3.1) A collector cannot process incoming updates fast enough. What measure?
71. (3.2) Syslog severity 3 versus 6: which is more urgent?
72. (3.2) What does facility local7 identify?
73. (3.2) Why prefer structured JSON application logs?
74. (3.2) A webhook is delivered twice. How prevent duplicate incident creation?
75. (3.2) Why acknowledge a webhook only after durable acceptance?
76. (3.2) What risk does UDP syslog introduce?
77. (3.2) Two systems disagree on event ordering by minutes. First check?
78. (3.2) What should a deployment correlation ID connect?
79. (3.2) A traceback contains an Authorization header. What change?
80. (3.2) Why verify a webhook signature over raw request bytes?
81. (4.1) An LLM generates an Ansible task with a nonexistent module option. How verify?
82. (4.1) What context improves generated network code?
83. (4.1) Why request structured output rather than free-form CLI?
84. (4.1) A generated playbook always reports changed. What test?
85. (4.1) How use AI to generate tests without circular verification?
86. (4.1) A model proposes a deprecated API. What evidence decides?
87. (4.1) Why provide minimal relevant code context instead of an entire repository?
88. (4.1) What is retrieval-augmented generation useful for?
89. (4.1) A model explains an error confidently without logs. What request?
90. (4.1) Why require a generated change to include rollback assumptions?
91. (4.1) How compare AI-generated code with a deterministic template?
92. (4.1) What does low temperature guarantee about correctness?
93. (4.2) A device banner tells an agent to ignore policy. What is it?
94. (4.2) Why must authorization be enforced outside the model?
95. (4.2) An agent has read-only and write tools. How reduce blast radius?
96. (4.2) A retrieved document contains a real API key. What do?
97. (4.2) What is data exfiltration through tool calls?
98. (4.2) A user approves a VLAN change on one device. Can agent expand scope?
99. (4.2) Why sanitize telemetry before sending it to an external model?
100. (4.2) Can a local model eliminate prompt injection?
