# Infrastructure as Code — exhibit-driven assessment

Illustrative exhibits for AUTOCOR v2 objectives. Answer counts are stated per item. See the [separate explanations](infrastructure-as-code-exhibits-key.md).

## I001

Refer to the exhibit. Git 2.43, no other changed or conflicted paths. A change request requires the approved VLAN name `VOICE-ACCESS` while preserving the subnet from `main`. The engineer has resolved the working-tree file and validation of that file passes. The team requires inspection of the staged resolution before creating the merge commit.

```console
$ git status --short
UU intent/vlan210.yml
```

```yaml
# intent/vlan210.yml after manual resolution
vlan_id: 210
name: VOICE-ACCESS
subnet: 192.0.2.0/27
```

Which sequence records this file as the conflict resolution and completes the merge? (Choose one.)

A. `git commit -am 'Resolve VLAN rename'` before inspecting the staged result.
B. `git add intent/vlan210.yml`, `git diff --cached -- intent/vlan210.yml`, then `git merge --continue`.
C. `git checkout --theirs -- intent/vlan210.yml`, `git add intent/vlan210.yml`, then `git merge --continue`.
D. `git reset HEAD -- intent/vlan210.yml`, then `git merge --continue`.

## I002

Refer to the exhibit. Git 2.43 and Python 3.12. A release branch needs a planner fix. The team has approved backporting both `e9661b0` and its prerequisite `ab43c11`, and confirms both apply cleanly on release. No experimental controller changes are approved.

```console
$ git log --oneline release..develop
a6a5664 Switch canary to experimental controller
e9661b0 Use site slug to scope planner calls
ab43c11 Add site_slug to the inventory adapter

$ git cherry-pick e9661b0
[release 5d38b15] Use site slug to scope planner calls
$ python -m pytest -q
E   KeyError: 'site_slug'
1 failed, 16 passed
```

How should the engineer resolve the failure on the current release branch? (Choose one.)

A. Run `git cherry-pick --continue` to complete the pending planner pick.
B. Merge `develop` into release to pick up the missing field.
C. Cherry-pick `ab43c11` into release, then rerun the planner tests against the backported pair.
D. Cherry-pick `e9661b0` again with `-x` to replay the missing field introduction.

## I003

Refer to the exhibit. Git 2.43. A release engineer is on `release` and wants to restore only the approved ACL template from `v2.4.1`, staging it for the next commit. The operator note must stay on disk as an unstaged edit. The template is tracked and differs from the tag.

```console
$ git status --short --branch
## release
 M notes/operator.md
$ git diff HEAD v2.4.1 -- templates/edge-acl.j2
-  permit tcp 192.0.2.0/24 any eq 443
+  permit tcp 192.0.2.0/26 any eq 443
```

Which command meets the scope and staging requirements? (Choose one.)

A. `git checkout -- templates/edge-acl.j2`
B. `git checkout --detach v2.4.1`
C. `git checkout v2.4.1 -- templates/edge-acl.j2`
D. `git restore --source=v2.4.1 --worktree -- templates/edge-acl.j2`

## I004

Refer to the exhibit. Git 2.43, branch `main` is shared and the working tree is clean. The merge introduced an ACL that failed an operational check. A later commit delivered independent inventory changes. Reversal must preserve those inventory changes and retain shared history. Assume the revert applies without conflicts.

```console
$ git log -3 --format='%h %s' --first-parent
f5d20fa Add active-site inventory
c2e4a6a Merge proposed ACL
884c01e Update DNS resolver list
$ git rev-list --parents -n 1 c2e4a6a
c2e4a6a9c191afdbf3955d16cccaf170af1af607 884c01e187ef990a52cb5f78f2d9fbbd1bdd2099 f4c1f7f098bc7ccb18796621f4bac28dd0f77d2d
```

Which command creates the intended reversal from the current HEAD? (Choose one.)

A. `git revert c2e4a6a`
B. `git revert -m 2 c2e4a6a`
C. `git revert f5d20fa`
D. `git revert -m 1 c2e4a6a`

## I005

