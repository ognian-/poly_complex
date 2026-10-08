"""Root full-question integration after the changed producer/search frontier.

Advisory packets supply evidence addresses. Only the explicit decisions below
close original questions; proposed completions are never copied automatically.
"""
from pathlib import Path
from hashlib import sha256
import json
from research_commitments import project
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
path=R/'discovery-frontier/commitments-v1.jsonl';es=[json.loads(s) for s in path.read_text().splitlines()];items=project(es,R)
assert len(items)==76 and len(es)==77,'execution integration is append once, not a replay'
a=json.loads((R/'campaign-code/theory357/review/backlog-attempt-advisory.json').read_text())['attempts'];advisory={r['commitment_id']:r for r in a};assert set(advisory)==set(items)
closed={
 'search-reviewed-mechanism-adapter':['search-prospective-cross-lineage'],
 'search-literature-federation':['search-prospective-cross-lineage'],
 'intake-targeted-mechanism-extraction':['search-prospective-cross-lineage','compiler-gale-higher-target-cycle-producer'],
 'compiler-integral-thimble':['compiler-global-retained-choice','compiler-general-higher-fillers'],
 'compiler-gale-correspondence':['compiler-gale-higher-target-cycle-producer'],
 'hodge-cm-nonpermutation-switch':['compiler-cm-primitive-field-extension','hodge-kuga-satake-tensor'],
 'gamma-stein-kernel':['gamma-stein-jump','gamma-stein-charts'],
 'gamma-stein-compactness':['gamma-stein-jump','gamma-stein-charts'],
 'gamma-tightness-coercive-features':['gamma-stein-jump','gamma-stein-charts'],
 'eml-raw-jet-execution':['376-eml-affine-jet'],
 'eml-generator-activation':['eml-generator-laws'],
 'eml-generator-dispatch':['dispatch-recorder-native-compiler-adapter'],
 'eml-flat-cutoff-compilation':['recorder-native-chain-forcing-observer'],
 'cutoff-gamma-mellin-spectral-bridge':['rdic-normalized-diffuse-gamma','foxh-positive-heat-producer'],
}
why={
 'search-reviewed-mechanism-adapter':'49 actual reviewed contracts including11 selected-source additions use common typed roles and actual fresh proposal/probe/feedback; all source casts remain rejected.',
 'search-literature-federation':'Current backend/default query is actually federated across both libraries, cardless leads and slots, with multiple mechanism IDs and concrete manually bound native recipes; actual runtime receipt is required below.',
 'intake-targeted-mechanism-extraction':'Selected hidden/source-local mechanisms became reviewed proposals and actual receiver probes; this completion test explicitly does not require whole-corpus deep semantic review.',
 'compiler-integral-thimble':'The exact stored sphere has a literal signed integral8-tetrahedron total-family chain with the specified boundary; this answers the registered literal thimble question and makes no fibrewise/Hodge/semistable claim.',
 'compiler-gale-correspondence':'On the declared quadric receiver the literal graph, full rational H2 push/pull matrices, projection formula and actual divisor producer are supplied; generalized higher target remains separately registered.',
 'hodge-cm-nonpermutation-switch':'An actual complete four-factor non-permutation CM switch uses rational Betti maps and genuine divisor kernels with exact period/sign/codimension. This existential question is answered; general CM/KS remains carried.',
 'gamma-stein-kernel':'Independent two-leg actual-law kernel with bounded domain and proved Laplace independence/characterization covers every declared half-line probability; no finite-atom substitution.',
 'gamma-stein-compactness':'Actual-law tightness plus bounded discrepancy gives weak convergence; delta_n is a precise hostile and the actual-law finitep-moment alternative is proved. A finite first moment is not used.',
 'gamma-tightness-coercive-features':'The concrete coercive x^p for0<p<1/2 has finite actual-law moment, and an explicit uniform candidate moment bound supplies tightness; the added hypothesis is visible, not inferred from discrepancy.',
 'eml-raw-jet-execution':'Executed actual234-node values/Jacobian/Hessian with230 strict positive logs, zero macro derivative substitution and independent actual-node reconstruction; corrected canonical tensor axes and reordered-key test pass.',
 'eml-generator-activation':'All constants and positive-real inverse/denominator domains in the full activation reconstruction are explicit; actual413-node execution and written algebra supply the complete declared positive-real construction, with complex branches excluded.',
 'eml-generator-dispatch':'Actual floor/payload transition and recorder-cell conjugacy retain state/independent tails and priority; all analytic floor boundaries are explicit, exactly as the native-comparison completion test requires.',
 'eml-flat-cutoff-compilation':'A separately typed native cutoff with all-order effective derivatives composes with the actual affine Hamiltonian route into smooth global chart fields; the arbitrary smooth forcing/native-chain question remains a different commitment.',
 'cutoff-gamma-mellin-spectral-bridge':'The actual infinite diffuse commutator complementary sector has positivegap, retained E_A, correct trace and branch, full norm-Bochner Mellin proof for Re(s)<0 and exact gapless hostile; this is not a finite spectral pilot.',
}
results=[]
for cid,item in items.items():
 r=advisory[cid]
 assert r.get('original_question',r.get('question_addressed',item['question']))==item['question'],cid
 result=r['substantive_result'];next_action=r['next_action']
 if cid=='poly-snc-integral-weight-comparison':
  result+=' Independent mixed-Hodge strictness gives a pure rank4 weight6 log subobject,20remaining weight6dimensions and60lower-weight dimensions. No native attachment weights are assigned.'
  next_action='Construct the meridian/deck-marked integral filtered84-class comparison against the explicit4+20+60target, preserving weight extensions and all80attachment classes.'
 if cid in ('ordered-circuit-work2-relift','group-tree-path-presentation'):
  result+=' Independent Smith invariants give source powered-cycle presentation abelianizationZ40 versus native graphZ14, so these declared presentations cannot be isomorphic.'
 if cid=='eml-raw-jet-execution':result+=' Root canonicalized ingress toX,Y,t and exposed variable_order; reversed JSON keys pass independently recorded corrected tests.'
 if cid in ('376-fold-full-tail-history','t356-true-recorder'):result+=' For independent later tails use corrected [2-(2K-2)/(B-1)]B^-n resolution; no uniform precision claim.'
 if cid=='gamma-stein-compactness':result+=' The new actual-law finitep-moment proof supplies explicit uniform coercive-tail tightness.'
 if cid=='search-literature-federation':result+=' Current postpublication runtime/default-query execution is pinned as actual evidence, rather than awaiting activation.'
 family='new-discovery' if cid in [e['commitment_id'] for e in es if e['event']=='register'][64:] else r.get('family',r.get('portfolio','carried-question'))
 if cid.startswith('search-') or cid.startswith('intake-'):proof='theory357-search-phase.md'
 elif cid in {x['commitment_id'] for x in [json.loads(s) for s in (R/'campaign-code/theory357/poly-work2/portfolio.jsonl').read_text().splitlines()]}:proof='theory357-poly-adjudication.md'
 elif cid in {x['commitment_id'] for x in [json.loads(s) for s in (R/'campaign-code/theory357/computation/attempts.jsonl').read_text().splitlines()]}:proof='theory357-computation-adjudication.md'
 elif cid in {x['commitment_id'] for x in json.loads((R/'campaign-code/theory357/geometry/attempt-packet.json').read_text())['attempts']}:proof='theory357-geometric-adjudication.md'
 elif cid=='compiler-cm-primitive-field-extension':proof='theory357-primitive-cm-adjudication.md'
 elif family=='new-discovery':proof='theory357-discovery-followups.md'
 else:proof='theory357-analytic-adjudication.md'
 # Root checks actual immutable evidence addresses and exact full original
 # question, then interprets all new producer/guard changes together.
 evidence=[pin(proof),pin('theory357-main-integration.md'),pin('theory357-publication.json'),pin('campaign-code/theory357/review/backlog-attempt-advisory.json')]
 if cid.startswith('search-') or cid.startswith('intake-'):evidence.append(pin('campaign-code/theory357/review/runtime-review.json'))
 results.append(dict(commitment_id=cid,question_addressed=item['question'],original_completion_test=item['completion_test'],retained_facets=item.get('facets',[]),retained_guards=item.get('guards',[]),result=result,next_action=next_action,proof=proof,evidence=evidence,outcome='closed' if cid in closed else 'partial',completion_reason=why.get(cid,'The actual local construction/source test is substantive; the broader original question still lacks the producer/domain/marking described by its next action.'),residual_commitment_ids=closed.get(cid,[]),post_change_receiver_local_review=True,automatic_promotions=0,authority='root-adjudicated scoped written proof and exact computation; formal kernels/imports distinguished'))
