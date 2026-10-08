"""Pin the discovery-driven successor scope and committed current baseline."""
from pathlib import Path
from hashlib import sha256
import subprocess,json
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 assert not (R/p).exists(),p
 (R/p).write_text(v if isinstance(v,str) else json.dumps(v,sort_keys=True,indent=2)+'\n')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()
assert head=='52bd98d4025c07a32714eeb6282bd5df09f7ed95'
scope='''# Theory355 — relative geometric families and fixed-algebra entropy

The baseline is the committed and audited five-campaign synthesis52bd98d4025c07a32714eeb6282bd5df09f7ed95.
The user requested a new goal to execute the strongest Theory354 successor.
The primary geometric frontier is a named nonconstant algebraic quadric family,
actual relative cycles and specialization with monodromy and integral saturation
kept explicit. The paired analytic frontier is conditional-expectation-relative
entropy on the actual finite Gamma quantum clock with its81dimensional fixed
algebra and normalizedtrace. Source hypotheses and global adapters are separate.

Candidate geometric carrier: X_s:x0*x1+x2²-s*x3²=0, split on t²=s. Derive rather
than presume deck transport, ruling closures, central singular fiber and scheme
multiplicity. Test invariant/anti-invariant integral lattices, saturation,
ramified basechange, smooth-relative versus singular comparison and rational
half-projector obstructions. Actual geometric cycles, graphs and period/monodromy
representatives must be supplied; vanishing or a constant trivialization does
not substitute for a relative construction. Standard imported algebraic premises
must be source-checked with exact hypotheses. A missing specialization map or
unproved global Chow/Pic statement stays a guarded research question.

On actualM81 with tau=Tr/81, construct the translation-average conditional
expectation and trace-relative entropy to it. Prove finite-dimensional production,
faithful-support conditions and quantitative contraction if real rates supply a
Doeblin decomposition. A primitive scalar-state entropy statement is false.
Symbolic logs/Gamma coefficients and exact rational matrices are acceptable;
no numerical matrix-log/Gamma evaluator or sampler is promised. Singular-density
endpoints must retain finite-relative-entropy versus infinite derivative guards.
Derived exact coefficient and output sizes are distinct from supplied budgets.

Success: receiver-local proof/construction or exact obstruction, meaningful exact
checks and hostile controls, independent skeptical reconstruction, reviewed
portable mechanism contracts and guarded executable ports where supplied.
Publish append-only atlas, grammar, coordinates, work/evidence, benchmark and
roadmap deltas. Test actual currentbackend examples and documented CLI recipes,
freeze manual/configuration snapshots and preserve all historical evidence.

Fresh blind4client15gate packet precedes conditioned literature reading.
Fresh bounded source/adapter and orthogonal historical challenges, conditioned
halo and deterministic verifier-constrained trajectory evaluation recur.
Two equal-budget symbolic baselines, guarded proposals and effective sample
accounting are required; learned training requires a readiness gate and is not
presumed. Root alone adjudicates. automatic_promotions=0.

Nonclaims: no originalC4insertion, rank84 period or universalnorm[10/81,55/162]
improvement; no general ruling5/ambient7filler, generic cochain/Floer law,
globalHodge or arbitrarydegeneration theorem, positiveglobal ramifiedRicci metric,
unbounded diffuse domain, heatFoxH or normalized diffuseRDIC closure.
All15standing client gates stay open unless actual matching native evidence
changes a named obligation. Lean/lake absence is a formalization limitation,
not analytic/geometric proof authority.

Commit validated mathematics, tested atlas/runtime/search and scoped synthesis.
Close the new goal only after actual scope execution, independent and current
runtime reviews, source/size/search/append-only validation, semantic commits and
cleanGit. Record recurrent lanes, no-ops, deferred obligations and strongest next
frontier without predetermining discoveries.
'''
write('theory355-scope.md',scope)
c=json.loads((R/'search-current.json').read_text())
paths=['AGENTS.md','benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md','search-manual.md','search-current.json','global-relation-complex-roadmap.md','benchmark-clients/manifest-v31.json','five-campaigns-after-theory349-final-audit.json','five-campaigns-after-theory349-synthesis.md','theory354-checkpoint.json','theory354-closure.md','theory354-validation.json','theory354-main-integration.md','theory354-recurrent-lanes-root-binding.json','next-campaign-after-theory354.md','apoly/theory354_geometry_v2.py','theory354-geometry_v2.md','apoly/theory354_clock.py','theory354-clock.md','apoly/theory353_levy.py','theory353-levy.md','apoly/theory345_overlap.py','apoly/autonomous_campaign_publication.py','theory355-scope.md','theory355-blind-halo.json',*c['data'].values()]
write('theory355-baseline.json',dict(schema='Theory355Baseline-v1',commit=head,data=c['data'],automatic_promotions=0,pins=[pin(p) for p in paths],inherited_obligations=['15standingv31nativegatesopen','OriginalC4=0/rank84/85enteredperiods/universalbounds[10/81,55/162]unchanged','Nonconstantrelativefamilyspecialization/monodromy/integralsaturation not supplied354','Conditional-expectation-relativeentropy not supplied354','Generalruling5/ambient7/uniformradius/objectlaw/Floer/globalHodge remain','Unboundeddiffusedomain/heatFoxH/normalizeddiffuseRDIC remain'],producer=pin(str(Path(__file__).relative_to(R)))))
for name in ['search-current.json','search-manual.md']:
 (R/('theory355-baseline-'+name)).write_bytes((R/name).read_bytes())
print('Baseline355 pinned',head)