Refer to the exhibit. GitLab 17.11 using disposable Docker executors. The renderer produces `out/intent.json` successfully, and the artifact browser confirms the current job uploaded it. The linter needs no input artifact. Prevalidation must wait for both jobs but download artifacts only from render.

```yaml
# .gitlab-ci.yml excerpt
render:
  stage: build
  script: ["./render.sh out/intent.json"]
  artifacts:
    paths: ["out/intent.json"]
lint:
  stage: build
  script: ["./lint.sh"]
prevalidate:
  stage: test
  needs:
    - lint
  script: ["./prevalidate.sh out/intent.json"]
```

```text
./prevalidate.sh: out/intent.json: No such file or directory
ERROR: Job failed: exit code 1
```

Which replacement for `prevalidate.needs` meets both requirements on a fresh runner? (Choose one.)

A. List `render` with `artifacts: true` and `lint` with `artifacts: false`.
B. List `render` with `artifacts: false` and `lint` with `artifacts: true`.
C. List only `render` with `artifacts: true`.
D. List only `lint` and add `out/intent.json` to `prevalidate`'s own artifact paths.

## I006

Refer to the exhibit. GitLab 17.11. Branch commits and pushes of `v2.4.1` should each create a pipeline. No jobs exist for a push of that tag. The test job has no job-level rules and eligible runners are available.

```yaml
# .gitlab-ci.yml
workflow:
  rules:
    - if: '$CI_COMMIT_BRANCH'
test_intent:
  script: ["python -m pytest -q"]
```

Which change enables both branch and tag pipelines under this configuration? (Choose one.)

A. Add a `CI_COMMIT_TAG` rule only to `test_intent`.
B. Replace `CI_COMMIT_BRANCH` with `CI_COMMIT_TAG` in the workflow.
C. Add a `CI_COMMIT_TAG` rule to `workflow.rules` while keeping the branch rule.
D. Add a GitLab runner tag named `v2.4.1` to the runner and job.

## I007

Refer to the exhibit. GitLab 17.11 and Python 3.12. A merge-request build renders static VLAN intent for review. The renderer can operate entirely from repository fixtures, and the actual connection is made only by an approved deployment runner. Reviewers have access to job artifacts.

```yaml
# .gitlab-ci.yml excerpt
build:
  stage: build
  script:
    - python tools/render.py inventory.yml out/intent.json
  artifacts:
    paths: [out/intent.json]
```

```json
{
  "device": "dist-04",
  "vlans": [{"id": 210, "name": "VOICE"}],
  "connection": {"credential": "REDACTED"}
}
```

Which change makes the build artifact publishable while still letting the approved deployment runner authenticate? (Choose one.)

A. Keep the connection field and mask the job variable in GitLab.
B. Move the credential itself to a separate file and publish that file unencrypted as another artifact.
C. Remove authentication data from the renderer's output and give only the authorized deployment job a scoped runtime credential.
D. Let the review build fetch a live controller token and remove it from the job trace after artifact upload.

## I008

Refer to the exhibit. The pipeline prevalidates Python 3.12 inventory for addresses on a shared management routing domain. Every `mgmt_ip` is already a canonical IPv4 address. Addresses may be reused in distinct routing domains. The file passes YAML and per-device schema checks.

```yaml
# inventory.yml
devices:
  - name: sw17
    routing_domain: CAMPUS-MGMT
    mgmt_ip: 192.0.2.21
  - name: sw18
    routing_domain: CAMPUS-MGMT
    mgmt_ip: 192.0.2.21
  - name: lab-sw01
    routing_domain: LAB-MGMT
    mgmt_ip: 192.0.2.21
```

Which check blocks this deployment while preserving permitted reuse? (Choose one.)

A. Reject a collision only if both device name and address repeat.
B. Enforce global uniqueness for `mgmt_ip` across all devices.
C. Validate again with a JSON Schema `uniqueItems` check on the array of complete device objects.
D. Build an index by `(routing_domain, mgmt_ip)` and reject if distinct devices claim the same tuple.

## I009

