# Organisation guardrails (service control policies). Applied by the founder from the management
# account through IAM Identity Center; CI does not hold management-account credentials.
# Region restriction uses the AWS Control Tower Region deny control, configured in the console.

provider "aws" {
  region = var.region
  default_tags {
    tags = {
      project    = "hcm-intelligence"
      owner      = "founder"
      managed-by = "terraform"
    }
  }
}

variable "region" {
  type    = string
  default = "ap-south-1"
}

variable "target_ids" {
  description = "Organisational unit IDs (for example the Workloads and Shared OUs) to attach the guardrails to"
  type        = list(string)
}

variable "exempt_role_patterns" {
  description = "Principals allowed to manage security services (Control Tower and the break-glass role)"
  type        = list(string)
  default = [
    "arn:aws:iam::*:role/AWSControlTowerExecution",
    "arn:aws:iam::*:role/aws-controltower-*",
    "arn:aws:iam::*:role/hcm-break-glass",
  ]
}

data "aws_iam_policy_document" "guardrails" {
  statement {
    sid       = "DenyLeavingOrganisation"
    effect    = "Deny"
    actions   = ["organizations:LeaveOrganization"]
    resources = ["*"]
  }

  statement {
    sid       = "DenyRootUser"
    effect    = "Deny"
    actions   = ["*"]
    resources = ["*"]
    condition {
      test     = "StringLike"
      variable = "aws:PrincipalArn"
      values   = ["arn:aws:iam::*:root"]
    }
  }

  statement {
    sid    = "ProtectAuditAndDetection"
    effect = "Deny"
    actions = [
      "cloudtrail:StopLogging", "cloudtrail:DeleteTrail", "cloudtrail:UpdateTrail", "cloudtrail:PutEventSelectors",
      "guardduty:DeleteDetector", "guardduty:DisassociateFromMasterAccount", "guardduty:DisassociateFromAdministratorAccount",
      "guardduty:UpdateDetector", "securityhub:DisableSecurityHub", "securityhub:DisassociateFromAdministratorAccount",
      "config:StopConfigurationRecorder", "config:DeleteConfigurationRecorder", "config:DeleteDeliveryChannel",
      "access-analyzer:DeleteAnalyzer",
    ]
    resources = ["*"]
    condition {
      test     = "ArnNotLike"
      variable = "aws:PrincipalArn"
      values   = var.exempt_role_patterns
    }
  }

  statement {
    sid       = "ProtectTerraformState"
    effect    = "Deny"
    actions   = ["s3:DeleteBucket", "s3:PutBucketVersioning", "s3:PutLifecycleConfiguration", "s3:DeleteBucketPolicy"]
    resources = ["arn:aws:s3:::hcm-tfstate-*"]
    condition {
      test     = "ArnNotLike"
      variable = "aws:PrincipalArn"
      values   = var.exempt_role_patterns
    }
  }

  statement {
    sid       = "ProtectEncryptionKeys"
    effect    = "Deny"
    actions   = ["kms:ScheduleKeyDeletion", "kms:DisableKey"]
    resources = ["*"]
    condition {
      test     = "ArnNotLike"
      variable = "aws:PrincipalArn"
      values   = concat(var.exempt_role_patterns, ["arn:aws:iam::*:role/hcm-github-apply"])
    }
  }

  statement {
    sid       = "DenyIamUserAccessKeys"
    effect    = "Deny"
    actions   = ["iam:CreateAccessKey", "iam:CreateUser", "iam:CreateLoginProfile"]
    resources = ["*"]
    condition {
      test     = "ArnNotLike"
      variable = "aws:PrincipalArn"
      values   = var.exempt_role_patterns
    }
  }
}

resource "aws_organizations_policy" "guardrails" {
  name        = "hcm-guardrails"
  description = "Deny leaving the org, root use, disabling audit and detection, state and key deletion, IAM users"
  type        = "SERVICE_CONTROL_POLICY"
  content     = data.aws_iam_policy_document.guardrails.json
}

resource "aws_organizations_policy_attachment" "guardrails" {
  for_each  = toset(var.target_ids)
  policy_id = aws_organizations_policy.guardrails.id
  target_id = each.value
}
