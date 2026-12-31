variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "workload_account_ids" {
  description = "Staging and production AWS account IDs"
  type        = list(string)
}
