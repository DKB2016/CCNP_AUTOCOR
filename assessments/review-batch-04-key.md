# Review batch 04 — explained key

Author review only; independent and vendor runtime acceptance pending.

## Z031

**Answer: D** · Objectives 2.5

Source: [A139](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Inside the collector, loopback refers to the collector. The 8080 publication belongs to the Docker host.
- **B. Incorrect.** The service name resolves to the gateway container. That container listens on 80; 8080 is the host-side port.
- **C. Incorrect.** Port 80 is correct at the gateway. Collector loopback still targets the wrong container.
- **D. Correct.** Compose DNS resolves `gateway` on the shared network and peers connect directly to its listening container port, 80.

Official references

- [Docker Compose networking, container and host ports](https://docs.docker.com/compose/how-tos/networking/)

---

## Z032

**Answer: B** · Objectives 2.7

Source: [A147](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** The counter encoding is correct. A YANG `uint32` must be a JSON number.
- **B. Correct.** RFC 7951 encodes `uint32` as a JSON number and `uint64` as a quoted decimal string. The string also preserves every digit in clients using binary64 for JSON numbers.
- **C. Incorrect.** The `uint64` numeric token violates the encoding rule and may also be rounded by a binary64 decoder.
- **D. Incorrect.** Both members use the wrong JSON token type for their YANG integer types.

Official references

- [RFC 7951 §6.1, numeric types](https://www.rfc-editor.org/rfc/rfc7951.html#section-6.1)

---

## Z033

**Answer: C** · Objectives 2.1.c

Source: [A154](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The default source for worktree-only restore is the index, which already holds the edited note. It leaves the note staged.
- **B. Incorrect.** A mixed reset to `HEAD` copies `HEAD` into the entire index. The working-tree edits survive, but the VLAN edit also becomes unstaged.
- **C. Correct.** With `--staged` alone the default source is `HEAD`. The path limits the index change to the note while preserving its working-tree edit.
- **D. Incorrect.** This restores the note from `HEAD` in both the index and the working tree, discarding the note's edits.

Official references

- [Git 2.43 git-restore manual](https://git-scm.com/docs/git-restore/2.43.0)
- [Git 2.43 git-reset manual](https://git-scm.com/docs/git-reset/2.43.0)

---

## Z034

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

---

## Z049

**Answer: C** · Objectives 2.1.a

Source: [A091](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Creates a merge commit with both histories as parents.
- **B. Incorrect.** Creates three separate commits.
- **C. Correct.** Squash prepares the combined change in the index; an explicit commit records a single ordinary commit.
- **D. Incorrect.** Fast-forward retains the three feature commits in main history.

Official references: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; runtime validation pending.

---

## Z050

**Answer: D** · Objectives 2.1.b

Source: [A094](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-a.md).

- **A. Incorrect.** Merging also incorporates the experimental controller commit.
- **B. Incorrect.** Resets release to the development tip including the experimental change.
- **C. Incorrect.** Switching branches does not integrate a fix into release.
- **D. Correct.** Cherry-pick applies the selected commit's change to release.

Official references: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; runtime validation pending.

---

