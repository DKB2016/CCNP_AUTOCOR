# Infrastructure as Code Practice Bank A

Original short-answer scenarios; not actual Cisco exam items. Score one point per correct explanation. YAML questions distinguish syntax from YANG schema validity.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A091 | 2.1.a | A feature branch has three noisy commits. What does git merge --squash feature do? | Stages the combined changes without creating a merge commit; commit them explicitly. Feature ancestry is not recorded as a merge. |
| A092 | 2.1.a | Both branches edit the same VLAN name. Git marks a conflict. What next? | Inspect both intents, edit the conflicted file, remove markers, validate the result, stage it and complete the merge. |
| A093 | 2.1.a | Retired — use [Z108](network-automation-z.md#z108). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-a.md) |
| A094 | 2.1.b | A bug fix on development is needed on release without other changes. Which operation? | Cherry-pick the fix commit onto release, resolve conflicts and test dependencies; it creates a new commit. |
| A095 | 2.1.b | A cherry-picked fix depends on an earlier schema change. Why might it fail despite a clean merge? | Git resolves textual changes, not semantic dependencies. Include prerequisites or adapt the fix and test. |
| A096 | 2.1.c | What remains staged after git reset --soft HEAD~1? | The removed commit's changes remain in the index; HEAD moves while index and working tree stay unchanged. |
| A097 | 2.1.c | What happens to tracked edits under git reset --hard HEAD? | Index and tracked working-tree changes are reset to HEAD; uncommitted tracked edits can be lost. |
| A098 | 2.1.d | What does git checkout -- path/to/file restore by default? | The working-tree copy from the index, not necessarily HEAD; unstaged changes are discarded. |
| A099 | 2.1.d | Why create a branch before committing from detached HEAD? | A named branch keeps the new commits reachable when switching away. |
| A100 | 2.1.e | A faulty commit is already shared on main. Why prefer revert over reset? | Revert records an inverse change in a new commit without rewriting shared history. |
| A101 | 2.2 | A GitLab job reports ModuleNotFoundError although the developer's laptop works. What inspect first? | Job image, interpreter, installation logs and declared dependencies; local packages are not automatically available in CI. |
| A102 | 2.2 | Retired — use [Z109](network-automation-z.md#z109). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-a.md) |
| A103 | 2.2 | Retired — use [Z110](network-automation-z.md#z110). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-a.md) |
| A104 | 2.2 | A job is pending and has no logs. Is this evidence of a failed Python test? | No. Check eligible runners, tags, protected-ref rules and capacity; execution may not have started. |
| A105 | 2.3.a | What should the build stage produce for a network change? | A reproducible, versioned artifact such as rendered intent and its digest, with no embedded secrets. |
| A106 | 2.3.b | Prevalidation finds an unexpected existing VLAN. Should deploy proceed? | No if it violates declared invariants; stop, reconcile and regenerate the approved artifact. |
| A107 | 2.3.c | Why deploy the exact artifact that passed prevalidation? | Re-rendering from mutable inputs introduces an unreviewed change; verify artifact identity before deployment. |
| A108 | 2.3.d | Deployment returns success but OSPF neighbors disappear. What stage detects this? | Post-validation comparing operational invariants with baseline; report failure and invoke approved recovery. |
| A109 | 2.4 | CML starts two routers but SSH immediately fails. What distinction matters? | Node started is not necessarily OS or management readiness; poll readiness and reachability with a deadline. |
| A110 | 2.4 | Why record node definitions and image versions with a CML topology? | Topology alone does not guarantee reproducible platform capabilities or behavior. |
| A111 | 2.4 | Retired — use [Z111](network-automation-z.md#z111). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-a.md) |
| A112 | 2.5 | Two Compose services share a network. Which address should a client use for the server? | The service DNS name and container port, rather than localhost or an ephemeral container IP. |
| A113 | 2.5 | What persists when docker compose down is run without -v? | Named volumes normally remain; containers and project networks are removed. External resources have separate lifecycle. |
| A114 | 2.5 | Does depends_on alone guarantee an HTTP service is ready? | No. Use healthchecks and a supported service_healthy condition or bounded client readiness checks. |
| A115 | 2.6 | NetBox contains planned and active devices. How prevent accidental deployment to planned devices? | Filter by approved status and scope, validate stable IDs and fail closed on missing required attributes. |
| A116 | 2.6 | Observed VLAN differs from NetBox intent. Should discovery overwrite NetBox automatically? | Not by default. Separate intended and observed state; review drift under an explicit ownership policy. |
| A117 | 2.6 | A NetBox response has next set but the script stops after results. What is the danger? | Incomplete inventory may be mistaken for authoritative absence; follow pagination and require completeness. |
| A118 | 2.7 | A YANG leaf has type uint16. Is JSON string "42" the correct RFC 7951 representation? | No. uint16 is encoded as a JSON number; validate against the schema. |
| A119 | 2.7 | A YANG list has key name. How represent two entries in JSON? | Use an array of objects each containing its unique name key and other valid children. |
| A120 | 2.7 | A YAML parser accepts a document containing an unknown YANG leaf. Is it valid network intent? | Not necessarily. YAML syntax validation is distinct from schema validation; reject unknown leaves using the target model. |
