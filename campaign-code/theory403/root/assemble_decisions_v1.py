#!/usr/bin/env python3
"""Serialize explicit root publication policy and mathematical grouping."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory403/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v1.json')['records'];by={r['ordinal']:r for r in rs}
cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
groups=[
 ('Original Work2 next phase and exact cable metric',[1,37,54,55]),
 ('Actual refined-open spheres and normalized compact cup comparison',[2,3,7,16,38,46,60,83]),
 ('Q8 abelianized splitting and higher arithmetic/building obligations',[4,25,67,73]),
 ('Signed integral degree14 resolution and residue overlattice',[5,39]),
 ('Retained source-machine arithmetic and initialized force/clock',[6,36,40,44,49,53,63,65]),
 ('Whole Gamma law, exact error budgets and CIR clocks',[8,11,13,14,30,41]),
 ('Geometric period equations, Fisher metrics and retained Haar',[52,84,85]),
 ('Actual NPT continuation and spectral state comparisons',[9,10,28,45,58,59,62,64,66,70]),
 ('Original entropy domains and noncommutative AF hierarchy',[12,34,35,71,74]),
 ('Original positive Work2 retained integer filtering and graded-cup obstruction',[56,61,72,75]),
 ('Actual A5 torsion, conductor theta and coefficient transitions',[15,21,22,31,42,51]),
 ('CM15 same-surface donors, bounded CM19 tests and cubic producer span',[17,18,19,68]),
 ('Moment Floer cohomology and original physical responses',[20]),
 ('Projective K3 ideals and complete rational marked Hodge criterion',[23,29,76,78]),
 ('Same-object translation deformations, proper-map obstruction and full kernel',[24,32,33,80,81,86]),
 ('Finite Witt subgroup, derived perfection and completed comparison guards',[26,27,48]),
 ('Hermitian Hom pairings and integral CM11 obstruction',[43,47,50,57,69]),
 ('Effective octic isogeny and signed cycle alternatives',[77,79]),
 ('Relative Chow reconstruction and historical inverse search',[82,87])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,88))
# Conservative shared-producer quotient; mixed consumer records are not independent
# mathematical samples. This is bookkeeping, not a universal equivalence relation.
family_groups=[[1,37,54,55],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,14,30,40,44,49,63,65],[9,45],[10,59],[11],[12],[13,41],[15,22,31,51],[17,68],[18],[19],[20],[21],[23,29,76,78,87],[24,32,33,80,81,86],[25,67],[26,27],[28,58,62,66],[34,35],[39],[42],[43,47,69],[48],[50,57],[52,84],[53],[56,72,75],[61],[64],[70],[71,74],[77],[79],[82],[83],[85]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,88))
fam={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-integral/review-v1.json',D+'review-integral/signed-constructor-addendum-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-analytic/review-v1.json',D+'review-runtime/advisory-v1.json',D+'review-publication/evidence-review-v1.json']
lanes=[D+x+'/advisory-packet-v1.json'for x in ['analytic','geometry','integral-history','root-cantor']]
conditioned=read(D+'review-geometry/conditioned-benchmark-receipt-v1.json')
halo=dict(authority='Fresh frozen blind precedes conditioned exact source/research and skeptical review. Scoped results do not discharge compound benchmark gates.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:' '.join(c['local_advances'])+' Remaining: '+c['residual']for c in conditioned['clients']},conditioned=[pin(D+'review-geometry/conditioned-benchmark-receipt-v1.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
sourceids={'MS1908.03221v2':76,'CPS2104.05576v1':77,'BFmath9912245v1':80,'Pridham1208.3111v4':82,'BFmath0606730-version-to-pin':81,'DFV2112.14818v2':76,'WW0905.1370v2':20,'WW0708.2851v3':20,'dlmf-euler-hypergeometric-2026-10-14':84,'ammann-baer-math9801091':59}
effspec=[
 ('analytic changed source constructions',102,63,D+'analytic/effort-v1.json'),
 ('integral/group/machine changed source constructions',100,35,D+'integral-history/effort-ledger-v1.json'),
 ('geometry research including source reconstruction and hostiles',120,36,D+'geometry/effort-ledger-v1.json'),
 ('root Cantor/AF/geometric period and original law constructions',99,38,D+'root-cantor/effort-v1.json'),
 ('late signed-cycle constructor and bounded AF heat extension',12,0,H+'mathematical-adjudication-v1.md'),
 ('fresh integral skeptical reconstruction',24,0,D+'review-integral/review-v1.json'),
 ('fresh geometric skeptical reconstruction',28,0,D+'review-geometry/advisory-packet-v1.json'),
 ('fresh analytic/root skeptical reconstruction',26,0,D+'review-analytic/review-v1.json'),
 ('runtime, strict wrapper, native and trajectory validation',26,0,D+'review-runtime/advisory-v1.json'),
 ('root mathematical and full continuity adjudication',28,0,H+'continuity-authority-v1.md'),
 ('publication validator and integrity implementation',18,0,D+'review-publication/evidence-review-v1.json'),
 ('blind sentinel mathematical assessment',6,0,H+'blind-adjudication-v1.json')]
eff=[dict(lane=name,total=total,protected=protected,evidence=pin(p),estimate='Retrospective normalized substantive research/implementation estimate, not telemetry or independent samples. Administrative serialization and reading excluded; no duplicate or unchanged replay credit.')for name,total,protected,p in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
source=dict(literal_source_actions=46,additional_source_followups=50,inherited_supplemental_prefix=40,new_supplemental_sources=list(sourceids),source_consumer_pairs=255,mirrors_read_only=True,authority='Exact46literal/40supplemental prefix preserved; ten source followups appended with receiver-specific consumers. Written applications, changed execution and native constructors remain distinct.',phase_evidence=[pin(p)for p in lanes]+[pin(D+'review-runtime/advisory-v1.json')],orthogonal_surprise='Actual Work2/cable metric equality with graded-cup obstruction; genuine period Fisher/Haar adapter; original A5 model; Q8 abelianized splitting despite nonabelian defect; AF ambient strong-continuity obstruction; source fake-plane hostile.')
runtime=read(D+'review-runtime/review-v1.json');contracts=read(H+'candidate-service-contracts-v1.json')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory403PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=87,new_checked_services=3,successor_test_count=87,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_completion_reason='All87 scoped results are current inputs, but no complete literal compound binding is discharged. Preserve exact128 completed prefix and2293 pending pairs; in particular signed alternatives do not complete general composition.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=fam,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer records, not independent experiments or permanent ontology.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Retain every old source/consumer and add ten pinned source mechanisms with typed consumers. Reading or written application alone is not an executable port. All six accepted discussion anchors are carried.',halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=213,new_services=3,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions frozen:',len(family_groups),'conservative families;',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected estimated effort')
