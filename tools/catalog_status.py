from pathlib import Path
import json, csv, hashlib, collections, datetime
root=Path(__file__).resolve().parents[1]; stage=root/'.codex-product-master'; products=root/'Products'; now=datetime.datetime.now(datetime.timezone.utc)
def load(p):
 with p.open(encoding='utf-8-sig') as f:return json.load(f)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write_json(p,obj):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
skus=load(stage/'inventory/SKU_MASTER.json'); packs=load(stage/'inventory/PACKAGING_CANDIDATES.json'); industrial=load(stage/'inventory/ADDITIONAL_INDUSTRIAL_PRODUCTS.json'); assets=load(products/'PRODUCTS_MANIFEST.json');
with (stage/'imagegen/queue.csv').open(encoding='utf-8-sig',newline='') as f:jobs=list(csv.DictReader(f))
states=collections.Counter(x['state'] for x in jobs); bysku=collections.defaultdict(list)
for j in jobs:bysku[j['sku']].append(j)
verified=[];missing=[];mismatch=[];duplicates=collections.defaultdict(list)
for row in assets['images']:
 p=products/row['path']
 if not p.is_file():missing.append(row['path']);continue
 sha=digest(p);duplicates[sha].append(row['path'])
 if sha!=row.get('sha256'):mismatch.append(row['path']);continue
 verified.append(row)
per=[]
for s in skus:
 sid=s['id']; js=bysku[sid]; per.append({'sku':sid,'packaging':s.get('format') or 'UNKNOWN','quantity':s.get('size') or 'UNKNOWN','queue_total':len(js),'queue_by_state':dict(collections.Counter(j['state'] for j in js)),'verified_products_files':sum(x.get('sku')==sid for x in verified),'conflict':s.get('status')=='CONFLICT'})
known={row['path'].replace('\\','/').lower() for row in assets['images']}
actual_images=[p for p in products.rglob('*') if p.is_file() and p.suffix.lower() in ('.png','.jpg','.jpeg','.webp')]
unregistered=[p.relative_to(products).as_posix() for p in actual_images if p.relative_to(products).as_posix().lower() not in known]
owner=states.get('owner_approved',0); qa=states.get('qa_approved',0); pending=states.get('pending_visual_qa',0); total=len(jobs); rest=total-owner-qa
out={'schema_version':1,'updated_at_utc':now.isoformat(),'scope':'Local queue records and hash-verified Products manifest; counts are not equivalent to unique images or commercial approval.','counts':{'sku_records':len(skus),'packaging_candidates':len(packs),'required_image_jobs':total,'queue_qa_approved_jobs':qa,'queue_owner_approved_jobs':owner,'pending_visual_qa_jobs':pending,'remaining_queue_jobs':rest,'produced_unique_images':'UNKNOWN','user_approved_unique_images':'UNKNOWN','rejected_unique_images':'UNKNOWN','generated_last_24h':'UNKNOWN','owner_approved_last_24h':'UNKNOWN','erp_completed_product_cards':'UNKNOWN','erp_completed_packaging_cards':'UNKNOWN','connect_completed_product_cards':'UNKNOWN','connect_completed_packaging_cards':'UNKNOWN','vault_completed_product_cards':'UNKNOWN','vault_completed_packaging_cards':'UNKNOWN','images_transferred_to_applications':'UNKNOWN','products_manifest_entries':len(assets['images']),'products_entries_hash_verified':len(verified),'products_entries_missing':len(missing),'products_entries_hash_mismatch':len(mismatch),'duplicate_hash_groups':sum(len(x)>1 for x in duplicates.values()),'inventory_conflicts':sum(x.get('status')=='CONFLICT' for x in skus),'industrial_without_sku':sum(not x.get('sku') for x in industrial)},'queue_states':dict(states),'rates':{'queue_accepted_percent':round((owner+qa)*100/total,2) if total else None,'numerator_accepted_jobs':owner+qa,'denominator_required_jobs':total,'owner_approval_rate':'UNKNOWN'},'sku_packaging_status':per,'issues':{'missing_products_paths':missing,'hash_mismatch_paths':mismatch,'duplicate_groups':[p for p in duplicates.values() if len(p)>1],'conflicting_skus':[x['id'] for x in skus if x.get('status')=='CONFLICT'],'industrial_without_sku_ids':[x['id'] for x in industrial if not x.get('sku')],'blocked_jobs':[{'sku':j['sku'],'view':j['view'],'state':j['state'],'reason':j.get('reason','')} for j in jobs if j['state'].startswith('blocked') or j['state'].startswith('awaiting_')]},'next_priority_jobs':[{'sku':j['sku'],'view':j['view'],'state':j['state']} for j in jobs if j['state'] in ('pending','pending_visual_qa')][:10],'sources':['.codex-product-master/inventory/SKU_MASTER.json','.codex-product-master/inventory/PACKAGING_CANDIDATES.json','.codex-product-master/inventory/ADDITIONAL_INDUSTRIAL_PRODUCTS.json','.codex-product-master/imagegen/queue.csv','Products/PRODUCTS_MANIFEST.json','Products file SHA-256'],'limitations':['Owner-approved queue jobs are recorded states, not a count of unique user-approved files.','Product file counts represent manifest entries; duplicate hashes are reported separately.','External application card and transfer counts require independent integration evidence.']}
out['counts']['products_image_files']=len(actual_images)
out['counts']['products_unregistered_files']=len(unregistered)
out['issues']['unregistered_products_paths']=unregistered
integration=stage/'qa/reports/catalog-integration-static-20261212.json'
if integration.is_file():
 evidence=load(integration)
 out['integration_static_evidence']={k:evidence[k] for k in ('erp_seed_sku_rows','vault_sku_records','shared_sku_codes','actual_transfers')}
 out['limitations'].append('ERP comparison is static seed data; it does not establish live database or CONNECT synchronization.')
write_json(root/'CATALOG_STATUS.json',out)
lines=['# Catalogue status','',f"Updated: {out['updated_at_utc']}",'','Counts are based on local records and SHA-256 verification. UNKNOWN means evidence was not available.','','## Counts','']+[f'- {k}: {v}' for k,v in out['counts'].items()]+['','## Queue states','']+[f'- {k}: {v}' for k,v in sorted(states.items())]+['','## Rates','',f"- Queue accepted jobs: {owner+qa}/{total} ({out['rates']['queue_accepted_percent']}%); owner approval rate: UNKNOWN.",'','## Sources and limits','']+[f'- {x}' for x in out['sources']+out['limitations']]+['','Per-SKU details, blocked jobs, duplicate paths, and discrepancies are in CATALOG_STATUS.json.']
lines += ['','## SKU and packaging status','','| SKU | Packaging | Quantity | Jobs | Accepted jobs | Products files |','| --- | --- | --- | ---: | ---: | ---: |']
lines += [f"| {x['sku']} | {x['packaging']} | {x['quantity']} | {x['queue_total']} | {x['queue_by_state'].get('owner_approved',0)+x['queue_by_state'].get('qa_approved',0)} | {x['verified_products_files']} |" for x in per]
if 'integration_static_evidence' in out:lines += ['','## Static integration evidence','',f"- ERP seed SKU rows: {out['integration_static_evidence']['erp_seed_sku_rows']}; matching Vault SKU codes: {out['integration_static_evidence']['shared_sku_codes']}. Live synchronization: UNKNOWN."]
(root/'CATALOG_STATUS.md').write_text('\n'.join(lines)+'\n',encoding='utf8');write_json(root/'reports/catalog-history'/f"{now.date().isoformat()}.json",out)
print(json.dumps(out['counts'],ensure_ascii=False))
