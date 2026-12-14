# Infrastructure as Code Practice Bank C

Original short-answer scenarios; not actual Cisco exam items. One point per correct explanation. Review missed objectives; 27/30 is a practice target only.

| ID | Objective | Question | Explained answer |
|---|---|---|---|
| A151 | 2.1.a | A squash merge is staged but not committed. How abandon it on an initially clean branch? | Inspect status, then reset index and working tree to HEAD using git reset --hard HEAD only after confirming no unrelated work exists. |
| A152 | 2.1.a | Retired — use [Z117](network-automation-z.md#z117). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-c.md) |
| A153 | 2.1.b | What does cherry-pick -x add to a backport? | A reference to the original commit in the new commit message, useful for tracing public branch backports. |
| A154 | 2.1.c | How unstage one file without discarding its edits? | Use git reset HEAD -- path or git restore --staged path; the working tree remains unchanged. |
| A155 | 2.1.d | You need to inspect an older release without modifying the current branch. How use checkout safely? | Start with a clean working tree, use git checkout --detach TAG, inspect the release, then return to the original branch. Create a branch if changes must be retained. |
| A156 | 2.1.e | A revert itself was incorrect. How undo it without rewriting shared history? | Revert the revert commit, review conflicts and test the resulting state. |
| A157 | 2.2 | A GitLab job reports no matching runner. Is this a Python dependency failure? | No. Check runner eligibility, tags, protected-ref restrictions and availability before debugging job commands. |
| A158 | 2.2 | pip resolves different transitive versions on two runners. How stabilize? | Use a tested lock or fully pinned constraints, matching Python/platform and verified package sources; test clean installs. |
| A159 | 2.2 | A pytest job exits 5. What does that imply? | Pytest collected no tests. Check discovery paths and naming rather than treating it as a successful test suite. |
| A160 | 2.2 | A deploy job starts despite a failed optional test. What configuration may explain it? | Inspect allow_failure and dependency rules; mandatory safety checks must fail the pipeline and gate deployment. |
| A161 | 2.3.a | Should build retrieve live device passwords to render static intent? | No. Render and validate nonsecret intent separately; inject scoped credentials only into authorized runtime jobs. |
| A162 | 2.3.b | Retired — use [Z114](network-automation-z.md#z114). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-c.md) |
| A163 | 2.3.c | How constrain an initial production deployment to one device? | Use an explicit approved canary inventory or limit, validate the resolved targets, and gate expansion on postchecks. |
| A164 | 2.3.d | A deploy task reports changed but the routing neighbor remains down. Is the release successful? | No. Configuration application is distinct from operational convergence; wait within a bounded interval and evaluate the invariant. |
| A165 | 2.3.d | Why retain postcheck artifacts even on failure? | They support diagnosis and recovery; configure artifact collection on failure and sanitize sensitive output. |
| A166 | 2.4 | Retired — use [Z115](network-automation-z.md#z115). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-c.md) |
| A167 | 2.4 | How test automation failure recovery without affecting production? | Use an isolated CML topology, deliberately introduce a controlled fault, assert failure handling, restore baseline and remove the lab. |
| A168 | 2.4 | Why distinguish API lab-start success from readiness? | Start acceptance is asynchronous; poll node state and then verify management and protocol readiness with a timeout. |
| A169 | 2.4 | A test creates a CML lab then fails before cleanup. How avoid leaks? | Track the created lab ID and use finally-style cleanup with ownership checks; report any cleanup failure. |
| A170 | 2.5 | What does a Compose network marked internal do? | It creates an externally isolated network; services attached to other networks may still have external connectivity. |
| A171 | 2.5 | Why does depends_on alone not guarantee database readiness? | Startup ordering is not application readiness; use a healthcheck with service_healthy where supported and client retries. |
| A172 | 2.5 | What happens to named volumes after docker compose down without -v? | They normally persist; external volumes are not removed by down even with -v. |
| A173 | 2.5 | A legacy links entry specifies db:database. What is database? | An alias for reaching the db service on the relevant network; modern shared networks already provide service-name discovery. |
| A174 | 2.6 | Retired — use [Z116](network-automation-z.md#z116). | [Explained key](network-automation-z-key.md) · [Original source at archived commit](https://github.com/DKB2016/CCNP_AUTOCOR/blob/6eec56ed0526a63b8469095a5fec68cd4b1a89dd/assessments/infrastructure-as-code-c.md) |
| A175 | 2.6 | Why distinguish NetBox desired VLANs from discovered VLANs? | Intent and observation have different authority; report drift and apply an explicit ownership and remediation policy. |
| A176 | 2.6 | How handle a paginated inventory request that fails halfway? | Mark the snapshot incomplete, retry within bounds or abort; never interpret missing pages as deletion intent. |
| A177 | 2.7 | A YANG list uses two key leaves. What makes an entry unique? | The combination of both key values, not either value independently. |
| A178 | 2.7 | A YANG leaf is config false. Can it appear in a configuration payload? | No. It represents operational data; exclude it from configuration writes. |
| A179 | 2.7 | A YANG choice permits either static or DHCP addressing. Why reject both in one instance? | Choice cases are mutually exclusive in the applicable data tree; validate against the model. |
| A180 | 2.7 | A JSON instance uses a module prefix from the YANG import statement instead of the module name. Is that RFC 7951 compliant? | Namespace-qualified JSON member names use the module name, not arbitrary YANG source prefixes; check namespace transitions. |
