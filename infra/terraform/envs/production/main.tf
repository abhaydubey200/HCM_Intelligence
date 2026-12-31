provider "aws" {
  region = var.region
  default_tags {
    tags = {
      project     = "hcm-intelligence"
      environment = "production"
      owner       = "founder"
      data-class  = "confidential-pii"
      managed-by  = "terraform"
    }
  }
}

provider "aws" {
  alias  = "dr"
  region = var.dr_region
}

module "kms" {
  source = "../../modules/kms"
  name   = "hcm-production"
  region = var.region
}

module "network" {
  source             = "../../modules/network"
  name               = "production"
  cidr               = var.vpc_cidr
  azs                = var.azs
  single_nat_gateway = false
  kms_key_arn        = module.kms.key_arn
}

module "app" {
  source             = "../../modules/app"
  name               = "production"
  region             = var.region
  vpc_id             = module.network.vpc_id
  public_subnet_ids  = module.network.public_subnet_ids
  app_subnet_ids     = module.network.app_subnet_ids
  kms_key_arn        = module.kms.key_arn
  image              = var.initial_image
  certificate_arn    = var.certificate_arn
  db_endpoint        = module.database.endpoint
  db_secret_arn      = module.database.master_secret_arn
  api_min_count      = 2
  api_max_count      = 6
  log_retention_days = 365
  alarm_email        = var.alarm_email
}

module "database" {
  source                     = "../../modules/database"
  name                       = "production"
  vpc_id                     = module.network.vpc_id
  subnet_ids                 = module.network.data_subnet_ids
  allowed_security_group_ids = [module.app.app_security_group_id]
  kms_key_arn                = module.kms.key_arn
  instance_class             = var.db_instance_class
  multi_az                   = true
  backup_retention_days      = 35
  deletion_protection        = true
}

resource "aws_budgets_budget" "monthly" {
  name         = "hcm-production-monthly"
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

# ---------- backups copied to the DR region ----------
module "kms_dr" {
  source    = "../../modules/kms"
  providers = { aws = aws.dr }
  name      = "hcm-production-dr"
  region    = var.dr_region
}

resource "aws_backup_vault" "primary" {
  name        = "hcm-production"
  kms_key_arn = module.kms.key_arn
}

resource "aws_backup_vault" "dr" {
  provider    = aws.dr
  name        = "hcm-production-dr"
  kms_key_arn = module.kms_dr.key_arn
}

resource "aws_backup_plan" "this" {
  name = "hcm-production"
  rule {
    rule_name         = "daily"
    target_vault_name = aws_backup_vault.primary.name
    schedule          = "cron(0 20 * * ? *)"
    lifecycle {
      delete_after = 35
    }
    copy_action {
      destination_vault_arn = aws_backup_vault.dr.arn
      lifecycle {
        delete_after = 35
      }
    }
  }
}

data "aws_iam_policy_document" "backup_trust" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["backup.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "backup" {
  name               = "hcm-production-backup"
  assume_role_policy = data.aws_iam_policy_document.backup_trust.json
}

resource "aws_iam_role_policy_attachment" "backup" {
  role       = aws_iam_role.backup.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSBackupServiceRolePolicyForBackup"
}

resource "aws_backup_selection" "db" {
  name         = "database"
  plan_id      = aws_backup_plan.this.id
  iam_role_arn = aws_iam_role.backup.arn
  resources    = [module.database.instance_arn]
}

output "alb_dns_name" {
  value = module.app.alb_dns_name
}

output "cluster_name" {
  value = module.app.cluster_name
}
