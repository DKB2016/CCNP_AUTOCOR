# Review batch 07 — explained key

Author review only; independent and runtime validation pending.

## Z083

**Answer: B** · Objectives 2.1.a

Source: [A121](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Fast-forward moves main to the feature tip without a merge commit.
- **B. Correct.** --no-ff creates a merge commit even when main is an ancestor of feature.
- **C. Incorrect.** Squash records an ordinary single-parent commit.
- **D. Incorrect.** Reset moves the branch pointer without recording integration ancestry.

Official reference: https://git-scm.com/docs/git-merge/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z084

**Answer: C** · Objectives 2.1.b

Source: [A123](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Skip omits the selected commit.
- **B. Incorrect.** Abort restores the pre-operation state.
- **C. Correct.** Adding the resolved file clears its unmerged index entries; continue completes the pick.
- **D. Incorrect.** Checking out the incoming side overwrites the engineer's reviewed resolution.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z085

**Answer: D** · Objectives 2.5

Source: [A140](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Read-only controls writes, not whether the mount obscures image files.
- **B. Incorrect.** Startup ordering cannot change mount visibility.
- **C. Incorrect.** The same bind mount still obscures the rebuilt directory.
- **D. Correct.** Moving the mount preserves the image directory and exposes the separate host override directory.

Official reference: https://docs.docker.com/engine/storage/bind-mounts/#bind-mounting-over-existing-data

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z086

**Answer: A** · Objectives 2.5

Source: [A141](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Correct.** The exec-form command makes the foreground collector the main container process, so its lifetime and exit status govern the container.
- **B. Incorrect.** The shell exits immediately.
- **C. Incorrect.** The shell lifetime is bounded by sleep rather than the collector.
- **D. Incorrect.** Tail can keep the container running after the collector fails and does not propagate its exit status.

Official reference: https://docs.docker.com/reference/dockerfile/#cmd

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z087

**Answer: B** · Objectives 2.5

Source: [A142](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** Project-scoped networks are separate by default and attaching every service violates isolation.
- **B. Correct.** Both projects reference the existing external network; explicit membership limits shared connectivity to the selected services while retaining their default-network access.
- **C. Incorrect.** Host port publication does not join the selected services to the shared bridge.
- **D. Incorrect.** Host networking bypasses the requested bridge isolation.

Official reference: https://docs.docker.com/compose/how-tos/networking/#use-an-existing-network

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z088

**Answer: C** · Objectives 2.7

Source: [A149](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-b.md).

- **A. Incorrect.** A container is encoded as an object, not null.
- **B. Incorrect.** Omitting the presence container disables the requested feature.
- **C. Correct.** The instantiated presence container requires its mandatory child, and the supplied string satisfies the declared type.
- **D. Incorrect.** The leaf belongs inside routing; the YANG prefix is also not the RFC 7951 module-name qualifier.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.6.5

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z089

**Answer: A** · Objectives 2.1.b

Source: [A153](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Correct.** The -x option appends the original commit reference to the new commit message for a conflict-free pick.
- **B. Incorrect.** This applies changes without creating the required commit.
- **C. Incorrect.** This integrates branch history, potentially including unrelated changes.
- **D. Incorrect.** Signoff adds a Signed-off-by trailer, not the original commit reference.

Official reference: https://git-scm.com/docs/git-cherry-pick/2.43.0

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

## Z092

**Answer: B** · Objectives 2.7

Source: [A179](https://github.com/DKB2016/CCNP_AUTOCOR/blob/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments/infrastructure-as-code-c.md).

- **A. Incorrect.** The two leaves belong to mutually exclusive cases.
- **B. Correct.** The dynamic case alone is selected; the empty leaf uses the RFC 7951 encoding.
- **C. Incorrect.** Neither case is selected, violating the mandatory choice.
- **D. Incorrect.** The fixed case is valid but does not satisfy DHCP intent.

Official reference: https://www.rfc-editor.org/rfc/rfc7950.html#section-7.9

JSON encoding: https://www.rfc-editor.org/rfc/rfc7951.html#section-6.9

Exhibit is illustrative; author-reviewed, independent and runtime validation pending.

---

