output "deployment_labels" {
  value       = terraform_data.portfolio_environment.output
  description = "Labels passed to a future cloud resource module."
}
