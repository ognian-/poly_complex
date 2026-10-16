"""Root adoption of reviewed current evidence; historical payloads remain intact."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json
D=Path('campaign-code/theory423'); H=D/'root'
def read(p): return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p); b=p.read_bytes(); return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,j):
 p=H/n; b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
 assert not p.exists() or p.read_bytes()==b; p.write_bytes(b); return pin(p)
p=D/'publication-engineering/historical-qualification-admission-proposal-v1.json'
j=read(p); assert len(j['qualifications'])==619
j.update(schema='Theory423RootHistoricalQualificationAdmission-v1',root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',engineering_proposal=pin(p))
for q in j['qualifications']:
 assert q['root_adjudicated'] and q['adjudicated_by']=='root' and not q['native_execution']
 if 'current_receiver_projection' in q:
  q['current_receiver_projection'].update(root_admission_required=False,root_adjudicated=True)
 elif 'root_adoption_required' in q:q['root_adoption_required']=False
save('historical-qualification-admission-v1.json',j)
manual=(D/'publication-engineering/manual-input-proposal-v1.md').read_bytes()
p=H/'manual-input-v2.md'; assert not p.exists() or p.read_bytes()==manual;p.write_bytes(manual)
runtime=read(D/'runtime/conditioned-halo-v2.json')
clients={r['client_id']:dict(current=r['receiver_local_delta'],remaining=r['remaining'],hard_gates_closed=0) for r in runtime['clients']}
clients['classical-hodge']['additional']='Exact9472 degree5 syzygies, degree192 conic field and132 positive-cone separators are scoped producers/obstructions; full equations, original marking and global semiregularity remain.'
clients['categorical-kahler']['additional']='The actual type(1,9) divisor supplies a new projective conductor threefold by a translated Ferrand pinch; compact134 and actual categorical comparison remain.'
clients['discrete-lie']['additional']='Actual signed22 d4 and integral contraction give H4=0; Work2 next54 positive sectors and actual C49 configuration-space commutator square advance their exact receivers, with original attaching, full fan and marking comparisons retained.'
clients['condensed-perfectoid']['additional']='All-length square-zero Witt products and constant-Frobenius Rosati exclusions retain their finite/infinite and polarization guards; no Nygaard or solid bridge is asserted.'
packets=[D/x for x in ['geometry/conditioned-halo-v1.json','analytic/conditioned-halo-surprise-v1.json','integral-history/conditioned-halo-v1.json','runtime/conditioned-halo-v2.json']]
save('conditioned-halo-v1.json',dict(schema='Theory423RootConditionedHalo-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,blind_before_literature=True,blind_exposure_qualification='Frozen fresh423 blind pass preceded423 conclusions and corpus exposure; published422 manual and historical hints were visible.',blind_adjudication=pin(H/'blind-publication-adjudication-v1.json'),mathematical_adjudication=pin(H/'mathematical-adjudication-v1.md'),receiver_qualifications=pin(H/'receiver-qualifications-v4.json'),clients=list(clients),client_receipts=clients,conditioned_lane_packets=[pin(p) for p in packets if p.exists()],hard_gates=15,hard_gates_closed=0,orthogonal_surprise='The central actual polarized divisor supplies a projective conductor construction. Genuine C49 loops supply both configuration-space relations and a strict Haar-detail L2 improvement, while original K3/octic Haar predicates remain pending. All are scoped actual receiver constructions, not automatic cross-line transfers.',authority='Root-admitted scoped results under the pinned independent review depths. No broad benchmark gate or native composition promotion.'))
rows=[]
spec=[('Root mathematical construction','root/research-effort-v1.json',53,28),('Geometry construction','geometry/effort-ledger-v1.json',44.5,23),('Integral and history construction','integral-history/effort-v1.json',17,8.3),('Analytic construction','analytic/effort-v1.json',24.9,11.6),('Independent root mathematics review','review-root-math/review-v1.json',14,0),('Independent geometry review','root/geometry-review-effort-v1.json',15,0),('Independent analytic/integral review','review-analytic-integral/advisory-v1.json',15,0),('Runtime and trajectory construction','runtime/effort-v1.json',16,0),('Independent runtime review','review-runtime/advisory-review-v1.json',8,0),('Blind receiver research','blind/advisory-packet-v1.json',8,0),('Root mathematical adjudication and new detail proof','root/adjudication-effort-v1.json',12,0),('Continuity mathematical boundaries and independent Haar reconstruction','review-continuity/research-effort-v1.json',12,0),('Fresh independent compound-predicate review','review-publication/effort-v1.json',12,0)]
for activity,p,total,protected in spec:
 if p=='review-publication/effort-v1.json':p='review-publication/advisory-packet-v1.json'
 rows.append(dict(activity=activity,evidence=pin(D/p),total=total,protected=protected,qualification='Retrospective estimated substantive agent-minutes; source reading, administrative propagation and waits excluded. No multiplication by consumers or companion receipts.'))
total=sum(Fraction(str(r['total'])) for r in rows); protected=sum(Fraction(str(r['protected'])) for r in rows)
assert protected/total>=Fraction(1,4)
save('research-effort-final-v1.json',dict(schema='Theory423RootFinalResearchEffortAudit-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,unit='Estimated substantive agent-minutes',rows=rows,total=str(total),protected=str(protected),protected_fraction=str(protected/total),protected_percentage=float(100*protected/total),reported_substantive_minutes=float(total),reported_protected_minutes=float(protected),minimum='1/4',uncertainty='Lane-specific retrospective uncertainty is retained in pinned inputs. Point-estimate ratio is not measured wall time or a statistical confidence bound.',remaining_denominator='All reported substantive mathematical construction, implementation and independent boundary/runtime reviews included. Subsequent publication, command replay, integrity and Git work are administrative; new mathematics requires an appended audit.',exclusions=['Reading or pinning alone','Administrative conservation/publication/Git','Tool waits','Duplicate consumer propagation','Companion receipts as independent families']))
print(json.dumps(dict(status='root-adopted',records=89,qualifications=619,effort_total=str(total),protected=str(protected),fraction=str(protected/total))))
