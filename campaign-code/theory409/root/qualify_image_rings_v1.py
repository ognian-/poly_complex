"""Correct current terminology without rewriting the frozen mathematical evidence."""
import json,hashlib,copy
from pathlib import Path
R=Path(__file__).resolve().parents[3];H='campaign-code/theory409/root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
p=H+'selected-records-input-v1.json';j=json.loads((R/p).read_text());changed=[]
guard='The displayed k[[r,rk,k²,k³]] and k[[r,rk,k³,k⁴]] are completed nonnormal image rings; their normalization is k[[r,k]]. The calculation concerns the normalization pushforward module and its local self-Ext, not normality of the image ring.'
for row in j['records']:
 if 'normalization rings' in row['statement']:
  row['statement']=row['statement'].replace('normalization rings','completed image rings');row['guards'].append(guard);changed.append(row['ordinal'])
assert changed
j['previous_revision']=pin(p);j['revision_reason']='Terminology qualification from fresh publication review: image ring versus its normalization. Exact equations, module resolutions, Ext values, remaining operands and service contracts unchanged.'
j['current_terminology_qualification']={'affected_ordinals':changed,'qualified_statement':guard,'evidence':pin('campaign-code/theory409/root/mathematical-adjudication-v1.md'),'new_mathematical_authority':False}
out=R/H/'selected-records-input-v2.json';b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not out.exists();out.write_bytes(b)
print('Qualified exact current image-ring terminology',changed)
