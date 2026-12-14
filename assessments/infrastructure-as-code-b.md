# Infrastructure as Code Practice Bank B

Original scenario questions, not actual Cisco exam items. Score one point per correct explanation. Review missed objectives using the lab guide. Target 27/30 for practice only.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A121 | 2.1.a | A merge fast-forwards main. Why is there no merge commit? | Main was an ancestor of the feature tip; Git only moved the branch pointer. Use --no-ff when a merge commit is required. |
| A122 | 2.1.a | After resolving a conflict, git diff shows no output but git status shows staged changes. Where inspect the resolution? | git diff --cached compares the index to HEAD; ordinary git diff compares working tree to index. |
| A123 | 2.1.b | A cherry-pick stops on a conflict. What commands complete it? | Resolve files, git add the resolutions, then git cherry-pick --continue. Use --abort to abandon the operation. |
| A124 | 2.1.c | What does git reset --mixed HEAD~1 do to a clean branch with one new commit? | Moves HEAD and resets the index to the parent while preserving working-tree content; the removed changes become unstaged. |
| A125 | 2.1.d | How restore a file from a specific commit without switching branches? | git checkout COMMIT -- path restores that version into index and working tree; inspect before committing. |
| A126 | 2.1.e | Why does reverting a merge require selecting a mainline parent? | The inverse change must be computed relative to a chosen parent. Inspect parent order before using git revert -m. |
| A127 | 2.2 | A CI job cannot find a file created by an earlier job. What should you inspect? | Artifact publication, expiration and download dependencies; jobs need not share a filesystem. |
| A128 | 2.2 | A pipeline runs on feature branches but not tags. Where investigate? | Workflow rules and job rules, including CI_COMMIT_TAG conditions; runner health is irrelevant if no job was created. |
| A129 | 2.2 | A job fails only on a clean runner because it previously used cached packages. What fix? | Declare all dependencies explicitly and test clean installation. Cache is an optimization, not a dependency contract. |
| A130 | 2.2 | Retired — use [Z112](network-automation-z.md#z112). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-b.md) |
| A131 | 2.3.a | Why attach a Git commit SHA and digest to a rendered configuration artifact? | They bind the artifact to reviewed source and allow later integrity checks; a digest alone does not authenticate the publisher. |
| A132 | 2.3.b | A syntax check passes but two devices have the same intended management IP. What additional check is needed? | Cross-device semantic validation for address uniqueness and scope; syntax checks cannot enforce fleet-wide invariants. |
| A133 | 2.3.c | Two approved pipelines target the same device simultaneously. How prevent conflicting deployment? | Serialize by device or environment using a deployment lock or GitLab resource_group; recheck state after obtaining the lock. |
| A134 | 2.3.d | Retired — use [Z113](network-automation-z.md#z113). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-b.md) |
| A135 | 2.4 | Why use a fresh CML topology for each CI run? | Isolation reduces cross-run state contamination; tag ownership and ensure cleanup even on failure. |
| A136 | 2.4 | A CML lab has stopped nodes but still retains startup configuration. Why distinguish stop from wipe? | Stopping ends execution; wiping resets node state according to platform behavior. Export required evidence before destructive reset. |
| A137 | 2.4 | A topology imports but a node cannot boot because its image is missing. What fix? | Install or select a compatible licensed image definition; topology YAML does not bundle every virtual machine image. |
| A138 | 2.4 | How verify a virtual link test beyond checking that both nodes started? | Check interface operational state, addressing, neighbor formation and traffic reachability against expected topology. |
| A139 | 2.5 | Compose maps 8080:80. Which port does a peer container use on the shared network? | 80 on the service DNS name; 8080 is the published host port. |
| A140 | 2.5 | A bind mount hides files shipped in a container image. Why? | Mounting over a directory obscures its original contents. Correct the mount source or destination. |
| A141 | 2.5 | A container exits immediately after launching a background process. Why? | Its main process ended; run the service in foreground or use an appropriate entrypoint. |
| A142 | 2.5 | Two Compose projects need a shared network without sharing all other services. How? | Declare a pre-created external network in both projects and attach only the required services. |
| A143 | 2.6 | NetBox returns two devices named edge01 at different sites. How identify the correct target? | Use stable device IDs and explicit site scope rather than assuming globally unique names. |
| A144 | 2.6 | A device has no primary IP in NetBox. Should inventory generation guess its management address? | No. Reject or quarantine the record and report missing required intent. |
| A145 | 2.6 | Why keep API credentials outside generated Ansible inventory artifacts? | Inventory artifacts may be widely readable; inject secrets at runtime through approved credential storage. |
| A146 | 2.6 | An interface discovered on a device is absent from intended inventory. Is deletion automatically justified? | No. Establish discovery completeness, ownership and approved reconciliation policy before destructive changes. |
| A147 | 2.7 | How does RFC 7951 encode a YANG uint64 value in JSON? | As a JSON string representing the integer, unlike uint16 or uint32; this avoids precision loss in common JSON implementations. |
| A148 | 2.7 | How encode a YANG empty leaf in RFC 7951 JSON? | As [null], not a bare null or boolean; presence represents the empty type. |
| A149 | 2.7 | A YANG leaf has mandatory true and no applicable default. What happens if required data is omitted? | Schema validation fails when the leaf is required in the applicable context; syntactically valid JSON is insufficient. |
| A150 | 2.7 | A YAML document contains duplicate mapping keys. Why reject it before converting to YANG JSON? | Parsers may silently overwrite one value, losing intent. Enforce unique keys and then validate the converted instance against the schema. |
