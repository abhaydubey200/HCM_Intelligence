variable "name" {
  description = "Environment name, e.g. staging or production"
  type        = string
}

variable "region" {
  type = string
}

variable "vpc_id" {
  type = string
}

variable "public_subnet_ids" {
  type = list(string)
}

variable "app_subnet_ids" {
  type = list(string)
}

variable "kms_key_arn" {
  type = string
}

variable "image" {
  description = "Initial container image; CI deploys new images by digest afterwards"
  type        = string
}

variable "certificate_arn" {
  description = "ACM certificate for HTTPS. Empty means HTTP only (staging bootstrap only)."
  type        = string
  default     = ""
}

variable "db_endpoint" {
  type = string
}

variable "db_secret_arn" {
  type = string
}

variable "api_cpu" {
  type    = number
  default = 512
}

variable "api_memory" {
  type    = number
  default = 1024
}

variable "api_min_count" {
  type    = number
  default = 2
}

variable "api_max_count" {
  type    = number
  default = 6
}

variable "log_retention_days" {
  type    = number
  default = 365
}

variable "alarm_email" {
  description = "Email for alarms; empty to skip the subscription"
  type        = string
  default     = ""
}

variable "app_db_password_version" {
  description = "Increase to generate and store a new hcm_app password; the next deploy's migrate task applies it"
  type        = number
  default     = 1
}
