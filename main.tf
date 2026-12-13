terraform {
  required_version = ">= 1.4.0"
}

locals {
  project     = var.project_name
  environment = var.environment
  labels      = { project = local.project, environment = local.environment }
}

resource "terraform_data" "portfolio_environment" {
  input = local.labels
}
