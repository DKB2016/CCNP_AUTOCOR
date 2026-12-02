# Lab 33: CA-signed TLS and hostname verification (3.5, 3.6)

## Theory and prerequisites
A CSR carries a public key and requested identity; the CA signs a certificate, not the private key. A client validates the chain, validity period and reference hostname. SAN identifies the service; serverAuth constrains intended usage. A production intermediate CA should issue leaf certificates while the root remains protected. Use Bash and OpenSSL 1.1.1+ on an isolated workstation. No network or credentials required.

## Guided exercise
Save as tls-lab.sh and run with bash. All generated keys are disposable and removed on exit.
```bash
set -eu
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
cd "$d"
umask 077
openssl req -x509 -newkey rsa:2048 -nodes -keyout ca.key -out ca.pem -days 2 -subj /CN=AUTOCOR-Lab-CA 2>/dev/null
openssl req -new -newkey rsa:2048 -nodes -keyout server.key -out server.csr -subj /CN=lab.example 2>/dev/null
printf 'subjectAltName=DNS:lab.example\nextendedKeyUsage=serverAuth\n' > ext.cnf
openssl x509 -req -in server.csr -CA ca.pem -CAkey ca.key -CAcreateserial -out server.pem -days 1 -extfile ext.cnf 2>/dev/null
openssl verify -CAfile ca.pem -verify_hostname lab.example server.pem
if openssl verify -CAfile ca.pem -verify_hostname wrong.example server.pem; then exit 1; fi
openssl version
```

## Verification and evidence
Expected: valid hostname succeeds; wrong hostname fails. Captured local execution on 2026-12-01 (not RHEL9 or live controller):
```text
server.pem: OK
CN=lab.example
error 62 at 0 depth lookup: hostname mismatch
error server.pem: verification failed
OpenSSL 3.5.5 27 Jan 2026 (Library: OpenSSL 3.5.5 27 Jan 2026)
```
Script exited zero. This verifies certificate files, not a TLS handshake.

## Break/fix and independent challenge
Before the version command, generate a second CA and verify the original leaf against it. Predict failure even when hostname is correct. Then inspect SAN and expiry. Explain why disabling verification is not a fix.

## Worked solution
```bash
openssl req -x509 -newkey rsa:2048 -nodes -keyout other.key -out other.pem -days 2 -subj /CN=OtherCA
if openssl verify -CAfile other.pem -verify_hostname lab.example server.pem; then exit 1; fi
openssl x509 -in server.pem -noout -ext subjectAltName -dates
```
Illustrative result: issuer trust failure; SAN DNS:lab.example. Challenge not executed in recorded run.

## Deployment and rollback
For a disposable controller, generate CSR using its documented certificate workflow, obtain a CA-issued leaf and intermediate chain, import them with the matching private key where required, bind to the intended HTTPS service, and distribute only CA public certificates to clients. Exact import procedure depends on controller version. Verify with curl --cacert ca.pem https://lab.example/ using authorized DNS and endpoint, then test wrong trust and hostname. Preserve previous service certificate and binding before changing them; restore both if validation fails. Never commit private keys. Local cleanup is automatic via trap.

Reference: https://docs.openssl.org/3.5/man1/openssl-verify/
