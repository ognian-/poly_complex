"""Exact advisory namespace inventory for root's current preflight declaration."""
from pathlib import Path
from hashlib import sha256
import ast,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
source=R/'campaign-code/theory399/publication-prep/preflight_v6.py'
tree=ast.parse(source.read_text());fn=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='reference_inventory'];assert len(fn)==1
ns={};exec(compile(ast.Module(body=fn,type_ignores=[]),str(source)+':pure-reference-inventory','exec'),ns)
p='campaign-code/theory399/blind/advisory-packet-v1.json';raw=(R/p).read_bytes();rows=ns['reference_inventory'](json.loads(raw))
assert len(rows)==73
for row in rows:
 q=Path(row['reference']['path']);assert not q.is_absolute()and'..'not in q.parts
 b=(R/q).read_bytes();assert len(b)==row['reference']['bytes']and sha256(b).hexdigest()==row['reference']['sha256']
out=dict(schema='ReferenceNamespaceDeclaration-v1',automatic_promotions=0,namespace_inferred_at_runtime=False,packet=dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest()),namespace='repository-relative',reference_base=None,pin_occurrence_count=len(rows),pin_occurrences=rows)
target=D/'blind-reference-namespace-preview-v1.json';assert not target.exists();target.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('Prepared73-occurrence exact repository-relative blind namespace preview; root review/install required')
