# Labs 47–50: Infrastructure change planning

Authored; execution deferred. Use a disposable IOS XE sandbox only. All output below is illustrative. Never apply a change to production. Prerequisites: Python 3.12, Ansible network collections, Terraform and trusted sandbox access. See repository setup and labs 02–06.

## 47: Ansible interface resource states (1.1)
Resource modules separate intent from transport. Merged preserves unspecified configuration; replaced replaces the specified resource subsection; overridden may remove other resources. Start with rendered, which needs no connection.

Save interface.yml:
```yaml
- hosts: localhost
  gather_facts: false
  tasks:
    - cisco.ios.ios_l3_interfaces:
        config:
          - name: Loopback47
            ipv4:
              - address: 192.0.2.47/32
        state: rendered
      register: plan
    - ansible.builtin.debug:
        var: plan.rendered
```
Run ansible-galaxy collection install cisco.ios, then ansible-playbook interface.yml. Expected commands include interface Loopback47 and ip address 192.0.2.47 255.255.255.255. Verify no connection was opened. Challenge: add Loopback48 with 192.0.2.48/32; solution: append a second config list item with that name and address. Break/fix: omit the prefix and inspect validation failure; restore /32. For live extension use network_cli and cisco.ios.ios, gather resource state before and after merged, run twice and require no second change. Remove only newly created loopbacks after checking dependencies. Offline cleanup: delete scratch playbook.

## 48: ACL ordering and shadow detection (1.1, 1.4)
IOS ACLs use first matching rule. A broad deny can shadow a narrow permit. Build an offline IPv4 model, deliberately limited to source address matching (not a full IOS ACL parser).
```python
from ipaddress import ip_network, ip_address
rules = [("deny","192.0.2.0/24"), ("permit","192.0.2.10/32")]
def decide(address, rules):
    for action, prefix in rules:
        if ip_address(address) in ip_network(prefix):
            return action
    return "deny"
def shadows(rules):
    return [(i,j) for j,(_,b) in enumerate(rules)
            for i,(_,a) in enumerate(rules[:j])
            if ip_network(b).subnet_of(ip_network(a))]
assert decide("192.0.2.10",rules) == "deny"
assert shadows(rules) == [(0,1)]
rules.reverse()
assert decide("192.0.2.10",rules) == "permit"
assert decide("192.0.2.11",rules) == "deny"
print("ACL assertions passed")
```
Save acl.py and run python acl.py. Expected: ACL assertions passed. Challenge: permit .20 as well, without permitting .21. Solution: insert ("permit","192.0.2.20/32") before the /24 deny; assert both cases. Break/fix: move deny to first position; assertion must fail. Live extension: render ios_acls resource module with explicit sequence numbers, review before applying; do not bind to management interface. Verify counters with show access-lists. Cleanup scratch file; if live, remove only lab ACL after detaching any lab binding.

## 49: Terraform replacement versus in-place update (1.2)
Terraform state maps resource addresses to objects. Replacement is not equivalent to an update. Use built-in terraform_data, not a device provider, to isolate lifecycle behavior.
```hcl
terraform {
  required_version = ">= 1.4"
}
variable "vlan" {
  type = number
  default = 47
}
resource "terraform_data" "intent" {
  input = var.vlan
  triggers_replace = var.vlan
}
```
Save main.tf in a new scratch directory. Run terraform init; terraform apply -auto-approve; terraform plan -var vlan=48 -out=change.tfplan; terraform show -json change.tfplan > plan.json. Expected resource action contains delete and create. Inspect with python -c 'import json; print(json.load(open("plan.json"))["resource_changes"][0]["change"]["actions"])'. Challenge: make input changes update in place. Solution: remove triggers_replace, apply baseline and plan again; expect update. Break/fix: set variable to a nonnumeric value; expect type rejection. Never reuse this simulated state for IOS XE. Cleanup terraform destroy -auto-approve in scratch directory, then remove scratch files. Live extension: inspect CiscoDevNet/iosxe provider schema and review actual resource actions before approval.

## 50: RESTCONF OSPF read and model discovery (1.3, 1.6)
RESTCONF paths use YANG module names, not CLI syntax. Discover supported models before assuming native or OpenConfig OSPF paths. Use read-only GET, no write.
```python
import os, requests
base = os.environ["RESTCONF_BASE"].rstrip("/")
assert base.startswith("https://")
with requests.Session() as s:
    s.auth = (os.environ["API_USER"],os.environ["API_PASSWORD"])
    s.verify = os.environ.get("API_CA", True)
    s.headers["Accept"] = "application/yang-data+json"
    r = s.get(base+"/data/ietf-yang-library:modules-state",timeout=20,
              allow_redirects=False)
    if r.status_code != 200:
        raise RuntimeError(f"Discovery HTTP {r.status_code}; check YANG library revision")
    modules = r.json()["ietf-yang-library:modules-state"]["module"]
    print(sorted(m["name"] for m in modules if "ospf" in m["name"].lower()))
```
Save discover.py; install requests; set RESTCONF_BASE to https://sandbox.example/restconf and credentials via shell read prompts. Run python discover.py. Expected: list of advertised OSPF modules, possibly empty. Newer servers may expose ietf-yang-library:yang-library instead; inspect revision and adapt schema rather than ignoring errors. Challenge: print module revisions as pairs; solution: sorted((m["name"],m.get("revision","")) for m in modules if "ospf" in m["name"].lower()). Break/fix: wrong path yields 404; correct using advertised library revision. Verify against device capabilities and official YANG model. Cleanup unset credentials and remove scratch file. No configuration change. Full OSPF CRUD remains a separate curriculum gap.

References: https://docs.ansible.com/ansible/latest/network/index.html ; https://developer.hashicorp.com/terraform/language/resources/terraform-data ; https://www.rfc-editor.org/rfc/rfc8040 ; https://www.rfc-editor.org/rfc/rfc8525
