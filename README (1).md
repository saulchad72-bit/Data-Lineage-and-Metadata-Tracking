# Infrastructure scaffold

This Terraform configuration uses the built-in `terraform_data` resource to validate project/environment inputs without creating billable cloud resources. Replace it with reviewed AWS/Azure resources only after setting up remote state, least-privilege IAM/RBAC, and environment-specific variables.

```bash
terraform init
terraform plan -var-file=terraform.tfvars.example
```
