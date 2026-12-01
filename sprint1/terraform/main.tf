terraform {
  required_providers {
    iosxe = {
      source = "CiscoDevNet/iosxe"
    }
  }
}
variable "url" { type = string }
variable "username" { type = string }
variable "password" {
  type = string
  sensitive = true
}
provider "iosxe" {
  url = var.url
  username = var.username
  password = var.password
  insecure = false
}
resource "iosxe_interface_loopback" "lab" {
  name = 123
  description = "AUTOCOR disposable loopback"
}
