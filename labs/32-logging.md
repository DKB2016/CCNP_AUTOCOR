# Lab 32: Structured logging and incident correlation

Objectives 3.2 and 3.3. Allow 45 minutes. Prerequisites: Python 3.9+, Bash, repository checkout; no network credentials or devices.

## Theory
A run ID correlates events across pipeline stages. Severity describes an event, not the overall deployment outcome. A missing postcheck is not success. Allowlisting fields prevents accidental inclusion of passwords, headers and raw device responses. Syslog provides centralized event transport; a webhook is an HTTP delivery mechanism and needs explicit timeout, authentication and response handling. UDP syslog is lossy; production transport should use authenticated TLS where supported.

## Guided execution
From repository root run:

```bash
python3 labs/32/logging_lab.py -v
```

Illustrative expected output: five tests, OK. Captured output: pending.

Read event(), emit() and diagnose(). The fixture intentionally interleaves two run IDs. Observe that a failure from another run is ignored. This simple diagnosis assumes ordered, single-attempt stage events; production must include sequence numbers, attempt IDs and timestamps and handle reordering.

## Local syslog exercise
In terminal A run this disposable UDP receiver (loopback only):

```bash
python3 -u -c 'import socket; s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM); s.bind(("127.0.0.1",15514)); print(s.recvfrom(8192)[0])'
```

In terminal B, from repository root:

```bash
PYTHONPATH=labs/32 python3 -c 'import logging,logging.handlers; from logging_lab import emit; l=logging.getLogger("lab32"); l.setLevel(logging.INFO); l.addHandler(logging.handlers.SysLogHandler(address=("127.0.0.1",15514))); emit(l,"run1","deploy",False)'
```

Illustrative output: a syslog priority prefix followed by JSON containing run1, deploy and false. With default user facility, ERROR maps to priority 11. This is a local demonstration, not proof of reliable or encrypted transport.

## Break/fix
Use an invalid run ID containing a newline; event creation must fail before logging. Remove the prevalidation record from a successful sequence; diagnosis must report unexpected:deploy, not success. Restore the missing event. Stop the receiver before sending again: UDP send success does not prove delivery.

## Independent challenge
Write a test for a successful build followed by a successful prevalidation and no deployment event. Explain why a successful build cannot prove a successful change.

## Worked solution
```python
rows = [event("run1", "build", True),
        event("run1", "prevalidation", True)]
assert diagnose(rows, "run1") == "missing:deploy"
```

The build only establishes that its own stage completed; deployment and postvalidation evidence are absent.

## Verification and cleanup
Capture the five test results and receiver output, compare JSON fields and severity, and record any deviations. Stop receiver with Ctrl-C if still waiting. No device changes or persistent services are created. Remove only local evidence files you created. Never publish real logs or secrets.

Reference: https://docs.python.org/3/library/logging.handlers.html#sysloghandler
