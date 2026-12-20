# Closed-book review batch 05

Seven existing Network Automation exhibits. Choose the stated number of answers. One point per exact answer set. Illustrative exhibits; author review only.

## Z041

Refer to the exhibit. cisco.ios 11.4.1 on IOS XE 17.15. The task owns VLAN 20 only; ordinary VLAN 30 carries an unrelated service. Neither VLAN is reserved.

```yaml
# Before: VLAN 20 DATA, VLAN 30 VOICE
- cisco.ios.ios_vlans:
    config:
      - vlan_id: 20
        name: USERS
    state: overridden
```

Which change preserves VLAN 30 while making the requested change to VLAN 20? (Choose one.)

A. Keep overridden and add check_mode: false.

B. Change state to merged.

C. Change state to rendered and deploy nothing.

D. Set changed_when: false without changing state.

---

## Z042

Refer to the exhibit. Terraform 1.9. Two CI jobs manage the same backend and workspace. The backend supports state locking. Job A is still applying an approved change.

```text
job-A: terraform apply approved.tfplan
job-A: example_vlan.users: Modifying...
job-B: terraform plan
Error: Error acquiring the state lock
Lock Info:
  Operation: OperationTypeApply
  Who: runner-a
  ID: 1728b4c0-0000-4000-8000-000000000001
```

Which action should job B take before making its own change? (Choose one.)

A. Force-unlock the displayed ID and rerun plan.

B. Run plan and apply with -lock=false.

C. Copy the state into a separate workspace and apply to the same VLAN.

D. Wait using a bounded -lock-timeout; generate and review a fresh plan after A releases the lock.

---

## Z043

Refer to the exhibit. Terraform 1.9. The registry offers provider releases 3.2.1 and 3.3.0. Both satisfy the requirement. The committed lock entry records 3.2.1 and a valid checksum for the runner platform.

```hcl
# main.tf
terraform {
  required_providers {
    random = {
      source  = "hashicorp/random"
      version = "~> 3.2"
    }
  }
}
# .terraform.lock.hcl (hashes omitted from exhibit)
provider "registry.terraform.io/hashicorp/random" {
  version     = "3.2.1"
  constraints = "~> 3.2"
}
# CI command: terraform init
```

Which result should a clean checkout produce under normal initialization without -upgrade? (Choose one.)

A. Select 3.3.0 because the registry has a newer compatible version.

B. Install Terraform CLI version 3.2.1.

C. Select provider 3.2.1 and verify its package against the recorded checksums.

D. Read VLAN device state from the lock file.

---

## Z044

Refer to the exhibit. RFC 8040 RESTCONF. The server supports only YANG JSON for this resource. Authentication and TLS succeed. The HTTP exchange is illustrative.

```http
GET /restconf/data/ietf-interfaces:interfaces HTTP/1.1
Host: router.example
Accept: application/xml

HTTP/1.1 406 Not Acceptable
Content-Length: 0
```

Which change corrects response representation negotiation without turning the request into a write? (Choose one.)

A. Set Accept: application/yang-data+json.

B. Set Content-Type: application/yang-data+json but retain the current Accept.

C. Set Accept-Encoding: application/yang-data+json.

D. Change GET to PUT and retain the Accept header.

---

## Z045

Refer to the exhibit. RFC 8040 plain PATCH and RFC 7951 JSON supported. The interface description is writable and no concurrent change occurs. Each option is a separate proposed transaction, with appropriate YANG JSON Content-Type for writes.

```json
{
  "ietf-interfaces:interface": [
    {
      "name": "GigabitEthernet1",
      "description": "OLD",
      "type": "iana-if-type:ethernetCsmacd",
      "enabled": true
    }
  ]
}
```

Which two transactions change only the description to CORE without replacing the entire interface entry? (Choose two.)

A. PUT /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 with only name and description.

B. PATCH /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 with {"ietf-interfaces:interface":[{"name":"GigabitEthernet1","description":"CORE"}]}.

C. DELETE the interface entry, then recreate it with the new description.

D. GET the interface entry with a JSON body containing the new description.

E. PUT /restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1/description with {"ietf-interfaces:description":"CORE"}.

---

## Z046

Refer to the exhibit. Python 3.12. A simplified IPv4 standard ACL evaluator models IOS ordered first-match behavior. The rules contain contiguous masks, no other match conditions, and an implicit deny.

```python
from ipaddress import ip_address, ip_network

rules = [(10, "deny", "192.0.2.0/24"),
         (20, "permit", "192.0.2.10/32")]
def evaluate(source):
    for seq, action, prefix in sorted(
            rules, key=lambda r: ip_network(r[2]).prefixlen,
            reverse=True):
        if ip_address(source) in ip_network(prefix):
            return action
    return "deny"

print(evaluate("192.0.2.10"))
```

Which change makes this evaluator produce the correct decision for the exhibit and preserve configured ACL order? (Choose one.)

A. Keep the sort and change the default action to permit.

B. Evaluate every rule and prefer permit whenever any rule matches.

C. Sort by sequence descending and return the first match.

D. Sort by sequence ascending and return the first match.

---

## Z047

Refer to the exhibit. Python 3.12, Requests 2.32. An authorized HTTPS inventory endpoint returns complete non-streaming responses. Assume `token` is a valid bearer token, neither request redirects and no local credential source overrides the header. No custom auth adapter, retry handler or token refresh callback is installed.

```python
import requests

with requests.Session() as s:
    s.headers.update({"Authorization": "Bearer " + token})
    a = s.get("https://controller.example/api/devices", timeout=5)
    b = s.get("https://controller.example/api/sites", timeout=5)
    a.raise_for_status()
    b.raise_for_status()
```

Which two statements describe the session behavior? (Choose two.)

A. The session can reuse a connection to the same origin.

B. A 401 response automatically obtains a new bearer token.

C. The Authorization header is included in both requests unless overridden.

D. Creating a session makes HTTP error responses impossible.

E. TLS certificate verification is disabled by default.

---

