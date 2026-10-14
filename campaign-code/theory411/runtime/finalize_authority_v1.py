from pathlib import Path
from hashlib import sha256
import json,copy
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(n):return json.loads((D/n).read_bytes())
def dump(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
p=read('proposed-records-v1.json');r=p['records'][0];keys=['schema','title','independent_review_depth','independent_review_required','root_adjudication_required','reviewed_verdict'];r['historical_inherited_authority_metadata']={k:r.get(k)for k in keys};r['historical_inherited_guard_text']=r['guards'];r.update(schema='Theory411RuntimeScopedCandidate-v1',title='Four guarded service constructors with deterministic trajectory and continuity checks',independent_review_depth='Fresh operational self-test by runtime agent; fresh independent reviewer pending',independent_review_required=True,root_adjudication_required=True,reviewed_verdict='PENDING-INDEPENDENT-REVIEW-AND-ROOT-ADMISSION')
cs=read('candidate-service-contract-proposals-v2.json')['services'];r['guards']=list(dict.fromkeys(g for s in cs for g in s['guards']))+[read('current-producer-qualification-v1.json')['qualification'],'The eight historical intent contracts and38 current qualifications remain pinned prior evidence, not a claim that their older missing operands are still missing.','Runtime checked instances, independent mathematics, root admission, native composition and Lean formal verification are distinct.']
p.update(previous_revision=pin(D/'proposed-records-v1.json'),metadata_revision='Corrects inherited prior-campaign authority/title fields and separates historical guard wording; current mathematics and commands unchanged.');dump('proposed-records-v2.json',p)
h=read('consumer-handoff-v1.json');h.update(previous_revision=pin(D/'consumer-handoff-v1.json'),proposed_records=pin(D/'proposed-records-v2.json'));dump('consumer-handoff-v2.json',h)
a=read('advisory-packet-v2.json');a.update(previous_revision=pin(D/'advisory-packet-v2.json'),proposed_records=pin(D/'proposed-records-v2.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'));dump('advisory-packet-v3.json',a)
v=read('publication-role-map-v2.json');v.update(previous_revision=pin(D/'publication-role-map-v2.json'),advisory=pin(D/'advisory-packet-v3.json'),consumer_handoff=pin(D/'consumer-handoff-v2.json'));dump('publication-role-map-v3.json',v)
print('PASS current candidate authority separated from historical inherited review')
