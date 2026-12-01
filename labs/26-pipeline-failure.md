# Lab 26: Diagnose a four-stage pipeline (2.2, 2.3)

Status: authored; local and GitLab execution evidence pending. No devices or credentials needed. Prerequisites: Bash, Python 3.9+, Git, optional disposable GitLab CE project with a Docker executor.

A build produces immutable intent; prevalidation rejects unsafe intent; deployment consumes that artifact; post-validation compares observed state. A successful deploy command alone does not prove convergence. A dependency failure differs from an incompatible API or a failed invariant.

## Guided exercise

From repository root run:
```bash
python3 labs/pipeline_failure.py good
python3 labs/pipeline_failure.py missing
python3 labs/pipeline_failure.py incompatible
python3 labs/pipeline_failure.py assertion
python3 labs/pipeline_failure.py drift
```

Expected (illustrative, not captured): good exits 0; missing and incompatible fail build; assertion fails prevalidation; drift fails post-validation. Each failure exits 1 and subsequent stages are not executed. Run one command at a time to inspect its exit code with echo $?.

## GitLab CE exercise

In a NEW disposable project copy the script into labs/ and use the following .gitlab-ci.yml. The exercise models a pipeline, not a real deployment. Use a hosted or isolated disposable runner, never the shared lab runner for public code.

```yaml
stages: [build, prevalidation, deploy, post-validation]
default:
  image: python:3.12-slim
variables:
  SCENARIO: good
build:
  stage: build
  script:
    - python labs/pipeline_failure.py "$SCENARIO" --stage build
  artifacts:
    paths: [intent.json]
prevalidation:
  stage: prevalidation
  script:
    - python labs/pipeline_failure.py "$SCENARIO" --stage prevalidation
deploy:
  stage: deploy
  when: manual
  allow_failure: false
  script:
    - python labs/pipeline_failure.py "$SCENARIO" --stage deploy
  artifacts:
    paths: [observed.json]
post-validation:
  stage: post-validation
  script:
    - python labs/pipeline_failure.py "$SCENARIO" --stage post-validation
```

Start a pipeline with SCENARIO=good and approve deploy. Repeat with each failure scenario; approve deploy for drift only. Inspect job logs and artifacts. Default GitLab artifact downloads make prior successful stage artifacts available; do not add needs/dependencies without accounting for that behavior.

## Independent challenge and solution

A deployment reports success but the observed VLAN differs from intent. Which stage should fail? Add a second desired VLAN and make the simulator omit it. Solution: post-validation must compare the entire intended and observed structures, not just the first VLAN or process exit code. Repair the simulated deploy to preserve all intended VLANs. A missing package is fixed in the build environment; an incompatible API requires compatible pinned versions and contract tests; a failed invariant requires correcting intent or the test, not bypassing it.

## Verification and cleanup

Record scenario, failed stage, exit status, artifact contents and remediation. Acceptance: good passes all four stages; each injected failure stops at the expected stage. Delete disposable GitLab project and its artifacts; local script uses a temporary directory for full runs. Single-stage mode writes intent.json and observed.json in the current directory; remove only those exercise files in the disposable project. No real network changes occur.
