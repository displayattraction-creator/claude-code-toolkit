# Kubernetes & Container Runtime Isolation

## Standards Mapping
- **OWASP Top 10:** A05:2021 Security Misconfiguration / A01:2021 Broken Access Control
- **CIS Kubernetes Benchmark / NSA-CISA K8s Hardening Guide**
- **CWE:** CWE-250 (Execution with Unnecessary Privileges), CWE-284 (Improper Access Control), CWE-732 (Incorrect Permission Assignment)

---

## 1. Attack Techniques and Vulnerability Classes
- **Control-Plane & Kubelet Exposure:** Anonymous/unauthenticated API server bindings (`system:anonymous`), exposed kubelet read/exec ports (`10250`), or unauthenticated `etcd` (`2379`).
- **Host & Socket Escape:** Mounting `/var/run/docker.sock`, running `privileged: true`, `hostPID`/`hostNetwork`/`hostPath` mounts, or excessive Linux capabilities (`CAP_SYS_ADMIN`).
- **Over-Privileged ServiceAccounts & RBAC:** Auto-mounted ServiceAccount tokens combined with wildcard RBAC (`verbs: ["*"]`, `resources: ["secrets"]`) or missing `NetworkPolicy` isolation.

## 2. How Vulnerabilities Occur
- Default pod specs omit `securityContext` hardening, mount host sockets for convenience, or attach cluster-admin roles to application namespaces.

## 3. Realistic Attacker Scenarios
A compromised web container uses an auto-mounted ServiceAccount token or mounted `docker.sock` to read secrets across namespaces or spawn a privileged host container.

## 4. Affected Technologies and Components
- Kubernetes YAML/Helm charts, Docker Compose, containerd/Docker, EKS/GKE/AKS manifests.

## 5. Safe, Authorized Testing Procedures
- **Scope:** Static IaC/manifest review (and `checkov`/`trivy` if installed and authorized). Never probe external cluster ports without explicit scope.

## 6. Expected Secure Behavior
- Pods run non-root (`runAsNonRoot: true`), `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities: {drop: ["ALL"]}`, and `automountServiceAccountToken: false` unless required.
- No `docker.sock` or sensitive `hostPath` mounts; least-privilege namespace-scoped RBAC; explicit `NetworkPolicy` ingress/egress defaults.

## 7. Reliable Detection Methods
- Inspect Kubernetes/Helm/Compose files for `privileged: true`, `hostNetwork`, `hostPID`, `/var/run/docker.sock`, `ClusterRoleBinding` to `cluster-admin`, and plaintext secrets in `env` vs. external secret stores.

## 8. Finding Verification
- Identify exact manifest line/resource granting privileged host access or wildcard RBAC (`FAIL`).

## 9. Framework-Specific Remediation
- Enforce Pod Security Standards (`restricted` profile), drop all capabilities, disable `automountServiceAccountToken` by default, isolate workloads with `NetworkPolicy`, and restrict API/kubelet/etcd access via TLS + RBAC.

## 10. Regression Tests
Run static IaC policy checks (`trivy config` / `checkov`) in CI to fail builds introducing `privileged: true` or wildcard RBAC.

## 11. Post-Fix Verification
Re-run static IaC validation after manifest hardening and confirm zero high/critical policy violations.

## 12. False-Positive Possibilities
- Dedicated cluster-level CNI/monitoring DaemonSets that legitimately require specific host capabilities (document exception and scope tightly).

## 13. Limitations and Untested Scenarios
- Live cluster runtime admission controllers, cloud metadata firewalling, and node OS kernel patches require authorized cluster inspection (`NOT TESTED` offline).
