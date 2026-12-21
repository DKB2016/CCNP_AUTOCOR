# Review batch 11 — Operations

Closed-book practice. Exhibits are illustrative. Select the stated number of options.

## O009

Refer to the exhibit. A collector on Python 3.12 drives an IOS XE 17.12 SSH CLI through an interactive session. Its SSH reader waits for `edge01#` before handing the text to a parser. The account is authorized for the show command and to set the terminal length for its own session. The captured prefix is illustrative.

**SSH read trace**

```text
2026-12-11T09:05:01Z prompt=edge01# command="show interfaces"
2026-12-11T09:05:02Z data="GigabitEthernet1/0/1 is up, line protocol is up\r\n..."
2026-12-11T09:05:02Z data=" --More-- "
2026-12-11T09:05:32Z TimeoutError: expected terminal prompt "edge01#"
2026-12-11T09:05:32Z parse_started=false
```

Which change addresses the evidenced cause and makes the dataset safe to treat as complete? (Choose one.)

A. Lengthen the prompt wait and parse the initial buffered page when the deadline expires.
B. Mark the pager token as equivalent to the final device prompt and hand the first page to the parser.
C. Reinstall the parser schema because it timed out while transforming raw output.
D. Set `terminal length 0` for the collector's session, rerun the command, and require the final prompt before parsing.

---

## O010

Refer to the exhibit. A pyATS 25.11 AEtest suite acquires a session during `CommonSetup`, then verifies mandatory baseline evidence. A failed baseline must bypass all testcases and still run cleanup. Assume `before` is a valid Boolean supplied by the fixture and that cleanup can release a partially initialized session.

**aetest excerpt**

```python
from pyats import aetest

class CommonSetup(aetest.CommonSetup):
    @aetest.subsection
    def establish_baseline(self, before):
        if not before:
            # Outcome call goes here.
            pass

class ChangeTests(aetest.Testcase):
    @aetest.test
    def verify(self):
        assert self.parent.parameters["after_ok"]

class CommonCleanup(aetest.CommonCleanup):
    @aetest.subsection
    def close_session(self, release_session):
        release_session()
```

Which replacement for `pass` makes AEtest record the baseline failure and jump directly to resource cleanup? (Choose one.)

A. `self.failed('Baseline missing', goto=['common_cleanup'])`
B. `self.skipped('Baseline missing')`
C. `self.failed('Baseline missing', goto=['exit'])`
D. `self.passed('Baseline missing', goto=['common_cleanup'])`

---

## O013

Refer to the exhibit. An inventory client uses OpenSSL 3.0 and trusts `root.pem`. The leaf is valid for `inventory.example.net` and its issuer is `Fabric SubCA`. The root directly signed that intermediate. Fresh clients cannot fetch or cache intermediates. These are illustrative excerpts from the same endpoint.

**TLS inspection**

```console
$ openssl s_client -connect inventory.example.net:443 \
    -servername inventory.example.net -CAfile root.pem \
    -verify_hostname inventory.example.net -verify_return_error -showcerts
...
Certificate chain
 0 s:CN=inventory.example.net
   i:CN=Fabric SubCA
...
verify error:num=20:unable to get local issuer certificate
```

**Local verification with the supplied intermediate**

```console
$ openssl verify -CAfile root.pem -untrusted fabric-subca.pem \
    -verify_hostname inventory.example.net inventory-leaf.pem
inventory-leaf.pem: OK
```

Which server-side change makes verification work for these clients with the original trust configuration? (Choose one.)

A. Replace the server leaf with `root.pem`.
B. Serve the leaf followed by `fabric-subca.pem` as the server chain.
C. Serve the leaf followed directly by `root.pem`.
D. Set a new server hostname and keep sending the same leaf only.

---

## O014

Refer to the exhibit. An NGINX 1.26 TLS 1.3 listener fronts an automation API. A test client trusts the API server CA and verifies the endpoint identity. The automation client certificates are issued by the separate CA in `clients-ca.pem`. The requirement is to admit only clients that prove possession of a private key for an accepted client certificate through TLS client authentication.

**Listener configuration excerpt**

```nginx
server {
    listen 443 ssl;
    server_name inventory.example.net;
    ssl_protocols TLSv1.3;
    ssl_certificate /etc/nginx/tls/server-chain.pem;
    ssl_certificate_key /etc/nginx/tls/server.key;
    ssl_client_certificate /etc/nginx/tls/clients-ca.pem;
    ssl_verify_client optional;
}
```

