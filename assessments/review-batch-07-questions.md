# Closed-book review batch 07

Existing canonical items; illustrative exhibits. Answer before opening the separate key.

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

---

