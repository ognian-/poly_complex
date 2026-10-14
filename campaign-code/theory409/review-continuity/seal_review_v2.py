"""Seal only the exact v2 terminology projection; retain immutable v1 seal."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D=str(O.relative_to(R))+'/'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((O/p).read_bytes())
def freeze(stem,j):
 p=O/(stem+'-v2.json');b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
P=read('advisory-packet-v2.json');V=read('revision-validation-v2.json')
assert V['status']=='PASS-ADVISORY'and V['advisory']==pin(O/'advisory-packet-v2.json')and V['whole_binding_closures']==0
oldseal=read('seal-v1.json')
for ref in oldseal['files']:assert pin(ref['path'])==ref
semantic=freeze('independent-semantic-review',dict(schema='Theory409ContinuityIndependentSemanticReview-v2',status='PASS-ADVISORY',previous_revision=pin(O/'independent-semantic-review-v1.json'),advisory=pin(O/'advisory-packet-v2.json'),root_selected=P['root_selected'],root_mathematical_adjudication=P['root_mathematical_adjudication'],revision_validation=pin(O/'revision-validation-v2.json'),qualification=P['selection_terminology_qualification'],scientific_review='The displayed nonnormal subrings are completed image rings. Their normalization is k[[r,k]]. The existing normalization-pushforward module and self-Ext calculations retain their original scope and values. The revision adds no whole-binding closure, calculation, source attempt or independent experiment. Completed producers remain inputs; original compound residuals remain pending.',unchanged_previous_semantic_review=P['semantic_review'],inherited_substantive_review_effort=P['effort_estimate'],additional_substantive_research_units=0,revision_administration_counted_as_paper_execution=False,mathematical_replay=False,root_adoption_required=True,automatic_promotions=0))
files=[pin(p)for p in sorted(O.iterdir())if p.is_file()and'v2'in p.name and p.name!='seal-v2.json']
seal=freeze('seal',dict(schema='Theory409ContinuityReviewSeal-v2',status='SEALED-ADVISORY',advisory=pin(O/'advisory-packet-v2.json'),previous_revision=pin(O/'seal-v1.json'),previous_seal_files_exactly_preserved=True,independent_semantic_review=semantic,independent_revision_validation=pin(O/'revision-validation-v2.json'),unchanged_structural_validation=pin(O/'structural-validation-v1.json'),files=files,all_outputs_below_decimal100MB=all(p['bytes']<100000000 for p in files),mathematical_replay=False,new_independent_execution_credit=0,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-SEALED-ADVISORY',seal=seal,files=len(files),advisory=pin(O/'advisory-packet-v2.json'),counts=V['counts']),indent=2))
