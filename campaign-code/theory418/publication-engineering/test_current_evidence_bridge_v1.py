"""Current raw-input schema and hostile controls; no producer reexecution."""
from pathlib import Path
from hashlib import sha256
import sys,json,gzip,copy
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;sys.path.insert(0,str(E/'proposed-helpers/publication-prep'))
import trajectory_schema_v1 as v
import publication_evidence_v2 as e

def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
T='campaign-code/theory418/trajectory/evaluation-v1.json';t=read(T);roles=read('campaign-code/theory418/runtime/publication-role-map-v2.json')['roles'];positive=v.validate(t,read,pin);projection,counts,check=e.trajectory_publication_view(read,pin,dict(roles=roles));assert check==positive
controls=[]
def hostile(name,tmut=None,override=None):
 q=copy.deepcopy(t)
 if tmut:tmut(q)
 def reader(p):return copy.deepcopy(override[p])if override and p in override else read(p)
 try:v.validate(q,reader,pin)
 except (ValueError,KeyError,AssertionError,TypeError)as exc:controls.append(dict(case=name,rejected=True,reason=str(exc)));return
 raise AssertionError('HOSTILE ACCEPTED: '+name)
hostile('wrong-total-callbacks',lambda x:x.update(actual_checker_calls=14))
hostile('false-training-ESS',lambda x:x.update(training_effective_sample_size=1))
hostile('learned-promotion',lambda x:x.update(policy_outputs_mutate_atlas=True))
hostile('wrong-case-count',lambda x:x.update(canonical_cases=12))
hostile('wrong-ancestry-count',lambda x:x.update(canonical_mathematical_families=3))
hostile('changed-evidence-hash',lambda x:x['canonical_trajectories'].update(sha256='0'*64))
hostile('escaped-evidence-path',lambda x:x['canonical_trajectories'].update(path='../outside.json'))
first=t['policy_results']['typed-forward']['outcomes'][0];trpath=v.canonical_path(first['trace']['path']);tr=read(trpath);tr['state_hashes']['before']='0'*64;hostile('raw-case-digest-lost',override={trpath:tr})
partial=next(x for x in t['policy_results']['typed-forward']['outcomes']if x['terminal_class']=='useful-partial');pp=v.canonical_path(partial['trace']['path']);tr=read(pp);tr['residual_AST']=None;hostile('partial-loses-original-marking-debt',override={pp:tr})
lineage=next(x for x in t['policy_results']['typed-forward']['outcomes']if x['case_class']=='whole-lineage');pp=v.canonical_path(lineage['trace']['path']);tr=read(pp);tr['initial_visible_atlas_slice'].append(dict(source_schema=tr['source_interface'],target_schema=tr['target_interface']));hostile('whole-lineage-mask-leaks',override={pp:tr})
cp=v.canonical_path(t['canonical_trajectories']['path']);idx=read(cp);idx['rows'][0]['independent_training_episode']=True;hostile('companion-independent-episode',override={cp:idx})
out=dict(schema='Theory418CurrentEvidenceBridgeValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,positive=positive,projection_runtime_counts=counts,hostile_controls=controls,raw_input=pin(T),runtime_role_map=pin('campaign-code/theory418/runtime/publication-role-map-v2.json'),implementations=[pin(str((E/'proposed-helpers/publication-prep'/n).relative_to(R)))for n in ['trajectory_schema_v1.py','publication_evidence_v2.py']],raw_case_and_output_hashes_checked_before_metadata_projection=True,producer_reexecution=False,root_adjudication_required=True)
b=(json.dumps(out,indent=2)+'\n').encode();p=E/'current-evidence-bridge-validation-v1.json';assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(dict(status='PASS-ADVISORY',positive=positive,hostile_rejections=len(controls))))
