# Closed-book review batch 03 — Z025–Z030

Existing canonical items; illustrative exhibits. Choose the stated number. No partial credit.

## Z025

Refer to the exhibit. Terraform 1.9, built-in terraform_data resource used as an offline stand-in for a network provisioning object. Existing state contains two objects keyed by switch name. The engineer must rename the inventory key for the first switch without replacing its existing managed object; the second switch must remain untouched. No other inputs change.

```hcl
locals {
  switches = {
    access-a = "192.0.2.10"
    access-b = "192.0.2.11"
  }
}
resource "terraform_data" "switch" {
  for_each = local.switches
  input    = each.value
}
```

After changing the key access-a to access-east, Terraform produces this illustrative plan excerpt:

```text
# terraform_data.switch["access-a"] will be destroyed
# terraform_data.switch["access-east"] will be created
Plan: 1 to add, 0 to change, 1 to destroy.
```

Which additional configuration achieves the requirement on the next plan? (Choose one.)

A. Add lifecycle { create_before_destroy = true } to the resource.
B. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-a"]
  to   = terraform_data.switch["access-east"]
}
```

C. Add the following block:

```hcl
moved {
  from = terraform_data.switch["access-east"]
  to   = terraform_data.switch["access-a"]
}
```

D. Add lifecycle { ignore_changes = [input] } to the resource.

---

## Z026

Refer to the exhibit. The inventory client must fetch one subinterface from a RESTCONF server implementing RFC 8040. The server advertises the fictional YANG 1.1 module below. The intended key values are `Ethernet1/1` and `210`.

```yang
module site-ports {
  yang-version 1.1;
  namespace "urn:example:site-ports";
  prefix sp;
  container ports {
    list subinterface {
      key "port unit";
      leaf port { type string; }
      leaf unit { type uint16; }
      leaf description { type string; }
    }
  }
}
```

Which GET request target selects that exact entry? (Choose one.)

A. `/restconf/data/site-ports:ports/subinterface=210,Ethernet1%2F1`
B. `/restconf/data/site-ports:ports/subinterface=Ethernet1/1,210`
C. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1,210`
D. `/restconf/data/site-ports:ports/subinterface=Ethernet1%2F1%2C210`

---

## Z027

Refer to the exhibit. A provisioning client sends the following request to an RFC 8040 server exposing RFC 8343 `ietf-interfaces`. This is an illustrative exchange excerpt. The authenticated identity may create entries, the physical interface already exists in configuration under the same key, and all submitted values are otherwise valid.

```http
POST /restconf/data/ietf-interfaces:interfaces HTTP/1.1
Host: router.example.net
Content-Type: application/yang-data+json
Content-Length: 125

{"ietf-interfaces:interface":[{"name":"GigabitEthernet1","type":"iana-if-type:ethernetCsmacd","description":"Transit east"}]}
```

Which response should the client handle as a duplicate creation attempt? (Choose one.)

A. `409 Conflict` with RESTCONF error-tag `data-exists`
B. `204 No Content` with the description merged into the existing entry
C. `201 Created` with a second list instance sharing the name
D. `412 Precondition Failed` with an ETag mismatch

---

## Z028

Refer to the exhibit. A team requires a second playbook run against the same access port to report no change. Assume ansible-core 2.19, cisco.ios 11.4.1, IOS XE 17.12, default line matching, and no intervening edits. The exhibit shows `tasks/configure.yml` and an illustrative running-config excerpt after its first successful run.

```yaml
# tasks/configure.yml
- name: Set the access VLAN
  cisco.ios.ios_config:
    parents: interface GigabitEthernet1/0/12
    lines:
      - sw acc vlan 210
```

```text
sw12# show running-config interface GigabitEthernet1/0/12
interface GigabitEthernet1/0/12
 switchport access vlan 210
```

Which edit makes the task converge under ordinary line matching? (Choose one.)

A. Set `match: none` and keep the abbreviated command.
B. Set `replace: block` and keep the abbreviated command.
C. Keep the task and mark it `changed_when: false`.
D. Use `switchport access vlan 210` under the same parent.

---

## Z029

Refer to the exhibit. A reviewer must determine whether the managed interface description drifted. Terraform 1.9 is configured with a provider whose Read operation reports the live description. The backend snapshot predates a recent console edit. The terminal output is illustrative.

```console
$ terraform plan -refresh=false
No changes. Your infrastructure matches the configuration.

$ ssh ops@edge01.example.net
edge01# show running-config interface GigabitEthernet1
interface GigabitEthernet1
 description TEMP-CIRCUIT
```

Configuration and the stored Terraform snapshot both contain `TRANSIT-A`. Which next step produces a plan that evaluates the live value? (Choose one.)

A. Apply the no-change result to update the provider's description cache.
B. Run a fresh `terraform plan` with normal refresh enabled and inspect the description diff.
C. Run the same refresh-disabled plan with `-detailed-exitcode`.
D. Use `terraform show` on the existing state snapshot to make Terraform reread the interface.

---

## Z030

Refer to the exhibit. Two child modules configure a controller for a new site. Assume Terraform 1.9, no dependency references elsewhere, and that `site_ready` completes only after the site becomes usable. Applying `port_profile` first fails because the site is missing.

```hcl
# main.tf
module "site_ready" {
  source    = "./modules/site"
  site_name = "Branch-17"
}

module "port_profile" {
  source    = "./modules/port-profile"
  site_name = "Branch-17"
  profile   = "ACCESS-VOICE"
}
```

Which edit explicitly represents this operational dependency in the graph? (Choose one.)

A. Add `depends_on = [module.site_ready]` inside `module "port_profile"`.
B. Move `module "port_profile"` to the last file loaded alphabetically.
C. Add `depends_on = [module.port_profile]` inside `module "site_ready"`.
D. Pass `local.site_name` to both modules instead of using the same literal twice.

---