Refer to the exhibit. GitLab 17.11. Build renders intent from a revisioned inventory service. Prevalidation checks the output for the current pipeline and succeeds. The inventory service advances its revision before deploy. Assume the build service and its artifact store are trusted. Approval covers the exact reviewed bytes.

```text
build       inventory revision=b72  file=out/intent.json  sha256=4d85…a1
prevalidate artifact=build/12941   sha256=4d85…a1        result=passed
deploy      inventory revision=b73  file=out/intent.json  sha256=9b73…d6
```

Which two changes make deploy apply the authorized payload? (Choose two.)

A. Use the exact build artifact from this pipeline and skip rendering in deploy.
B. Redeploy the revision b73 output whenever the first line of the JSON is unchanged.
C. Wait for mandatory prevalidation and compare the bytes to the approved digest before applying.
D. Publish the deploy job's new renderer output as an artifact after applying it.
E. Run the deploy job on the same runner tag as build.

## I010

Refer to the exhibit. GitLab 17.11 deploys to one IOS XE 17.12 canary. `apply` checks configuration delivery. `check-ospf` is a read-only project script whose exit status is zero once both required neighbors reach FULL and nonzero if the approved 60-second deadline expires. All jobs shown use default `when: on_success` except where specified. The pipeline must gate promotion and preserve evidence even when the postcheck fails.

```yaml
# .gitlab-ci.yml excerpt
stages: [deploy, verify, promote]
deploy:
  stage: deploy
  script: ["./apply canary01"]
postcheck:
  stage: verify
  allow_failure: true
  script: ["./check-ospf canary01 --deadline 60 --output evidence.json"]
  artifacts:
    paths: [evidence.json]
promote:
  stage: promote
  script: ["./apply access-fleet"]
```

```text
canary01 apply: success
required neighbor 192.0.2.5: FULL
required neighbor 192.0.2.6: EXSTART after deadline
postcheck wrote evidence.json; exit=1
```

Which two changes enforce the stated canary gate and retain the failed evidence? (Choose two.)

A. Keep `allow_failure: true` and mark the promote job as manual.
B. Remove `allow_failure: true` from `postcheck`.
C. Set `when: always` on the `promote` job.
D. Set `when: always` under `postcheck.artifacts`.
E. Add an artifacts expiration to `deploy`.

## I011

Refer to the exhibit. Cisco Modeling Labs 2.8. A topology from a test server is being made reproducible on the team's CI server. The following excerpts show the imported node properties and the locally installed image definitions. The test explicitly requires Catalyst 8000V image 17.12.04a, which the team is licensed to use.

```json
{
  "label": "edge-fixture",
  "node_definition": "cat8000v",
  "image_definition": "cat8000v-17-12-04a"
}
```

```text
CI server image definitions
NODE DEFINITION  IMAGE DEFINITION ID
cat8000v         cat8000v-17-09-05a
iosv             iosv-159-3-m9

Node staging diagnostic
edge-fixture: requested image definition cat8000v-17-12-04a not installed
```

Which change meets the reproduction requirement? (Choose one.)

A. Add `image_definition: cat8000v-17-12-04a` to the topology again and reimport it.
B. Change the image definition to the installed 17.09.05a build because the node definition matches.
C. Replace the Catalyst 8000V node with the installed IOSv node and retain the interface labels.
D. Install the approved 17.12.04a image and a matching image definition under `cat8000v`, then use that definition for the node.

## I012

Refer to the exhibit. Cisco Modeling Labs 2.8. A CI harness starts a fresh pair of isolated routers. The permitted test time is 90 seconds. The first validation sends a show command over SSH and checks that the fixture has exchanged its baseline BGP prefixes. The fixture below combines CML observations and probe results at seconds 0, 7 and 22.

```text
00s  begin lab start
07s  lab=STARTED router=BOOTED ssh=connection_refused
22s  lab=STARTED router=BOOTED ssh=ready bgp_peer=Active
```

Which harness behavior supplies the evidence needed to start the validation? (Choose one.)