# Require actual release rather than publishing prospective runtime assertions.
runtime=json.loads((R/'campaign-code/theory357/review/runtime-review.json').read_text());assert runtime['status']=='PASS'
write('theory357-commitment-adjudication.json',dict(schema='Theory357RootCommitmentAdjudication-v1',automatic_promotions=0,original=64,new_discoveries=12,attempted=len(results),closed=len(closed),pending=len(results)-len(closed),root_review='theory357-main-integration.md',results=results))
es.append(dict(schema='ResearchCommitmentEvent-v1',sequence=len(es)+1,event='change',automatic_promotions=0,scope_id='after-theory356-complete-frontier-v2',reason='Published new reviewed native producers, corrected tensor/history guards, full metric/period targets and source-group invariant require all original questions to be reinterpreted after the integrated frontier change.',evidence=[pin('theory357-publication.json'),pin('theory357-commitment-adjudication.json'),pin('campaign-code/theory357/review/runtime-review.json')],changes=dict(lines=sorted({l for v in items.values() for l in v['watch_lines']}),inputs=['Theory357 actual integrated constructors, typed registry and independent mathematical corrections'],commitment_ids=list(items))))
for r in results:
 item=items[r['commitment_id']];out=dict(schema='ResearchCommitmentEvent-v1',sequence=len(es)+1,event='attempt',automatic_promotions=0,scope_id='after-theory356-complete-frontier-v2',commitment_id=r['commitment_id'],question_addressed=item['question'],outcome=r['outcome'],result=r['result'],evidence=r['evidence']+[pin('theory357-commitment-adjudication.json')],next_action='Completed exact registered test; continue residual commitments '+', '.join(r['residual_commitment_ids']) if r['outcome']=='closed' else r['next_action'],atlas_disposition=dict(status='published',reason='Typed append-only actual receiver family, written proof route and guard/residual; source-global claims remain separate',publication='theory357-publication.json',proof=r['proof']),revisit_triggers=['changed producer, coefficient/domain/trace/branch, native receiver map, or newly supplied marking','new source/contract role matching the full original question'],changes=dict(lines=[],inputs=[],commitment_ids=[]))
 if r['outcome']=='closed':out.update(adjudicated_by='root',completion_test_addressed=item['completion_test'],residual_commitment_ids=r['residual_commitment_ids'])
 es.append(out)
project(es,R);path.write_text(''.join(json.dumps(e,sort_keys=True)+'\n' for e in es));print('root attempts',len(results),'closed',len(closed),'pending',len(results)-len(closed),'events',len(es))
