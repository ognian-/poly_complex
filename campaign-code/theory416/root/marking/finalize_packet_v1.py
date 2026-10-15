"""Freeze the completed root marking packet; no atlas or ledger publication."""
from pathlib import Path
from hashlib import sha256
import json, subprocess

D = Path(__file__).parent
def read(p): return json.loads(Path(p).read_bytes())
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())
def put(n,j):
    p=D/n; b=(json.dumps(j,indent=2,ensure_ascii=False)+'\n').encode()
    assert not p.exists() or p.read_bytes()==b, 'Use a new immutable revision'
    if not p.exists(): p.write_bytes(b)

assert read(D/'anti-monodromy-certificate-v7.json')['status']=='ALL_THREE_LOOPS_CERTIFIED'
for name in ['prepare_records_v1.py','prepare_consumers_v1.py']:
    subprocess.run(['python',str(D/name)],check=True)
rows=[
 ('Internal inverse-section probes, exact cofactor construction and saturated relation lattice',38,0),
 ('Internal palindromic family ansatz and exact specialization',16,0),
 ('Pinned Kummer mechanism: actual tau resolvent, branch permutations, coefficient cover and integral image',30,30),
 ('Interval continuation implementation, failed versions and strict Rouche controls',24,0),
 ('Original Q8 identification and integral coefficient cohomology',18,0),
 ('Strict principal114 constructor and actual changed requests',12,0),
 ('Pinned square-zero pencil mechanism on actual functions: primitive classes, multisections and frames',18,18),
 ('Generic guarded pencil interface and changed/hostile receiver checks',8,6),
 ('New receiver-local comparisons, without repeated consumer credit',7,0),
]
put('effort-v1.json',dict(schema='Theory416RootMarkingEffort-v1',total=sum(x[1]for x in rows),protected=sum(x[2]for x in rows),rows=[dict(work=a,total=b,protected=c)for a,b,c in rows],unit='Estimated substantive research/implementation task units, not elapsed compute time or file counts.',prospective_total=130,prospective_protected=60,reconciliation='Expanded exact-family, interval and Q8 work increased the denominator. The source was read after the internal ansatz, so that ansatz and all original cofactor work receive zero source credit. The Kummer/resolvent application and subsequent pencil implementation use their frozen source questions. Generic Rouche implementation is conservatively internal.',excludes=['Reading alone','Publication and consumer serialization','Unchanged historical inputs','Independent reviewer effort','Peer implementation','Repeated consumer associations'],source_questions=[pin(D/'anti-conic-family-source-question-v1.json'),pin(D/'genus-one-pencil-source-question-v1.json')],automatic_promotions=0))
put('question-proposal-probe-feedback-v1.json',dict(schema='Theory416MarkingQuestionProbeFeedback-v1',automatic_promotions=0,questions=[dict(question='Can all132-supported integral relations produce actual functions?',question_pin=pin(D/'source-query-plan-v1.json'),proposal='Exact degree4 sections, signed determinant cofactors and integral exponent compilation.',probe=pin(D/'principal114-direct-checks-v1.json'),feedback='Complete saturated rank114 domain; remaining60 full192 directions stay unconstructed. Internal proposal receives zero retrospective paper credit.'),dict(question='Does the actual complement and integral gluing have geometric family monodromy?',question_pin=pin(D/'anti-conic-family-source-question-v1.json'),proposal='Actual tau Kummer resolvent, root continuation and exact NS action.',probe=pin(D/'anti-monodromy-certificate-v7.json'),feedback='All three actual generator loops and outer loop certified. Full NS image144 and genus49 marking cover; no fullH2 period or original134 comparison.'),dict(question='Can an actual principal relation supply a genus-one fibration?',question_pin=pin(D/'genus-one-pencil-source-question-v1.json'),proposal='Primitive squarezero effective positive divisor, disjoint pole, exact fiber lattice.',probe=pin(D/'genus-one-pencil-service-checks-v1.json'),feedback='20 retained relations give14 classes, index2 and frame determinant576; generic fiber/Jacobian and residual degree2 equations remain.')]))
files=['proposed-records-v1.json','section-and-family-derivations-v1.md','transport-and-q8-derivations-v1.md','genus-one-pencil-derivations-v1.md','consumer-handoff-v1.json','source-consumer-probes-v1.json','discovery-consumer-probes-v1.json','new-discoveries-v1.json','new-source-followups-v1.json','successor-tests-v1.json','effort-v1.json','question-proposal-probe-feedback-v1.json','anti-monodromy-certificate-v7.json','anti-monodromy-outer-certificate-v1.json','principal114-dependencies-v1.json']
put('advisory-packet-v1.json',dict(schema='Theory416MarkingAdvisory-v1',status='PASS-ADVISORY',root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,independent_review_required=True,files=[pin(D/x)for x in files],counts=read(D/'consumer-handoff-v1.json')['counts'],completed_local_inputs=['Full132 relation lattice with actual function constructor','Actual retained NS18 geometric monodromy image144','Original Q8 coefficient module with H1=(C2)^4','14 primitive index2 genus-one fiber classes and exact frames'],whole_original_binding_closures=0))
files.append('advisory-packet-v1.json')
put('mathematical-packet-seal-v1.json',dict(schema='Theory416RootMarkingSeal-v1',automatic_promotions=0,pins=[pin(D/x)for x in files],scope='Final mathematical packet inputs only; failed exploratory logs remain separate history.',root_publication=False))
print(json.dumps(pin(D/'advisory-packet-v1.json')))