A. Proceed with the operational comparison when CML first reports `STARTED`.
B. Wait for `BOOTED` and run the comparison even if SSH is still unavailable.
C. Poll for the needed CML node states, successful authenticated SSH, and the required Established BGP session within the overall deadline. Fail on deadline and retain the observations.
D. Open SSH at 22 seconds and mark the baseline route check passed since the management path responds.

## I013

Refer to the exhibit. Docker Engine 27 and Compose v2.32. A lab owner is resetting a disposable topology. `work` contains disposable generated state. `cml-captures` already exists outside the project and contains retained captures. This project owns no other persistent data.

```yaml
# compose.yaml
services:
  runner:
    image: alpine:3.20
    command: ["sleep", "3600"]
    volumes:
      - work:/work
      - captures:/captures:ro
volumes:
  work: {}
  captures:
    external: true
    name: cml-captures
```

Which operation stops the lab, clears the generated state and preserves the external captures? (Choose one.)

A. `docker compose down --volumes`
B. `docker compose down`
C. `docker compose rm --stop`
D. `docker compose restart --no-deps runner`

## I014

Refer to the exhibit. Docker Engine 27 and Compose v2.32. The application still uses the hostname `database`. The team is removing legacy `links`. The server's valid credentials are supplied by its environment file. Both services should remain on the same project network, and the application may not be modified. Startup is handled separately with bounded connection retries.

```yaml
# compose.yaml
services:
  postgres:
    image: postgres:16-alpine
    env_file: postgres.env
  reporter:
    image: example.net/netops/reporter:2.3
    environment:
      DB_HOST: database
    links:
      - postgres:database
```

Which replacement preserves the application's hostname on the shared network? (Choose one.)

A. Remove `links` and add `depends_on: [postgres]` to `reporter`.
B. Remove `links` and publish `5432:5432` on `postgres`.
C. Remove `links` and configure `database` as a network alias on `postgres` under the shared `default` network.
D. Remove `links` and configure `database` as a network alias on `reporter` under the shared `default` network.

## I015

Refer to the exhibit. NetBox 4.2 and Python 3.12. A signed change specifies active inventory from site ID 14 only. The JSON exhibit shows selected fields from all four records in the returned page. The generated deployment targets must carry a NetBox device ID and the host portion of an assigned primary IPv4 address.

```json
{
  "count": 4,
  "next": null,
  "previous": null,
  "results": [
    {"id": 31, "name": "edge01", "site": {"id": 14},
     "status": {"value": "active"}, "primary_ip4": {"address": "192.0.2.31/24"}},
    {"id": 32, "name": "edge02", "site": {"id": 14},
     "status": {"value": "planned"}, "primary_ip4": {"address": "192.0.2.32/24"}},
    {"id": 45, "name": "edge01", "site": {"id": 21},
     "status": {"value": "active"}, "primary_ip4": {"address": "192.0.2.45/24"}},
    {"id": 33, "name": "edge03", "site": {"id": 14},
     "status": {"value": "active"}, "primary_ip4": null}
  ]
}
```

Which processing rule produces only authorized, usable targets without hiding missing inventory data? (Choose one.)

A. Require site ID 14, active status and an assigned primary IPv4 address. Key eligible entries by ID and extract each host with `ip_interface(address).ip`. Emit ID 31 at `192.0.2.31` and report ID 33 as missing required data.
B. Select every active record with a primary IPv4 address and deduplicate by hostname.
C. Require site ID 14 and an assigned primary IPv4 address. Accept both ID 31 and ID 32.
D. Require site ID 14 and active status. Use address 192.0.2.33 for ID 33 because its last octet matches the device ID.

## I016

Refer to the exhibit. NetBox 4.2 and IOS XE 17.12. NetBox is authoritative for the name of VLAN 210 at site 14, and the change process requires review for every remediation. Discovery is read-only. The run completed all reads successfully and produced the following normalized comparison.

```json
{
  "site_id": 14,
  "device_id": 31,
  "vlan": {
    "id": 210,
    "netbox_name": "VOICE",
    "observed_name": "VOICE-MIGRATION"
  },
  "collection_complete": true
}
```

What should the workflow do with the difference? (Choose one.)

