# AUTOCOR v2 exhibit-driven practice

## Study mode — start here

Choose an entire domain. Each question includes its answer, explanation and references behind a collapsed reveal. No separate answer file required.

| Domain | Exam weight | Study questions | Open study bank |
|---|---:|---:|---|
| Network Automation | 30% | 90 | [Study Network Automation](study-network-automation.md) |
| Infrastructure as Code | 30% | 90 | [Study Infrastructure as Code](study-infrastructure-as-code.md) |
| Operations | 20% | 60 | [Study Operations](study-operations.md) |
| AI Automation | 20% | 60 | [Study AI Automation](study-ai-automation.md) |
| **Total** | **100%** | **300** | |

The Infrastructure as Code bank now includes all 90 questions and answers (36 I-series and 54 Z-series). Original IDs are retained. The older short-answer banks and duplicate split professional banks/keys were removed from the active directory. Original sources remain accessible at the pinned historical commit; the four self-contained study banks are now canonical.

## Interactive academy

**Domain 1 · Network Automation:** [Download/open the standalone HTML source](interactive-domain1.html) in a local browser. 50 construction missions plus 90 existing interactive drills, objective filtering, local progress, missed-item review and six state simulators. [Objective-level coverage and acceptance](interactive-domain1-coverage.md). Offline simulations only; browser and independent technical acceptance pending.

**Domain 2 · Infrastructure as Code:** [Open/download HTML source](interactive-domain2.html) and open locally in a browser. 48 guided construction missions, 90 existing exhibit drills and 7 state simulators. [Coverage and acceptance](interactive-domain2-coverage.md). Offline only; real-browser and independent validation pending.

## Interactive exhibit playground

[Open the standalone HTML source](interactive-exhibits.html) and download the raw file, then open it in your local browser. It includes Git reset, Ansible VLAN state, and YANG constraint simulations with immediate feedback. GitHub's Markdown viewer does not execute JavaScript. The exercises are offline simulations, not live device tests or additional scored bank items.

## Full-length timed mock exams

Each form has **100 questions and 120 minutes**, with a 30/30/20/20 domain distribution and 14 multi-select items. Questions and explained keys are separate. The three forms partition the 300 bank scenarios without sharing any source question; if you studied the banks, these are review items rather than unseen material.

| Form | Questions | Answer key and scoring |
|---|---|---|
| Mock 01 | [Start exam](mock-professional-01.md) | [Open key after finishing](mock-professional-01-key.md) |
| Mock 02 | [Start exam](mock-professional-02.md) | [Open key after finishing](mock-professional-02-key.md) |
| Mock 03 | [Start exam](mock-professional-03.md) | [Open key after finishing](mock-professional-03-key.md) |

Score one point only for an exact correct answer set. No partial credit. These are unofficial practice simulations, not Cisco exam item-count or passing-score claims. All six files passed structural and exact readback verification; independent technical acceptance remains pending.

## What the exhibits cover

- **Network Automation** — Ansible execution and IOS resources, Terraform state and provider behavior, RESTCONF retrieval and edits, Python intent and evidence, automation selection, and client workflows for six Cisco API families.
- **Infrastructure as Code** — Git merge, cherry-pick, reset, checkout and revert, GitLab automation and deployment stages, CML readiness, Compose networking and state, NetBox source of truth, and YANG encoding and constraints.
- **Operations** — Telemetry subscriptions and rate processing, logging and webhooks, structured troubleshooting, pyATS gates, TLS trust and identity, and defensive automation code.
- **AI Automation** — AI-assisted engineering and independent checks, permissions and data boundaries, MCP and FastMCP contracts, bounded agent workflows, and evaluation of safe and grounded results.

The exhibit banks provide practice across the blueprint's numbered objectives. The [coverage ledger](../COVERAGE.md) records the scope and [backlog](../BACKLOG.md) records offline checks and remaining targets. Independent acceptance and live validation are pending. [Cisco AUTOCOR v2 blueprint](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-901-AUTOCOR-v2.0-7-9-2025.pdf)


