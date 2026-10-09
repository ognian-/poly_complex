"""Publish a guarded successor QUESTION, with an explicitly selectable view.

No advisory conclusion is promoted to a theorem, constructor or full-parent
answer. The main admitted current view remains byte-identical.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
from atlas_delta_adapter import canonical,digest_value
from theory154_atlas import fast_materialize
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
proposal='campaign-code/theory361/cm-projector-probe/question-proposal-v1.json'
question=read(proposal)['question']
parents=['compiler-cm-primitive-field-extension','poly-affine-period-compactification',
 'poly-snc-integral-weight-comparison','affine-pochhammer-full-period-producer',
 'hodge-kuga-satake-tensor','compiler-gale-higher-target-cycle-producer',
 'retained-splitting-parallel-transfer']
originals={r['commitment_id']for r in read('campaign-code/theory361/execution-scope.json')['questions']}
assert set(parents)<=originals
guards=['candidate successor mechanism; advisory proof packet requires root receiver-local admission',
 'rational Chow correspondences and exact resolved degree9 map on actualcompactFermat cubic',
 'unmarked rational projector descent distinct from chosen K-map/CM markings',
 'no integral inverse, affine MHS section, native GL10 marking or standingoctic/KS cast',
 'abstract CM Hodge structure is not an executable Chow isomorphism',
 'optional X-powers Hodge argument needs its own elliptic divisor/blowup premises']
candidate=dict(schema='Theory361PersistentSuccessorCandidate-v1',candidate_id='t361-cm-rational-projector-successor',
 question=question,parents=parents,existing_facet='t361-cm-elliptic-cube-map-resolution',
 proposal=pin(proposal),guards=guards,authority='root-accepted research question; advisory conclusions unpromoted',
 status='candidate',semantic_executable=False,automatic_promotions=0,
 completion_test='Reconstruct actual graph-composition and algebraic middle projector; distinguish Q/K unmarked versus marked descent; compute actual marked/rational CM-to-target maps and separately discharge integral/affine/Hodge receiver guards.',
 next_actions=['Check exact Chow identity Gamma_f composedtransposeGamma_f=9Delta and pi3 degree/coefficient normalization.',
  'Check unmarked projector deck invariance/descent and Q Artin factors in27elliptic blowup contributions.',
  'Supply a marked rational CM/elliptic correspondence on the actual H3 target; separate abstract Hodge-structure isomorphism from Chow-motive realization.',
  'Investigate the optional scoped X-powers Hodge construction through actual elliptic divisors; keep standingoctic/KS target adapters pending.',
  'Compare rational geometric projector with ordinary/equivariant retained complement choices; no integral/MHS-affine splitting cast.'],
 watch_inputs=[proposal,'theory361-compact-adjudication.md','theory361-compact-guard-refinement.json',
  'campaign-code/theory361/cm-projector-probe/manifest-v1.json'])
write('theory361-projector-successor-candidate.json',candidate)
parent='atlas-deltas/theory361-current/atlas/manifest.json';m=read(parent);old=fast_materialize(parent)
cols=('nodes','edges','higher_cells','proof_routes','residual_signatures');new={c:[]for c in cols}
nid=candidate['candidate_id']
new['nodes'].append(dict(id=nid,name=question,rank=1,lineage='theory361-successor-candidate',
 carrier='actualresolvedCM map / rationalChow graph correspondence',evidence=pin('theory361-projector-successor-candidate.json'),
 authority=candidate['authority'],guards=guards,status='candidate',semantic_executable=False,automatic_promotions=0))
for p in parents:new['edges'].append(dict(id=nid+'-parent-'+p,source=nid,target='t361-question-'+p,
 kind='guarded research question; no transferred theorem',evidence=pin('theory361-projector-successor-candidate.json'),
 automatic_promotions=0,guards=guards))
new['residual_signatures'].append(dict(id='T361-CM-PROJECTOR-SUCCESSOR-RESIDUAL',carrier=nid,
 observer='rootreceiver-local Chow/field/target comparison',kernel=candidate['completion_test'],status='open',
 evidence=pin('theory361-projector-successor-candidate.json'),automatic_promotions=0))
assert all(e['target']in {r['id']for r in old['nodes']}for e in new['edges'])
overlay=deepcopy(m['top_level_overlay']);overlay.update(identifier='Coh_poly/Theory361-projector-candidate/v1',parent=parent,
 successor_candidate=pin('theory361-projector-successor-candidate.json'),
 candidate_authority='Selectable guarded question view; mainadmittedcurrent view unchanged; no automatic theorem/native promotion',
 global_counts={c:len(old[c])+len(new[c])for c in cols},new_counts={c:len(new[c])for c in cols})
target={**overlay,**{c:old[c]+new[c]for c in cols}};ds={};cs={}
for c in cols:
 p='atlas-deltas/theory361-projector-candidate/atlas/'+c+'.jsonl';q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists()
 raw=''.join(canonical(dict(collection=c,ordinal=len(old[c])+i,payload=r))+'\n'for i,r in enumerate(new[c])).encode();q.write_bytes(raw)
 ds[c]=dict(path=p,file_sha256=sha256(raw).hexdigest(),record_count=len(new[c]))
 cs[c]=dict(parent_length=len(old[c]),delta_length=len(new[c]),target_length=len(target[c]),target_collection_digest=digest_value(target[c]))
p='atlas-deltas/theory361-projector-candidate/atlas/manifest.json'
write(p,dict(format_version=2,parent_manifest=parent,parent_manifest_sha256=pin(parent)['sha256'],
 parent_semantic_digest=digest_value(old),top_level_overlay=overlay,deltas=ds,collections=cs,target_semantic_digest=digest_value(target)))
assert digest_value(fast_materialize(p))==digest_value(target)
config=deepcopy(read('theory361-search-current.json'));config['data']['atlas']=p
config.update(status='Theory361 explicit successor-question view; advisory candidate unpromoted',
 projector_successor_candidate='theory361-projector-successor-candidate.json')
write('theory361-search-projector-candidate.json',config)
write('theory361-projector-candidate-publication.json',dict(schema='Theory361GuardedQuestionPublication-v1',
 parent=pin(parent),selectable_atlas=pin(p),config=pin('theory361-search-projector-candidate.json'),
 candidate=pin('theory361-projector-successor-candidate.json'),new_counts={c:len(new[c])for c in cols},
 mathematical_admissions=0,new_native_ports=0,automatic_promotions=0))
print('PASS selectable guardedprojector question1node7parentedges1residual; noadmission/native/grammar changes')