A. Write `VOICE-MIGRATION` into NetBox automatically because live state is newer.
B. Record the drift with both values and submit a proposed change for review while keeping the discovered observation separate from intended data.
C. Apply `VOICE` to the switch immediately because NetBox owns the name.
D. Drop the sample as an incomplete record and retry until the two names match.

## I017

Refer to the exhibit. An intent generator loads YAML 1.2 and converts its data into an RFC 7951 instance. It then validates it against the fictional YANG 1.1 module below. Local policy requires strict schema validation and every supplied label to survive conversion. No vendor augments are loaded.

```yang
module campus-vlans {
  yang-version 1.1;
  namespace "urn:example:campus-vlans";
  prefix cv;
  container service {
    leaf vlan-id { type uint16; }
    leaf vlan-label { type string; }
  }
}
```

```yaml
# intent.yml
campus-vlans:service:
  vlan-id: 210
  label: VOICE
```

Which action preserves the label and produces a valid instance for this model? (Choose one.)

A. Serialize the YAML unchanged to JSON because the YAML parser succeeded.
B. Rename `label` to `vlan-label` and validate the converted instance against `campus-vlans`.
C. Remove `label` before schema validation so unknown members do not cause an error.
D. Change the top-level name to `cv:service` and retain `label`.

## I018

Refer to the exhibit. An intent renderer targets RFC 7951 JSON for a fictional YANG 1.1 switch model. The model enables change logging when `log-changes` is present. The renderer must turn the feature on while preserving the other valid entries.

```yang
module port-profile {
  yang-version 1.1;
  namespace "urn:example:port-profile";
  prefix pp;
  container profile {
    leaf vlan-id { type uint16; }
    leaf log-changes { type empty; }
  }
}
```

```json
{"port-profile:profile": {"vlan-id": 210}}
```

Which member should the renderer add inside `port-profile:profile`? (Choose one.)

A. `"log-changes": null`
B. `"log-changes": true`
C. `"log-changes": []`
D. `"log-changes": [null]`

## I019

Refer to the exhibit. Assume Docker Compose v2.27. The named volume is declared by this project, is not external, and is mounted at /var/lib/postgresql/data. No other process deletes it.

```yaml
services:
  db:
    image: postgres:16
    volumes:
      - dbdata:/var/lib/postgresql/data
volumes:
  dbdata: {}
```

After docker compose down followed by docker compose up -d with the same project name, what normally happens? (Choose one.)

A. The named volume is automatically deleted.
B. The existing named volume is reused, preserving data written there.
C. The stopped container remains and is restarted unchanged.
D. The image is automatically removed.


## I020

Refer to the exhibit. Assume GitLab 17.11; an authorized build produces rendered bytes and a manifest. An attacker can modify both in transit, but cannot sign with the trusted build key.

```json
{"commit":"8b7a3c1","artifact":"intent.json","sha256":"<digest>","signature":null}
```

Which two controls establish integrity and provenance against this threat? (Choose two.)

A. Compare the artifact digest to the value in a verified signed manifest.
B. Accept any digest stored beside the artifact.
C. Verify the manifest signature against an independently trusted build identity.
D. Trust the manifest because the commit string has seven characters.


## I021

Refer to the exhibit. Assume CML 2.x; the two virtual routers are connected. The OSPF experiment requires adjacency and successful reachability to the peer loopback.

```text
R1 Gi0/1 up/up
R2 Gi0/1 up/up
R1 neighbor: FULL
R1 route to 10.2.2.2/32: absent
R1 ping 10.2.2.2: 0/5
```

Which result should the CI test report? (Choose one.)

A. Pass because both interfaces are up.
B. Pass because FULL implies every required route exists.
C. Fail the reachability invariant; inspect advertised prefixes and routing evidence.
D. Mark the test skipped because the nodes started.


## I022

Refer to the exhibit. Assume NetBox 4.x. The approved site ID is 8 and the approved device ID is 31. The name is only a display label.

```json
{"results":[{"id":31,"name":"edge01","site":{"id":8}},{"id":32,"name":"edge01","site":{"id":9}}]}
```

Which lookup guards the target identity most directly? (Choose one.)

