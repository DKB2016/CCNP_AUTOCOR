# Infrastructure as Code — self-contained study bank

90 original practice items for AUTOCOR v2 domain 2. Answer each question before opening its explanation. IDs, exhibits, answers, rationale and official references are preserved from the existing professional banks. Exhibits are illustrative; this consolidation is not independent technical acceptance.

## Z031

Refer to the exhibit. A collector in a Linux Docker Engine 27 environment must reach an HTTP gateway. Assume Docker Compose v2.32, the implicit default network, NGINX listening on port 80, and no custom DNS or host-gateway mapping. The host has other clients that still need the published port.

```yaml
# compose.yaml
services:
  gateway:
    image: nginx:1.27-alpine
    ports:
      - "8080:80"
  collector:
    image: curlimages/curl:8.11.1
    entrypoint: ["sleep", "3600"]
```

Which URL should `docker compose exec collector curl` request over the Compose network? (Choose one.)

A. `http://localhost:8080/`
B. `http://gateway:8080/`
C. `http://localhost:80/`
D. `http://gateway:80/`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.5

Source: [A139](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Inside the collector, loopback refers to the collector. The 8080 publication belongs to the Docker host.
- **B. Incorrect.** The service name resolves to the gateway container. That container listens on 80; 8080 is the host-side port.
- **C. Incorrect.** Port 80 is correct at the gateway. Collector loopback still targets the wrong container.
- **D. Correct.** Compose DNS resolves `gateway` on the shared network and peers connect directly to its listening container port, 80.

Official references

- [Docker Compose networking, container and host ports](https://docs.docker.com/compose/how-tos/networking/)

</details>

---

## Z032

Refer to the exhibit. The gateway exports a decoded interface sample from the fictional YANG 1.1 module shown below. Its RFC 7951 validator must preserve the exact `rx-octets` value 9007199254740993 and encode `if-index` 12 according to its type. The object is a top-level module-qualified `port-sample`.

```yang
module link-stats {
  yang-version 1.1;
  namespace "urn:example:link-stats";
  prefix ls;
  container port-sample {
    config false;
    leaf if-index { type uint32; }
    leaf rx-octets { type uint64; }
  }
}
```

Which pair of JSON member values can the gateway emit inside that object? (Choose one.)

A. `"if-index": "12", "rx-octets": "9007199254740993"`
B. `"if-index": 12, "rx-octets": "9007199254740993"`
C. `"if-index": 12, "rx-octets": 9007199254740993`
D. `"if-index": "12", "rx-octets": 9007199254740993`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.7

Source: [A147](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The counter encoding is correct. A YANG `uint32` must be a JSON number.
- **B. Correct.** RFC 7951 encodes `uint32` as a JSON number and `uint64` as a quoted decimal string. The string also preserves every digit in clients using binary64 for JSON numbers.
- **C. Incorrect.** The `uint64` numeric token violates the encoding rule and may also be rounded by a binary64 decoder.
- **D. Incorrect.** Both members use the wrong JSON token type for their YANG integer types.

Official references

- [RFC 7951 §6.1, numeric types](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1)

</details>

---

## Z033

Refer to the exhibit. A reviewer wants to commit the VLAN intent separately and keep the incident note on disk for later edits. Assume Git 2.43, a non-unborn branch, both files tracked in `HEAD`, and the following illustrative short status immediately after staging both edits.

```console
$ git status --short
M  intent/vlans.yml
M  notes/incident.md
```

Which command leaves only `intent/vlans.yml` staged while retaining the incident note edits? (Choose one.)

A. `git restore --worktree -- notes/incident.md`
B. `git reset --mixed HEAD`
C. `git restore --staged -- notes/incident.md`
D. `git restore --source=HEAD --staged --worktree -- notes/incident.md`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.c

Source: [A154](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The default source for worktree-only restore is the index, which already holds the edited note. It leaves the note staged.
- **B. Incorrect.** A mixed reset to `HEAD` copies `HEAD` into the entire index. The working-tree edits survive, but the VLAN edit also becomes unstaged.
- **C. Correct.** With `--staged` alone the default source is `HEAD`. The path limits the index change to the note while preserving its working-tree edit.
- **D. Incorrect.** This restores the note from `HEAD` in both the index and the working tree, discarding the note's edits.

Official references

- [Git 2.43 git-restore manual](https://git-scm.com/docs/git-restore/2.43.0)
- [Git 2.43 git-reset manual](https://git-scm.com/docs/git-reset/2.43.0)

</details>

---

## Z034

Refer to the exhibit. Two pipelines in one GitLab 17.11 project can deploy to the same router at the same time. Assume every writer uses this job in the same project, with a canonical `TARGET_DEVICE` ID and a plan tied to the pre-state digest. Different device deployments should be able to overlap.

```yaml
# .gitlab-ci.yml excerpt
deploy:
  stage: deploy
  parallel:
    matrix:
      - TARGET_DEVICE: [edge01, edge02]
  script:
    - ./deploy-device "$TARGET_DEVICE" "plans/$TARGET_DEVICE.json"
```

Which two changes together prevent overlapping writes to one device and reject a plan that became stale while waiting? (Choose two.)

A. Set job-level `resource_group: "router-$TARGET_DEVICE"` on the deploy job.
B. Set `interruptible: false` on every matrix instance.
C. Refresh and verify the plan's pre-state digest in the deploy script before applying, after the job acquires its resource group.
D. Verify the live digest in a separate earlier job and pass along its result.
E. Add a single resource group called `routers` for every device deployment.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.3.c

Source: [A133](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** GitLab queues jobs with the same resource-group key across pipelines in the project. The expanded device ID allows different devices to use separate groups.
- **B. Incorrect.** Interruptibility controls cancellation behavior. It does not serialize jobs.
- **C. Correct.** The check runs while the per-device lock is held. An earlier job could have updated the device while this job waited, so the script must compare against the newly observed pre-state.
- **D. Incorrect.** Another deployment can change the pre-state between an earlier check and the deploy job acquiring the group.
- **E. Incorrect.** One shared group serializes different devices as well, violating the parallelism requirement.

Official references

- [GitLab 17.11 resource groups](https://archives.docs.gitlab.com/17.11/ci/resource_groups/)
- [GitLab 17.11 CI/CD YAML, resource_group](https://archives.docs.gitlab.com/17.11/ci/yaml/#resource_group)

</details>

---

## Z049

Refer to the exhibit. Git 2.43. Clean working tree; feature has three commits not present on main, with no merge conflicts. The team wants one reviewed commit on main without recording the feature branch as a merge parent.

```text
$ git switch main
$ git log --oneline --graph --all
* c3c3333 (feature) fix VLAN schema
* b2b2222 add VLAN validation
* a1a1111 add VLAN intent
* 1111111 (HEAD -> main) baseline
```

Which operation produces the desired history? (Choose one.)

A. git merge --no-ff feature

B. git cherry-pick a1a1111 b2b2222 c3c3333

C. git merge --squash feature; review the staged diff, then git commit

D. git merge --ff-only feature

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.a

Source: [A091](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Creates a merge commit with both histories as parents.
- **B. Incorrect.** Creates three separate commits.
- **C. Correct.** Squash prepares the combined change in the index; an explicit commit records a single ordinary commit.
- **D. Incorrect.** Fast-forward retains the three feature commits in main history.

Official references: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z050

Refer to the exhibit. Git 2.43. The fix commit is independent of the preceding development changes and applies cleanly to release. Both branches have a common baseline. The current branch is release with a clean tree.

```text
$ git log --oneline development
f00d123 fix inventory timeout
ab12000 add experimental controller
e120000 baseline
$ git log --oneline release
c120000 release metadata
e120000 baseline
```

Which action brings only the timeout fix onto release as a new commit? (Choose one.)

A. git merge development

B. git reset --hard development

C. git checkout development

D. git cherry-pick f00d123

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.1.b

Source: [A094](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Merging also incorporates the experimental controller commit.
- **B. Incorrect.** Resets release to the development tip including the experimental change.
- **C. Incorrect.** Switching branches does not integrate a fix into release.
- **D. Correct.** Cherry-pick applies the selected commit's change to release.

Official references: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z051

Refer to the exhibit. Git 2.43. Local feature branch, no push and no uncommitted changes. The last commit modifies only vlans.yml. The engineer wants to amend the contents before creating a replacement commit, retaining the changes staged.

```text
$ git log --oneline -2
a120001 (HEAD -> vlan-intent) add VLAN 210
a120000 baseline
$ git status --short
# no output
$ git show --stat HEAD
 vlans.yml | 2 ++
```

Which command moves HEAD to the baseline while leaving the last commit's changes staged? (Choose one.)

A. git reset --soft HEAD~1

B. git reset --mixed HEAD~1

C. git reset --hard HEAD~1

D. git revert --no-edit HEAD

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.1.c

Source: [A096](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Soft reset moves the branch pointer without changing index or working tree.
- **B. Incorrect.** Mixed reset also resets the index, leaving the changes unstaged.
- **C. Incorrect.** Hard reset discards the tracked differences from index and working tree.
- **D. Incorrect.** Revert adds an inverse commit rather than moving HEAD to its parent.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z052

Refer to the exhibit. Git 2.43. Main has already been pushed and colleagues have based work on it. The tip introduces an incorrect VLAN intent. No later commit depends on that change. The team prohibits rewriting shared history.

```text
$ git log --oneline -2
b120001 (HEAD -> main, origin/main) change voice VLAN to 999
b120000 approved voice VLAN 30
$ git status --short
# no output
```

Which action restores the prior intent while preserving the shared commit history? (Choose one.)

A. git reset --hard HEAD~1; git push --force

B. git reset --soft HEAD~1; git push

C. git revert --no-edit b120001; review and push the new commit

D. git checkout b120000; git push origin main

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.e

Source: [A100](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Force push rewrites shared history.
- **B. Incorrect.** Soft reset rewinds the branch and retains changes staged; a normal push cannot fast-forward remote main.
- **C. Correct.** Revert creates an inverse commit and preserves both historical commits.
- **D. Incorrect.** Checking out the old commit detaches HEAD without updating the main branch.

Official references: https://git-scm.com/docs/git-revert/2.43.0

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z053

Refer to the exhibit. Docker Compose v2.30. The API exits if Redis is not ready at startup. Both services use the default Compose network. Redis can take several seconds to accept commands; the redis image includes redis-cli.

```yaml
services:
  cache:
    image: redis:7.4-alpine
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 2s
      timeout: 1s
      retries: 15
  api:
    image: lab-api:1.0
    environment:
      REDIS_HOST: cache
    depends_on:
      - cache
```

Which replacement of the API depends_on field requires Compose to wait for the cache health check before starting the API? (Choose one.)

A. depends_on: {cache: {condition: service_started}}

B. depends_on: {cache: {condition: service_healthy}}

C. depends_on: {cache: {condition: service_completed_successfully}}

D. Remove depends_on and add restart: unless-stopped to cache.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.5

Source: [A114](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Started does not guarantee health readiness.
- **B. Correct.** Compose waits for a dependency marked service_healthy to pass its health check.
- **C. Incorrect.** Redis is a long-running service, not a completed initialization job.
- **D. Incorrect.** A cache restart policy does not establish the required API startup condition.

Official references: https://docs.docker.com/compose/how-tos/startup-order/

Exhibit is illustrative; runtime validation pending.

</details>

---

## Z083

Refer to the exhibit. Git 2.43 uses default merge settings. The release policy requires a two-parent integration commit even when the branch can fast-forward. The worktree is clean.

```console
$ git log --all --graph --oneline --decorate
* 7c0a221 (feature) Add VLAN validation
* 8f2b123 Add VLAN intent
* 9a3c456 (HEAD -> main) Baseline
```

Which command integrates both feature commits and satisfies the policy? (Choose one.)

A. `git merge --ff-only feature`
B. `git merge --no-ff feature`
C. `git merge --squash feature && git commit -m integration`
D. `git reset --hard feature`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.1.a

Source: [A121](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Fast-forward moves main to the feature tip without a merge commit.
- **B. Correct.** --no-ff creates a merge commit even when main is an ancestor of feature.
- **C. Incorrect.** Squash records an ordinary single-parent commit.
- **D. Incorrect.** Reset moves the branch pointer without recording integration ancestry.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z084

Refer to the exhibit. Git 2.43 is backporting a single approved ACL fix. The engineer has edited the conflicted file to the desired resolution but has not staged it. No other files are modified.

```console
$ git status --short
UU templates/acl.j2
$ git status
You are currently cherry-picking commit 7c0a221.
  (fix conflicts and run "git cherry-pick --continue")
```

Which sequence records the resolved backport and completes the existing operation? (Choose one.)

A. `git cherry-pick --skip`
B. `git cherry-pick --abort`
C. `git add templates/acl.j2 && git cherry-pick --continue`
D. `git checkout --theirs templates/acl.j2 && git add templates/acl.j2 && git cherry-pick --continue`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.b

Source: [A123](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Skip omits the selected commit.
- **B. Incorrect.** Abort restores the pre-operation state.
- **C. Correct.** Adding the resolved file clears its unmerged index entries; continue completes the pick.
- **D. Incorrect.** Checking out the incoming side overwrites the engineer's reviewed resolution.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z085

Refer to the exhibit. Docker Engine 27 and Compose v2 run a renderer. The image contains /app/templates/base.j2. The host directory ./overrides exists but is empty. The renderer must retain the image templates and read optional overrides from /app/overrides.

```yaml
services:
  renderer:
    image: local/renderer:1.0
    volumes:
      - ./overrides:/app/templates:ro
```

```console
$ docker compose run --rm renderer ls -A /app/templates
```

The illustrated command produces no entries. Which change meets the requirement? (Choose one.)

A. Remove the :ro suffix.
B. Add a depends_on entry for the renderer.
C. Rebuild the image with the same template files and retain the mount.
D. Change the mount target to /app/overrides and recreate the container.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.5

Source: [A140](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Read-only controls writes, not whether the mount obscures image files.
- **B. Incorrect.** Startup ordering cannot change mount visibility.
- **C. Incorrect.** The same bind mount still obscures the rebuilt directory.
- **D. Correct.** Moving the mount preserves the image directory and exposes the separate host override directory.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/#bind-mounting-over-existing-data

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z086

Refer to the exhibit. Docker Engine 27 builds an image from python:3.12-slim. collector.py is a long-running foreground service with no daemonization. It starts successfully when run directly. The container must remain running while the collector runs and expose its exit status.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY collector.py .
CMD ["sh", "-c", "python collector.py &"]
```

Which replacement CMD meets the requirement? (Choose one.)

A. `CMD ["python", "collector.py"]`
B. `CMD ["sh", "-c", "python collector.py & exit 0"]`
C. `CMD ["sh", "-c", "python collector.py & sleep 5"]`
D. `CMD ["sh", "-c", "python collector.py & tail -f /dev/null"]`

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.5

Source: [A141](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** The exec-form command makes the foreground collector the main container process, so its lifetime and exit status govern the container.
- **B. Incorrect.** The shell exits immediately.
- **C. Incorrect.** The shell lifetime is bounded by sleep rather than the collector.
- **D. Incorrect.** Tail can keep the container running after the collector fails and does not propagate its exit status.

Official reference: https://docs.docker.com/reference/dockerfile/#cmd

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z087

Refer to the exhibit. Compose v2 runs two independent projects on one Docker Engine. An administrator has already created the bridge network shared-telemetry. Only the collector and dashboard should join it; each project's other services must remain on its default network.

```yaml
# collector project's compose.yaml
services:
  collector:
    image: local/collector:1.0
  database:
    image: postgres:16
# dashboard project has dashboard and cache services
```

Which configuration strategy satisfies the requirement? (Choose one.)

A. Declare a nonexternal network called shared-telemetry in both projects and attach every service.
B. In both projects declare a network with external: true and name: shared-telemetry; attach only collector or dashboard to it in addition to default.
C. Publish all service ports on the host and leave both projects on their default networks.
D. Set network_mode: host on both projects' services.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.5

Source: [A142](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Project-scoped networks are separate by default and attaching every service violates isolation.
- **B. Correct.** Both projects reference the existing external network; explicit membership limits shared connectivity to the selected services while retaining their default-network access.
- **C. Incorrect.** Host port publication does not join the selected services to the shared bridge.
- **D. Incorrect.** Host networking bypasses the requested bridge isolation.

Official reference: https://docs.docker.com/compose/how-tos/networking/#use-an-existing-network

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z088

Refer to the exhibit. A YANG 1.1 validator checks a complete configuration datastore encoded according to RFC 7951. No other constraints or defaults apply. The presence container is explicitly instantiated.

```yang
module edge-intent {
  yang-version 1.1;
  namespace "urn:example:edge-intent";
  prefix ei;
  container routing {
    presence "Enable routing";
    leaf router-id {
      type string;
      mandatory true;
    }
  }
}
```

```json
{"edge-intent:routing": {}}
```

Which change preserves the enabled routing intent and passes the shown schema? (Choose one.)

A. Replace the empty object with null.
B. Remove the routing container.
C. Add "router-id": "192.0.2.1" inside the routing object.
D. Add "ei:router-id": "192.0.2.1" at the JSON root.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.7

Source: [A149](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A container is encoded as an object, not null.
- **B. Incorrect.** Omitting the presence container disables the requested feature.
- **C. Correct.** The instantiated presence container requires its mandatory child, and the supplied string satisfies the declared type.
- **D. Incorrect.** The leaf belongs inside routing; the YANG prefix is also not the RFC 7951 module-name qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6.5

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z089

Refer to the exhibit. Git 2.43. The release branch and main are public. The selected fix applies without conflicts. The release audit requires the original commit ID in the new commit message, without merging unrelated main changes.

```console
$ git switch release/17.15
$ git log main -1 --oneline
8f1a2b3 Fix VLAN validation
```

Which command meets the audit requirement? (Choose one.)

A. git cherry-pick -x 8f1a2b3
B. git cherry-pick --no-commit 8f1a2b3
C. git merge main
D. git cherry-pick --signoff 8f1a2b3

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.1.b

Source: [A153](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The -x option appends the original commit reference to the new commit message for a conflict-free pick.
- **B. Incorrect.** This applies changes without creating the required commit.
- **C. Incorrect.** This integrates branch history, potentially including unrelated changes.
- **D. Incorrect.** Signoff adds a Signed-off-by trailer, not the original commit reference.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z090

Refer to the exhibit. GitLab 17.x. The project has only the two eligible project runners shown below; both are online, accept this unprotected branch, and have free capacity. The job requires both tags because it needs the RHEL network environment.

```text
Job tags: [rhel9, network]
Runner A tags: [rhel9, docker]
Runner B tags: [network, ubuntu]
Job status: pending (no matching runner)
```

Which change allows the job to run while preserving the environment requirement? (Choose one.)

A. Increase the pip timeout.
B. Remove the network tag from the job.
C. Register an eligible RHEL 9 runner with network access and both required tags.
D. Set allow_failure: true.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.2

Source: [A157](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The job has not started, so pip is not involved.
- **B. Incorrect.** This drops a required environment constraint.
- **C. Correct.** GitLab requires a runner to have every job tag; the new runner satisfies both requirements.
- **D. Incorrect.** This changes failure handling, not runner matching.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/#a-runner-and-a-job-have-multiple-tags

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z091

Refer to the exhibit. Docker Compose v2, Linux Docker Engine 27, bridge networks. No host networking or proxy is configured. The worker needs external connectivity; the database must have only the isolated network.

```yaml
services:
  worker:
    image: example/worker:1
    networks: [backend, uplink]
  db:
    image: postgres:16
    networks: [backend]
networks:
  backend:
    internal: true
  uplink: {}
```

Which connectivity conclusion follows from the network configuration? (Choose one.)

A. Neither service can communicate with the other.
B. The database gains external connectivity because the worker has two networks.
C. The worker loses external connectivity on every network.
D. The worker can reach the database over backend and can use uplink for external connectivity.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.5

Source: [A170](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Both services share backend.
- **B. Incorrect.** Network membership is per service; the worker does not automatically route database traffic externally.
- **C. Incorrect.** The internal setting applies to backend, not uplink.
- **D. Correct.** The shared internal bridge supports service communication, and the worker also belongs to a noninternal bridge.

Official reference: https://docs.docker.com/reference/compose-file/networks/#internal

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z092

Refer to the exhibit. YANG 1.1, RFC 7951 JSON. A complete configuration datastore is validated against the following module. The operator wants DHCP only.

```yang
module edge-address {
  yang-version 1.1;
  namespace "urn:example:edge-address";
  prefix ea;
  container interface {
    choice addressing {
      mandatory true;
      case dynamic {
        leaf dhcp { type empty; }
      }
      case fixed {
        leaf static-ip { type string; }
      }
    }
  }
}
```

Which JSON instance satisfies the schema and the operator's intent? (Choose one.)

A. {"edge-address:interface":{"dhcp":[null],"static-ip":"192.0.2.10"}}
B. {"edge-address:interface":{"dhcp":[null]}}
C. {"edge-address:interface":{}}
D. {"edge-address:interface":{"static-ip":"192.0.2.10"}}

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.7

Source: [A179](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The two leaves belong to mutually exclusive cases.
- **B. Correct.** The dynamic case alone is selected; the empty leaf uses the RFC 7951 encoding.
- **C. Incorrect.** Neither case is selected, violating the mandatory choice.
- **D. Incorrect.** The fixed case is valid but does not satisfy DHCP intent.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.9

JSON encoding: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z093

Refer to the exhibit. Git 2.43. A merge conflict has been resolved and staged. Before committing, the reviewer needs to inspect the exact staged change relative to the current branch tip.

```console
$ git status --short
M  inventory.yml
$ git diff
$ git diff --name-only
```

Which command displays the staged patch? (Choose one.)

A. git diff --cached
B. git diff HEAD --name-only
C. git diff --check
D. git status --short

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.1.a

Source: [A122](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Compares the index with HEAD and displays the patch.
- **B. Incorrect.** Lists paths rather than the patch.
- **C. Incorrect.** Checks unstaged changes for whitespace errors.
- **D. Incorrect.** Reports status rather than the patch.

Official references: https://git-scm.com/docs/git-diff/2.43.0

</details>

---

## Z094

Refer to the exhibit. Git 2.43. The working tree is clean. An engineer must inspect the old release without moving the main branch or creating a new branch.

```console
$ git branch --show-current
main
$ git tag --list
v1.0
v2.0
```

Which command meets the requirement? (Choose one.)

A. git reset --hard v1.0
B. git switch --detach v1.0
C. git switch -c audit v1.0
D. git revert v1.0

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.1.d

Source: [A155](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Moves the current branch.
- **B. Correct.** Detaches HEAD at the tag without moving main.
- **C. Incorrect.** Creates a new branch.
- **D. Incorrect.** Attempts an inverse commit on main.

Official references: https://git-scm.com/docs/git-switch/2.43.0

</details>

---

## Z095

Refer to the exhibit. Git 2.43. All commits are published on main. The rollback was erroneous and the original change must be restored without rewriting history. Assume no conflicts.

```console
$ git log -3 --oneline
c3c3c3c Update documentation
b2b2b2b Revert VLAN audit
 a1a1a1a Add VLAN audit
```

Which command restores the change while retaining the documentation commit? (Choose one.)

A. git reset --hard a1a1a1a
B. git revert a1a1a1a
C. git revert b2b2b2b
D. git checkout a1a1a1a

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.e

Source: [A156](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Moves main and discards later history from its tip.
- **B. Incorrect.** Attempts to invert the original change again.
- **C. Correct.** Inverts the rollback in a new commit.
- **D. Incorrect.** Detaches HEAD rather than restoring main.

Official references: https://git-scm.com/docs/git-revert/2.43.0

</details>

---

## Z096

Refer to the exhibit. YAML 1.2.2 and RFC 7951. An intent converter must reject ambiguous input before converting it to JSON. The two values below represent competing VLAN requests.

```yaml
interface:
  name: Ethernet1/1
  vlan: 120
  vlan: 220
```

Which preprocessing policy preserves the integrity of the intent? (Choose one.)

A. Always keep the first value.
B. Always keep the last value.
C. Convert both values into an array automatically.
D. Reject duplicate mapping keys before schema validation.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.7

Source: [A150](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Silently loses the second request.
- **B. Incorrect.** Silently loses the first request.
- **C. Incorrect.** Changes the data model without authorization.
- **D. Correct.** YAML mapping keys must be unique; reject ambiguity before conversion.

Official references: https://yaml.org/spec/1.2.2/#mapping

</details>

---

## Z097

Refer to the exhibit. YANG 1.1 and RFC 7951. The operator needs two VLAN records with the same VLAN ID at different sites. Validate the complete configuration against this module.

```yang
module site-vlan {
  yang-version 1.1;
  namespace "urn:example:site-vlan";
  prefix sv;
  list vlan {
    key "site id";
    leaf site { type string; }
    leaf id { type uint16; }
  }
}
```

Which pair of list entries is valid and meets the requirement? (Choose one.)

A. {"site":"east","id":120}, {"site":"west","id":120}
B. {"site":"east","id":120}, {"site":"east","id":120}
C. {"site":"east","id":120}, {"id":120}
D. {"site":"east","id":120}, {"site":"west","id":"120"}

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.7

Source: [A177](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The composite keys differ and both IDs are numeric.
- **B. Incorrect.** The complete key is duplicated.
- **C. Incorrect.** The second entry lacks a key leaf.
- **D. Incorrect.** RFC 7951 encodes uint16 as a JSON number, not a string.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.8.2
- https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1

</details>

---

## Z098

Refer to the exhibit. GitLab 17.x and Python 3.12. A job previously succeeded on a reused environment but fails on a fresh runner. The approved package index contains all required dependencies.

```yaml
test:
  image: python:3.12
  script:
    - python -c 'import yaml'
    - python validate.py
```

Which change makes the dependency contract explicit? (Choose one.)

A. Retry the job until it lands on a warm runner.
B. Add a reviewed requirements file containing PyYAML and install it before validation.
C. Set allow_failure: true.
D. Cache the previous job log.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.2

Source: [A129](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Relies on undeclared state.
- **B. Correct.** Installs the declared dependency in a clean environment.
- **C. Incorrect.** Masks the failure rather than resolving it.
- **D. Incorrect.** Logs do not install packages.

Official references: https://pip.pypa.io/en/stable/user_guide/#requirements-files

</details>

---

## Z099

Refer to the exhibit. Assume Git 2.43. The branch is private, initially clean, and the last commit modified only inventory.yml. The engineer wants to undo the commit while keeping its changes unstaged.

```console
$ git log -2 --oneline
b123456 Update inventory
a123456 Baseline
$ git status --short
```

Which command meets the requirement? (Choose one.)

A. git reset --soft HEAD~1
B. git reset --mixed HEAD~1
C. git reset --hard HEAD~1
D. git revert HEAD

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.1.c

Source: [A124](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Soft reset keeps the changes staged.
- **B. Correct.** Mixed reset moves HEAD and resets the index while retaining working-tree changes.
- **C. Incorrect.** Hard reset discards the tracked changes.
- **D. Incorrect.** Revert creates an inverse commit rather than retaining the edits unstaged.

Official reference: https://git-scm.com/docs/git-reset

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z100

Refer to the exhibit. Assume Git 2.43. The index contains the reviewed VLAN change; a later unstaged edit is unwanted. No other files need modification.

```console
$ git status --short
MM vlans.yml
$ git diff --cached -- vlans.yml
-  name: OLD
+  name: USERS
$ git diff -- vlans.yml
-  name: USERS
+  name: TEMP
```

Which command restores the reviewed working-tree version without changing the index? (Choose one.)

A. git checkout HEAD -- vlans.yml
B. git reset HEAD -- vlans.yml
C. git checkout -- vlans.yml
D. git checkout --ours -- vlans.yml

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.d

Source: [A098](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Explicit HEAD restores both index and working tree to the committed version.
- **B. Incorrect.** Path reset changes the index, not the working tree.
- **C. Correct.** With no tree argument checkout restores the working tree from the index.
- **D. Incorrect.** The ours selector is for unmerged index entries; this path is not unmerged.

Official reference: https://git-scm.com/docs/git-checkout

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z101

Refer to the exhibit. Assume Python 3.12 and pytest 8.x. The CI job invokes pytest directly without exit-code overrides.

```console
$ pytest -q tests/network
no tests ran in 0.01s
$ echo $?
5
```

What should the engineer investigate first? (Choose one.)

A. A failed assertion in a collected test
B. An interrupted test session
C. A successful suite with zero failures
D. Test discovery paths and naming conventions

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.2

Source: [A159](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Test failures normally return 1.
- **B. Incorrect.** Interruption normally returns 2.
- **C. Incorrect.** Exit 5 is not a successful suite.
- **D. Correct.** Exit 5 means no tests were collected; inspect discovery.

Official reference: https://docs.pytest.org/en/stable/reference/exit-codes.html

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z102

Refer to the exhibit. Assume Python 3.12 and CML 2.x. The adapter methods below are local wrappers, not literal CML SDK methods. Each run owns only the lab it creates; the wrapper returns its ID on success.

```python
lab_id = cml.create_lab(run_id)
cml.start_lab(lab_id)
assert cml.wait_ready(lab_id, timeout=120)
run_checks(lab_id)
cml.remove_owned_lab(lab_id, run_id)
```

Which change prevents a failed readiness assertion from bypassing cleanup? (Choose one.)

A. Wrap start, readiness and checks in try/finally; call ownership-checked cleanup in finally and report cleanup errors.
B. Delete every stopped lab before each run.
C. Catch AssertionError and report the run as successful.
D. Move cleanup immediately before run_checks.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.4

Source: [A169](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** Finally executes on ordinary exception unwinding and targets the owned lab.
- **B. Incorrect.** Other stopped labs may belong to other users.
- **C. Incorrect.** Suppressing failure does not guarantee cleanup.
- **D. Incorrect.** Removing the lab before checks invalidates the test.

Official reference: https://docs.python.org/3.12/tutorial/errors.html#defining-clean-up-actions

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

</details>

---

## Z103

Refer to the exhibit. Assume Git 2.43. A clean detached HEAD contains a new commit that must remain reachable before switching to main.

```console
$ git status --short --branch
## HEAD (no branch)
$ git log -1 --oneline
abc1234 Fix inventory
```

Which command creates a named reference to the current commit? (Choose one.)

A. git branch rescue HEAD
B. git branch rescue main
C. git checkout main
D. git reset --hard main

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.1.d

Source: [A099](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Creates a branch at the detached commit.
- **B. Incorrect.** Points at main instead.
- **C. Incorrect.** Switches away without naming the commit.
- **D. Incorrect.** Moves detached HEAD to main.

Official reference: https://git-scm.com/docs/git-branch

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z104

Refer to the exhibit. Assume GitLab 17.11. The only online runner accepts untagged jobs and has tag linux; no other runners exist.

```yaml
validate:
  tags: [network]
  script:
    - pytest
```

The job is pending with no trace. Which change addresses the demonstrated scheduling mismatch? (Choose one.)

A. Change pytest assertions.
B. Set artifacts:when to always.
C. Register an eligible runner with the network tag.
D. Increase Python recursion limit.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.2

Source: [A104](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** No test has started.
- **B. Incorrect.** Artifact collection happens after execution.
- **C. Correct.** The runner must match all requested tags.
- **D. Incorrect.** Python is not yet executing.

Official reference: https://docs.gitlab.com/ci/runners/configure_runners/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z105

Refer to the exhibit. Assume CML 2.x. A disposable IOS XE node has been stopped after a test. Its saved configuration must be removed before the next test; evidence has already been exported.

```text
Node: r1
State: STOPPED
Saved configuration: present
Next run: clean node state
```

Which lifecycle action is appropriate? (Choose one.)

A. Start the node again.
B. Wipe the stopped node before restarting.
C. Stop the already stopped node again.
D. Rename the node.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.4

Source: [A136](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Restart can retain state.
- **B. Correct.** Wipe resets node state; the scenario authorizes destructive reset.
- **C. Incorrect.** Stop does not wipe persistent state.
- **D. Incorrect.** Renaming does not reset state.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z106

Refer to the exhibit. Assume YANG 1.1 and RFC 7951. The server accepts configuration writes only. Both leaves are implemented.

```yang
container port {
  leaf description { type string; }
  leaf oper-up { config false; type boolean; }
}
```

Which member may be included in a configuration write to port? (Choose one.)

A. oper-up only
B. Both leaves
C. Neither leaf
D. description only

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.7

Source: [A178](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Operational state is not configuration.
- **B. Incorrect.** Includes a config false leaf.
- **C. Incorrect.** Description inherits config true.
- **D. Correct.** Description is writable configuration.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z107

Refer to the exhibit. Assume RFC 7951. Module acme-port defines the top-level container below. Its YANG prefix is ap.

```yang
module acme-port {
  namespace "urn:acme:port";
  prefix ap;
  container port {
    leaf name { type string; }
  }
}
```

Which JSON object correctly encodes the top-level container? (Choose one.)

A. {"ap:port":{"name":"eth0"}}
B. {"port":{"name":"eth0"}}
C. {"acme-port:port":{"name":"eth0"}}
D. {"urn:acme:port:port":{"name":"eth0"}}

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.7

Source: [A180](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** YANG prefix is not the JSON namespace identifier.
- **B. Incorrect.** Top-level member requires qualification.
- **C. Correct.** RFC 7951 uses the module name.
- **D. Incorrect.** Namespace URI is not the JSON qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z108

Refer to the exhibit. Assume Git 2.43. The repository was clean before an ordinary merge. The engineer has decided not to integrate the feature; no merge commit has been created.

```console
$ git merge feature/ospf
Auto-merging intent.yml
CONFLICT (content): Merge conflict in intent.yml
Automatic merge failed; fix conflicts and then commit the result.
$ git status --short
UU intent.yml
```

Which command restores the pre-merge state without discarding any preexisting work (none exists)? (Choose one.)

A. git merge --continue
B. git merge --abort
C. git revert HEAD
D. git reset --soft HEAD

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.1.a

Source: [A093](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Continues the merge rather than abandoning it.
- **B. Correct.** Aborts the in-progress merge and reconstructs the clean pre-merge state.
- **C. Incorrect.** Inverts a committed change, not an unfinished merge.
- **D. Incorrect.** Leaves the index and working tree untouched, including the conflict.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z109

Refer to the exhibit. Assume ansible-core 2.19 and GitLab 17.11. Two clean jobs use the same playbook and Python interpreter. Collection versions below are illustrative; the internal module example is not a Cisco module.

```text
Known-good job: acme.network 2.4.0
Failing job:    acme.network 3.0.0
Task: acme.network.device_apply
Error: Unsupported parameters: commit_mode
requirements.yml: version not constrained
```

Which action best establishes the cause before changing production automation? (Choose one.)

A. Increase the SSH timeout.
B. Replace commit_mode with an arbitrary new parameter.
C. Compare the installed module argument specifications and release notes, then reproduce using the known-good collection version.
D. Clear the device startup configuration.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.2

Source: [A102](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Argument validation fails independently of SSH timeout.
- **B. Incorrect.** An unverified parameter change can alter deployment semantics.
- **C. Correct.** The collection version changed; comparing module schemas and reproducing the prior version isolates that variable.
- **D. Incorrect.** The failure is in module argument validation, not device persistence.

Official reference: https://docs.ansible.com/ansible/latest/collections_guide/collections_installing.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z110

Refer to the exhibit. Assume GitLab 17.11, Bash 5.2. The runner executes the shown block with pipefail enabled; pytest returns 1. The report command returns 0. The report must still run on failed tests, and the job must fail.

```bash
# current job script
pytest -q || echo 'tests failed'
python report.py
```

Which replacement preserves the test failure while still generating the report? (Choose one.)

A. pytest -q || true; python report.py
B. pytest -q && python report.py
C. python report.py; pytest -q || echo done
D. rc=0; pytest -q || rc=$?; python report.py; exit "$rc"

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.2

Source: [A103](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Explicitly suppresses the test failure.
- **B. Incorrect.** Skips the report when tests fail.
- **C. Incorrect.** The final echo masks the test failure and the report precedes the tests.
- **D. Correct.** The OR-list captures pytest's status without immediate exit; the report runs and the final exit propagates the failure.

Official reference: https://www.gnu.org/software/bash/manual/html_node/Lists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z111

Refer to the exhibit. Assume Cisco Modeling Labs 2.x. A disposable routing test uses synthetic addresses and must never form an adjacency with the campus. The management path is separately provided. The shown topology is a conceptual inventory, not CML import syntax.

```text
r1 Gi0/1 ---- r2 Gi0/1
r2 Gi0/2 ---- external connector (bridged campus VLAN 40)
OSPF enabled on r2 Gi0/1 and Gi0/2
Test requirement: r1/r2 adjacency only
```

Which topology change directly removes the demonstrated unintended production adjacency path? (Choose one.)

A. Remove the external connector link; retain only isolated virtual test links.
B. Increase the OSPF hello interval on Gi0/2.
C. Change the CML lab title.
D. Leave the bridge and configure a higher OSPF cost on Gi0/2.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.4

Source: [A111](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Removes the Layer 2 path from the routing experiment to the campus while preserving the internal adjacency.
- **B. Incorrect.** A different timer is not a durable isolation boundary.
- **C. Incorrect.** Metadata does not change connectivity.
- **D. Incorrect.** Cost affects path selection, not whether a neighbor can form.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z112

Refer to the exhibit. Assume GitLab 17.11. A masked credential was transformed by a debug helper and appeared in a trace. Assume the credential is still valid and the trace was visible to other project users. The values below are synthetic placeholders.

```text
job: deploy
DEBUG: encoded_token=<reversible credential representation>
Credential status: active
Trace visibility: project members
```

Which immediate response addresses both the exposure and the remaining credential risk? (Choose one.)

A. Enable masking again and leave the existing token active.
B. Restrict access to the exposed trace, revoke or rotate the token, and remove the unsafe debug output.
C. Delete the local checkout only.
D. Move the same token to a different variable name.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.2

Source: [A130](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Masking does not revoke a credential already exposed.
- **B. Correct.** Containment limits further disclosure; revocation or rotation invalidates the leaked value, and removing the debug output prevents recurrence.
- **C. Incorrect.** Local deletion does not remove the remote trace or invalidate the credential.
- **D. Incorrect.** Renaming a variable changes neither the leaked value nor its validity.

Official reference: https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z113

Refer to the exhibit. Assume GitLab 17.11; IOS XE 17.15. A serial rollout stops after a failed postcheck. Captured pre-state exists per device, and the recovery policy requires confirming current state before restoring it.

```text
device   apply result    postcheck
sw01     changed         PASS
sw02     changed         FAIL
sw03     not started     N/A
Recovery authorization: changed devices only; verify current state first
```

Which response complies with the recovery policy? (Choose one.)

A. Restore every device, including sw03, using sw01's backup.
B. Continue the rollout and revisit the failure afterward.
C. Stop promotion, inspect sw01/sw02 actual state, and perform approved device-specific recovery where required.
D. Rerun deployment on all three without inspecting state.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.3.d

Source: [A134](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The policy excludes untouched devices and backups are device-specific.
- **B. Incorrect.** Promotion would expand the incident before recovery.
- **C. Correct.** It bounds the affected set, verifies actual changes, and uses approved per-device pre-state.
- **D. Incorrect.** Blind reapplication may worsen the fault and ignores the required inspection.

Official reference: https://docs.gitlab.com/ci/environments/deployment_safety/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z114

Refer to the exhibit. Assume IOS XE 17.15. An automation controller uses SSH from 192.0.2.10 to a router's dedicated management interface. The candidate ACL would be applied inbound there. Assume normal ordered IPv4 ACL evaluation and no other management route.

```text
ip access-list extended MGMT-IN
 10 deny tcp host 192.0.2.10 any eq 22
 20 permit ip any any
!
interface GigabitEthernet0
 ip access-group MGMT-IN in
```

Which prevalidation decision is justified? (Choose one.)

A. Approve because line 20 permits all IP.
B. Approve because SSH encrypts traffic.
C. Apply now and depend on the same SSH path for rollback.
D. Reject the candidate as written; correct the management permit and verify an independent recovery path before deployment.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.3.b

Source: [A162](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The earlier matching deny takes precedence.
- **B. Incorrect.** Encryption does not bypass an IP ACL.
- **C. Incorrect.** The candidate can sever the same path needed for recovery.
- **D. Correct.** It identifies the explicit lockout and requires a validated alternative before change.

Official reference: https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z115

Refer to the exhibit. Assume CML 2.x. The deployment target is a virtual IOS XE router. The engineer reused interface intent from a physical platform; the test topology's link labels and authenticated device output are shown.

```text
Approved virtual link: r1 GigabitEthernet2 <-> r2 GigabitEthernet2
Physical intent: GigabitEthernet1/0/48
r1# show ip interface brief
Interface              IP-Address      Status  Protocol
GigabitEthernet1       192.0.2.11      up      up
GigabitEthernet2       unassigned      up      up
```

Which action preserves the test intent without assuming physical interface numbering? (Choose one.)

A. Map the approved virtual link to GigabitEthernet2 and regenerate/validate the candidate.
B. Use GigabitEthernet1 because it appears first.
C. Keep GigabitEthernet1/0/48 because the operating-system family is the same.
D. Configure every discovered interface with the same point-to-point address.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.4

Source: [A166](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The topology and device evidence agree on the actual test interface.
- **B. Incorrect.** The first interface is not the approved virtual link and already has an address.
- **C. Incorrect.** Interface numbering differs by platform and is not guaranteed by OS family.
- **D. Incorrect.** This exceeds scope and introduces address collisions.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z116

Refer to the exhibit. Assume NetBox 4.x and Python 3.12. The pipeline deploys only an approved source-of-truth snapshot. Both digests are computed from the same deterministic serialization of relevant intent; the deployment has not started.

```text
Approval record:
  device_id: 57
  intent_digest: sha256:111...111
Fresh NetBox read:
  device_id: 57
  intent_digest: sha256:222...222
Policy: deploy only reviewed snapshot; changed intent requires reapproval
```

Which action enforces the approval boundary? (Choose one.)

A. Deploy the old payload because the device ID matches.
B. Abort before writing, regenerate the candidate and obtain approval for the new digest.
C. Replace the approval digest automatically.
D. Deploy the fresh payload because NetBox is authoritative.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.6

Source: [A174](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Stable identity does not establish that the approved intent remains current.
- **B. Correct.** The digest mismatch shows the relevant intent changed; reapproval restores the required link between intent and authorization.
- **C. Incorrect.** Editing the approval record bypasses review.
- **D. Incorrect.** Source-of-truth authority is not equivalent to deployment approval.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z117

Refer to the exhibit. Assume Git 2.43. Main received a squash merge of feature. The feature branch was not rebased, and both branches have since changed. Commit IDs and graph are illustrative.

```text
          F1---F2---F3  feature
         /
B-------+---S----M     main
S: squash of F1 and F2; single parent B
F3 and M: later edits
```

Why can a subsequent ordinary merge of feature revisit earlier changes? (Choose one.)

A. Squash commits have no parent.
B. Git automatically rewrites F1 and F2 as ancestors of S.
C. The squash copied content but did not record F1/F2 as merge ancestry, so the merge base remains B.
D. Every merge always uses the tip of main as the merge base.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.a

Source: [A152](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** S is an ordinary single-parent commit.
- **B. Incorrect.** Squashing does not rewrite the source branch's ancestry.
- **C. Correct.** The histories diverge from B; an ordinary merge compares changes since their common ancestor, so earlier edits can be revisited.
- **D. Incorrect.** The merge base is a common ancestor, not necessarily either tip.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z123

Refer to the exhibit. Assume Git 2.43. The repository has no unmerged entries. The engineer has explicitly authorized discarding tracked edits. notes.txt is untracked and does not obstruct a tracked path.

```console
$ git status --short
MM intent.yml
 M inventory.yml
?? notes.txt
$ git reset --hard HEAD
```

Which two outcomes follow? (Choose two.)

A. Both staged and unstaged modifications to intent.yml are discarded.
B. notes.txt is necessarily removed.
C. inventory.yml returns to its HEAD version.
D. HEAD moves to its parent.
E. The staged version of intent.yml survives in the index.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.1.c

Source: [A097](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Both index and worktree are reset to HEAD.
- **B. Incorrect.** The untracked file does not obstruct a tracked path, so it remains.
- **C. Correct.** The tracked unstaged change is discarded.
- **D. Incorrect.** The target is HEAD, not HEAD~1.
- **E. Incorrect.** The index is reset too.

Official references: https://git-scm.com/docs/git-reset/2.43.0

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z124

Refer to the exhibit. Assume IOS XE 17.15 and a deterministic prevalidation policy. VLAN IDs 220 and 221 are reserved for a new tenant. No automatic adoption or renaming of existing VLANs is permitted.

```yaml
approved:
  vlans:
    - {id: 220, name: TENANT-A}
    - {id: 221, name: TENANT-B}
observed:
  vlans:
    - {id: 220, name: SECURITY}
policy:
  allow_existing_id_reuse: false
```

Which prevalidation result is correct? (Choose one.)

A. Pass because VLAN 221 is available.
B. Fail because VLAN 220 conflicts with the approved exclusive allocation; reconcile the intent before deployment.
C. Pass if the module uses merged rather than overridden.
D. Pass if the existing name is excluded from validation.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.3.b

Source: [A106](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** One free ID does not satisfy the two-ID invariant.
- **B. Correct.** The occupied ID violates an explicit allocation policy; no write should occur.
- **C. Incorrect.** Merged may modify an existing VLAN and cannot authorize reuse.
- **D. Incorrect.** Removing the name check would conceal the observed conflict.

Official references: https://docs.ansible.com/ansible/latest/collections/cisco/ios/ios_vlans_module.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z125

Refer to the exhibit. Assume NetBox 4.x. The discovery contract requires a complete inventory before detecting absent devices. The fixture represents the first successful API response; there are no filters beyond the site.

```json
{"count":3,"next":"https://netbox.example/api/dcim/devices/?site=lab&limit=2&offset=2","previous":null,"results":[{"id":11,"name":"r1"},{"id":12,"name":"r2"}]}
```

Which two conclusions are supported? (Choose two.)

A. Device ID 13 is absent from the site's inventory.
B. Two device records have been retrieved successfully.
C. The snapshot is incomplete; follow the authorized next URL and require successful completion before reporting absence.
D. A null previous field means the last page was reached.
E. The count field proves all three device records are already present in results.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, C** · Objectives 2.6

Source: [A117](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** The unseen record has not been retrieved.
- **B. Correct.** The results array has two entries.
- **C. Correct.** A non-null next link and count of three show an incomplete first page.
- **D. Incorrect.** Null previous indicates no preceding page.
- **E. Incorrect.** Count describes the matching collection, not this page's contents.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z126

Refer to the exhibit. Assume CML 2.x. Two concurrent CI jobs require independent router configuration and lifecycle ownership. Lab names are display labels; each created lab receives its own unique ID. Both jobs are authorized to create disposable labs.

```text
Pipeline 501: lab_id=L501, label=ospf-test
Pipeline 502: lab_id=L502, label=ospf-test
Cleanup input currently uses label=ospf-test
Policy: a job may remove only its own lab
```

Which change satisfies the isolation and cleanup requirement? (Choose one.)

A. Select the first lab with label ospf-test.
B. Share L501 and reset its routers before each job.
C. Have each job persist its returned lab ID and use that ID for all lifecycle actions, including cleanup.
D. Delete every lab labelled ospf-test after either job finishes.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.4

Source: [A135](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Display labels are not unique in this fixture.
- **B. Incorrect.** Concurrent resets would contaminate both jobs.
- **C. Correct.** Unique owned IDs separate state and scope cleanup.
- **D. Incorrect.** The other pipeline's lab is outside the job's ownership.

Official references: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z127

Refer to the exhibit. Assume NetBox 4.x and an IOS XE 17.15 reconciliation pipeline. Only interfaces explicitly marked managed by this application can be removed, and deletion requires complete observation plus approval.

```json
{"intent":[{"id":17,"name":"Loopback17","managed":true}],"observed":[{"name":"Loopback17"},{"name":"Loopback99"}],"observation_complete":true,"ownership":{"Loopback99":"unknown"},"deletion_approved":false}
```

What should the reconciler do with Loopback99? (Choose one.)

A. Remove it because observation is complete.
B. Add it automatically to approved intent.
C. Remove it after a second successful discovery.
D. Report an unexpected interface and require ownership and deletion authorization before removal.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.6

Source: [A146](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Completeness does not establish ownership or authorization.
- **B. Incorrect.** Automatic adoption changes approved intent without review.
- **C. Incorrect.** Repeated reads do not grant permission.
- **D. Correct.** The unknown ownership and missing approval are independent reasons to withhold deletion.

Official references: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z128

Refer to the exhibit. Assume Python 3.12 and pip 24.x. Both Linux runners install into fresh virtual environments from the same approved index. The application package is fictional; the resolved dependencies below are illustrative.

```text
requirements.in: network-client==2.0
network-client metadata: Requires-Dist: http-lib>=1.0,<3.0
Runner A resolved http-lib==1.8
Runner B resolved http-lib==2.1
Compatibility tests passed only with 1.8
```

Which two actions improve reproducibility? (Choose two.)

A. Add a tested constraint pinning http-lib==1.8 and apply it during installation.
B. Use pip install --upgrade on every build.
C. Record and test the resolved dependency set on the intended Python/platform before promotion.
D. Pin only network-client==2.0 again.
E. Disable dependency resolution without provisioning its dependencies.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.2

Source: [A158](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** A constraint restricts the permitted transitive version.
- **B. Incorrect.** Unbounded updates introduce new variation.
- **C. Correct.** Reproducing and testing the full dependency set establishes evidence for the target environment.
- **D. Incorrect.** The top-level pin already exists and does not fix transitive selection.
- **E. Incorrect.** Disabling resolution alone can leave requirements unsatisfied.

Official references: https://pip.pypa.io/en/stable/user_guide/#constraints-files

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z129

Refer to the exhibit. Assume GitLab 17.11. A failed postcheck produces a sanitized report. Compliance requires the report to remain available for at least 48 hours after upload. Instance policy allows the requested retention; automatic retention of latest successful artifacts does not apply to this failed job.

```yaml
postcheck:
  stage: verify
  script: [python verify.py]
  artifacts:
    when: always
    expire_in: 1 hour
    paths: [reports/post.json]
```

Which change satisfies the retention requirement without allowing the failed job to pass? (Choose one.)

A. Set artifacts:when to on_success.
B. Set artifacts:expire_in to 3 days and keep when: always.
C. Set allow_failure to true and leave the expiration unchanged.
D. Set the job timeout to 3 days and leave the expiration unchanged.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.3.d

Source: [A165](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** This would not upload the report on ordinary job failure.
- **B. Correct.** Three days exceeds the 48-hour minimum; always preserves upload on failure and the default job failure behavior remains unchanged.
- **C. Incorrect.** This weakens the gate and does not extend artifact retention.
- **D. Incorrect.** A job execution timeout does not determine artifact expiration.

Official references: https://docs.gitlab.com/ci/yaml/#artifactsexpire_in ; https://docs.gitlab.com/ci/yaml/#artifactswhen

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z130

Refer to the exhibit. Assume YANG 1.1 and RFC 7951. The complete intended configuration has no VLAN other than the one shown. The model is an illustrative complete module.

```yang
module lab {
  yang-version 1.1;
  namespace "urn:lab";
  prefix l;
  list vlan {
    key "id";
    leaf id { type uint16; }
  }
  leaf access-vlan {
    type leafref { path "/l:vlan/l:id"; }
  }
}
```

Which JSON configuration satisfies both type and referential constraints? (Choose one.)

A. {"lab:vlan":[{"id":10}],"lab:access-vlan":"10"}
B. {"lab:vlan":[{"id":10}],"lab:access-vlan":20}
C. {"lab:vlan":[{"id":10}],"lab:access-vlan":10}
D. {"lab:vlan":[{"id":"10"}],"lab:access-vlan":10}

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.7

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** A leafref follows the JSON encoding of its referenced uint16, not a string.
- **B. Incorrect.** The referenced VLAN 20 does not exist; require-instance defaults to true.
- **C. Correct.** The referenced instance exists and both values are JSON numbers.
- **D. Incorrect.** The VLAN key has the wrong JSON type.

Official references: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.9 ; https://www.rfc-editor.org/rfc/rfc7951.html#section-6.5

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z131

Refer to the exhibit. Assume Docker Compose v2.27. The shell exports no TAG or MODE. The project .env and compose.yaml are as shown; the image supplies MODE=base. No CLI environment override or other env file is used.

**Project .env**

```dotenv
TAG=2.4
MODE=lab
```

**compose.yaml**

```yaml
services:
  worker:
    image: example/worker:${TAG}
    environment:
      MODE: production
```

Which two outcomes occur when the service is created? (Choose two.)

A. The image tag resolves to 2.4.
B. The container receives MODE=lab because .env has highest precedence.
C. The container receives MODE=production.
D. TAG is automatically injected as a container environment variable.
E. The image's MODE=base overrides the Compose environment mapping.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.5

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The project .env supplies the interpolation value for TAG.
- **B. Incorrect.** The explicitly configured container environment wins.
- **C. Correct.** The environment mapping sets MODE directly.
- **D. Incorrect.** Interpolation inputs are not automatically exported into the container.
- **E. Incorrect.** Compose environment overrides image ENV.

Official references: https://docs.docker.com/compose/how-tos/environment-variables/variable-interpolation/ ; https://docs.docker.com/compose/how-tos/environment-variables/envvars-precedence/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

## Z132

Refer to the exhibit. Assume GitLab 17.11. A successful build is followed by the approval stage and then deployment. No needs dependencies bypass stages. The manual job is defined outside rules. Deployment must wait for successful human approval.

```yaml
stages: [build, approve, deploy]
build:
  stage: build
  script: [python build.py]
approve:
  stage: approve
  when: manual
  script: [python validate_approval.py]
deploy:
  stage: deploy
  script: [python deploy.py]
```

Which edit makes the manual approval a blocking gate? (Choose one.)

A. Set approve allow_failure: true.
B. Set deploy when: always.
C. Set approve interruptible: true.
D. Set approve allow_failure: false.

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Outside rules, manual jobs default to optional; true preserves that behavior.
- **B. Incorrect.** Always can run despite a failed approval.
- **C. Incorrect.** Interruptibility controls cancellation, not blocking behavior.
- **D. Correct.** False makes this manual job blocking and its successful completion required before the later default stage.

Official references: https://docs.gitlab.com/ci/jobs/job_control/#types-of-manual-jobs

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.1.a

Source: [A092](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** The goal includes inspecting the staged resolution before recording it. An all-path commit stages and commits in one step without the specified review.
- **B. Correct.** Adding the resolved file replaces the unmerged index entries with the reviewed content. The cached diff lets the engineer inspect the proposed resolution, and continuing completes the merge.
- **C. Incorrect.** Restoring the incoming side discards the reviewed working-tree resolution. This sequence also omits the required staged inspection.
- **D. Incorrect.** Resetting the index for the path to HEAD records the current branch's version in the index and leaves the edited file in the working tree. The reviewed resolution would not be committed.

Official references

- [Git merge 2.43, how to resolve conflicts](https://git-scm.com/docs/git-merge/2.43.0#_how_to_resolve_conflicts)
- [Git diff 2.43, cached comparison](https://git-scm.com/docs/git-diff/2.43.0)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.b

Source: [A095](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** The success line shows the pick already made a commit. There is no ongoing pick to continue.
- **B. Incorrect.** A branch merge also includes the experimental controller commit, exceeding the authorization.
- **C. Correct.** The inventory adapter supplies the field that the cleanly applied fix expects. Backporting the approved prerequisite completes the pair; executing tests verifies their semantic compatibility.
- **D. Incorrect.** The planner commit consumes the new field and does not add it to the adapter. `-x` changes traceability in the commit message, not the picked content.

Official references

- [Git cherry-pick 2.43](https://git-scm.com/docs/git-cherry-pick/2.43.0)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.1.d

Source: [A125](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** This form restores from the index. The current release version is staged there.
- **B. Incorrect.** A detached checkout moves HEAD to the tag and switches the tree; it does not stage the ACL change for the release branch.
- **C. Correct.** The tree-ish selects the tag, and the pathspec limits the update to the one template in the index and worktree. HEAD and the unstaged note remain as they were.
- **D. Incorrect.** The tag selects the desired version, but updating only the worktree leaves the change unstaged.

Official references

- [Git checkout 2.43, path restore forms](https://git-scm.com/docs/git-checkout/2.43.0)
- [Git restore 2.43, staged and worktree targets](https://git-scm.com/docs/git-restore/2.43.0)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.1.e

Source: [A126](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A merge has more than one parent; Git requires a mainline selection for this revert.
- **B. Incorrect.** The second parent is the feature tip. Using it treats that tree as the mainline, so the inversion is relative to the wrong baseline.
- **C. Incorrect.** This reverses the inventory change the release needs to retain.
- **D. Correct.** Parent 1 is the pre-merge mainline. Reverting relative to it generates an inverse of what the merge introduced on that branch. Later unrelated inventory edits stay in place.

Official references

- [Git revert 2.43, mainline selection](https://git-scm.com/docs/git-revert/2.43.0)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.2

Source: [A127](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Both jobs become scheduling dependencies. Only the renderer supplies the file, and the `needs` entry requests its download.
- **B. Incorrect.** The scheduling is correct but the only needed file is on the renderer. Disabling the renderer's artifact download leaves the file absent.
- **C. Incorrect.** This retrieves the file but permits prevalidation to start without the linter's result.
- **D. Incorrect.** A job's artifact paths publish files from its own workspace. That setting cannot retrieve a file from the renderer.

Official references

- [GitLab CI/CD YAML, needs:artifacts](https://docs.gitlab.com/ci/yaml/#needsartifacts)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.2

Source: [A128](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** GitLab evaluates workflow rules to decide whether it creates a pipeline. Job rules cannot admit a pipeline that workflow excluded.
- **B. Incorrect.** The workflow would now admit tag pipelines but lose the intended branch pipelines.
- **C. Correct.** `CI_COMMIT_BRANCH` is present in branch pipelines, while `CI_COMMIT_TAG` is present for the tag pipeline. The two workflow rules admit both.
- **D. Incorrect.** Runner tags select eligible executors for jobs that already exist. They do not select Git refs.

Official references

- [GitLab workflow rules](https://docs.gitlab.com/ci/yaml/workflow/)
- [GitLab predefined CI/CD variables](https://docs.gitlab.com/ci/variables/predefined_variables/)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.3.a

Source: [A161](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Variable masking affects applicable job log output. The value serialized in the JSON artifact remains available to artifact readers.
- **B. Incorrect.** Publishing the secret separately still gives artifact readers access to it. The issue is credential distribution through the build.
- **C. Correct.** The build can render nonsecret intent without device access. Only the authorized job that connects to the controller receives the runtime credential.
- **D. Incorrect.** Removing trace output does not withdraw a previously published artifact, and the static build has no need for a live token.

Official references

- [GitLab CI/CD variables, masked variables](https://docs.gitlab.com/ci/variables/#mask-a-cicd-variable)
- [GitLab job artifacts](https://docs.gitlab.com/ci/jobs/job_artifacts/)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.3.b

Source: [A132](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Devices on a shared management domain still collide when their names differ. This key would miss sw17 and sw18.
- **B. Incorrect.** Global uniqueness also rejects this fixture but would wrongly exclude reuse between isolated management domains.
- **C. Incorrect.** Array element uniqueness compares whole objects. Distinct names make the sw17 and sw18 objects different even though they claim one address.
- **D. Correct.** The tuple scopes uniqueness to the routing domain. It identifies the sw17–sw18 collision while permitting the lab address reuse.

Official references

- [Python 3.12 mapping types and tuple keys](https://docs.python.org/3.12/library/stdtypes.html#mapping-types-dict)
- [JSON Schema validation vocabulary, uniqueItems](https://json-schema.org/draft/2020-12/json-schema-validation#name-uniqueitems)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.3.c

Source: [A107](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** Retrieving the original artifact eliminates a second render against changed inputs and makes the reviewed payload available to deploy.
- **B. Incorrect.** A matching first line gives no evidence that the rest of the candidate equals the approved bytes.
- **C. Correct.** The mandatory gate must have passed for the payload. Digest comparison before using the artifact detects a different payload at deploy time.
- **D. Incorrect.** Recording a replacement afterward leaves the original authorization problem unresolved.
- **E. Incorrect.** Runner selection supplies no immutable artifact identity and imposes no constraint on external inventory changes.

Official references

- [GitLab job artifacts, fetching artifact files](https://docs.gitlab.com/ci/jobs/job_artifacts/#fetching-artifacts)
- [Python 3.12 hashlib, file digests](https://docs.python.org/3.12/library/hashlib.html#file-hashing)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B, D** · Objectives 2.3.d

Source: [A108](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** A manual promotion would still be eligible despite a failed optional job. It does not enforce the gate.
- **B. Correct.** A normal failing postcheck blocks later on-success stages. This makes actual neighbor recovery part of the success condition.
- **C. Incorrect.** This makes promotion eligible after failed earlier stages, which violates the canary rule.
- **D. Correct.** The artifact upload runs for successful and failing exits under this setting. The failed neighbor evidence remains available for recovery.
- **E. Incorrect.** Expiration on a different job does not change whether the postcheck uploads evidence on failure.

Official references

- [GitLab CI/CD YAML, allow_failure](https://docs.gitlab.com/ci/yaml/#allow_failure)
- [GitLab CI/CD YAML, artifacts:when](https://docs.gitlab.com/ci/yaml/#artifactswhen)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.4

Source: [A137](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The topology already names the requested definition. Naming it again does not install a VM image or its definition.
- **B. Incorrect.** The server could start a different software release, which fails the required reproduction constraint.
- **C. Incorrect.** IOSv is a different platform. Matching interface labels cannot provide the required Catalyst 8000V behavior and release.
- **D. Correct.** The image definition links the required virtual machine image to a compatible node definition. Installing it gives the server the image the topology expects.

Official references

- [Cisco Modeling Labs documentation, node and image definitions](https://developer.cisco.com/docs/modeling-labs/)
- [Cisco CML client node image definition model](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.4

Source: [A168](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The lab state indicates the lab was started. The transcript shows that authenticated command execution is still unavailable soon after.
- **B. Incorrect.** A node can be booted before the management service accepts sessions. The evidence would still be incomplete.
- **C. Correct.** The gates verify both the simulator and the conditions required by the actual test. An overall deadline bounds the job if either never becomes ready.
- **D. Incorrect.** Management access is independent of BGP convergence. The exhibited neighbor is still in Active, before Established.

Official references

- [Cisco CML client, node runtime state markers](https://github.com/CiscoDevNet/virl2-client/blob/main/virl2_client/models/node.py)
- [RFC 4271 §8.2.2, BGP finite state machine](https://www.rfc-editor.org/rfc/rfc4271.html#section-8.2.2)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.5

Source: [A172](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The flag removes the project's declared nonexternal named volume. Compose excludes external volumes from removal, so cml-captures remains available.
- **B. Incorrect.** The containers and project network are removed, but the named work volume survives and would be reused.
- **C. Incorrect.** Removing stopped service containers leaves named volume work intact.
- **D. Incorrect.** Restart preserves the service and its volumes. The lab would still be running with the same state.

Official references

- [Docker Compose down, volume lifecycle](https://docs.docker.com/reference/cli/docker/compose/down/)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.5

Source: [A173](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Declaring a dependency sets startup ordering. It does not define the hostname `database`.
- **B. Incorrect.** Publishing a port changes host reachability but does not add the missing alias on the project network.
- **C. Correct.** A network alias belongs to a service on the specified network. Assigning it to postgres makes database resolve to that service for peers.
- **D. Incorrect.** That would make database resolve to the reporter itself, the wrong endpoint.

Official references

- [Docker Compose services, links](https://docs.docker.com/reference/compose-file/services/#links)
- [Docker Compose services, aliases](https://docs.docker.com/reference/compose-file/services/#aliases)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.6

Source: [A115](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Correct.** The filters enforce approved site and lifecycle status. ID 31 has the required address and ID 33 produces an explicit missing-data result without becoming a target.
- **B. Incorrect.** Global status and address filtering includes a different site. Deduplicating by name can select the wrong edge01.
- **C. Incorrect.** ID 32 is still planned. Its assigned primary address supplies connectivity data but does not authorize deployment.
- **D. Incorrect.** NetBox object IDs do not encode network addresses. Inferring a missing primary address could configure another device.

Official references

- [NetBox devices, identifiers and primary IP addresses](https://netbox.readthedocs.io/en/stable/models/dcim/device/)
- [NetBox REST API, retrieving objects](https://netbox.readthedocs.io/en/stable/integrations/rest-api/)
- [Python 3.12 ipaddress interface host addresses](https://docs.python.org/3.12/library/ipaddress.html#interface-objects)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.6

Source: [A116](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** The working configuration is an observation. Updating NetBox based on the latest read would erase approved intent without review.
- **B. Correct.** This preserves both inputs for a reviewer to determine what happened and choose the appropriate remediation.
- **C. Incorrect.** NetBox supplies the intended value, but changing the device requires separate review. The discovery job has read-only authority.
- **D. Incorrect.** The collection succeeded. Repeating it cannot reconcile a real difference and suppressing it would lose evidence.

Official references

- [NetBox documentation, intended state and network source of truth](https://netbox.readthedocs.io/en/stable/introduction/)
- [NetBox VLAN model](https://netbox.readthedocs.io/en/stable/models/ipam/vlan/)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.7

Source: [A120](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** YAML syntax checks permit the key. The model declares a leaf named vlan-label, so strict validation rejects the undeclared label.
- **B. Correct.** The edit aligns the input with the YANG leaf while preserving its string value. The qualified top-level container name already uses the module name.
- **C. Incorrect.** Removing the input field might make the remainder valid, but the label value would be lost.
- **D. Incorrect.** RFC 7951 namespace qualifiers use the module name. The YANG source prefix cv does not repair the unknown leaf.

Official references

- [RFC 7951 §4, names and namespaces](https://www.rfc-editor.org/rfc/rfc7951.html#section-4)
- [RFC 7950 §7.6, YANG leaf statements](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.7

Source: [A148](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A bare JSON null does not have the representation RFC 7951 defines for a YANG empty leaf.
- **B. Incorrect.** A boolean true encodes a YANG boolean. This leaf carries presence and has type empty.
- **C. Incorrect.** The array must contain exactly one null. An array with no elements is unrelated to the specified scalar encoding.
- **D. Correct.** RFC 7951 represents a present YANG empty leaf as the single-element array [null]. Omission instead represents absence of this optional leaf.

Official references

- [RFC 7951 §6.9, the empty type](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9)

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.5

Source: [A113](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Down without -v does not remove declared named volumes.
- **B. Correct.** The project volume survives and is mounted again.
- **C. Incorrect.** Down removes the service containers.
- **D. Incorrect.** Image removal requires an explicit option.

Official reference: https://docs.docker.com/reference/cli/docker/compose/down/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.3.a

Source: [A131](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** A trusted manifest binds the expected bytes.
- **B. Incorrect.** An attacker can replace both artifact and unsigned digest.
- **C. Correct.** Signature verification authenticates the manifest under the stated trust model.
- **D. Incorrect.** A short commit identifier is not authentication.

Official reference: https://slsa.dev/spec/v1.0/provenance

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.4

Source: [A138](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Link state does not prove the intended forwarding behavior.
- **B. Incorrect.** Adjacency alone does not guarantee a particular prefix.
- **C. Correct.** The measured result fails a required invariant.
- **D. Incorrect.** The test ran and produced evidence.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.6

Source: [A143](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Result ordering is not authorization.
- **B. Incorrect.** The other site is outside scope.
- **C. Incorrect.** Numerical order has no authorization meaning.
- **D. Correct.** Stable ID and site scope satisfy the explicit approval.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.6

Source: [A145](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** Separates nonsecret inventory data from runtime credentials.
- **B. Incorrect.** Base64 is reversible encoding.
- **C. Incorrect.** Renaming does not protect contents.
- **D. Incorrect.** Masking job logs does not sanitize artifact bytes.

Official reference: https://docs.gitlab.com/ci/variables/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, C** · Objectives 2.3.c

Source: [A163](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The limit intersects the play's hosts with sw02.
- **B. Incorrect.** Serial limits batch size, not total scope.
- **C. Correct.** Host-list verification checks the actual selected target.
- **D. Incorrect.** Forks limits concurrency rather than authorization.

Official reference: https://docs.ansible.com/ansible/latest/cli/ansible-playbook.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.4

Source: [A167](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** Violates the explicit isolation constraint.
- **B. Correct.** Exercises both negative and restoration paths with bounded scope.
- **C. Incorrect.** Does not execute failure logic.
- **D. Incorrect.** Without a baseline the test cannot attribute the outcome to the injected fault.

Official reference: https://developer.cisco.com/docs/modeling-labs/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.6

Source: [A176](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** A partial page is not the full inventory.
- **B. Incorrect.** 503 is a failed retrieval, not absence evidence.
- **C. Correct.** The failure prevents a complete absence assertion.
- **D. Incorrect.** This discards previous evidence and risks destructive reconciliation.

Official reference: https://netbox.readthedocs.io/en/stable/integrations/rest-api/#pagination

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.1.c

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Only the index is restored.
- **B. Incorrect.** The staged change is removed from the index.
- **C. Incorrect.** No --worktree flag was supplied.
- **D. Correct.** With --staged the default source is HEAD and the working tree is unchanged.

Official reference: https://git-scm.com/docs/git-restore

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.1.b

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Skip omits the current commit and resumes the sequence.
- **B. Incorrect.** Abort returns to the pre-sequence state.
- **C. Incorrect.** Quit clears sequencer state without continuing the sequence.
- **D. Incorrect.** Reset changes HEAD and does not express skipping the conflict.

Official reference: https://git-scm.com/docs/git-cherry-pick

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** That changes failure behavior of deploy itself.
- **B. Correct.** An optional need can be absent; when present it remains a dependency.
- **C. Incorrect.** Always can bypass a failed required gate.
- **D. Incorrect.** Artifact selection does not allow a missing dependency.

Official reference: https://docs.gitlab.com/ci/yaml/#needsoptional

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.2

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Rules are evaluated in order until the first match.
- **B. Incorrect.** Later rules are not evaluated after a match.
- **C. Correct.** The main rule matches and when: never excludes this job.
- **D. Incorrect.** Job rules do not delete the entire pipeline.

Official reference: https://docs.gitlab.com/ci/jobs/job_rules/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A, D** · Objectives 2.5

Source: Original scenario; not a legacy conversion.

- **A. Correct.** Service DNS and the container port address the peer.
- **B. Incorrect.** Container loopback is not host loopback.
- **C. Incorrect.** Remote loopback addresses that remote host itself.
- **D. Correct.** The publication binds host loopback port 9000.

Official reference: https://docs.docker.com/compose/how-tos/networking/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.5

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Bind mounts do not merge files.
- **B. Correct.** The mounted file obscures the image path and ro prevents container-side writes through it.
- **C. Incorrect.** Read-only does not disable mounting.
- **D. Incorrect.** A runtime mount does not build an image layer.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: C** · Objectives 2.7

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Below the restricted range.
- **B. Incorrect.** Above the restricted range.
- **C. Correct.** Within range and encoded as a JSON number.
- **D. Incorrect.** uint16 is not encoded as a JSON string.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-9.2.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: D** · Objectives 2.7

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** User ordering need not follow key order.
- **B. Incorrect.** Each entry still requires its key.
- **C. Incorrect.** RFC 7951 encodes lists as arrays.
- **D. Correct.** Preserving sequence and unique keys respects both model constraints.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-5.4

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: A** · Objectives 2.7

Source: Original scenario; not a legacy conversion.

- **A. Correct.** The JSON boolean false is explicit and valid.
- **B. Incorrect.** A string does not encode a YANG boolean.
- **C. Incorrect.** A number is not a boolean encoding.
- **D. Incorrect.** Omission does not explicitly disable and the model has a true default.

Official reference: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.3

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---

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

<details>
<summary>Reveal answer and explanation</summary>

**Answer: B** · Objectives 2.3.b

Source: Original scenario; not a legacy conversion.

- **A. Incorrect.** Normalization changes the approved-byte contract.
- **B. Correct.** The bytes differ and the digest check detects that difference in this fixture.
- **C. Incorrect.** Line count is not byte equality.
- **D. Incorrect.** Visual similarity does not meet the stated control.

Official reference: https://docs.python.org/3.12/library/hashlib.html

Illustrative exhibit; author-reviewed, independent and runtime validation pending.

</details>

---
