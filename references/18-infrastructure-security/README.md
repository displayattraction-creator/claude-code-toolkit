# 18 — Infrastructure Security

Load this domain when the detected stack includes containerization, orchestration, or Infrastructure-as-Code (`Dockerfile`, `docker-compose.yml`, Kubernetes manifests, Terraform `.tf`, Helm charts).

## Implemented Categories
- [Containers & Infrastructure-as-Code (IaC)](containers-and-iac.md) — Load when reviewing Dockerfiles, Compose configs, Kubernetes specs, or Terraform/IaC modules.
- [Kubernetes & Container Runtime Isolation](kubernetes-and-runtime-isolation.md) — Load when auditing Kubernetes manifests, Helm charts, `securityContext`, RBAC, `NetworkPolicy`, or container socket mounts.
- [CI/CD Runner & Pipeline Secret Hygiene](ci-cd-runner-and-secret-hygiene.md) — Load when auditing `.github/workflows/*.yml`, GitLab CI, Jenkins, artifact exposure, or workflow expression injection.
- [Self-Hosted PaaS, Proxies, BaaS & Observability Hardening](self-hosted-paas-proxy-and-observability.md) — Load when securing `docker.sock` panels (`Coolify`, `Dokploy`, `Portainer`, `Dozzle`), edge proxies (`Caddy`, `Traefik`, `Nginx Proxy Manager`), `Supabase`/`Redis`/`MinIO`, or `Grafana`/`Prometheus`/`Uptime Kuma`.
