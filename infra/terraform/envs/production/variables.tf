variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "dr_region" {
  type    = string
  default = "ap-south-2"
}

variable "azs" {
  type    = list(string)
  default = ["ap-south-1a", "ap-south-1b", "ap-south-1c"]
}

variable "vpc_cidr" {
  type    = string
  default = "10.30.0.0/16"
}

variable "initial_image" {
  description = "Image used only when the service is first created, e.g. <shared-account>.dkr.ecr.ap-south-1.amazonaws.com/hcm-api:<sha>"
  type        = string
}

variable "certificate_arn" {
  description = "ACM certificate ARN for the API domain"
  type        = string
  default     = ""
}

variable "db_instance_class" {
  type    = string
  default = "db.m7g.large"
}

variable "alarm_email" {
  type    = string
  default = ""
}

variable "monthly_budget_usd" {
  description = "Monthly AWS budget for this account; alerts at 80 percent forecast"
  type        = string
  default     = "1000"
}