Which change makes certificate authentication mandatory for incoming clients? (Choose one.)

A. Set `ssl_verify_client on;` and keep the configured client CA.
B. Keep `ssl_verify_client optional;` and shorten the TLS session timeout.
C. Replace `ssl_certificate` with the client CA certificate.
D. Set `ssl_verify_client optional_no_ca;`.

---

## O015

Refer to the exhibit. A team is rotating the server CA for an HTTPS controller. Linux automation runners use Python 3.12 with explicit OpenSSL CA bundles and strict hostname verification. Each root is independent and the new leaf is correctly issued under the new root for the same identity. The service has a single active server chain at any instant, and client updates are rolling.

**Illustrative trust inventory before the change**

```yaml
endpoint: inventory.example.net
active_chain: old-leaf-to-old-root
runners:
  - pool: east
    trusted_roots: [old-root]
  - pool: west
    trusted_roots: [old-root]
candidate_chain: new-leaf-to-new-root
```

Which sequence avoids expected verification failures during the rollout and ends with only the new root trusted? (Choose one.)

A. Switch the server chain, then replace each runner bundle with the new root as runners become available.
B. Replace the old root with the new root in every runner bundle first, then switch the chain.
C. Leave the old root in each bundle during the switch and change the service DNS name.
D. Install both roots in all runner bundles, confirm the transition trust, switch the served chain, verify all pools, then remove the old root.

---

## O016

Refer to the exhibit. An inventory agent on Python 3.12 and Requests 2.32.5 accepts at most 1 MiB of decoded response body and must bound a stalled read. HTTPS verification is enabled and normal servers sometimes send gzip-compressed, chunked responses. The body must be complete and within budget before parsing or updating inventory.

**Client excerpt**

```python
import requests

def fetch_inventory(url):
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()
```

**Illustrative response headers**

```http
HTTP/1.1 200 OK
Content-Type: application/json
Content-Encoding: gzip
Transfer-Encoding: chunked
```

Which two changes enforce the requirements? (Choose two.)

A. Set `stream=True` and count decoded bytes from `iter_content` before buffering each chunk, closing and rejecting the transfer if the limit would be exceeded.
B. Use `Content-Length` as the sole size gate before parsing.
C. Keep finite connect and read timeouts. Parse only after the bounded streaming loop completes successfully.
D. Allow `stream=True` but access `response.content` before checking its size.
E. Use `response.raw` to count the compressed wire bytes and treat a small wire size as a decoded size guarantee.

---

## O017

Refer to the exhibit. An inventory service account uses OAuth 2.0 client credentials and needs only `GET /devices`. Assume OpenAPI 3.1.0 and an authorization service that issues only requested approved scopes. The API enforces the displayed scope per operation. The current account can request both scopes.

**API authorization excerpt**

```yaml
paths:
  /devices:
    get:
      security:
        - inventoryOAuth: [inventory.read]
      responses:
        '200':
          description: Inventory returned
  /devices/{id}:
    parameters:
      - name: id
        in: path
        required: true
        schema:
          type: string
    patch:
      security:
        - inventoryOAuth: [inventory.write]
      responses:
        '204':
          description: Device updated
components:
  securitySchemes:
    inventoryOAuth:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.net/token
          scopes:
            inventory.read: Read inventory
            inventory.write: Modify inventory
```

Which authorization change prevents the collector identity itself from obtaining write-capable tokens and retains read access? (Choose one.)

A. Keep both scopes available to the service account and delete the collector's PATCH code.
B. Rename the `inventory.write` scope and give its renamed equivalent to the collector.
C. Restrict the authorization service's grant for the collector identity to `inventory.read` and request that scope when obtaining a token.
D. Use the same read/write grant and shorten the token's lifetime.

---

## O018

Refer to the exhibit. Assume Prometheus 3.x. A collector exposes one sample per interface per scrape. Interface IDs are stable; descriptions may be edited frequently and can contain arbitrary text.

```text
# at 10:00
if_in_octets{device="r1",if_id="17",description="WAN-A"} 1000
# at 10:01
if_in_octets{device="r1",if_id="17",description="WAN-primary"} 1600
```

Which design keeps a stable counter series when the description changes? (Choose one.)

A. Keep descriptions as labels and reset the counter on each edit.
B. Use stable device and interface IDs as labels; keep mutable descriptions in separate inventory metadata.
C. Replace the device ID with the description.
D. Add the scrape timestamp as a label.

---

