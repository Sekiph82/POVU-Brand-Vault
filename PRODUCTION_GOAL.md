# POVU — active production goal requirements

This document preserves the owner's latest autonomous production and catalogue directive as part of the active production goal. It supplements the goal objective; it does not replace existing owner approvals, the current SKU-by-SKU order, the 14-view queue, or earlier authorized production rules. The source directive is the owner's pasted prompt, “POVU BRAND VAULT – OTONOM ÜRETİM VE KATALOG TAMAMLAMA TALİMATI” (2026-12-12). If it conflicts with a later owner instruction, follow the later instruction.

## Priorities and required work

1. **P0 — Catalogue reporting:** maintain `CATALOG_STATUS.json`, `CATALOG_STATUS.md`, and daily `reports/catalog-history/` records; publish authorized reporting changes to GitHub main and verify they are accessible. Keep reporting synchronized after production, QA, approval, rejection, and synchronization events. Verify automatic refresh rather than assuming it is working.
2. **P1 — Approved-image inventory:** identify all existing product and packaging images, determine the evidence-backed number of distinct owner-approved images, verify their correct placement in `Products`, detect duplicates and missing files, and separately track generated, QA-passed, owner-approved, rejected and synchronized assets. Preserve and reuse approvals without needless regeneration.
3. **P1 — Production queue:** reconcile each SKU and packaging variant against the current 14 requested image types and available images; separate obsolete tasks, queue missing and rejected work, and preserve the owner's SKU-by-SKU priority and previously approved files.
4. **P1 — SKU and packaging reconciliation:** investigate the 12 known catalogue conflicts, the seven industrial products without SKU codes, and other discrepancies. Resolve only from verified sources; record owner decisions needed separately, never invent identifiers, and continue unrelated work.
5. **P2 — Cross-application synchronization:** compare product, SKU, packaging and image identities in POVU ERP, POVU CONNECT and Brand Vault using existing integration mechanisms. Verify actual completed cards and transfers, fix Vault-side problems, and document external-agent actions with paths, identities and errors. Do not assert a transfer without evidence.

## Production and QA invariants

Continue the existing native ImageGen workflow and current production order without pausing for routine permission, planning, reporting, owner-review waits or batch boundaries. Use catalogue and official assets as references; preserve approved product identity, owner approvals, official character identity, and final logo placement rules. Produce each applicable required image as a final 1024 × 1024 asset, genuine PNG alpha for transparent views, and avoid unnecessary regeneration. Review final pixels, SKU, package shape and size, logo, label and text, approved colours, label-only and carton views, deformation, filenames and duplicates. Keep QA acceptance separate from owner approval; never self-approve for the owner or overwrite approved images. After an actionable failure, make the authorized targeted correction; record unresolved work and continue eligible tasks. Preserve true evidence and do not invent product data or packaging details.

## Reports and evidence

Reports must include source-backed totals and per-SKU/package status: SKU and package counts; completed product and package cards per application; required, uniquely generated, QA-passed, owner-approved, pending-owner, rejected and remaining images; last-24-hour production and approvals; completion and approval rates with denominators; verified application transfers; conflicts, quality defects, blockers, next priorities, timestamps and evidence sources. Use `UNKNOWN` for unverified values. Do not equate queue states or QA passes with unique owner approvals or verified integration.

## Continuation and completion

Read current task state; select the next executable item by priority; perform and verify it, update the queue and reports, commit and push authorized reporting/task changes, verify remote accessibility, then continue automatically. Record exact checkpoints and next work at quota or session limits. Preserve user and parallel work; no destructive reset, force push, GitHub Actions, unapproved paid API, secrets publication or fabricated QA.

Do **not** mark the overarching goal complete until all SKU and packaging cards and required images are finished, QA-passed, required owner approvals obtained, resolvable discrepancies addressed, cross-application synchronization actually verified, reports accessible on GitHub, and no executable open tasks remain in `TASKS.md`. Record outstanding owner approvals and external dependencies explicitly; they prevent a claim that the whole project is complete, but must not stop independent executable work.

The complete original owner directive is preserved locally at `.codex-product-master/handoff/OWNER_DIRECTIVE_20261212.md` (SHA-256 `e0abbe46a1a43d4330389877245306ed59520b42cdcfda9ef97c6e3702615c65`). Read that full text when resuming; this tracked document is the public-safe operational index, not a substitute for the original.
