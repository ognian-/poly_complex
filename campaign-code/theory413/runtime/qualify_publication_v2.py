from pathlib import Path
from hashlib import sha256
import copy,json
D=Path(__file__).resolve().parent;R=D.parents[2]
def read(n):return json.loads((D/n).read_text())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
old=read('proposed-records-v1.json');out=copy.deepcopy(old);r=out['records'][0]
old_fields={k:r[k]for k in['schema','title','independent_review_depth','reviewed_verdict','root_adjudication_required']}
r.update(schema='Theory413RuntimeProposedScopedRecord-v1',title='Four bounded interfaces, fixed-vector recorder costs, and prospectively typed symbolic execution',independent_review_depth='No independent reviewer endorsement in this author packet. Fresh28malformed,12copied-digest,4changed-sort,32policy,7backend,5alternate finite-math controls and4native API probes are self-tested; independent campaign review remains required.',reviewed_verdict='proposed-runtime-self-tested-pending-independent-review',root_adjudication_required=True,independent_review_required=True)
qualification=dump('record-metadata-qualification-v1.json',dict(schema='Theory413RuntimeRecordMetadataQualification-v1',automatic_promotions=0,previous_draft=pin(D/'proposed-records-v1.json'),inherited_fields=old_fields,reason='These five fields were inherited from the closed412selected input and describe its previous review,not a413review. Version2 assigns current proposed metadata without changing arithmetic,question,typed prestate,scope or evidence.',new_independent_review_claim=False,execution_credit=0))
out.update(previous_revision=pin(D/'proposed-records-v1.json'),metadata_qualification=qualification,arithmetic_or_trajectory_changed=False)
records=dump('proposed-records-v2.json',out)
handoff=read('consumer-handoff-v1.json');handoff.update(previous_revision=pin(D/'consumer-handoff-v1.json'),proposed_records=records);handoffpin=dump('consumer-handoff-v2.json',handoff)
advisory=read('advisory-packet-v1.json');advisory.update(previous_revision=pin(D/'advisory-packet-v1.json'),proposed_records=records,consumer_handoff=handoffpin,metadata_qualification=qualification,software_environment=pin(D/'software-environment-v1.json'));advisorypin=dump('advisory-packet-v2.json',advisory)
roles=read('publication-role-map-v1.json');roles.update(previous_revision=pin(D/'publication-role-map-v1.json'),operative_proposed_records=records,advisory=advisorypin,consumer_handoff=handoffpin);dump('publication-role-map-v2.json',roles)
print('Qualified current proposed-record metadata; no changed executions or independent sample credit')
