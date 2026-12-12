# Catalogue status

Updated: 2026-12-12T16:58:55.799543+00:00

Counts are based on local records and SHA-256 verification. UNKNOWN means evidence was not available.

## Counts

- sku_records: 119
- packaging_candidates: 119
- required_image_jobs: 1666
- queue_qa_approved_jobs: 58
- queue_owner_approved_jobs: 125
- pending_visual_qa_jobs: 116
- remaining_queue_jobs: 1483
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
- products_manifest_entries: 399
- products_entries_hash_verified: 399
- products_entries_missing: 0
- products_entries_hash_mismatch: 0
- duplicate_hash_groups: 0
- inventory_conflicts: 12
- industrial_without_sku: 7
- products_image_files: 399
- products_unregistered_files: 0

## Queue states

- awaiting_identity_evidence: 53
- blocked: 4
- blocked_visual_qa: 49
- owner_approved: 125
- pending: 1259
- pending_visual_qa: 116
- qa_approved: 58
- rejected: 2

## Rates

- Queue accepted jobs: 183/1666 (10.98%); owner approval rate: UNKNOWN.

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
- ERP comparison is static seed data; it does not establish live database or CONNECT synchronization.

Per-SKU details, blocked jobs, duplicate paths, and discrepancies are in CATALOG_STATUS.json.

## SKU and packaging status

