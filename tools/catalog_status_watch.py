"""Refresh local catalogue reports when production evidence changes; no network access."""
from pathlib import Path
import hashlib, subprocess, sys, time
root=Path(__file__).resolve().parents[1]
stage=root/'.codex-product-master'
def signature():
 h=hashlib.sha256()
 paths=[stage/'imagegen/queue.csv',stage/'imagegen/manifest.json',root/'Products/PRODUCTS_MANIFEST.json']
 for directory in [stage/'qa/receipts',stage/'imagegen/attempts',root/'Products']:
  if directory.is_dir():paths.extend(p for p in directory.rglob('*') if p.is_file() and p.suffix.lower() in ('.json','.png'))
 for p in sorted(set(paths)):
  try:
   st=p.stat();h.update((str(p.relative_to(root))+'|'+str(st.st_size)+'|'+str(st.st_mtime_ns)+'\n').encode('utf8'))
  except OSError:continue
 return h.hexdigest()
last=None
while True:
 try:
  current=signature()
  if current!=last:
   result=subprocess.run([sys.executable,str(root/'tools/catalog_status.py')],cwd=root,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   if result.returncode==0:last=current
 except OSError:pass
 time.sleep(30)
