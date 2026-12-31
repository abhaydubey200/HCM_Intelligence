provider "aws" {
  region = var.region
  default_tags {
    tags = {
      project     = "hcm-intelligence"
      environment = "shared"
      owner       = "founder"
      data-class  = "internal"
      managed-by  = "terraform"
    }
  }
}

module "ecr" {
  source           = "../../modules/ecr"
  repositories     = ["hcm-api"]
  pull_account_ids = var.workload_account_ids
}

output "repository_urls" {
  value = module.ecr.repository_urls
}
