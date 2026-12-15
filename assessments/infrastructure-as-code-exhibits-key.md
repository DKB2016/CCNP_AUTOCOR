# Infrastructure as Code — explained key

The legacy source and blueprint objective appear with each [question](infrastructure-as-code-exhibits.md).

## I001 — B (2.1.a)

Source: [A092](infrastructure-as-code-a.md).

- **A. Incorrect.** The goal includes inspecting the staged resolution before recording it. An all-path commit stages and commits in one step without the specified review.
- **B. Correct.** Adding the resolved file replaces the unmerged index entries with the reviewed content. The cached diff lets the engineer inspect the proposed resolution, and continuing completes the merge.
- **C. Incorrect.** Restoring the incoming side discards the reviewed working-tree resolution. This sequence also omits the required staged inspection.
- **D. Incorrect.** Resetting the index for the path to HEAD records the current branch's version in the index and leaves the edited file in the working tree. The reviewed resolution would not be committed.

Official references

- [Git merge 2.43, how to resolve conflicts](https://git-scm.com/docs/git-merge/2.43.0#_how_to_resolve_conflicts)
- [Git diff 2.43, cached comparison](https://git-scm.com/docs/git-diff/2.43.0)

## I002 — C (2.1.b)

Source: [A095](infrastructure-as-code-a.md).

- **A. Incorrect.** The success line shows the pick already made a commit. There is no ongoing pick to continue.
- **B. Incorrect.** A branch merge also includes the experimental controller commit, exceeding the authorization.
- **C. Correct.** The inventory adapter supplies the field that the cleanly applied fix expects. Backporting the approved prerequisite completes the pair; executing tests verifies their semantic compatibility.
- **D. Incorrect.** The planner commit consumes the new field and does not add it to the adapter. `-x` changes traceability in the commit message, not the picked content.

Official references

- [Git cherry-pick 2.43](https://git-scm.com/docs/git-cherry-pick/2.43.0)

## I003 — C (2.1.d)

Source: [A125](infrastructure-as-code-b.md).

- **A. Incorrect.** This form restores from the index. The current release version is staged there.
- **B. Incorrect.** A detached checkout moves HEAD to the tag and switches the tree; it does not stage the ACL change for the release branch.
- **C. Correct.** The tree-ish selects the tag, and the pathspec limits the update to the one template in the index and worktree. HEAD and the unstaged note remain as they were.
- **D. Incorrect.** The tag selects the desired version, but updating only the worktree leaves the change unstaged.

Official references

- [Git checkout 2.43, path restore forms](https://git-scm.com/docs/git-checkout/2.43.0)
- [Git restore 2.43, staged and worktree targets](https://git-scm.com/docs/git-restore/2.43.0)

## I004 — D (2.1.e)

Source: [A126](infrastructure-as-code-b.md).

- **A. Incorrect.** A merge has more than one parent; Git requires a mainline selection for this revert.
- **B. Incorrect.** The second parent is the feature tip. Using it treats that tree as the mainline, so the inversion is relative to the wrong baseline.
- **C. Incorrect.** This reverses the inventory change the release needs to retain.
- **D. Correct.** Parent 1 is the pre-merge mainline. Reverting relative to it generates an inverse of what the merge introduced on that branch. Later unrelated inventory edits stay in place.

Official references

- [Git revert 2.43, mainline selection](https://git-scm.com/docs/git-revert/2.43.0)

## I005 — A (2.2)

Source: [A127](infrastructure-as-code-b.md).

- **A. Correct.** Both jobs become scheduling dependencies. Only the renderer supplies the file, and the `needs` entry requests its download.
- **B. Incorrect.** The scheduling is correct but the only needed file is on the renderer. Disabling the renderer's artifact download leaves the file absent.
- **C. Incorrect.** This retrieves the file but permits prevalidation to start without the linter's result.
- **D. Incorrect.** A job's artifact paths publish files from its own workspace. That setting cannot retrieve a file from the renderer.

Official references

- [GitLab CI/CD YAML, needs:artifacts](https://docs.gitlab.com/ci/yaml/#needsartifacts)

## I006 — C (2.2)

Source: [A128](infrastructure-as-code-b.md).

- **A. Incorrect.** GitLab evaluates workflow rules to decide whether it creates a pipeline. Job rules cannot admit a pipeline that workflow excluded.
- **B. Incorrect.** The workflow would now admit tag pipelines but lose the intended branch pipelines.
- **C. Correct.** `CI_COMMIT_BRANCH` is present in branch pipelines, while `CI_COMMIT_TAG` is present for the tag pipeline. The two workflow rules admit both.
- **D. Incorrect.** Runner tags select eligible executors for jobs that already exist. They do not select Git refs.

Official references

- [GitLab workflow rules](https://docs.gitlab.com/ci/yaml/workflow/)
- [GitLab predefined CI/CD variables](https://docs.gitlab.com/ci/variables/predefined_variables/)

## I007 — C (2.3.a)

Source: [A161](infrastructure-as-code-c.md).

- **A. Incorrect.** Variable masking affects applicable job log output. The value serialized in the JSON artifact remains available to artifact readers.
- **B. Incorrect.** Publishing the secret separately still gives artifact readers access to it. The issue is credential distribution through the build.
- **C. Correct.** The build can render nonsecret intent without device access. Only the authorized job that connects to the controller receives the runtime credential.
- **D. Incorrect.** Removing trace output does not withdraw a previously published artifact, and the static build has no need for a live token.

Official references

- [GitLab CI/CD variables, masked variables](https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable)
- [GitLab job artifacts](https://docs.gitlab.com/ci/jobs/job_artifacts/)

## I008 — D (2.3.b)

Source: [A132](infrastructure-as-code-b.md).

- **A. Incorrect.** Devices on a shared management domain still collide when their names differ. This key would miss sw17 and sw18.
- **B. Incorrect.** Global uniqueness also rejects this fixture but would wrongly exclude reuse between isolated management domains.
- **C. Incorrect.** Array element uniqueness compares whole objects. Distinct names make the sw17 and sw18 objects different even though they claim one address.
- **D. Correct.** The tuple scopes uniqueness to the routing domain. It identifies the sw17–sw18 collision while permitting the lab address reuse.

Official references

- [Python 3.12 mapping types and tuple keys](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict)
- [JSON Schema validation vocabulary, uniqueItems](https://json-schema.org/draft/2020-12/json-schema-validation#name-uniqueitems)

## I009 — A, C (2.3.c)

Source: [A107](infrastructure-as-code-a.md).

- **A. Correct.** Retrieving the original artifact eliminates a second render against changed inputs and makes the reviewed payload available to deploy.
- **B. Incorrect.** A matching first line gives no evidence that the rest of the candidate equals the approved bytes.
- **C. Correct.** The mandatory gate must have passed for the payload. Digest comparison before using the artifact detects a different payload at deploy time.
- **D. Incorrect.** Recording a replacement afterward leaves the original authorization problem unresolved.
- **E. Incorrect.** Runner selection supplies no immutable artifact identity and imposes no constraint on external inventory changes.

Official references

- [GitLab job artifacts, fetching artifact files](https://docs.gitlab.com/ci/jobs/job_artifacts/#fetching-artifacts)
- [Python 3.12 hashlib, file digests](https://docs.python.org/3.12/library/hashlib.html#file-hashing)

## I010 — B, D (2.3.d)

Source: [A108](infrastructure-as-code-a.md).

- **A. Incorrect.** A manual promotion would still be eligible despite a failed optional job. It does not enforce the gate.
- **B. Correct.** A normal failing postcheck blocks later on-success stages. This makes actual neighbor recovery part of the success condition.
- **C. Incorrect.** This makes promotion eligible after failed earlier stages, which violates the canary rule.
- **D. Correct.** The artifact upload runs for successful and failing exits under this setting. The failed neighbor evidence remains available for recovery.
- **E. Incorrect.** Expiration on a different job does not change whether the postcheck uploads evidence on failure.

Official references

- [GitLab CI/CD YAML, allow_failure](https://docs.gitlab.com/ci/yaml/#allow_failure)
- [GitLab CI/CD YAML, artifacts:when](https://docs.gitlab.com/ci/yaml/#artifactswhen)

## I011 — D (2.4)

Source: [A137](infrastructure-as-code-b.md).

- **A. Incorrect.** The topology already names the requested definition. Naming it again does not install a VM image or its definition.
- **B. Incorrect.** The server could start a different software release, which fails the required reproduction constraint.
- **C. Incorrect.** IOSv is a different platform. Matching interface labels cannot provide the required Catalyst 8000V behavior and release.
- **D. Correct.** The image definition links the required virtual machine image to a compatible node definition. Installing it gives the server the image the topology expects.

Official references

- [Cisco Modeling Labs documentation, node and image definitions](https://developer.cisco.com/docs/modeling-labs/)
- [Cisco CML client node image definition model](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)

## I012 — C (2.4)

Source: [A168](infrastructure-as-code-c.md).

- **A. Incorrect.** The lab state indicates the lab was started. The transcript shows that authenticated command execution is still unavailable soon after.
- **B. Incorrect.** A node can be booted before the management service accepts sessions. The evidence would still be incomplete.
- **C. Correct.** The gates verify both the simulator and the conditions required by the actual test. An overall deadline bounds the job if either never becomes ready.
- **D. Incorrect.** Management access is independent of BGP convergence. The exhibited neighbor is still in Active, before Established.

Official references

- [Cisco CML client, node runtime state markers](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)
- [RFC 4271 §8.2.2, BGP finite state machine](https://www.rfc-editor.org/rfc/rfc4271.html#section-8.2.2)

## I013 — A (2.5)

Source: [A172](infrastructure-as-code-c.md).

- **A. Correct.** The flag removes the project's declared nonexternal named volume. Compose excludes external volumes from removal, so cml-captures remains available.
- **B. Incorrect.** The containers and project network are removed, but the named work volume survives and would be reused.
- **C. Incorrect.** Removing stopped service containers leaves named volume work intact.
- **D. Incorrect.** Restart preserves the service and its volumes. The lab would still be running with the same state.

Official references

- [Docker Compose down, volume lifecycle](https://docs.docker.com/reference/cli/docker/compose/down/)

## I014 — C (2.5)

Source: [A173](infrastructure-as-code-c.md).

- **A. Incorrect.** Declaring a dependency sets startup ordering. It does not define the hostname `database`.
- **B. Incorrect.** Publishing a port changes host reachability but does not add the missing alias on the project network.
- **C. Correct.** A network alias belongs to a service on the specified network. Assigning it to postgres makes database resolve to that service for peers.
- **D. Incorrect.** That would make database resolve to the reporter itself, the wrong endpoint.

Official references

- [Docker Compose services, links](https://docs.docker.com/reference/compose-file/services/#links)
- [Docker Compose services, aliases](https://docs.docker.com/reference/compose-file/services/#aliases)

## I015 — A (2.6)

Source: [A115](infrastructure-as-code-a.md).

- **A. Correct.** The filters enforce approved site and lifecycle status. ID 31 has the required address and ID 33 produces an explicit missing-data result without becoming a target.
- **B. Incorrect.** Global status and address filtering includes a different site. Deduplicating by name can select the wrong edge01.
- **C. Incorrect.** ID 32 is still planned. Its assigned primary address supplies connectivity data but does not authorize deployment.
- **D. Incorrect.** NetBox object IDs do not encode network addresses. Inferring a missing primary address could configure another device.

Official references

- [NetBox devices, identifiers and primary IP addresses](https://netbox.readthedocs.io/en/stable/models/dcim/device/)
- [NetBox REST API, retrieving objects](https://netbox.readthedocs.io/en/stable/integrations/rest-api/)
- [Python 3.12 ipaddress interface host addresses](https://docs.python.org/3.12/library/ipaddress.html#interface-objects)

## I016 — B (2.6)

Source: [A116](infrastructure-as-code-a.md).

- **A. Incorrect.** The working configuration is an observation. Updating NetBox based on the latest read would erase approved intent without review.
- **B. Correct.** This preserves both inputs for a reviewer to determine what happened and choose the appropriate remediation.
- **C. Incorrect.** NetBox supplies the intended value, but changing the device requires separate review. The discovery job has read-only authority.
- **D. Incorrect.** The collection succeeded. Repeating it cannot reconcile a real difference and suppressing it would lose evidence.

Official references

- [NetBox documentation, intended state and network source of truth](https://netbox.readthedocs.io/en/stable/introduction/)
- [NetBox VLAN model](https://netbox.readthedocs.io/en/stable/models/ipam/vlan/)

## I017 — B (2.7)

Source: [A120](infrastructure-as-code-a.md).

- **A. Incorrect.** YAML syntax checks permit the key. The model declares a leaf named vlan-label, so strict validation rejects the undeclared label.
- **B. Correct.** The edit aligns the input with the YANG leaf while preserving its string value. The qualified top-level container name already uses the module name.
- **C. Incorrect.** Removing the input field might make the remainder valid, but the label value would be lost.
- **D. Incorrect.** RFC 7951 namespace qualifiers use the module name. The YANG source prefix cv does not repair the unknown leaf.

Official references

- [RFC 7951 §4, names and namespaces](https://www.rfc-editor.org/rfc/rfc7951.html#section-4)
- [RFC 7950 §7.6, YANG leaf statements](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6)

## I018 — D (2.7)

Source: [A148](infrastructure-as-code-b.md).

- **A. Incorrect.** A bare JSON null does not have the representation RFC 7951 defines for a YANG empty leaf.
- **B. Incorrect.** A boolean true encodes a YANG boolean. This leaf carries presence and has type empty.
- **C. Incorrect.** The array must contain exactly one null. An array with no elements is unrelated to the specified scalar encoding.
- **D. Correct.** RFC 7951 represents a present YANG empty leaf as the single-element array [null]. Omission instead represents absence of this optional leaf.

Official references

- [RFC 7951 §6.9, the empty type](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9)

## I019 — B (2.5)

Source: [A113](infrastructure-as-code-a.md).

- **A. Incorrect.** Down without -v does not remove declared named volumes.
- **B. Correct.** The project volume survives and is mounted again.
- **C. Incorrect.** Down removes the service containers.
- **D. Incorrect.** Image removal requires an explicit option.

Official reference: https://docs.docker.com/reference/cli/docker/compose/down/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I020 — A, C (2.3.a)

Source: [A131](infrastructure-as-code-b.md).

- **A. Correct.** A trusted manifest binds the expected bytes.
- **B. Incorrect.** An attacker can replace both artifact and unsigned digest.
- **C. Correct.** Signature verification authenticates the manifest under the stated trust model.
- **D. Incorrect.** A short commit identifier is not authentication.

Official reference: https://slsa.dev/spec/v1.0/provenance

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I021 — C (2.4)

Source: [A138](infrastructure-as-code-b.md).

- **A. Incorrect.** Link state does not prove the intended forwarding behavior.
- **B. Incorrect.** Adjacency alone does not guarantee a particular prefix.
- **C. Correct.** The measured result fails a required invariant.
- **D. Incorrect.** The test ran and produced evidence.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I022 — D (2.6)

Source: [A143](infrastructure-as-code-b.md).

- **A. Incorrect.** Result ordering is not authorization.
- **B. Incorrect.** The other site is outside scope.
- **C. Incorrect.** Numerical order has no authorization meaning.
- **D. Correct.** Stable ID and site scope satisfy the explicit approval.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I023 — A (2.6)

Source: [A145](infrastructure-as-code-b.md).

- **A. Correct.** Separates nonsecret inventory data from runtime credentials.
- **B. Incorrect.** Base64 is reversible encoding.
- **C. Incorrect.** Renaming does not protect contents.
- **D. Incorrect.** Masking job logs does not sanitize artifact bytes.

Official reference: https://docs.gitlab.com/ci/variables/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I024 — A, C (2.3.c)

Source: [A163](infrastructure-as-code-c.md).

- **A. Correct.** The limit intersects the play's hosts with sw02.
- **B. Incorrect.** Serial limits batch size, not total scope.
- **C. Correct.** Host-list verification checks the actual selected target.
- **D. Incorrect.** Forks limits concurrency rather than authorization.

Official reference: https://docs.ansible.com/ansible/latest/cli/ansible-playbook.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I025 — B (2.4)

Source: [A167](infrastructure-as-code-c.md).

- **A. Incorrect.** Violates the explicit isolation constraint.
- **B. Correct.** Exercises both negative and restoration paths with bounded scope.
- **C. Incorrect.** Does not execute failure logic.
- **D. Incorrect.** Without a baseline the test cannot attribute the outcome to the injected fault.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I026 — C (2.6)

Source: [A176](infrastructure-as-code-c.md).

- **A. Incorrect.** A partial page is not the full inventory.
- **B. Incorrect.** 503 is a failed retrieval, not absence evidence.
- **C. Correct.** The failure prevents a complete absence assertion.
- **D. Incorrect.** This discards previous evidence and risks destructive reconciliation.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I027 — D (2.1.c)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Only the index is restored.
- **B. Incorrect.** The staged change is removed from the index.
- **C. Incorrect.** No --worktree flag was supplied.
- **D. Correct.** With --staged the default source is HEAD and the working tree is unchanged.

Official reference: https://git-scm.com/docs/git-restore

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I028 — A (2.1.b)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Skip omits the current commit and resumes the sequence.
- **B. Incorrect.** Abort returns to the pre-sequence state.
- **C. Incorrect.** Quit clears sequencer state without continuing the sequence.
- **D. Incorrect.** Reset changes HEAD and does not express skipping the conflict.

Official reference: https://git-scm.com/docs/git-cherry-pick

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I029 — B (2.2)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** That changes failure behavior of deploy itself.
- **B. Correct.** An optional need can be absent; when present it remains a dependency.
- **C. Incorrect.** Always can bypass a failed required gate.
- **D. Incorrect.** Artifact selection does not allow a missing dependency.

Official reference: https://docs.gitlab.com/ci/yaml/#needsoptional

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I030 — C (2.2)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Rules are evaluated in order until the first match.
- **B. Incorrect.** Later rules are not evaluated after a match.
- **C. Correct.** The main rule matches and when: never excludes this job.
- **D. Incorrect.** Job rules do not delete the entire pipeline.

Official reference: https://docs.gitlab.com/ci/jobs/job_rules/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I031 — A, D (2.5)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Service DNS and the container port address the peer.
- **B. Incorrect.** Container loopback is not host loopback.
- **C. Incorrect.** Remote loopback addresses that remote host itself.
- **D. Correct.** The publication binds host loopback port 9000.

Official reference: https://docs.docker.com/compose/how-tos/networking/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I032 — B (2.5)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Bind mounts do not merge files.
- **B. Correct.** The mounted file obscures the image path and ro prevents container-side writes through it.
- **C. Incorrect.** Read-only does not disable mounting.
- **D. Incorrect.** A runtime mount does not build an image layer.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I033 — C (2.7)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Below the restricted range.
- **B. Incorrect.** Above the restricted range.
- **C. Correct.** Within range and encoded as a JSON number.
- **D. Incorrect.** uint16 is not encoded as a JSON string.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.2.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I034 — D (2.7)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** User ordering need not follow key order.
- **B. Incorrect.** Each entry still requires its key.
- **C. Incorrect.** RFC 7951 encodes lists as arrays.
- **D. Correct.** Preserving sequence and unique keys respects both model constraints.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-5.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I035 — A (2.7)

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The JSON boolean false is explicit and valid.
- **B. Incorrect.** A string does not encode a YANG boolean.
- **C. Incorrect.** A number is not a boolean encoding.
- **D. Incorrect.** Omission does not explicitly disable and the model has a true default.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.


## I036 — B (2.3.b)

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Normalization changes the approved-byte contract.
- **B. Correct.** The bytes differ and the digest check detects that difference in this fixture.
- **C. Incorrect.** Line count is not byte equality.
- **D. Incorrect.** Visual similarity does not meet the stated control.

Official reference: https://docs.python.org/3.12/library/hashlib.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.
