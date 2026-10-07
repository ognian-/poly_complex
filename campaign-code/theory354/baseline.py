"""Pin final campaign scope and current baseline; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 assert not (R/p).exists(),p
 (R/p).write_text(v if isinstance(v,str) else json.dumps(v,sort_keys=True,indent=2)+'\n')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head=='9ef0e2609e53f266b7eb6433288313f7a7193581'
scope='''# Theory354 scope — fifth successive discovery campaign

Baseline is Theory353 closure9ef0e2609e53f266b7eb6433288313f7a7193581.
The primary frontier is actual realization of the new normalized Gamma-clock
law on native in-house carriers, plus actual filtered geometric cycle/period
comparison on the fixed Segre quadric. This is the fifth substantive execution,
not merely a plan; the user-requested five-campaign goal remains active through
final validation, semantic commits and the cross-campaign audit.

Construct Gamma functional calculus on the original retained3skeleton with
ordinary unit cellular metrics and actual signed incidences. Retain C4=0 and
H3rank84; Fourier/Koszul reconstruction must match actual cell maps. Preserve
the original integral differential and period quotient. Completion before
functional calculus is an explicit hostile, not an alternate implementation.
Construct a positive Gamma-subordinated translation law on81vertices and a
named finite von Neumann algebra, with CP/unital/trace, fixed-algebra and exact
quadratic dissipation guards. Scalar diagonal and whole quantum fixed spaces
are distinct. Exact Gamma expressions are not numerical evaluation or samplers.

Geometrically build the actual filtered cycle/period comparison on fixed Q:
actual algebraic ruling/point cycles and holomorphic finite-flat power maps,
full normalized forms, integral/rational coefficient distinction, ramification
scheme multiplicities, and PD/Gysin/flat-pullback variance. Supply actual local
Artin monomial quotients or comparable scheme witnesses, not degree guesses.
Tie naturality to the actual U/W primitives; retain smooth versus integral
chain authority. General ruling triple five-filling and general seven-filling
remain outside this scope unless a real new producer appears.

Success is new receiver-local constructions/obstructions with full derivation,
fresh independent reconstruction, hostile controls, guarded callable native
ports and typed append-only atlas/grammar/coordinates/work/evidence. All current
search recipes must pass and manual/config snapshots must agree. Consume pinned
selected literature read-only after a fresh blind4client15gate sentinel, with
source/adapter and orthogonal surprise roles. Evaluate exact trajectories with
equal-budget symbolic baselines, ESS and leakage guards; no training readiness
is presumed. Root alone adjudicates; automatic_promotions=0.

Nonclaims: no original C4 insertion or universal period-radius improvement,
no generic object-per-dimension/cochain or Floer realization, no ramified global
Kahler/Ricci metric, no unbounded diffuse Psi(A) domain theorem, normalized RDIC
closure, positive heat Fox-H evaluator or global standing Hodge benchmark
closure. All15standing gates remain open unless actual matching native evidence
justifies otherwise. Lean/lake remain unavailable; no kernel proof claim.

Commit mathematics, tested atlas/runtime/search, and synthesis/recovery phases.
Close the user's goal only after all five actual closures are audited against
their baseline/successor chain, source/proof/authority/size/search evidence and
clean repository state. Publish the strongest remaining discovery frontier.
'''
write('theory354-scope.md',scope)
config=json.loads((R/'search-current.json').read_text())
paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-manual.md','search-current.json','global-relation-complex-roadmap.md','benchmark-clients/manifest-v31.json','five-campaigns-after-theory349.md','theory353-checkpoint.json','theory353-closure.md','theory353-validation.json','theory353-main-integration.md','theory353-recurrent-lanes-root-binding.json','next-campaign-after-theory353.md','apoly/theory353_geometry.py','theory353-geometry.md','apoly/theory353_levy.py','theory353-levy.md','apoly/theory348_integral.py','apoly/theory348_metric.py','apoly/theory345_overlap.py','apoly/autonomous_campaign_publication.py','theory354-scope.md',*config['data'].values()]
write('theory354-baseline.json',dict(schema='Theory354Baseline-v1',commit=head,data=config['data'],automatic_promotions=0,pins=[pin(p) for p in paths],inherited_obligations=['All15standing v31 gates open','Original C4=0 rank84 universalnorm[10/81,55/162], nonuniform phase frontier','General ruling triple5 and ambient7 fillers missing','Universal cochain/object law/Floer/standing filtered period adapters missing','Actual finite Markov/Hodge Gamma-clock carrier not yet constructed','Unbounded diffuse domain, numerical Gamma, heat Fox-H and normalized RDIC open'],producer=pin(str(Path(__file__).relative_to(R)))))
for name in ['search-current.json','search-manual.md']:
 (R/('theory354-baseline-'+name)).write_bytes((R/name).read_bytes())
print('Baseline354 pinned',head)
