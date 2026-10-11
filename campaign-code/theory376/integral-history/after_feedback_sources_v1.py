"""One fresh source proposal/probe/feedback round on the actual new results."""
from pathlib import Path
import collections,datetime,gzip,hashlib,json,re
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=OUT/n;assert not p.exists();b=(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
questions=[
 dict(id='signed-affine',question='Do signed negative monomial/permutation/gridtranslation maps satisfy literal native cubical boundary commutation and primitive twisted four-extension naturality?',feedback='Exact shifted negative supports, Koszul signs and semilinearity are necessary; omitted-sign hostiles fail actual columns.'),
 dict(id='translation-lift',question='Can geometric based lifts of the order-three grid translations give a strict G81 action on the Laurent higher module?',feedback='T_i^3=t_i. Changing lift gives t^(3u+e_i), never1. Unbased action and unrelated abstract module actions remain distinct.'),
 dict(id='anisotropic-choice',question='Does signed anisotropic native cochain pullback preserve minimum entropy or all retained choices on the fixed27unit atoms?',feedback='3^r outputs and3^(3-r)inputlabels; m9,1,1 haslog3 excess at period9.'),
 dict(id='prescribed-pi1',question='Which arbitrary integer pi1 matrices occur for continuous unpunctured T4 maps into actual X3?',feedback='Exactly detA=0, via rational annihilator-character shift avoiding all81punctures and actual radial retraction. Nonlinear continuous map is distinct from affine carrier and full higher classification.')]
freeze=save('after-feedback-question-freeze-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=questions,new_input_proofs=[pin(OUT/'primary-proofs-v1.md'),pin(OUT/'prescribed-matrix-proof-v1.md')],automatic_promotions=0))
pool=json.load(gzip.open(OUT/'physical-source-pool-v1.json.gz','rt'))['rows']
stop=set('the and for actual native full retained source with from this that into'.split())
def terms(x):return {w for w in re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x).lower())if w not in stop and len(w)<40}
idx=collections.defaultdict(list)
for i,row in enumerate(pool):
 s=row['source']
 for t in terms({k:s.get(k)for k in ['source_claim','inputs','operation','outputs','guards','cheap_test','residual']}):idx[t].append(i)
def anchors(x):
 if isinstance(x,dict):
  if all(k in x for k in ['path','start_line','end_line']):yield x
  for v in x.values():yield from anchors(v)
 elif isinstance(x,list):
  for v in x:yield from anchors(v)
rows=[]
for q in questions:
 scores=collections.Counter()
 for t in terms(q):
  for i in idx[t]:scores[i]+=max(1,100000//(len(idx[t])+1))
 ordered=sorted(scores.items(),key=lambda p:(-p[1],p[0]));selected=[]
 for i,score in ordered[:3]:
  source=pool[i]['source'];spans=[];seen=set()
  for a in anchors(source):
   key=(a['path'],a['start_line'],a['end_line'])
   if key in seen:continue
   seen.add(key);p=ROOT/a['path']
   if not p.is_file()or p.suffix=='.pdf':spans.append(dict(anchor=a,status='unavailable-or-PDF-not-claimed-read'));continue
   data=p.read_bytes();actual=hashlib.sha256(data).hexdigest();assert a.get('sha256')in(None,actual)
   text='\n'.join(data.decode(errors='replace').splitlines()[a['start_line']-1:a['end_line']])
   spans.append(dict(anchor=a,actual_file_sha256=actual,span=text,span_sha256=hashlib.sha256(text.encode()).hexdigest()))
  selected.append(dict(physical_ordinal=i,score=score,mechanism=source,actual_primary_spans=spans,
       receiver_local_feedback=q['feedback'],source_imported=False,
       review_boundary='Bytes of these bounded spans exposed; only explicit source mechanism arguments in proofs and authored receiver/action cards claim mathematical review.'))
 rows.append(dict(question=q,complete_eligible_order=ordered,selected=selected))
receipt=save('after-feedback-source-proposals-v1.json.gz',dict(freeze=freeze,pool_pin=pin(OUT/'physical-source-pool-v1.json.gz'),rows=rows,automatic_promotions=0,source_theorems_imported=0))
print(json.dumps(dict(status='PASS',requests=len(questions),selected=sum(len(r['selected'])for r in rows),receipt=receipt)))
