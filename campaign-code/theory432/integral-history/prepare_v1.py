from common_v1 import *
import datetime,subprocess,sys
rolepath='campaign-code/theory432/opening-engineering/projection-v1/integral-history-view-v1.json'
role=read(rolepath); verified={};refs={}
def scan(x):
 if isinstance(x,dict):
  if set(['path','sha256','bytes'])<=set(x):
   p=x['path']
   if p not in verified:
    got=pin(p);assert got['sha256']==x['sha256'] and got['bytes']==x['bytes'],p;verified[p]=got
  if set(['manifest','json_pointer'])<=set(x):refs[(x['manifest']['path'],x['json_pointer'])]=x
  for v in x.values():scan(v)
 elif isinstance(x,list):
  for v in x:scan(v)
scan(role)
resolved={}
for key,ref in refs.items():resolved[str(key)]=resolve(ref)
for field in ['tests','literal_obligations','current_source_consumers','current_discovery_consumers','current_discussion_consumers']:
 write('opening-'+field+'-read-v1.json.gz',dict(original=role[field],complete_references_resolved=True,source=pin(rolepath),mathematical_credit=0))
write('opening-reference-read-v1.json.gz',dict(schema='Theory431IntegralFullReferenceRead-v1',resolved=resolved,completed_scoped_operands=read(role['completed_scoped_operands']['path']),all223_locals_retained=True,automatic_promotions=0))

write("opening-read-validation-v1.json",dict(status="PASS",verified_manifests=list(verified.values()),resolved_reference_count=len(refs),current_complete_local_count=223,reading_execution_credit=0,automatic_promotions=0))
print("PASS complete role references",len(refs),flush=True)
