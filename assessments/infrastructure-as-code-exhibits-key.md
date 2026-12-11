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
