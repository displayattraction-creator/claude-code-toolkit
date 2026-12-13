# Multi-Platform CLI Security Audit & Operations Runbook

> **Authorization & Safety Rule:** Run these commands **only** on hosts, containers, devices, and domains you own or hold explicit written permission to test. Operations that mutate OS firewalls, install daemons, modify production backups, or probe external domains require approval under [`docs/approval-policy.md`](../../docs/approval-policy.md).

AI agents should use this structured command map to distinguish **safe read-only inspection** (`Auto-Allowed`) from **host/network-mutating steps** (`Approval Required`), avoiding destructive defaults or accidental credential leaks.

---

## 1. Ubuntu VPS Hardening & Firewall (`Approval Required`)
Apply patches and enable firewalls intentionally; **always allow SSH before enabling UFW** to prevent remote lockout.

```bash
# OS updates & security patching (Approval Required)
sudo apt update && sudo apt upgrade -y
sudo apt install unattended-upgrades -y
sudo dpkg-reconfigure -plow unattended-upgrades

# Security utilities & firewall/intrusion prevention (Approval Required)
sudo apt install ufw fail2ban curl wget git unzip openssl dnsutils -y

# Firewall: permit SSH before enabling UFW
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
sudo ufw status verbose
# Run ONLY after verifying SSH rule matches your active SSH port:
sudo ufw enable

# Fail2ban & SSH daemon syntax verification
sudo systemctl enable --now fail2ban
sudo fail2ban-client status
sudo fail2ban-client status sshd
sudo sshd -t
sudo systemctl status ssh
```

## 2. Linux Server Read-Only Health, Port & Permission Audit (`Auto-Allowed`)
```bash
whoami && id
hostnamectl && uname -a && uptime
df -h && free -h && lsblk
ps aux
sudo ss -tulpn
sudo ss -tunap
sudo systemctl --failed
sudo journalctl -p warning -n 100
sudo journalctl -u ssh --since "24 hours ago"
last
lastb

# Flag world-writable files or directories in the active project
find . -type f -perm -o+w -print
find . -type d -perm -o+w -print
```
*(Interactive `top` requires a TTY; prefer `ps aux --sort=-%cpu | head -n 20` in non-interactive shells.)*

## 3. Node.js & Python Dependency Audits
```bash
# Node.js / npm (Read-only checks: Auto-Allowed; package installs/fixes: Approval Required)
node --version && npm --version
npm audit
npm audit --omit=dev
npm outdated
npm ls
# Clean deterministic CI install (disposable/CI):
npm ci
# Review changelogs and re-run test suites before applying:
# npm audit fix

# Python (Prefer running inside project virtualenv)
python --version
python -m pip list
python -m pip list --outdated
python -m pip install pip-audit
python -m pip_audit
```

## 4. Secret, SAST, Container & Dependency Scanners (`Local Repo: Auto-Allowed`)
Also callable safely via [`scripts/run_scanners.py`](../../scripts/run_scanners.py).

```bash
# Always pass --redact when scanning secrets so leaked values are masked in logs
gitleaks detect --source . --redact --verbose

# Source code SAST
semgrep scan --config auto .

# Filesystem & container image vulnerability/secret/misconfig scanning
trivy fs .
trivy image YOUR_DOCKER_IMAGE_NAME

# Open Source Vulnerabilities (OSV-Scanner)
osv-scanner scan source -r .
```

