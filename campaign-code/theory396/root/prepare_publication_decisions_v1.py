"""Explicit root grouping, scope, source and runtime admission decisions."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
rows=read(H+'selected-records-input-v3.json')['records'];by={r['ordinal']:r for r in rows}
groups=[
('Work2 genuine phase wall, released winner and marked geometric periods',[1,54,55]),
('Original puncture cycles, explicit bar transgression and integral higher relations',[2,3,4,5,16,46]),
('Reverse nonabelian correspondences, valued lattices and coherent seam domains',[25,28,37,38,39,58]),
('Native biased observers, retained histories and signed concurrent bar coherence',[6,40,44,53,63,73]),
('Original graded geometry, Cayley-Menger quotient and retained translation choices',[7,36,52,56,60,61,72]),
('Gamma law guards, four-residue mixtures and global compactified atom optimum',[8,13,14,30,41,49,65]),
('Geometric matrix modules, coupled quantum descent and evolved cusp domains',[9,10,11,12,34,35,45,59,62]),
('Actual AF order classification, shifted zeta, memory decay and survival forms',[64,67,70,71,74]),
('Localized Roos nullhomotopies, insertion-domain memory and derived Witt data',[26,27,48]),
('Actual cube maps, expanded integral cycles and changed cup-compatible projectors',[15,31,42,43,50,51,57,66,68,69]),
('Compiler character obstructions, nonharmonic donors and actual cycle producers',[17,18,19,29]),
('Integral K3 coinvariant lattice, non-graph kernels and mixed Picard deformations',[23,24,32,33]),
('Universal conductor, full integral Rees cochains and outside-norm divisor maps',[20,21,22,47])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,75))
families={r['id']:r['id']for r in rows}
for ns in [[1,55],[2,3,7,52],[6,8,40,49,65],[12,34,59,62],[16,46],[23,29],[24,32],[26,27],[28,58],[43,51],[50,57],[60,61],[64,71]]:
 for n in ns:families[by[n]['id']]=by[ns[0]]['id']
reviews=[pin(D+p)for p in ['review-analytic/advisory-packet-v1.json','review-geometry/advisory-v1.json','review-integral-root/advisory-packet-v1.json','runtime-review/advisory-packet-v2.json']]
advisories=[pin(D+p)for p in ['analytic/advisory-packet-v1.json','geometry/advisory-packet-v1.json','integral-history/advisory-packet-v1.json','root/advisory-packet-v1.json','source-surprise/advisory-packet-v1.json']]
eff=[('Root changed chain, metric, DPP, Chow and actual AF implementations',56,27,'root/effort-accounting-v1.json'),('Analytic changed source constructions',48,27,'analytic/effort-v1.json'),('Geometry changed source constructions',52,16,'geometry/effort-ledger-v1.json'),('Integral and native source implementations',46,17,'integral-history/effort-accounting-v1.json'),('Orthogonal source-surprise constructions',6,6,'source-surprise/effort-v1.json'),('Fresh analytic independent reconstruction',16,0,'review-analytic/effort-v1.json'),('Fresh geometric reconstruction and conditioned halo',18,0,'review-geometry/advisory-v1.json'),('Fresh integral/root reconstruction and wall separator',20,0,'review-integral-root/effort-v1.json'),('Actual runtime and malformed-input review',12,0,'runtime-review/advisory-packet-v2.json'),('Root integration and receiver-local admission',14,0,None),('Fresh blind receiver/search probes and retrieval diagnosis',8,0,'search-diagnosis/seal-v2.json')]
# Include every substantive continuity/trajectory activity conservatively;
# no duplicate primary source execution or packaging receives protected credit.
for name,path,total in [('Complete continuity and invariant geometric-domain comparison','continuity-review/advisory-packet-v1.json',24),('Verifier-constrained trajectory policy comparison','trajectory-policy/evaluation-v1.json',8)]:
 eff.append((name,total,0,path))
source=dict(literal_source_actions=46,additional_source_followups=23,inherited_supplemental_prefix=20,new_supplemental_sources=['pham-explicit-cycles-2609.27301','insertion-tower-2609.36089v1','oai-conditional-coordinate-memory-2026-09-26'],paper_execution_effort_receipt=H+'paper-execution-effort-v1.json',phase_evidence=[pin(H+'blind-adjudication-v1.json')],source_packets=[pin(D+p)for p in ['analytic/source-action-results-v1.json','geometry/source-actions-v1.json','integral-history/literal-source-coverage-v1.json','root/source-actions-v1.json','source-surprise/advisory-packet-v1.json']],source_association_not_execution=True,protected_source_effort='93 changed source-execution units counted once by family. No credit for reading alone, administration, unchanged replay, duplicate reconstruction or co-consumption.',orthogonal_surprise='Actual weighted translation projectors reduce the punctured geometric Hodge forms while retaining cup/positivity and85-mark losses. Conditional DPP deletion breaks the chain square; changed AF sweeps decay without finite erasure; insertion support/completion changes inverse-limit classes.',search_diagnostic=pin(D+'search-diagnosis/seal-v2.json'))
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=15,hard_gates_closed=0,conditioned=[pin(D+'review-geometry/halo/advisory-v1.json'),*reviews],client_receipts={
'classical-hodge':'Actual original graded carrier has a mixed-weight punctured abelian realization; the full integral K3 coinvariant Betti lattice is constructed. A non-graph kernel passes Ext but has zero tau. New integral torsion and changed NS25 cup projectors do not supply original CM15 rational surface H1 maps, literal KS normalization or the missing cubic complement.',
'categorical-kahler':'Full integral equivariant cochains and local normalized node data, universal conductor Poincare term, actual Picard-extension mixed family and outside-norm index1 divisor map. Full nearby attachments, three normal lifts, original normal metric frames and global marked stack push remain.',
'discrete-lie':'Actual81-object fundamental groupoid and corrected nonunit power witness, reverse nonabelian H3 identity84, explicit bar3 transgression, valued lattice index and full retained seam cocycles. Original group/building, higher attachments and physical/timed maps remain.',
'condensed-perfectoid':'Common-denominator Roos chain maps are explicitly nullhomotopic; insertion domains retain different limit parameters. Necessary W3 differential relations and nonzero cotangent H-minus-one preclude an Omega-only replacement. Full solid tensor/limit and Witt initiality remain.'},blind_before_literature=True,deep_attacks_triggered_by_typed_inputs=True,unaffected_clients=[],authority='All four fresh blind and conditioned passes ran; no matching original hard-gate producer was proved.')
out=dict(schema='Theory396RootPublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,work_groups=[dict(number=42135+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],families=families,coordinates=[['test'+str(n)+'-'+by[n]['id'],by[n]['id'],dict(current_scoped_statement=by[n]['statement'],remaining_operand=by[n]['remaining_operand'],guards=by[n]['guards'])]for n in range(1,75)],source_context=source,halo=halo,effort_rows=[dict(work=name,total=a,protected=b,evidence=pin(D+p)if p else None)for name,a,b,p in eff],reviews=reviews,lane_advisories=advisories,source_growth_records={'pham-explicit-cycles-2609.27301':23,'insertion-tower-2609.36089v1':26,'oai-conditional-coordinate-memory-2026-09-26':74},source_growth_reason='Explicit integral Pham-cycle execution and independent compact-pair reconstruction, insertion-domain counterexamples and actual noncommuting AF memory supply three new source obligations. All46 literal actions and exact20 supplemental prefix remain.',runtime_review=pin(D+'runtime-review/advisory-packet-v2.json'),current_historical_pending_records=245,first_work_number=42135,new_checked_services=3,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0)
p=R/H/'publication-decisions-v1.json';b=(json.dumps(out,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print('Root decisions:74 records/coordinates,13 works,195 services,23 supplements;93/328 protected estimated units.')
