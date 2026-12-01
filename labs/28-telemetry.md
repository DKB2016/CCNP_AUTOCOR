# Lab 28: Diagnose telemetry counter streams (3.1, 3.3)

## Theory and prerequisites
Python 3.9+, no external dependencies. A publisher samples a YANG-modeled operational counter; a subscription specifies path, cadence and transport. A collector decodes and stores observations. gNMI Subscribe supports STREAM, ONCE and POLL; STREAM can use SAMPLE or ON_CHANGE where supported. Dial-out is device initiated; dial-in is collector initiated. This exercise models decoded events, not the gNMI wire protocol. Counter deltas are not gauges; a reset must not produce a negative traffic rate.

## Guided exercise
From repository root run `python3 labs/28/telemetry.py` and `python3 -m unittest discover -s labs/28 -p telemetry.py -v`. Read the source and predict each result before running. The fixture represents octet counters sampled every ten seconds, with an out-of-order sample and a reset.

Illustrative expected output (not captured):
```
baseline
80.0 bps
stale
reset
40.0 bps
```

## Verification and break/fix
All six tests should pass. Change the second timestamp to equal the first: the result should be stale, not division by zero. Restore it. Change the second counter to a negative value: validation should reject it. Restore it. Explain why missing samples change the denominator and why a reset is not proof of a reboot (wrap or discontinuity are possible).

## Independent challenge
Add a second interface and interleave its observations. Predict the rate for each interface independently. Add a test showing an invalid event does not corrupt existing state.

## Worked solution
Use a distinct dictionary key for each device/interface pair, as the supplied Collector does. For example, after R1/Gi1 has baseline 100 at t=10, R1/Gi2 at t=11 with 500 is a separate baseline. Gi2 at t=21 with 550 yields 40 bps; Gi1 at t=20 with 200 yields 80 bps. Reject negative input before updating the dictionary. Compare source timestamps, not arrival order.

## Live extension and acceptance
On isolated IOS XE, inspect supported telemetry models and subscription transport for the installed release. Use a trusted collector and subscribe to an interface octet counter at a supported interval. Record the actual path, source timestamp, interface identity and decoded counter; compare two samples against the formula. Disconnect collector and observe reconnect behavior. This is a separate live validation task, not a supplied platform-specific configuration.

## Cleanup
Restore any modified fixture using Git diff and manual edits; no network changes in offline exercise. Remove only the disposable live subscription after recording its ID. Never commit real telemetry exports or credentials.

Reference: https://openconfig.net/docs/gnmi/gnmi-specification/
