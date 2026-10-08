"""Freeze the opening state; never rewrite an existing campaign freeze."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json, subprocess
R=Path(__file__).resolve().parents[2]
def pin(p):
    b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def install(p,b):
    q=R/p;q.parent.mkdir(parents=True,exist_ok=True)
    if q.exists():
        if q.read_bytes()!=b: raise ValueError('immutable freeze already exists: '+p)
    else:q.write_bytes(b)
def write(p,d):install(p,(json.dumps(d,indent=2,sort_keys=True)+'\n').encode())
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head=='09db66e9bae4a5b85c273765ee0b6c413738e806'
current=json.loads((R/'search-current.json').read_text())
scope=json.loads((R/'planning/after-theory358/scope-v3.json').read_text())
assert len(scope['questions'])==63
assert all(x['status']!='closed' for x in scope['questions'])
policies={}
for p in ['search-current.json','search-manual.md']:
    target='theory359-baseline-'+p;install(target,(R/p).read_bytes());policies[p]=pin(target)
paths=['AGENTS.md','SETUP.md','research-continuity-protocol.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','planning/after-theory358/scope-v3.json','next-campaign-after-theory358-v3.md','research-frontier-current.json','discovery-frontier/manifest-v6.json','discovery-frontier/commitments-v1.jsonl','theory358-runtime-dependencies.json','theory358-addendum-publication.json','adjudication/theory358/manifest.json','literature/september-2026/assignments-manifest.json','literature/october-2026-high-value/assignments-manifest.json','literature/intake-backlog/theory356/manifest.json']
write('theory359-baseline.json',dict(schema='Theory359Baseline-v1',commit=head,created_at_utc=datetime.now(timezone.utc).isoformat(),data=current['data'],current={k:pin(v)for k,v in current['data'].items()},baseline_policies=policies,pins=[pin(p)for p in paths],automatic_promotions=0,scope='all63 full questions and all inherited facets, substantive investigation and watched post-change pass',source_boundary='poly-assist and OpenAI math read-only; selected physical bytes pinned upon consumption'))
execution=dict(scope,schema='Theory359ExecutionScope-v1',scope_id='theory359-complete-execution-v1',parent_scope=pin('planning/after-theory358/scope-v3.json'),baseline=pin('theory359-baseline.json'),execution_status='prospective',opening_event_count=228,opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),automatic_promotions=0)
write('campaign-code/theory359/execution-scope.json',execution)
write('campaign-code/theory359/root-prospective.json',dict(schema='Theory359RootProspective-v1',baseline=pin('theory359-baseline.json'),questions=[dict(id=x['commitment_id'],question=x['question'],completion_test=x['completion_test'],facets=x.get('retained_facets',[])+x.get('new_facets_from_theory358',[]))for x in scope['questions']],proposals=[dict(parents=['object-jacobian-metric-gamma-rdic','poly-affine-metric-distortion','metric-attachment-response','cosine-metric-gamma-native-adapter','rdic-normalized-diffuse-gamma'],question='Does the actual retained SNC torus carry a full ambient logarithmic Gram tensor and normalized closed Laplace/Gamma receiver, beyond a volume determinant?',probe='Compute exact rank-two Gram perturbation on mixed rational phases, prove uniform ellipticity and weighted Poincare bounds; check nonconstant metric and distinguish same-carrier chosen flat metric.',hostile='No scalar determinant-to-tensor cast, no arbitrary global affine metric/trace or native RDIC conclusion.'),dict(parents=['categorical-moment-floer-adapter','compiler-global-retained-choice'],question='Can a retained primitive make the actual local period torus and its moment/action graph exact, and what Floer/Morse bridge is really supplied?',probe='Write actual logarithmic chart, shifted primitive, moment and full pullback, relative disk obstruction and finite Morse signs; verify required cotangent/Floer hypotheses against a primary source.',hostile='Retain primitive, grading, spin, support and local/global distinction; no global categorical benchmark discharge.')],success='new receiver-local constructors/proofs and honest partials; complete question/facet conservation',non_claims=['full84 physical period matrix without producers','standing benchmark hard-gate discharge from search','learned ranking authority','bounded no-path as global obstruction'],automatic_promotions=0))
print('frozen63questions',pin('theory359-baseline.json'))
