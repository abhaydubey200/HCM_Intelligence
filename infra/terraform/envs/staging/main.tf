provider "aws" {
  region = var.region
  default_tags {
    tags = {
      project     = "hcm-intelligence"
      environment = "staging"
      owner       = "founder"
      data-class  = "confidential-pii"
      managed-by  = "terraform"
    }
  }
}

module "kms" {
  source = "../../modules/kms"
  name   = "hcm-staging"
  region = var.region
}

module "network" {
  source             = "../../modules/network"
  name               = "staging"
  cidr               = var.vpc_cidr
  azs                = var.azs
  single_nat_gateway = true
  kms_key_arn        = module.kms.key_arn
}

module "app" {
  source             = "../../modules/app"
  name               = "staging"
  region             = var.region
  vpc_id             = module.network.vpc_id
  public_subnet_ids  = module.network.public_subnet_ids
  app_subnet_ids     = module.network.app_subnet_ids
  kms_key_arn        = module.kms.key_arn
  image              = var.initial_image
  certificate_arn    = var.certificate_arn
  db_endpoint        = module.database.endpoint
  db_secret_arn      = module.database.master_secret_arn
  api_min_count      = 1
  api_max_count      = 2
  log_retention_days = 90
  alarm_email        = var.alarm_email
}

module "database" {
  source                     = "../../modules/database"
  name                       = "staging"
  vpc_id                     = module.network.vpc_id
  subnet_ids                 = module.network.data_subnet_ids
  allowed_security_group_ids = [module.app.app_security_group_id]
  kms_key_arn                = module.kms.key_arn
  instance_class             = var.db_instance_class
  multi_az                   = false
  backup_retention_days      = 7
  deletion_protection        = false
}

resource "aws_budgets_budget" "monthly" {
  name         = "hcm-staging-monthly"
  budget_type  = "COST"
  limit_amount = var.monthly_budget_usd
  limit_unit   = "USD"
  time_unit    = "MONTHLY"
  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 80
    threshold_type             = "PERCENTAGE"
    notification_type          = "FORECASTED"
    subscriber_email_addresses = var.alarm_email == "" ? [] : [var.alarm_email]
    subscriber_sns_topic_arns  = [module.app.alarm_topic_arn]
  }
}

output "alb_dns_name" {
  value = module.app.alb_dns_name
}

output "cluster_name" {
  value = module.app.cluster_name
}
