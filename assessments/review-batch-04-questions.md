# Closed-book review batch 04 — Infrastructure as Code

Six existing canonical items; choose the stated number. Illustrative exhibits. One point per exact answer set. Author review only.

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

---

