#!/usr/bin/env python3
"""Serialize explicit root publication policy and mathematical grouping."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory404/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v2.json')['records'];by={r['ordinal']:r for r in rs}
cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
groups=[
 ('Original Work2 H3 phase, integral filling and exact cable metric',[1,37,54,55]),
 ('Actual spheres, dual Work2 cup complex and elliptic de Rham comparison',[2,3,7,16,38,46,60,83]),
 ('Original Q8 higher module, Tate norm and new building chamber',[4,25,67,73]),
 ('Signed integral degree15 first map and residue metric',[5,39]),
 ('Retained source-machine arithmetic and initialized force/clock',[6,36,40,44,49,53,63,65]),
 ('Whole Gamma law, exact error budgets and CIR clocks',[8,11,13,14,30,41]),
 ('Geometric period equations, Fisher metrics and retained Haar',[52,84,85]),
 ('Actual NPT continuation and spectral state comparisons',[9,10,28,45,58,59,62,64,66,70]),
 ('Original entropy domains and noncommutative AF hierarchy',[12,34,35,71,74]),
 ('Shared arithmetic and original DPP chain obstruction',[56,61,72,75]),
 ('Actual A5 torsion, conductor theta and coefficient transitions',[15,21,22,31,42,51]),
 ('CM15 same-surface donors, bounded CM19 tests and cubic producer span',[17,18,19,68]),
 ('Moment Floer cohomology and original physical responses',[20]),
 ('Eight conics and full40 signed geometric equation constructor',[23,29,76,78,88]),
 ('Seven-dimensional same-object kernel family and retained obstruction maps',[24,32,33,80,81,86]),
 ('Ordinary W3 transitions and positive Tor direct-colimit vanishing',[26,27,48]),
 ('Hermitian Hom pairings and integral CM11 obstruction',[43,47,50,57,69]),
 ('Degree64 octic resolution, corrected isogeny jets and signed composition',[77,79]),
 ('Relative Chow rank84 fibre and historical inverse search',[82,87]),
 ('Original Pham period transport and conic genus-one pencil',[89])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,90))
# Conservative shared-producer quotient; mixed consumer records are not independent
# mathematical samples. This is bookkeeping, not a universal equivalence relation.
family_groups=[[1,37,54,55],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,14,30,40,44,49,63,65],[9,45],[10,59],[11],[12],[13,41],[15,22,31,51],[17,68],[18],[19],[20],[21],[23,29,76,78,87,88],[24,32,33,80,81,86],[25,67],[26,27],[28,58,62,66],[34,35],[39],[42],[43,47,69],[48],[50,57],[52,84],[53],[56,72,75],[61],[64],[70],[71,74],[77],[79],[82],[83],[85],[89]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
fam={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-integral/advisory-packet-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-analytic/advisory-packet-v1.json',D+'review-runtime/advisory-v1.json',D+'review-publication/evidence-review-v1.json',D+'review-publication/current-selection-review-v1.json']
lanes=[D+x+'/advisory-packet-v1.json'for x in ['analytic','geometry','integral-history']]+[H+'marking/proposed-records-v1.json']
conditioned=read(D+'review-geometry/conditioned-halo-v1.json')
halo=dict(authority='Fresh frozen blind precedes conditioned exact source/research and skeptical review. Scoped results do not discharge compound benchmark gates.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after'],sort_keys=True)for c in conditioned['clients']},conditioned=[pin(D+'review-geometry/conditioned-halo-v1.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
sourceids={'pichon-pharabod-2401.05131v2':89,'ozeki-2209.01811v2':15,'ferrand-2003':21,'stacks-0ECH':21,'huybrechts-k3-nef-pencil-proposition3.10':89,'conductor-extension-2609.12854-version-unresolved':17,'vertical-line-bundle-sign-2609.38442v1':23}
effspec=[
 ('analytic changed source constructions',64,35,D+'analytic/effort-v1.json'),
 ('integral/group/machine changed source constructions',55,20,D+'integral-history/effort-ledger-v1.json'),
 ('geometry research with changed source implementations',100,44,D+'geometry/effort-ledger-v1.json'),
 ('root original Pham normalization and certified continuation',52,24,H+'marking/derivations-v1.md'),
 ('fresh integral skeptical reconstruction',24,0,D+'review-integral/advisory-packet-v1.json'),
 ('fresh geometric skeptical reconstruction and corrections',32,0,D+'review-geometry/advisory-packet-v1.json'),
 ('fresh analytic and original-marking skeptical reconstruction',26,0,D+'review-analytic/advisory-packet-v1.json'),
 ('runtime, native and trajectory implementation',25,0,D+'review-runtime/advisory-v1.json'),
 ('fresh continuity semantic review',6,0,D+'review-continuity/advisory-packet-v1.json'),
 ('root mathematical adjudication and complete frontier handoff',20,0,H+'mathematical-adjudication-v1.md'),
 ('publication integrity and boundary validation',18,0,D+'review-publication/evidence-review-v1.json'),
 ('fresh blind sentinel mathematics',6,0,H+'blind-adjudication-v1.json')]

eff=[dict(lane=name,total=total,protected=protected,evidence=pin(p),estimate='Retrospective normalized substantive research/implementation estimate, not telemetry or independent samples. Administrative serialization and reading excluded; no duplicate or unchanged replay credit.')for name,total,protected,p in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
source=dict(literal_source_actions=46,additional_source_followups=57,inherited_supplemental_prefix=50,new_supplemental_sources=list(sourceids),source_consumer_pairs=330,mirrors_read_only=True,authority='All46 literal and50 supplemental prefixes and290 inherited consumer tuples preserved; seven guarded source records and40 current consumers appended. Written, reading-only, changed execution and native construction have distinct authority.',phase_evidence=[pin(p)for p in lanes]+[pin(D+'review-runtime/advisory-v1.json')],orthogonal_surprise='Conic genus-one pencil and smooth84-domain; original Pham certified transport; dual Work2 cups and genuine GKSL obstruction; higher Q8 two-primary Tate module; Frobenius kills positive direct-limit Tor; source multiplicity counterexample and snapshot mutation-history boundary.')
runtime=read(D+'review-runtime/review-v1.json');contracts=read(H+'candidate-service-contracts-v1.json')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory404PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=4,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/local-binding-review-v1.json'),local_binding_completion_reason='All89 scoped results are current inputs, but no complete literal compound binding is discharged. Preserve exact128 completed prefix and2302 pending pairs; completed conic equations and octic resolution are successor inputs, while original marking and full class composition remain.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=fam,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer records, not independent experiments or permanent ontology.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Retain every old source/consumer and append seven guarded sources with actual typed consumers. Reading-only followups receive no implementation credit. Both after403 questions and every earlier discovery remain carried.',halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=216,new_services=4,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions frozen:',len(family_groups),'conservative families;',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected estimated effort')