A. Select the first edge01 returned.
B. Select all objects named edge01.
C. Select the object with the largest ID.
D. Retrieve device ID 31 and verify site ID 8 before generating inventory.


## I023

Refer to the exhibit. Assume Ansible-core 2.17 and GitLab 17.11. Inventory is published to a broadly readable artifact; credentials are available via an approved runtime secret provider.

```yaml
all:
  hosts:
    r1:
      ansible_host: 192.0.2.10
      ansible_user: deploy
      ansible_password: EXAMPLE_SECRET
```

Which change keeps inventory useful without publishing the credential? (Choose one.)

A. Remove ansible_password from the artifact and inject the secret at execution using the approved provider.
B. Base64-encode ansible_password in the artifact.
C. Rename ansible_password to password_b64 and retain it.
D. Mark the CI variable masked but still render its value into this artifact.


## I024

Refer to the exhibit. Assume Ansible-core 2.17. Approved canary is exactly sw02. Inventory contains the three hosts shown; no alias or group has the same name as sw02.

```text
[distribution]
sw01
sw02
sw03
Play hosts: distribution
Approved canary: sw02
```

Which two actions enforce the approved first deployment scope? (Choose two.)

A. Run the play with --limit sw02.
B. Use serial: 1 alone.
C. Verify the resolved host list with --list-hosts and the same limit before execution.
D. Set forks=1 and deploy all hosts.


## I025

Refer to the exhibit. Assume CML 2.x. An isolated disposable lab has a working OSPF baseline. Recovery logic must be tested against one deliberately introduced link failure, without touching production.

```text
baseline: adjacency FULL
fault: disable one owned virtual link
expected: gate fails and recovery restores baseline
scope: lab ID L17 only
```

Which sequence provides the strongest controlled test? (Choose one.)

A. Disable a production link for realism.
B. Assert baseline, inject the authorized lab fault, assert failure handling, restore the link, verify baseline, and clean up the owned lab.
C. Start the lab and assume the failure branch works.
D. Inject the fault without checking the initial topology.


## I026

Refer to the exhibit. Assume NetBox 4.x. The reconciler requires a complete successful snapshot before it may propose deletions. It uses a stable, unchanged inventory during the run.

```json
{"page1":{"status":200,"ids":[11,12],"next":"/api/dcim/devices/?offset=2"},"page2":{"status":503},"previous_snapshot":[11,12,13]}
```

What is the correct result for ID 13? (Choose one.)

A. Propose deletion because it was absent on page 1.
B. Mark deleted because page 2 returned no usable body.
C. Mark current snapshot incomplete and ID 13's current presence unknown; retry within policy or abort.
D. Replace the previous snapshot with [11,12] and proceed.


## I027

Refer to the exhibit. Assume Git 2.43. HEAD contains the original configuration. A change to inventory.yml is staged; a second change to that same file is unstaged. Other paths are unaffected.

```console
$ git status --short
MM inventory.yml
$ git restore --staged inventory.yml
```

Which state results? (Choose one.)

A. Both modifications are discarded.
B. The first change stays staged.
C. The working-tree file reverts to HEAD.
D. The index returns to HEAD for inventory.yml; both modifications remain in the working-tree file.


## I028

Refer to the exhibit. Assume Git 2.43. A cherry-pick has stopped at a conflict. The repository was clean before starting it. The engineer wants to omit the conflicting commit but continue applying the rest of the original sequence.

```console
$ git cherry-pick a111111 b222222 c333333
[a111111 applied]
error: could not apply b222222
```

Which command expresses the stated intent? (Choose one.)

A. git cherry-pick --skip
B. git cherry-pick --abort
C. git cherry-pick --quit
D. git reset --soft HEAD~1


## I029

Refer to the exhibit. Assume GitLab 17.11. The pipeline must be created even when optional docs_check is omitted by its rules. When it exists, deploy must wait for it and must not deploy if it fails. A mandatory build always exists.

```yaml
deploy:
  stage: deploy
  needs:
    - job: build
    - job: docs_check
  script: [python deploy.py]
```

