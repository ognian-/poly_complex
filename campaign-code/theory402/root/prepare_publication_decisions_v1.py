"""Root's explicit Theory402 publication choices, with no inferred admissions."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory402';H=D/'root'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
    text=json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n'
    if p.exists():assert p.read_text()==text
    else:p.write_text(text)

selection=read('campaign-code/theory402/root/selected-records-input-v2.json')
assert selection['root_adjudicated']is True
rows=selection['records'];byord={r['ordinal']:r for r in rows}
manifest=read('campaign-code/theory399-402/engineering/captures-v4/theory402/capture-manifest-v1.json')
capref=manifest['outputs']['campaign-code/theory402/prep/predecessor-capture-v1.json']['preview'];cap=read(capref['path'])
assert cap['first_work_number']==42219 and cap['previous_checked_service_count']==212
old=read('campaign-code/theory401/root/publication-decisions-v1.json')
oldsel=read('campaign-code/theory401/root/selected-records-input-v4.json')
oldord={r['id']:r['ordinal']for r in oldsel['records']}
titles=[
 'Exact original Work2 secondary branch and marked metric through the next wall',
 'Geometric completed-to-open comparison, Laurent spheres and chosen cup operations',
 'Original arithmetic coherence, coefficient transgression and building monodromy',
 'Degree-thirteen signed integral relations and saturated kernels',
 'Initialized history tubes, exact event machine and original instruction obligations',
 'Full metric transport, integral splitting obstruction and positive retained dynamics',
 'Gamma-power perpetuity strips, certified tapes and corrected diffuse event',
 'Actual quotient derivatives and coupled local nonstationarity',
 'Complete Gamma entropy, scalar reset, weighted production and RN obstruction',
 'Heisenberg central spin term, prescribed force and conditional variance',
 'Flat conductor collision, derived nearby sign and supersingular torsion',
 'CM15 and CM19 donor tests with complete cubic plane exclusion',
 'Actual Hamiltonian suspension and Maslov-four correspondence',
 'Ordered K3 integral descent and full extension-cone obstruction',
 'Specialized singular Witt inverse and bounded torsion lifts',
 'Polarized Cech gauge, actual AS kernels, CM11 norm and signed state channel',
]
groups=[dict(number=42219+i,title=titles[i],record_ids=[byord[oldord[rid]]['id']for rid in g['record_ids']])for i,g in enumerate(old['work_groups'])]
assert len(groups)==16 and sum(len(g['record_ids'])for g in groups)==75
# Preserve old common-family ancestry, then join actual newly shared producers.
parent={n:n for n in byord}
def find(n):
    while parent[n]!=n:n=parent[n]
    return n
def join(ns):
    root=min(find(n)for n in ns)
    for n in ns:parent[find(n)]=root
inherited={}
for rid,f in old['families'].items():inherited.setdefault(f,[]).append(oldord[rid])
for ns in inherited.values():join(ns)
shared=[[10,28,58,62,66,67,70],[10,34,35,64,71,74],[3,16,37,38,46,60],[4,25,73],[1,54,55,56,61,72,75]]
for ns in shared:join(ns)
families={r['id']:byord[find(r['ordinal'])]['id']for r in rows}
familydata=dict(schema='Theory402RootConservativeReferenceFamilies-v1',root_adjudicated=True,automatic_promotions=0,predecessor=pin('campaign-code/theory401/root/publication-decisions-v1.json'),explicit_shared_producer_groups=shared,record_families=families,reference_families=len(set(families.values())),independent_training_samples=0,reason='Preserve inherited whole-lineage ancestry and conservatively join the actual shared state, scalar, geometric and arithmetic producers. This quotient is a reference family partition, not the number of independent experiments or executed trajectory families.')
write(H/'reference-families-v1.json',familydata)
lanes=[
 'analytic/advisory-packet-v1.json','integral-history/advisory-packet-v1.json',
 'geometry/advisory-packet-v1.json','root/cantor-advisory-packet-v1.json',
 'review-runtime/advisory-v1.json','review-continuity/advisory-packet-v1.json',
]
reviews=[
 'review-analytic-root/advisory-packet-v1.json','review-integral/review-packet-v1.json',
 'review-geometry/review-packet-v1.json','review-runtime/independent-review-v1.json',
 'review-continuity/advisory-packet-v1.json','review-continuity/exact-plane-binding-review-v2.json',
 'review-publication/engineering-advisory-v1.json',
]
phase=[pin(D/p)for p in lanes]
eff=[]
estimate='Retrospective normalized substantive research/review/implementation units, not elapsed telemetry or independent samples. Reading, packaging, unchanged replay and duplicate consumers receive zero protected credit.'
for name,total,protected,path in [
 ('analytic primary',93,57,'analytic/effort-v1.json'),
 ('integral-history primary',100,45,'integral-history/effort-ledger-v1.json'),
 ('geometry primary',80,43,'geometry/effort-ledger-v1.json'),
 ('root primary',92,37,'root/cantor-effort-v1.json'),
 ('independent analytic/root reconstruction and endpoint correction',34,0,'review-analytic-root/effort-v1.json'),
 ('independent integral reconstruction and new complement obstruction',32,0,'review-integral/review-packet-v1.json'),
 ('independent geometry reconstruction and conductor surprise',28,0,'review-geometry/review-packet-v1.json'),
 ('runtime search and trajectory implementation review',24,0,'review-runtime/effort-v1.json'),
 ('root cross-producer mathematical adjudication',36,0,'root/mathematical-adjudication-v2.md'),
 ('complete literal continuity adjudication',24,0,'review-continuity/advisory-packet-v1.json'),
 ('publication integrity implementation and hostile checks',20,0,'review-publication/engineering-advisory-v1.json'),
 ('blind standing-client sentinel reasoning',6,0,'root/blind-adjudication-v1.json'),
 ]:
    eff.append(dict(lane=name,total=total,protected=protected,evidence=pin(D/path),estimate=estimate))
eff.append(dict(lane='final current-guard and four-campaign scientific audit',total=12,protected=0,evidence=pin('campaign-code/theory399-402/synthesis-review/current-guard-proposal-v1.json'),estimate=estimate))
source=dict(literal_source_actions=46,additional_source_followups=40,inherited_supplemental_prefix=38,new_supplemental_sources=['2609.14957v1-conditional-fibre-law','dembele-honda-tate-2023-dieudonne-kernel'],source_consumer_pairs=255,phase_evidence=phase,
 orthogonal_surprise='Exact original-open order3 complement obstruction; actual Laurent pi3 producer; conductor nearby sign; bounded faithful density with infinite weighted production; source-machine endpoint repair.',
 authority='Pinned exact sources and receiver-local implementations; no source-proximity promotion. Root source growth preserves every46literal and38supplemental input and adds two guarded source obligations.',mirrors_read_only=True)
halo=dict(clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],hard_gates=old['halo']['hard_gates'],hard_gates_closed=0,blind_before_literature=True,conditioned=[pin(D/p)for p in ['geometry/advisory-packet-v1.json','analytic/advisory-packet-v1.json','integral-history/advisory-packet-v1.json','review-geometry/review-packet-v1.json','review-integral/review-packet-v1.json']],authority='Fresh blind sentinels preceded conditioned literature and changed receiver work. Local completions close no standing benchmark hard gate.',client_receipts={
 'classical-hodge':'Primitive integral K3 anti-divisors, ordered algebraic sections and CM11 integral4D=0/Z5 equality advance actual cycle inputs. Complete no-plane result settles a literal local facet. Same-surface nondivisorial CM15, a compatible CM19 donor, Pham/invariant/glue and original target maps remain.',
 'categorical-kahler':'Actual Hamiltonian suspension and Maslov4, full changed-cone Ext2 obstruction, flat conductor collision with derived/nearby sign. Original Floer/response, correctedHKR and global compactified-Jacobian/theta maps remain.',
 'discrete-lie':'Original full arithmetic factor/triple coherence with nonconstant basepoint tracks, actual C5 order5 coefficient class, explicit C3 split and Q8 nonsplit restriction; building coefficient monodromy survives object truncation. Coefficient-one periodic-to-bar-to-cellular/Smith lift and original infinite state/core remain.',
 'condensed-perfectoid':'Specialized singular polynomial inverse, actual boundedW2annihilators, chosen Cech/cup gauge and negative cotangent transition. Original inverse-Frobenius coefficient sequence, both completed comparison kernel/cokernel and solid geometric map remain.',},native_admissions=0)
coords=[[f'test{r["ordinal"]}-{r["id"]}',r['id'],dict(actual_receiver=r['actual_receiver'],statement=r['statement'],remaining_operand=r['remaining_operand'],next_exact_test=r['next_exact_test'],guards=r['guards'],authority=r['authority_class'],native_composable=False,full_parent_closed=False,automatic_promotions=0)]for r in rows]
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
x=dict(schema='Theory402PublicationDecisions-v1',root_adjudicated=True,automatic_promotions=0,
 predecessor_capture=capref,record_count=75,first_work_number=42219,work_groups=groups,coordinates=coords,
 families=families,family_count=len(set(families.values())),family_qualification=familydata['reason'],
 mathematical_adjudication=pin(H/'mathematical-adjudication-v2.md'),continuity_authority=pin(H/'continuity-authority-v1.md'),
 reviews=[pin(D/p)for p in reviews]+[pin('campaign-code/theory399-402/synthesis-review/current-guard-proposal-v1.json')],lane_advisories=phase,
 runtime_review=pin(D/'review-runtime/review-v1.json'),candidate_service_contracts=pin(H/'candidate-service-contracts-v2.json'),publication_evidence_adoption=pin(H/'publication-evidence-adoption-v1.json'),
 new_checked_services=1,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=3,new_whole_binding_closures=3,
 binding_completion_admission=pin(H/'binding-completion-admission-v1.json'),successor_test_count=75,effort_rows=eff,source_context=source,halo=halo,
 local_binding_completion_reason='Exact full plane-system elimination completes three literal facetbindings, preserving all5307contexts and all63broadparents. Opening2259/550/125 becomes2256pending/549facets/128completed;5125pendingcontexts and182completedcontexts. Other current completed clauses are retained inputs to larger original predicates.',
 optional_search_admission=None,
 checked_service_authorities={'t402-work2-retained-conditional-law':authority},
 checked_service_publication_metadata=dict(inherited_services=212,new_services=1,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),
 source_growth_records={'2609.14957v1-conditional-fibre-law':56,'dembele-honda-tate-2023-dieudonne-kernel':42},
 source_growth_reason='Preserve the exact46literal and38supplemental prefix. Add two exact sources with receiver-local implementations, complete explicit consumers, falsifiers and reopening conditions. Source association, written proof, checked instance and native construction remain distinct.')
write(H/'publication-decisions-v1.json',x)
print(json.dumps(dict(decisions=pin(H/'publication-decisions-v1.json'),reference_families=x['family_count'],effort_total=sum(e['total']for e in eff),protected=sum(e['protected']for e in eff))))
