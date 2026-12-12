# Catalogue status

Updated: 2026-12-12T07:08:05.653725+00:00

Counts are based on local records and SHA-256 verification. UNKNOWN means evidence was not available.

## Counts

- sku_records: 119
- packaging_candidates: 119
- required_image_jobs: 1666
- queue_qa_approved_jobs: 40
- queue_owner_approved_jobs: 125
- pending_visual_qa_jobs: 148
- remaining_queue_jobs: 1501
- produced_unique_images: UNKNOWN
- user_approved_unique_images: UNKNOWN
- rejected_unique_images: UNKNOWN
- generated_last_24h: UNKNOWN
- owner_approved_last_24h: UNKNOWN
- erp_completed_product_cards: UNKNOWN
- erp_completed_packaging_cards: UNKNOWN
- connect_completed_product_cards: UNKNOWN
- connect_completed_packaging_cards: UNKNOWN
- vault_completed_product_cards: UNKNOWN
- vault_completed_packaging_cards: UNKNOWN
- images_transferred_to_applications: UNKNOWN
- products_manifest_entries: 378
- products_entries_hash_verified: 378
- products_entries_missing: 0
- products_entries_hash_mismatch: 0
- duplicate_hash_groups: 0
- inventory_conflicts: 12
- industrial_without_sku: 7

## Queue states

- awaiting_identity_evidence: 53
- blocked: 3
- blocked_visual_qa: 32
- owner_approved: 125
- pending: 1263
- pending_visual_qa: 148
- qa_approved: 40
- rejected: 2

## Rates

- Queue accepted jobs: 165/1666 (9.9%); owner approval rate: UNKNOWN.

## Sources and limits

- .codex-product-master/inventory/SKU_MASTER.json
- .codex-product-master/inventory/PACKAGING_CANDIDATES.json
- .codex-product-master/inventory/ADDITIONAL_INDUSTRIAL_PRODUCTS.json
- .codex-product-master/imagegen/queue.csv
- Products/PRODUCTS_MANIFEST.json
- Products file SHA-256
- Owner-approved queue jobs are recorded states, not a count of unique user-approved files.
- Product file counts represent manifest entries; duplicate hashes are reported separately.
- External application card and transfer counts require independent integration evidence.

Per-SKU details, blocked jobs, duplicate paths, and discrepancies are in CATALOG_STATUS.json.