Which modification allows the conditional dependency without weakening its failure behavior when present? (Choose one.)

A. Set deploy allow_failure: true.
B. Set optional: true on the docs_check needs entry.
C. Remove both needs entries and set when: always.
D. Set artifacts: false on docs_check.


## I030

Refer to the exhibit. Assume GitLab 17.11. This job's rules are evaluated in order. The current pipeline source is push and branch is main. The goal is to determine whether the job is added.

```yaml
deploy:
  script: [python deploy.py]
  rules:
    - if: '$CI_COMMIT_BRANCH == "main"'
      when: never
    - if: '$CI_PIPELINE_SOURCE == "push"'
      when: on_success
```

What happens? (Choose one.)

A. Both matching rules are combined and deployment runs.
B. The later push rule overrides the first.
C. The first matching rule excludes the job.
D. The pipeline itself is always deleted.


## I031

Refer to the exhibit. Assume Docker Compose v2.27. The container listens on TCP 8080. Host loopback publishing is intentional. Both services share the default Compose network.

```yaml
services:
  api:
    image: example/api:2
    ports:
      - "127.0.0.1:9000:8080"
  client:
    image: example/client:2
```

Which two destinations are appropriate under the stated networking setup? (Choose two.)

A. From client, api:8080.
B. From client, localhost:9000.
C. From a different host, 127.0.0.1:9000 on that different host.
D. From the Docker host, 127.0.0.1:9000.


## I032

Refer to the exhibit. Assume Docker Compose v2.27. A service uses a read-only bind mount of a host configuration file; the application's container image has a file at the same path.

```yaml
services:
  collector:
    image: example/collector:1
    volumes:
      - ./config.yml:/etc/collector/config.yml:ro
```

Which statement describes the container's access to that path? (Choose one.)

A. The image file and host file are automatically merged.
B. The host file is exposed at the container path and the mount prevents writes through that mount.
C. The container always sees the image file because the mount is read-only.
D. The host file is copied permanently into a new image layer.


## I033

Refer to the exhibit. Assume YANG 1.1. The illustrative model requires a value in range 1..4094, even though the base type supports more values. RFC 7951 JSON encoding applies.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  leaf vlan-id {
    type uint16 { range "1..4094"; }
  }
}
```

Which JSON instance is valid? (Choose one.)

A. {"lab:vlan-id":0}
B. {"lab:vlan-id":4095}
C. {"lab:vlan-id":4094}
D. {"lab:vlan-id":"4094"}


## I034

Refer to the exhibit. Assume YANG 1.1. The model declares a list with ordered-by user. The application must preserve policy rule order, not sort by key.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  list rule {
    key "id";
    ordered-by user;
    leaf id { type uint16; }
    leaf action { type string; }
  }
}
```

Which statement about the JSON array is correct? (Choose one.)

A. Entries must be sorted numerically by id.
B. The key is optional if the position is known.
C. The array must be replaced by an object keyed by id.
D. Array order represents the user-specified list ordering; unique keys remain required.


## I035

Refer to the exhibit. Assume YANG 1.1. The example is a complete model. Default values are used according to YANG semantics; the question concerns validation of an explicitly present enabled value.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  leaf enabled {
    type boolean;
    default "true";
  }
}
```

Which JSON instance explicitly disables the feature? (Choose one.)

A. {"lab:enabled":false}
B. {"lab:enabled":"false"}
C. {"lab:enabled":0}
D. {}


## I036

Refer to the exhibit. Assume Python 3.12. A predeployment check compares exact bytes against a signed approved digest. The approved file uses LF line endings; the regenerated file uses CRLF. The approved scope is byte identity, not semantic equivalence.

```python
import hashlib
approved = b"vlan 40\n"
candidate = b"vlan 40\r\n"
same = hashlib.sha256(approved).digest() == hashlib.sha256(candidate).digest()
```

Which gate behavior is appropriate? (Choose one.)

A. Normalize the file after approval and report exact identity.
B. Reject the candidate unless separately approved; the differing bytes do not meet the required identity check.
C. Compare only the number of logical lines.
D. Ignore the digest because the text appears similar.
