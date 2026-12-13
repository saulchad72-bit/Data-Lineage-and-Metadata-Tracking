# Deployment notes

The local demo runs without cloud credentials. The `infra/` directory contains a minimal Terraform planning scaffold and `Dockerfile` provides a repeatable container entrypoint. Before a real deployment, define a remote state backend, secret management, network boundaries, service identities, monitoring, and a rollback procedure.