## Historical sources

[Pre-cleanup assessment directory](https://github.com/DKB2016/CCNP_AUTOCOR/tree/2f3b96788136d88edc9b55ddb90a26fbb845c731/assessments) retains every legacy and split-format file, including unconverted source material. Prior obsolete mocks remain in [their historical archive](https://github.com/DKB2016/CCNP_AUTOCOR/tree/b962b58bb6d5ce7dafade04c0eec4c8af166cc43/assessments).

## Source maintenance

The four self-contained banks are the canonical 300-question inventory. Maintain their IDs, source references and explanations; synchronize affected mock and interactive content when revising an item. Independent technical acceptance is still pending.


## Closed-book review batches

- [Z001–Z012 questions](review-pilot-questions.md) · [key](review-pilot-key.md)
- [Z013–Z024 questions](review-batch-02-questions.md) · [key](review-batch-02-key.md)

24 existing items separated; not additional inventory or independent acceptance.

- [Z025–Z030 questions](review-batch-03-questions.md) · [key](review-batch-03-key.md)

30 existing items separated in total; no new inventory.

- [Batch 04 IaC questions](review-batch-04-questions.md) · [key](review-batch-04-key.md)

36 existing items separated in total; no new inventory.

- [Batch 05 questions](review-batch-05-questions.md) · [key](review-batch-05-key.md)

43 existing items separated in total; no new inventory or independent acceptance.

- [Batch 06 questions](review-batch-06-questions.md) · [key](review-batch-06-key.md)

47 existing items separated in total; no new inventory or independent acceptance.

- [Batch 07 questions](review-batch-07-questions.md) · [key](review-batch-07-key.md)

55 existing items separated in total; no new inventory or independent acceptance.

- [Batch 08 questions](review-batch-08-questions.md) · [key](review-batch-08-key.md)
- [Batch 09 questions](review-batch-09-questions.md) · [key](review-batch-09-key.md)
- [Batch 10 questions](review-batch-10-questions.md) · [key](review-batch-10-key.md)

75 existing items separated in total; no new inventory or independent acceptance.


## 2026-12-22 — Closed-book batch 16

121 → 132 published canonical items (11 additional, not new authored inventory). X013←A281 (4.4), X014←A286 (4.4), X015←A290 (4.5), X016←A297 (4.5), X017←A294/A295 (4.5), X018←A300 (4.5), X019←A243 (4.1), X020←A269 (4.3), X022←A292 (4.5), X023←A291 (4.5), X024←A244 (4.1). X021 deferred for uncertain POST overlap. Historical sources retained. Selection/key agreement and JSON/JSONL parsing checked; YAML/runtime and independent acceptance pending. Exact main readback verified: [questions](https://github.com/DKB2016/CCNP_AUTOCOR/commit/487954547e08ebb044c26e5b345e74c1b9e8e9f8), [key](https://github.com/DKB2016/CCNP_AUTOCOR/commit/1d97fd9192062b61b7243ff3bc5f93ad15867797). No objective promotion or deletions.

[Batch 16 questions](review-batch-16-questions.md) · [key](review-batch-16-key.md)


## 2026-12-22 — Closed-book batch 17

132 → 140 published canonical items; authored inventory remains 300. Existing mappings: X026/A252, X027/A257, X028/A258, X029/A265, X030/A268, X031/A271, X032/A276, X034/A296. X025 and X033 deferred for potential version-contract and pagination overlap. All 16 earlier keys retrieved; 132 unique prior IDs. Legacy AI source files retrieved; source IDs checked. Eight labelled exhibits, choose-one and correct-rationale alignment checked; JSON parsed. Author review only; independent/live validation and comprehensive semantic screening pending. Exact main readback verified: [questions](https://github.com/DKB2016/CCNP_AUTOCOR/commit/e9aea0426cfdd8c986041c66d81c34f0b9a8d442), [key](https://github.com/DKB2016/CCNP_AUTOCOR/commit/06278b6069f7206619e0479a32d2917c7b1d1b84). No deletions or mock changes.
