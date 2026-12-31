variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "github_repository" {
  description = "owner/name of the GitHub repository allowed to assume the CI roles"
  type        = string
  default     = "abhaydubey200/HCM_Intelligence"
}

variable "account_kind" {
  description = "shared (ECR, image builds) or workload (staging, production)"
  type        = string
  validation {
    condition     = contains(["shared", "workload"], var.account_kind)
    error_message = "account_kind must be shared or workload."
  }
}

variable "environment" {
  description = "Environment name for workload accounts (staging or production); 'shared' for the shared account"
  type        = string
}
