"""Actual search and primary reads after changed receiver feedback, not a plan."""
import json,gzip,pathlib,hashlib,datetime,re,sys
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def terms(x):return set(re.findall(r'[a-z0-9][a-z0-9]{2,}',x.lower()))
qs=[
('CM19-cross-producer','Actual D=ResK/Q detK H1(B), D(1)=H1(C−19)^3; full six exceptional H4 cross classes on C×B, NS10 ordinaryH4 45 total51. Construct proper CH2 Gamma with exact Betti action; complete four-factor relation v0+v6=chi19−v12. Source actual same-surface rational H1 maps and ordered nonzero period remain missing.'),
('CM19-polarization','Primitive determinant H3(B) carries inherited polarization; induced weight1 C³ has principal product polarization but no integral physical or Rosati identification. Compute proper cycle transfer and rational coefficient/field descent with all ordered exterior signs.'),
('CM15-phase-producer','Both M1/M2 matrix conjugation bound ambient691920000, nativeOE12869712000000, actual sourceVrank3 timesWrank2. Standard theta lifts stabilize finite Schwartz; exact SU(V) nonsplit and2-adic Kudla splitting ratio character/conductor still missing. Construct exact local phase comparison before numerical actual Weil level or rational surface H1 period.'),
('fine-radial-changed-carrier','Actual origin0 [n] on J(C5) with grid puncturesc0=(1/6)^4; preimagecenters1/(6n)+A[3n]; fine radial r_n gives exact[n]r_n=r[n]. OriginalX3 includes fineX_(3n); oldsamecoarse retraction fails, centered evenn grid fails. Construct actual integral period marking and original Fermat/MHS/forcing comparison.'),
('cubic-QQ-failure','Literal cubic329 fullninevariable QQ Fano [0,1,3] chart freezes10coefficientequations and excludesdirectrix by e4 pivot. Sage exact Groebner computation interrupted after bounded12minutes without result. Need exact unit-ideal certificate or actual proper plane; no allresidue/Eisenstein impossibility, other19charts and surfaces stay open.'),
('orthogonal-derived-cycle','C×B six exceptional crossH4 tensors need a full actual CH2 map; rational Hodge or motivic projector alone insufficient. Compare full source formal-Lie nilpotent arrows and opposite-left resolutions, retain kernel/extension data rather than cokernels/ranks.'),
]
catalog=json.loads(gzip.decompress((P/'physical-catalog-v1.json.gz').read_bytes()));pools={}
for r in catalog['records']:pools.setdefault(str(pathlib.Path(r['path']).parent),[]).append((r['index'],terms(canon(r['record']).decode())))
orders=[];selected={}
for qid,q in qs:
 qt=terms(q)
 for pool,rs in pools.items():
  rank=sorted(((len(qt&t),i)for i,t in rs),key=lambda z:(-z[0],catalog['records'][z[1]]['path'],catalog['records'][z[1]]['line']));ids=[i for s,i in rank[:2]if s];orders.append(dict(question_id=qid,pool=pool,full_eligible_order=[[i,s]for s,i in rank if s],selected=ids))
  for i in ids:selected.setdefault(i,[]).append(qid)
reads=[]
for i,qids in selected.items():
 card=catalog['records'][i]['record']
 for an in card.get('anchors',[]):
  if not all(k in an for k in ['path','start_line','end_line']):continue
  f=(ROOT/an['path']).resolve();raw=f.read_bytes();assert not an.get('sha256')or hashlib.sha256(raw).hexdigest()==an['sha256'];ln=raw.decode(errors='replace').splitlines();reads.append(dict(catalog_index=i,question_ids=qids,source=pin(f),start_line=an['start_line'],end_line=an['end_line'],literal_lines=ln[an['start_line']-1:an['end_line']],exact_source_guards=card.get('guards'),application_authority='advisory exact-source only; source proximity does not construct receiver'))
cm=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for name,lo,hi in [('02-tensors.tex',196,398),('03-surface.tex',10,156),('04-theta.tex',518,691),('05c-cm-types.tex',360,430)]:
 f=cm/name;ln=f.read_text().splitlines();reads.append(dict(question_ids=['CM19-cross-producer','CM15-phase-producer'],source=pin(f),start_line=lo,end_line=hi,literal_lines=ln[lo-1:hi],purpose='Changed exact receiver guard/source mechanism reread; no wholesale CM theorem admission'))
owner=ReviewedFrontier(json.loads((ROOT/'theory374-search-current-v1.json').read_bytes()),root=ROOT);actual=[]
for qid,q in qs:actual.append(dict(question_id=qid,result=owner.query(q,4)))
owner.verify();owner.close()
out=dict(schema='Theory375GeometryActualAfterFeedbackSourceSearch-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=[dict(id=i,question=q)for i,q in qs],physical_orders=orders,actual_reviewed383_queries=actual,actual_primary_reads=reads,source_catalog=pin(P/'physical-catalog-v1.json.gz'),feedback_math=[pin(P/n)for n in ['CM19-determinant-elliptic-reduction-v1.json','CM19-elliptic-cross-CH2-receiver-v1.json','CM15-numerical-matrix-level-and-phase-guard-v1.json','native-power-fine-radial-square-v1.json','cubic329-char0-chart-question-v1.json']],mirror_mutations=0,actual_Source_instances=0,native_checker_calls=0,automatic_promotions=0)
(P/'after-feedback-source-search-and-primary-reads-v1.json.gz').write_bytes(gzip.compress(canon(out),mtime=0));print(json.dumps(dict(status='PASS-ACTUAL-AFTER-FEEDBACK',questions=len(qs),physical_queries=len(orders),reviewed_queries=len(actual),primary_spans=len(reads))))