| SKU | Packaging | Quantity | Jobs | Accepted jobs | Products files |
| --- | --- | --- | ---: | ---: | ---: |
| POVU-HWP-20G | sachet | 20g | 14 | 1 | 3 |
| POVU-HWP-1KG | pouch | 1kg | 14 | 2 | 4 |
| POVU-HWP-10KG | bag | 10kg | 14 | 2 | 4 |
| POVU-WCP-40G | sachet | 40g | 14 | 1 | 3 |
| POVU-WCP-1KG | pouch | 1kg | 14 | 1 | 3 |
| POVU-WCP-10KG | bag | 10kg | 14 | 1 | 2 |
| POVU-CGP-40G | sachet | 40g | 14 | 5 | 7 |
| POVU-CGP-1KG | pouch | 1kg | 14 | 5 | 7 |
| POVU-CGP-10KG | bag | 10kg | 14 | 5 | 7 |
| POVU-OXB-20G | sachet | 20g | 14 | 0 | 1 |
| POVU-OXB-1KG | pouch | 1kg | 14 | 1 | 3 |
| POVU-OXB-10KG | bag | 10kg | 14 | 1 | 3 |
| POVU-SCS-25G | sachet | 25g | 14 | 1 | 3 |
| POVU-SCS-1KG | pouch | 1kg | 14 | 2 | 4 |
| POVU-SCS-10KG | bag | 10kg | 14 | 2 | 4 |
| POVU-CFL-1L | bottle | 1L | 14 | 2 | 5 |
| POVU-CFL-40ML | sachet | 40ml | 14 | 3 | 5 |
| POVU-WFL-1L | bottle | 1L | 14 | 1 | 3 |
| POVU-WFL-50ML | sachet | 50ml | 14 | 1 | 3 |
| POVU-SBL-1L | bottle | 1L | 14 | 1 | 3 |
| POVU-SBL-40ML | sachet | 40ml | 14 | 1 | 3 |
| POVU-FLS-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-PRS-1L | bottle | 1L | 14 | 1 | 3 |
| POVU-FSF-30ML | sachet | 30ml | 14 | 1 | 3 |
| POVU-SFB-20L | drum | 20L | 14 | 2 | 4 |
| POVU-PWB-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-STL-50ML | sachet | 50ml | 14 | 2 | 4 |
| POVU-STL-500ML | bottle | 500ml | 14 | 2 | 4 |
| POVU-LMB-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-LMB-15ML | sachet | 15ml | 14 | 2 | 4 |
| POVU-ORS-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-GFD-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-ALC-30ML | sachet | 30ml | 14 | 7 | 10 |
| POVU-ALC-1L | bottle | 1L | 14 | 3 | 6 |
| POVU-BGS-1L | bottle | 1L | 14 | 3 | 5 |
| POVU-GRA-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-SCG-1L | bottle | 1L | 14 | 2 | 4 |
| POVU-CRV-20ML | sachet | 20ml | 14 | 5 | 9 |
| POVU-CRV-500ML | trigger | 500ml | 14 | 10 | 15 |
| POVU-FLF-1L | bottle | 1L | 14 | 2 | 6 |
| POVU-FLF-30ML | sachet | 30ml | 14 | 2 | 4 |
| POVU-BWG-750ML | angled | 750ml | 14 | 1 | 2 |
| POVU-BWG-50ML | sachet | 50ml | 14 | 3 | 6 |
| POVU-CRS-500G | bottle | 500g | 14 | 6 | 8 |
| POVU-SHS-500ML | trigger | 500ml | 14 | 1 | 3 |
| POVU-BSP-50ML | sachet | 50ml | 14 | 0 | 0 |
| POVU-BSP-500ML | angled | 500ml | 14 | 0 | 0 |
| POVU-AQF-300ML | trigger | 300ml | 14 | 0 | 0 |
| POVU-AFM-30ML | sachet | 30ml | 14 | 6 | 8 |
| POVU-AFM-500ML | bottle | 500ml | 14 | 8 | 13 |
| POVU-CBC-500ML | trigger | 500ml | 14 | 4 | 4 |
| POVU-PLC-500ML | pump | 500ml | 14 | 1 | 2 |
| POVU-PLC-5ML | sachet | 5ml | 14 | 1 | 3 |
| POVU-WTT-75G | tube | 75g | 14 | 1 | 3 |
| POVU-WTT-6G | sachet | 6g | 14 | 1 | 3 |
| POVU-SHH-250ML | bottle | 250ml | 14 | 1 | 3 |
| POVU-SHH-8ML | sachet | 8ml | 14 | 1 | 3 |
| POVU-SBS-250ML | bottle | 250ml | 14 | 0 | 0 |
| POVU-SBS-8ML | sachet | 8ml | 14 | 0 | 0 |
| POVU-FSP-250ML | bottle | 250ml | 14 | 1 | 3 |
| POVU-FSP-8ML | sachet | 8ml | 14 | 1 | 3 |
| POVU-FSP-20L | drum | 20L | 14 | 1 | 3 |
| POVU-SFH-500ML | pump | 500ml | 14 | 1 | 3 |
| POVU-SLC-250ML | bottle | 250ml | 14 | 1 | 3 |
| POVU-SLC-10ML | sachet | 10ml | 14 | 1 | 3 |
| POVU-SLC-20L | drum | 20L | 14 | 0 | 1 |
| POVU-GLC-10ML | sachet | 10ml | 14 | 1 | 3 |
| POVU-GLC-150ML | pump | 150ml | 14 | 1 | 2 |
| POVU-SGL-10ML | sachet | 10ml | 14 | 1 | 3 |
| POVU-SGL-150ML | pump | 150ml | 14 | 1 | 3 |
| POVU-SMS-100ML | bottle | 100ml | 14 | 0 | 0 |
| POVU-BDS-20ML | sachet | 20ml | 14 | 2 | 4 |
| POVU-BDS-250ML | pump | 250ml | 14 | 1 | 2 |
| POVU-PBP-20L | drum | 20L | 14 | 0 | 1 |
| POVU-SCP-20L | drum | 20L | 14 | 0 | 1 |
| POVU-DSP-20L | drum | 20L | 14 | 0 | 1 |
| POVU-SSP-20L | drum | 20L | 14 | 0 | 1 |
| POVU-QAC-500ML | trigger | 500ml | 14 | 1 | 3 |
| POVU-QAC-20L | drum | 20L | 14 | 0 | 1 |
| POVU-GTR-250ML | bottle | 250ml | 14 | 1 | 3 |
| POVU-GTR-10L | drum | 10L | 14 | 0 | 1 |
| POVU-LDS-500ML | bottle | 500ml | 14 | 1 | 3 |
| POVU-LDS-10L | drum | 10L | 14 | 0 | 1 |
| POVU-SFW-64 | wipes | 64pcs | 14 | 1 | 3 |
| POVU-SFW-100 | wipes | 100pcs | 14 | 1 | 3 |
| POVU-MDW-50 | wipes | 50pcs | 14 | 1 | 3 |
| POVU-MDW-100 | wipes | 100pcs | 14 | 1 | 3 |
| POVU-FFT-50 | wipes | 50pcs | 14 | 1 | 3 |
| POVU-FFT-80 | wipes | 80pcs | 14 | 1 | 3 |
| POVU-BBW-48 | wipes | 48pcs | 14 | 2 | 4 |
| POVU-BBW-72 | wipes | 72pcs | 14 | 2 | 4 |
| STG-SCALESHIELD-20G-SACHET | sachet | 20g | 14 | 1 | 3 |
| STG-HAND-WASH-POWDER-10G-SACHET | sachet | 10g | 14 | 1 | 3 |
| STG-SOFTTOUCH-30ML-SACHET | sachet | 30ml | 14 | 1 | 3 |
| STG-SMOOTHSHAVE-100ML-TUBE | tube | 100ml | 14 | 1 | 3 |
| STG-LEMONBRIGHT-750ML-BOTTLE | bottle | 750ml | 14 | 1 | 3 |
| STG-ALLCLEAN-750ML-TRIGGER | trigger | 750ml | 14 | 1 | 3 |
| STG-SHINYHAIR-400ML-BOTTLE | bottle | 400ml | 14 | 1 | 3 |
| STG-FRESHSPLASH-400ML-BOTTLE | bottle | 400ml | 14 | 1 | 3 |
| STG-SMOOTHSHAVE-200ML-TUBE | tube | 200ml | 14 | 1 | 3 |
| STG-BODYSOFT-400ML-PUMP | pump | 400ml | 14 | 1 | 3 |
| STG-QACSHIELD-5L-DRUM | drum | 5L | 14 | 0 | 1 |
| STG-LAUNDRYSHIELD-PROFESSIONAL-DETERGENT-10KG-BAG | bag | 10kg | 14 | 2 | 4 |
| STG-SURFACEPRO-5L-DRUM | drum | 5L | 14 | 0 | 1 |
| STG-SAFEWIPE-80PCS-WIPES | wipes | 80pcs | 14 | 1 | 3 |
| STG-MEDIWIPE-CHX-72PCS-WIPES | wipes | 72pcs | 14 | 1 | 3 |
| STG-FRESHFLUSH-60PCS-WIPES | wipes | 60pcs | 14 | 1 | 3 |
| STG-WHITECARE-5KG-BAG | bag | 5kg | 14 | 1 | 3 |
| STG-LAUNDRYSHIELD-LIQUID-DETERGENT-20L-DRUM | drum | 20L | 14 | 1 | 2 |
| STG-CRYSTALVIEW-750ML-TRIGGER | trigger | 750ml | 14 | 1 | 3 |
| STG-FLOORFRESH-ALL-PURPOSE-CLEANER-750ML-BOTTLE | bottle | 750ml | 14 | 2 | 4 |
| STG-DISHWASH-750ML-PUMP | pump | 750ml | 14 | 0 | 1 |
| STG-GLOWCLEAN-SHAMPOO-BOTTLE | bottle | ? | 14 | 0 | 0 |
| STG-CABINCLEAN-200ML-TRIGGER | trigger | 200ml | 14 | 1 | 3 |
| STG-OXYBRIGHT-DETERGENT-20G-SACHET | sachet | 20g | 14 | 0 | 0 |
| STG-FLORASOFT-20G-SACHET | sachet | 20g | 14 | 1 | 3 |
| STG-GLOWCLEAN-SHAMPOO-20G-SACHET | sachet | 20g | 14 | 2 | 4 |
| STG-AUTOFOAM-50ML-SACHET | sachet | 50ml | 14 | 1 | 3 |
| STG-MEDIWIPEEX-100PCS-WIPES | wipes | 100pcs | 14 | 2 | 4 |

## Static integration evidence

- ERP seed SKU rows: 91; matching Vault SKU codes: 91. Live synchronization: UNKNOWN.
