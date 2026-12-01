terraform {
  required_version = ">= 1.4"
}
variable "vlans" {
  type = map(string)
  default = { "10" = "USERS", "20" = "SERVERS" }
}
resource "terraform_data" "vlan" {
  for_each = var.vlans
  input = { id = tonumber(each.key), name = each.value }
}
output "desired" { value = { for k, v in terraform_data.vlan : k => v.output } }
