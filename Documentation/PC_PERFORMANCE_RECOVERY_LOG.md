# PC Performance & Hang Recovery Log

Verified record of workstation performance diagnostics, approved cleanup steps, skipped locked files, before/after resource metrics, and remaining root causes under [`AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md`](../AI_AUTONOMOUS_PC_HANG_RECOVERY_POLICY.md). **Never store passwords, session cookies, tokens, or personal files here.**

---

## Entry Template
```markdown
### [YYYY-MM-DD HH:MM] <Summary of Detected Issue>
- **Detected Problem:** <e.g., Sustained >85% RAM pressure during Unreal + Chrome + Flutter session>
- **Baseline Metrics:** CPU `<value/NOT TESTED>` | RAM `<used/free>` | Disk `<free>` | GPU/VRAM `<status>`
- **Top Resource Consumers:** <process summary (Category A/B/C)>
- **Safe Cleanup Performed:** <locations cleaned, locked/skipped files, approximate space recovered>
- **Approval Requests (If Any):** <Recycle Bin / Cache clear / Process close — Approved or Declined>
- **Post-Recovery Verification:** <Before vs. After metrics + active project integrity confirmation>
- **Remaining Root Cause / Recommendation:** <e.g., RAM upgrade, closing unused Unreal viewport, memory leak fix>
```
