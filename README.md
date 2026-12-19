# DPDPA assessment workbench

Local noncommercial reference evaluation of [Everything TMT's DPDPA Playbook](https://github.com/siddharthaiyar9-lang/dpdpa-engine/tree/782be71bc790b98f9570d7d320bca53ef13e5f06) by Siddharth Aiyar. All 117 files under platform match tree c348c6021465b699d8818bc70fd07d8f2b94cb1c. See platform/NOTICE, platform/LICENSE (AGPL-3.0-only) and platform/LICENSE-CONTENT.txt (CC BY-NC-SA 4.0). The root Apache license does not relicense these files. Added only surrounding scripts, documentation and review artifacts.

## Start

Use Node 24 (tested 24.22.3, npm 11.19.1). From the repository root on PowerShell, macOS or Linux, run each command after the previous succeeds.

```
npm run setup
npm test
npm run build
npm start
```

Open http://127.0.0.1:3000 on the same machine. Stop with Ctrl+C and restart with npm start. Keep the service private. Anyone with access can select another identity. Use fictional data only. Stop before backing up the entire platform/data folder including team, engagements and attachments to protected storage. To restore, stop, move the current data folder aside, copy the saved folder back to platform/data, restart and verify engagement counts and files. Never commit backups.

## Verification

Run python inventory.py to check original hashes and generate static indexes. With Python Playwright and Chromium on PATH, run python verify.py after building on Linux. It uses disposable storage and port 3117. For python compare.py start a separate build of the pinned commit on loopback port 3118 alongside port 3000, both with the fresh demo. Compare only fictional data. Review logs include CLI v1.0.0 and web v1.4.0 results separately.

## Route and role guide

Layout and Chrome wrap the pages listed in review/inventory.csv. Forms submit to lib/actions.ts. The store reads session cookies and local JSON. View and progress recompute coverage and findings through src rules, scoring and gaps. See review/actions.csv for static guard references across 38 mutations.

| Area | Access |
| --- | --- |
| Home, dashboard and reports | Visible engagements, demo open to all |
| Profile, register and scoping | Team writers except client lead |
| Assessment and sector | Team writers except client lead, system tests require technical reviewer |
| Legal interpretation and library upgrades | Partner |
| Archive and restore | Admin, partner or engagement manager |
| Delete engagement | Admin or partner |
| Files | Engagement visibility required |

These are pilot controls. Static indexing cannot establish authorization. Remaining checks include exhaustive permissions, all evidence and import cases, full custom assessment and workshop lifecycle, backup recovery and visual comparisons beyond the dashboard.
