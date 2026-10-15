"""Serialize root's explicit Theory416 publication decisions, without publishing."""
from pathlib import Path
from hashlib import sha256
import argparse, json

R=Path(__file__).resolve().parents[3]
D='campaign-code/theory416/'
H=D+'root/'
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,j):
    b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    f=R/p
    assert not f.exists() or f.read_bytes()==b, 'Immutable output differs: '+p
    if not f.exists(): f.write_bytes(b)

def build(family_path):
    rows=read(H+'selected-records-input-v2.json')['records']
    ids={r['ordinal']:r['id'] for r in rows}
    outline=read(H+'publication-outline-v1.json')
    advice=read(D+'runtime/publication-adoption-advice-v1.json')
    d=advice['proposed_publication_decision_fields']
    d.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,
        candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),
        publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'))
    d['checked_service_publication_metadata'].update(
        root_adjudicated=True,root_admission_pending=False,
        current_admission_status='ADMITTED-CHECKED-INSTANCES')
    family=read(family_path)
    d['families']=family['families']
    assert set(d['families'])==set(ids.values())
    d['family_count']=len(set(d['families'].values()))
    d['family_quotient_evidence']=pin(family_path)
    d['family_qualification']='Conservative transitive dependency components of namespaced candidate families and explicitly shared current producers. Compound consumers merge constructions. These are not independent experiments, mechanism counts, training examples or a frozen ontology. Trajectory families and training ESS have separate meanings.'
    d['publication_outline']=pin(H+'publication-outline-v1.json')
    d['work_groups']=[dict(number=g['number'],title=('Six guarded services and native resumed construction' if g['number']==42512 else g['title']),record_ids=[ids[n]for n in g['test_ordinals']])for g in outline['work_groups']]
    d['coordinates']=[[name,ids[n],values]for name,n,values in outline['coordinate_proposals']]
    for name,rid,value in d['coordinates']:
        if name=='witt-nine':
            value.update(finite_FVR_lengths=[1,2,3,4],source_components_per_length=9,target_envelope_components_per_length=27,
                selected_cokernel_invariants={'3':27},cokernel_F_invertible=True,cokernel_V_zero=True,
                cokernel_R_rank=9,cokernel_R2_rank=3,cokernel_R3_rank=1,absolute_dt_included=False,
                polynomial_multiplication_closed=False)
    d.update(first_work_number=42494,record_count=89,successor_test_count=89,
        mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),
        additional_mathematical_admissions=[pin(H+'witt-execution-admission-v1.json')],
        continuity_authority=pin(H+'continuity-authority-v1.md'),
        new_whole_binding_closures=0,new_exact_local_discharges=0,binding_completion_admission=None,
        local_binding_independent_review=pin(D+'review-publication/local-binding-review-v1.json'),
        local_binding_completion_reason='All89 scoped constructions and current qualifications become completed operands. None proves an entire remaining original compound predicate. Preserve155 completed inputs,2275 pending bindings,558 facets,63 parents and all5353 contexts. The full source-execution discussion requires its literal geometric retrieval/reconstruction/source comparison guards, beyond service availability.',
        optional_search_admission=None)
    d['lane_advisories']=[pin(D+p)for p in ['integral/advisory-v1.json','geometry/advisory-packet-v1.json','analytic/advisory-packet-v1.json','root/marking/advisory-packet-v1.json','runtime/advisory-packet-v3.json','witt-execution/advisory-v1.json']]
    d['reviews']=[pin(D+p)for p in ['review-integral/adjudication-v1.json','review-geometry/review-packet-v1.json','review-analytic/advisory-packet-v1.json','review-marking/advisory-packet-v2.json','review-runtime/advisory-review-v2.json','review-integral/witt-execution/adjudication-v1.json','review-continuity/advisory-packet-v2.json','review-continuity/independent-full-validation-v2.json','review-publication/local-binding-review-v1.json']]
    eff=[]
    def effort(lane,total,protected,path,basis):
        eff.append(dict(lane=lane,total=total,protected=protected,evidence=pin(D+path),estimate=basis,
            exclusion_statement='Reading alone, administration, unchanged replay and duplicate producer/consumer propagation earn no protected execution credit. Estimates are not measured time or independent sample counts.'))
    effort('Integral constructions',156,43,'review-integral/adjudication-v1.json','Root adopts strict reviewer attribution: AS318, graph/inverse20 and Bogomolov5. Exclude old written Witt14, source-guard Heisenberg3 and internally derived signed9 from primary69.')
    effort('Geometry constructions',134,26,'geometry/effort-ledger-v1.json','Root accepts mixed graph16 and node/cusp10. Exclude mixed same-W8 because the cited codimension-one theorem does not apply to this receiver.')
    effort('Analytic source constructions',146,66,'analytic/effort-v1.json','Primary retrospective estimate with actual new receiver/source implementations and exact controls.')
    effort('Root geometric marking and principal constructors',171,54,'root/marking/effort-v1.json','Source Kummer30, pencil18 and generic-pencil6; initial internal ansatz, cofactors, Q8 and continuation utility receive zero source credit.')
    effort('Runtime and native composition',64,18,'runtime/effort-v3.json','New OAI376 invariant application only; no duplicate analytic recorder, geometric principal or Witt implementation credit.')
    effort('Finite Witt operator construction',26,22,'witt-execution/advisory-v1.json','Fresh source-driven F/V/R quotient construction and strict executable. Old14 written units are not reclassified.')
    effort('Independent geometry review',24,0,'review-geometry/review-packet-v1.json','Reviewer retrospective estimate.')
    effort('Independent marking review',18,0,'review-marking/advisory-packet-v2.json','Cumulative reviewer v1/v2 estimate; no duplicate earlier review.')
    effort('Independent runtime review',37,0,'review-runtime/effort-v3.json','24 original plus9 followup plus4 public harness implementation; no protected source credit.')
    effort('Independent finite Witt review',6,0,'review-integral/witt-execution/adjudication-v1.json','Fresh independently constructed operator, quotient and hostile checks.')
    effort('Literal continuity review',16,0,'review-continuity/effort-v1.json','Substantive predicate, guard and source-identity review; excludes packaging and counting.')
    eff += read(H+'additional-effort-v1.json')['rows']
    effort('Root final Witt and execution authority adjudication',2,0,'root/witt-execution-admission-v1.json','Root incremental review beyond the earlier mathematical adjudication; publication serialization excluded.')
    assert sum(e['protected']for e in eff)*4 >= sum(e['total']for e in eff)
    d['effort_rows']=eff
    halo=read(H+'conditioned-halo-v1.json')
    d['halo']=dict(clients=list(halo['clients']),hard_gates=halo['hard_gates'],hard_gates_closed=0,
        blind_before_literature=True,conditioned_evidence=pin(H+'conditioned-halo-v1.json'),
        client_receipts={k:v['result']+' Remaining: '+v['remaining']+' Guards: '+v['guards']for k,v in halo['clients'].items()},
        authority='Fresh four-client blind pass preceded source conditioning. Receiver-local results retain all15 broad gates. Native and callable admissions do not close benchmark gates.')
    sources=read(D+'review-continuity/source-followups-v2.json')['additional_source_followups'][105:]
    growth={'2609.22952v1-positive-Gamma-Tonelli':13,'2609.21287v1':17,'2609.17139v1':32,
        '2609.23941v1':17,'2609.21189v1':32,'2609.30236v1':42,'2609.23871v1':2}
    assert set(growth)=={s['id']for s in sources}
    assert all(growth[s['id']]in s['consumer_test_ordinals']for s in sources)
    d['source_growth_records']=growth
    d['source_growth_reason']='Append seven explicitly reviewed followup identities and actual receiver applications; retain all canonical aliases, pinned source versions and original mechanisms. Registration does not assert a new paper body or implementation credit.'
    d['source_context']=dict(literal_source_actions=46,additional_source_followups=112,inherited_supplemental_prefix=105,
        new_supplemental_sources=list(growth),mirrors_read_only=True,
        identity_qualification=pin(D+'review-continuity/source-identity-applications-v1.json'),
        phase_evidence=d['lane_advisories'],
        authority='151 inherited sources/847 consumers survive in158 identities/950 consumers. All source hypotheses are locally checked; written, finite executable and native authorities remain distinct. No duplicate body or execution credit.',
        orthogonal_surprise='Principal cofactors yield actual genus-one pencils and a new effective degree-two residual. Full NS18 transport supplies an original-Q8 geometric coefficient module. Quantum conditioning has complete threshold1 rather than classical1/2, while the original cable action is nonclosable. Finite Witt cokernel F is invertible although V is zero; R composites retain ranks9,3,1. These are distinct guarded interfaces, not automatic cross-line identifications.')
    put(H+'publication-decisions-v2.json',d)
    return dict(output=pin(H+'publication-decisions-v2.json'),records=89,families=d['family_count'],services=6,
        effort_total=sum(e['total']for e in eff),protected=sum(e['protected']for e in eff))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--families',required=True);a=p.parse_args()
    print(json.dumps(build(a.families),indent=2))