## 5. Authorized Web DAST, TLS/DNS & HTTP Response Verification
```bash
# OWASP ZAP passive baseline against owned/staging HTTPS target (remove report after triage)
docker run --rm -t \
  -v "$(pwd):/zap/wrk/:rw" \
  ghcr.io/zaproxy/zaproxy:stable \
  zap-baseline.py \
  -t https://YOUR-DOMAIN.com \
  -r zap-report.html

# DNS, HTTP status, security headers & TLS certificate expiration
dig YOUR-DOMAIN.com
curl -I https://YOUR-DOMAIN.com
curl -I http://YOUR-DOMAIN.com
curl -sS -o /dev/null -w "%{http_code}\n" https://YOUR-DOMAIN.com
curl -sS https://YOUR-DOMAIN.com/robots.txt
curl -sS https://YOUR-DOMAIN.com/sitemap.xml
curl -sSI https://YOUR-DOMAIN.com

openssl s_client -connect YOUR-DOMAIN.com:443 -servername YOUR-DOMAIN.com </dev/null
echo | openssl s_client -servername YOUR-DOMAIN.com -connect YOUR-DOMAIN.com:443 2>/dev/null \
  | openssl x509 -noout -dates
```

## 6. Malware Scanning (`ClamAV`)
```bash
sudo apt install clamav clamav-daemon -y
sudo freshclam
sudo clamscan -r /var/www --infected
clamscan -r . --infected
```

## 7. Database & Site Backup Hygiene (`Approval Required`)
> **Critical Storage Warning:** Never save `backup.sql` or `website-backup.tar.gz` inside `/var/www/` (public webroot) or inside a Git working tree (`CWE-530`). Write backups to a dedicated off-webroot `0700` directory, restrict permissions (`chmod 600`), encrypt backups at rest, and verify integrity.

```bash
# Example safe destination outside webroot/repo:
mkdir -p /var/backups/app && chmod 700 /var/backups/app

# PostgreSQL & MySQL logical backups
pg_dump -U DB_USER DB_NAME > /var/backups/app/backup.sql && chmod 600 /var/backups/app/backup.sql
mysqldump -u DB_USER -p DB_NAME > /var/backups/app/backup.sql && chmod 600 /var/backups/app/backup.sql

# Website archive & checksum verification
sudo tar -czf /var/backups/app/website-backup.tar.gz /var/www/YOUR_SITE
sha256sum /var/backups/app/website-backup.tar.gz
```

## 8. Docker Runtime Audit (`Auto-Allowed Read-Only`)
```bash
docker --version
docker ps -a
docker images
docker info
docker inspect YOUR_CONTAINER_NAME
docker logs --tail 200 YOUR_CONTAINER_NAME
trivy image YOUR_DOCKER_IMAGE_NAME
```
*(Inspect `docker inspect` for privileged mode, `docker.sock` mounts, `0.0.0.0` admin port bindings, and plaintext `Env` secrets.)*

## 9. Android ADB Security & Performance Diagnostics (`Dedicated Lab/Test Devices Only`)
```bash
adb version
adb devices
adb shell getprop ro.build.version.release
adb shell getprop ro.product.model
adb shell dumpsys package YOUR.PACKAGE.NAME
adb shell dumpsys meminfo YOUR.PACKAGE.NAME
adb shell dumpsys cpuinfo
adb shell dumpsys gfxinfo YOUR.PACKAGE.NAME
adb shell dumpsys activity processes
adb shell dumpsys battery
adb shell df -h
adb shell dumpsys connectivity
# Bound logcat history and treat output as potentially sensitive (strip tokens/PII before saving):
adb logcat -d -t 500
```
*(Run MobSF locally on your test APK; never upload private proprietary APKs to public shared scanners.)*

## 10. Windows PowerShell Host Security Audit (`Run in Elevated PowerShell`)
```powershell
# Read-only security posture inspection (Auto-Allowed)
Get-HotFix
Get-MpComputerStatus
Get-NetFirewallProfile
Get-NetTCPConnection -State Listen
Get-Process
Get-Service

# Active remediation / scan execution (Approval Required)
Start-MpScan -ScanType QuickScan
Set-NetFirewallProfile -Profile Domain,Private,Public -Enabled True
```

## 11. Pre-Commit / Final Release Security Gate
Before publishing or pushing any repository:
```bash
git status
git diff --check
npm audit --omit=dev
semgrep scan --config auto .
gitleaks detect --source . --redact
trivy fs .
osv-scanner scan source -r .
```
