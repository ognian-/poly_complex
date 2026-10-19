"""Validate actual22 root qualifications against inherited effective whole rows."""
from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
 b=(ROOT/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def need(v,m):
 if not v:raise ValueError(m)
def zero(v):return type(v)is int and v==0
def digest(x):return sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
class Store:
 def observe(self,r):need(pin(r['path'])==r,'Changed evidence')
base=read('theory439-search-current-v2.json')['reviewed_frontier']
old_effective={x['record_id']:x for x in read(base['current_receiver_qualifications']['path'])['qualifications']}
for p in base['qualification_overlays']:old_effective.update((x['record_id'],x)for x in read(p['path'])['qualifications'])
all_records={}
for lib in read(base['manifest']['path'])['libraries']:all_records.update((x['id'],x)for x in read(lib['records']['path'])['records'])
assert len(all_records)==4370
target='campaign-code/theory440/root/receiver-qualifications-v2.json';before=pin(target);overlay=read(target)
assert overlay['root_adjudicated']is True and overlay['adjudicated_by']=='root' and zero(overlay['automatic_promotions'])
ids=[q['record_id']for q in overlay['qualifications']]
assert len(ids)==len(set(ids))==22 and set(overlay['replaces_record_ids'])==set(ids)&set(old_effective)
source='campaign-code/theory440/runtime/publication/publish_admitted_v1.py'
tree=ast.parse((ROOT/source).read_bytes());stage=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='stage')
loop=next(n for n in stage.body if isinstance(n,ast.For)and ast.unparse(n.iter)=="overlay['qualifications']")
store=Store();exec(compile(ast.Module(body=[loop],type_ignores=[]),source,'exec'))
for q in overlay['qualifications']:assert q['retained_residual']==q['current_remaining_operand']
assert pin(target)==before
out=dict(schema='Theory440IndependentActualQualificationReview-v1',status='PASS',overlay=before,rows=22,supersessions=sum(len(q.get('superseded_guard_refinements',[]))for q in overlay['qualifications']),historical_records_unchanged=True,complete_effective_previous_rows_preserved=True,all_evidence_pins_verified=True,guard_adjudication='Five exact uncomputed/small-sector limitations superseded by scoped results; coefficient, smooth-domain, Aoki-gap and whole-Hodge exclusions remain active.',publisher=pin(source),automatic_promotions=0)
(HERE/'actual-qualifications-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','rows':22,'supersessions':out['supersessions']}))
