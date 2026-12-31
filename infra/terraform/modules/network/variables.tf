variable "name" {
  type = string
}

variable "cidr" {
  type    = string
  default = "10.20.0.0/16"
}

variable "azs" {
  description = "Three availability zones"
  type        = list(string)
}

variable "single_nat_gateway" {
  description = "true for staging (one NAT), false for production (one per AZ)"
  type        = bool
  default     = false
}

variable "kms_key_arn" {
  type = string
}

variable "flow_log_retention_days" {
  type    = number
  default = 365
}
