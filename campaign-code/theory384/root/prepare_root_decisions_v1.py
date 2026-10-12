"""Serialize root's personally reviewed mathematical decisions, without automatic admission."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory384/';O=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def verify(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=pin(x['path']);assert q['bytes']==x['bytes'] and q['sha256']==x['sha256'],x['path']
  else:
   for v in x.values():verify(v)
 elif isinstance(x,list):
  for v in x:verify(v)
def freeze(p,x):
 b=x.encode() if isinstance(x,str) else (json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
 f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
seals=[D+'review-'+k+('/review-seal-v1.json' if k=='integral' else '/seal-v1.json') for k in ['geometry','integral','analytic','prismatic']]
for p in seals:verify(read(p))
records=read(O+'selected-records-draft-v1.json')['records']
reviews={k:{q.get('id',q.get('record_id')):q for q in read(D+'review-'+k+'/review-v1.json')['records']} for k in ['geometry','integral','analytic','prismatic']}
service_map={2:['t384-proper-rees'],5:['t384-character-energy'],11:['t384-sixary'],15:['t384-exterior-third'],17:['t384-overlap'],18:['t384-validator'],21:['t384-halfgamma'],22:['t384-angular'],23:['t384-dirac'],24:['t384-cir'],25:['t384-contact'],26:['t384-thorin'],27:['t384-stein'],28:['t384-history'],29:['t384-cm-roos']}
pq='Root accepts the independently reconstructed ordinary derived CM source: completed Witt specialization has H0=W^2 and H1=B, W(m)B=0 and B_W=B; for C=C3 both row residues and defects are nonzero. The original odd shift has source degrees1,2 and cone degrees0,1. Actual G_Q3(i) descent requires the specified field action and retains fG=q_g^r Gf. CM11 and elliptic H1 have disjoint slopes, excluding direct H1 maps only. Solid realization, original coefficient/variance maps, full G_Q3 coset and higher tensor/correspondence constructions remain pending.'
pp=[pin(D+'review-prismatic/review-v1.json'),pin(D+'review-prismatic/fullmathreview.md')]
source376=read(D+'review-integral/source-read-review-v1.json')['source376_primary'];verify(source376)
decisions={}
for i,r in enumerate(records):
 lane={'integral-history':'integral','root':'prismatic'}.get(r['integration_lane'],r['integration_lane']);q=reviews[lane][r['id']]
 quals=[q.get('qualification',q.get('mandatory_qualification',q.get('required_qualification')))];assert quals[0]
 guards=q.get('guards',[]);quals+=([guards] if isinstance(guards,str) else guards)
 a=dict(decision='admit-scoped-with-guards',authority=q.get('authority',q.get('source_authority')),qualifications=quals,callable_services=service_map.get(i,[]),automatic_promotions=0,supplemental_evidence=[])
 if 'reviewed_statement'in q:a['statement']=q['reviewed_statement']
 if 'retained_residual'in q:a['remaining_operand']=q['retained_residual']
 if i==1:
  a['remaining_operand']='Original Cartier/opposite-left variance, full derived coefficient map, higher A-infinity cup homotopies and higher-degree geometric operand; the accepted completed-derived CM result and descent are named inputs but do not construct these maps.'
  a['qualifications'].append(pq);a['supplemental_evidence']+=pp
 if i in [16,17,18,28]:
  a['supplemental_source_anchors']=source376
  a['supplemental_evidence']+=[pin(D+'review-integral/source-read-review-v1.json'),pin(D+'integral-history/source376-exact-reads-v1.json.gz')]
 if i>=29:
  a['qualifications']=[x.replace('Review corollaries require root adjudication.','Root has read and admits the independent B_W=B and C=C3 nonvanishing corollaries with their stated assumptions.') for x in a['qualifications']]
  a['supplemental_evidence']+=[pin(D+'review-prismatic/fullmathreview.md'),pin(O+'prismatic/primary-seal-v1.json')]
 decisions[r['id']]=a
assert len(decisions)==32 and all(d['authority']for d in decisions.values())
qp=D+'review-analytic/binding-source-qualifications-v1.json';qs=read(qp)['qualifications'];assert len(qs)==165
overrides=[dict(lanes=['analytic'],binding_pairs=[[q['commitment_id'],q['facet_id']]],qualifications=[q['mandatory_qualification']],evidence=[pin(qp)],additive_only=True,source_action_ordinal=q['retained_source_action_ordinal'])for q in qs]
overrides.append(dict(facet_ids=sorted({f for r in records[29:]for f in r['watched_facets']}),qualifications=[pq],evidence=pp,additive_only=True))
# The cross-line qualification supplements, never silently rewrites, preserved local residuals.
for lane in ['geometry','analytic','integral-history']:
 import gzip
 cv=json.loads(gzip.decompress((R/D/'continuity-integration/normalized-binding-coverage-draft-v1.json.gz').read_bytes()))
 pairs=[]
 for row in cv['rows']:
  if row['lane']!=lane:continue
  text=json.dumps([row.get('actual_receiver_application'),row.get('current_residual')]).lower()
  if any(t in text for t in ['prismatic','nygaard','witt','derived cm','lubin','cm descent']):pairs.append([row['commitment_id'],row['facet_id']])
 if pairs:overrides.append(dict(lanes=[lane],binding_pairs=pairs,qualifications=[pq],evidence=pp,additive_only=True))
freeze(O+'service-review-decision-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,service_ids=[s for ss in service_map.values()for s in ss],independent_reviews=[pin(p)for p in seals],authority='Finite checked instances only; written geometry, stochastic law provenance and native composition remain separate.',activation_requires_fresh_runtime=True))
freeze(O+'scoped-math-admission-v1.json',dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,record_decisions=decisions,independent_seals=[pin(p)for p in seals],integral_coverage_review=pin(D+'review-integral/coverage-family-qualifications-v1.json.gz'),coverage_overrides=overrides,source_action_reviews=[pin(D+p)for p in ['review-geometry/source-review-v1.json','review-analytic/source-action-review-v1.json','review-integral/source-action-review-v1.json','review-prismatic/review-v1.json','continuity-integration/source-action-coverage-draft-v1.json']],new_whole_binding_closures=0,full_parent_closed=False))
text=(R/O/'mathematical-adjudication-draft-v1.md').read_text();text=text[text.index('The integral calculations'):]
intro='# Theory384 root mathematical adjudication\n\nRoot admits32 receiver-local clauses after reading all four independent mathematical reviews and their proofs. Fifteen bounded finite checker contracts require separate public runtime validation. All63 parents,557 facets and2298 operative bindings retain their literal completion tests. The165 source-action qualifications are additive. Written mathematics, directed arithmetic and checked instances retain distinct authority; no new Lean proof or native port is claimed. Automatic promotions remain zero.\n\n'
text=text.replace('Source disk spin\nchanges link both signs','In the inherited range0<l<1, source disk spin\nchanges link both signs')
freeze(O+'mathematical-adjudication-v1.md',intro+text)
print(json.dumps(dict(status='ROOT-DECISIONS-FROZEN',records=32,services=15,additive_source_bindings=len(qs),review_seals=4)))
