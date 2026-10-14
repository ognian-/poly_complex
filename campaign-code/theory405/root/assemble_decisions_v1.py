#!/usr/bin/env python3
"""Serialize explicit root publication policy and mathematical grouping."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v3.json')['records'];by={r['ordinal']:r for r in rs}
cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
groups=[
 ('Original Work2 H4 phase, equivariant integral filling and cable domain',[1,37,54,55]),
 ('Actual spheres, dual Work2 cup complex and elliptic de Rham comparison',[2,3,7,16,38,46,60,83]),
 ('Actual Q8 permutation module, dual UCT and building coefficient algebra',[4,25,67,73]),
 ('Uniform signed integral first syzygies and persistent residue obstruction',[5,39]),
 ('Source-compliant binary count machine and same-force horizontal flows',[6,36,40,44,49,53,63,65]),
 ('Thorin local identification, initialized state maps and joint CIR clocks',[8,11,13,14,30,41]),
 ('Geometric period equations, Fisher metrics and retained Haar',[52,84,85]),
 ('Actual NPT continuation and spectral state comparisons',[9,10,28,45,58,59,62,64,66,70]),
 ('Original entropy domains and noncommutative AF hierarchy',[12,34,35,71,74]),
 ('Shared arithmetic and original DPP chain obstruction',[56,61,72,75]),
 ('Actual A5 degree-nine jet, conductor Poincare extension and coefficient transitions',[15,21,22,31,42,51]),
 ('CM15 same-surface donors, bounded CM19 tests and cubic producer span',[17,18,19,68]),
 ('Moment Floer cohomology and original physical responses',[20]),
 ('Original marking to signed geometric cycle equations and conic pencil',[23,29,76,78,88]),
 ('Fixed-donor Hodge obstruction and eligible Chow norm-zero kernel',[24,32,33,80,81,86]),
 ('Ordinary W4 transitions and nilpotent-preserving flat root tower',[26,27,48]),
 ('Hermitian Hom pairings and integral CM11 obstruction',[43,47,50,57,69]),
 ('Degree64 octic exceptional excess and refined cycle composition',[77,79]),
 ('Special84 proper-cycle portfolio and explicit runtime routing',[82,87]),
 ('Original Pham correspondence, integral images and restricted tensor ideals',[89])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,90))
# Conservative shared-producer quotient; mixed consumer records are not independent
# mathematical samples. This is bookkeeping, not a universal equivalence relation.
family_groups=[[1,54],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,14,30,49,65],[9,45],[10,59,64],[11,12],[13,41],[15,22,31,51],[17,68],[18],[19],[20],[21,86],[23,29,76,78,83,89],[24,32,33,80,81],[25,67],[26,27],[28,58,66],[34,35],[37,55,61],[39],[40,44,56,63,75],[42],[43,47,69],[48],[50,57],[52,84,85],[53],[62,71,74],[70],[72],[77,79],[82],[87],[88]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
fam={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-integral/advisory-packet-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-analytic/advisory-packet-v3.json',D+'review-runtime/advisory-v1.json',D+'review-publication/evidence-review-v1.json',D+'review-publication/current-selection-review-v1.json']
lanes=[D+'analytic/advisory-packet-v1.json',D+'geometry/advisory-packet-v2.json',D+'integral-history/advisory-packet-v1.json',H+'marking/proposed-records-v3.json']
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh frozen blind precedes conditioned exact source/research and skeptical review. Scoped results do not discharge compound benchmark gates.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after'],sort_keys=True)for c in conditioned['clients']},conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'review-runtime/conditioned-halo-v1.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
sourceids={'dlmf-23.6-elliptic-periods-1.2.8':89}
effspec=[
 ('analytic changed source constructions',93,62,D+'analytic/effort-v1.json'),
 ('integral/group/machine changed source constructions',59,21,D+'integral-history/effort-ledger-v1.json'),
 ('geometry changed source constructions',60,23,D+'geometry/effort-ledger-v1.json'),
 ('root original symmetry, elliptic periods and ideal adapter',64,26,H+'marking/correspondence-derivations-v1.md'),
 ('fresh integral reconstruction and initialization repair',17,0,D+'review-integral/advisory-packet-v1.json'),
 ('fresh geometric reconstruction and proof correction',18,0,D+'review-geometry/advisory-packet-v1.json'),
 ('fresh analytic and original-marking reconstruction',20,0,D+'review-analytic/advisory-packet-v3.json'),
 ('runtime, typed routing, immutable closure and trajectory',12,0,D+'review-runtime/advisory-v1.json'),
 ('fresh continuity semantic review',6,0,D+'review-continuity/advisory-packet-v2.json'),
 ('root mathematical adjudication and complete handoff',10,0,H+'mathematical-adjudication-v1.md'),
 ('publication integrity and authority checks',8,0,D+'review-publication/evidence-review-v1.json'),
 ('fresh blind sentinel mathematics',6,0,H+'blind-adjudication-v1.json')]

eff=[dict(lane=name,total=total,protected=protected,evidence=pin(p),estimate='Retrospective normalized substantive research/implementation estimate, not telemetry or independent samples. Administrative serialization and reading excluded; no duplicate or unchanged replay credit.')for name,total,protected,p in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
source=dict(literal_source_actions=46,additional_source_followups=58,inherited_supplemental_prefix=57,new_supplemental_sources=list(sourceids),source_consumer_pairs=332,mirrors_read_only=True,authority='All46 literal and57 supplemental prefixes and330 inherited consumer tuples preserved. Append DLMF23.6 with actual consumers83and89. Qualify the mislabeled2609.34751 source append-only. Reading, written proof, changed execution and native construction remain distinct.',phase_evidence=[pin(p)for p in lanes]+[pin(D+'review-runtime/advisory-v1.json')],orthogonal_surprise='Actual original C and64-coordinate ideal adapter; conic pencil and special84 portfolio; fixed-donor obstruction and norm-zero eligibility; Q8 dual UCT; machine initialization correction; AF conditional-square defect; octic exceptional excess.')
runtime=read(D+'review-runtime/review-v1.json');contracts=read(H+'candidate-service-contracts-v1.json')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory405PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=5,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/local-binding-review-v3.json'),local_binding_completion_reason='All89 scoped results are current inputs; no complete literal compound binding is discharged. Preserve exact128 completed prefix and2302 pending pairs. Original C, kernel/projector and restricted64 tensor ideals are completed inputs; named divisor, full compact, family and refined octic interfaces remain.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=fam,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer records, not independent experiments or permanent ontology.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Retain every old source and consumer, append DLMF23.6 with two actual consumers, and preserve the Plateau source correction. Reading-only followups receive no implementation credit. Every inherited question and discovery remains carried.',halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=220,new_services=5,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions frozen:',len(family_groups),'conservative families;',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected estimated effort')
