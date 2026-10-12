from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=D.parents[3]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,d):
 p=D/name;assert not p.exists(),name;p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');return p
sources=[D/'sources'/n for n in ['bkf-cm-1707.08857.pdf','bkf-cm-erratum.pdf','bms-integral-padic-hodge.pdf','prismatic-dieudonne-1907.10525v4.pdf']]
mirror=R.parent/'poly-assist/sources/arxiv/2610.05892/source/generic_hodge_special_hodge_witt_1_.tex'
b=mirror.read_bytes();external=dict(path=str(mirror.relative_to(R.parent)),relative_to='repository parent',bytes=len(b),sha256=sha256(b).hexdigest(),readonly=True)
feedback=dict(schema='Theory383RootQuestionProposalProbeFeedback-v1',authority='candidate awaiting fresh independent review and root adjudication',automatic_promotions=0,
 question=pin(D/'prospective-question-v1.json'),proposal=pin(D/'source-proposal-v1.json'),searches=[pin(D/x) for x in ['search-before-v1.json','search-source-tower-v1.json']],probe=pin(D/'finite-checks-v1.json'),proof=pin(D/'proof-v1.md'),source_pins=[pin(p) for p in sources],readonly_source=external,
 findings=['Explicit integral CM height-one Ainf companion with retained eigenbasis and generic Hodge line; geometric identification and odd Nygaard adapter await independent review.','Actual twisted finite source ideals distinguish inverse-Frobenius divisors; Witt specialization recovers382 parity.','Integral CM period equation plus p-adic division computes ordinary source intersection as a free rank-two Ainf module; ordinary specialization/limit fails.','Erratum forbids unrestricted filtered exactness while preserving the CM classification.'],
 remaining_producers=['R1lim of the original source and its derived/solid completed specialization; no derived conclusion from ordinary noncommutation.','Explicit descent datum and comparison from original poly/CM11 geometric carrier.'],
 successor_test='Compute R1lim of the alternating-divisor lattice tower and W derived tensor of its derived inverse limit; use the proved ordinary intersection instead of trying to prove ordinary source vanishing.',
 total_substantive_units=4,protected_effort_units=3,effort_basis='estimated substantive research and implementation units; exact-source classification, original finite diagram and CM period equation each include receiver derivation/implementation, not elapsed-time claims',new_family_count=1)
save('question-proposal-probe-feedback-v1.json',feedback)
service=dict(id='CM-Nygaard-inverse-Frobenius-divisors',name='CM-Nygaard-inverse-Frobenius-divisors',capability='checked-instance',authority='proposed separately callable finite symbolic checker; root admission pending',automatic_promotions=0,native_source_port=False,implementation=pin(D/'cm_nygaard_divisors_v1.py'),arguments=['--input','{input}'],environment='python',input_schema='CMNygaardDivisorsInput-v1',output_schema='CMNygaardDivisorsOutput-v1',max_input_bytes=100000,timeout_seconds=30,dependencies=[],command='python3 apoly/checked_source_service.py execute CM-Nygaard-inverse-Frobenius-divisors --input PATH.json',positive_example=pin(D/'positive-input-v1.json'),changed_example=pin(D/'changed-input-v1.json'),hostile_example=pin(D/'hostile-forward-input-v1.json'),evidence=[pin(D/n) for n in ['proof-v1.md','source-proposal-v1.json','finite-checks-v1.json','question-proposal-probe-feedback-v1.json']],source_mechanisms=['2610.05892 finite relative Nygaard spans','Anschuetz integral CM BKF prime factors and period equation, with erratum restriction','Anschuetz-Le Bras actual abelian prismatic Dieudonne object'],guards=['Finite symbolic arithmetic does not construct period-ring elements or prove geometric identification.','Preserve CM marking, inverse-Frobenius divisor direction and first-Hodge-line eigenspace.','Ordinary source-limit nonvanishing does not settle derived or solid specialization exchange.','No canonical period basis, explicit descent datum or native port is supplied.'])
save('candidate-service-v1.json',service)
files=[p for p in D.rglob('*') if p.is_file() and '__pycache__' not in str(p) and p.name!='primary-seal-v1.json']
save('primary-seal-v1.json',dict(schema='Theory383RootPrismaticPrimarySeal-v1',status='SEALED-CANDIDATE-AWAITING-INDEPENDENT-REVIEW',automatic_promotions=0,files=[pin(p) for p in sorted(files)]))
print(json.dumps({'status':'SEALED-CANDIDATE','files':len(files)}))
