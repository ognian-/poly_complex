"""Serialize root's explicit Theory412 mathematical and publication decisions."""
import ast
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory412/'
H = D+'root/'

def read(p):
    return json.loads((R/p).read_text())

def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

def freeze(p,j):
    b = (json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    f=R/p
    assert not f.exists() or f.read_bytes()==b, 'Frozen '+p
    f.write_bytes(b)

records=read(H+'selected-records-input-v1.json')['records']
by={r['ordinal']:r for r in records}
capture=read(D+'publication-engineering/opening-capture-advisory-v1.json')
tree=ast.parse((R/'campaign-code/theory409/root/assemble_decisions_v2.py').read_text())
inherited={n.targets[0].id:ast.literal_eval(n.value) for n in tree.body
           if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)
           and n.targets[0].id in ['groups','family_groups']}
titles=[
    'Next Work2 wall, two-parameter chamber and variational homology metric',
    'Primitive inverse chains and actual polarized elliptic dual kernel',
    'Quaternion quotient-row cocycles and retained periodic orientation',
    'Signed fourth repair and finite higher-strand exactness',
    'All-length source adder, retained arithmetic and cubic force obstruction',
    'Regularized small-u normalization and the new k2 observer chart',
    'Actual Eplus periods and mixed integral image of index36',
    'Head-modular cut smoothing and exact state-action boundaries',
    'Infinite summable scale coupling and positive cable memory',
    'Retained history computation and original partition-law separators',
    'Node-to-cusp extension, Nygaard lattices and six-model AS3 exclusion',
    'Uniform donor-sieve limit, all-quotient Weil push and weak del Pezzo surface',
    'Integral unipotent local systems with torsion and zero-vector guard',
    'Principal functions for all22 relations on36 actual divisors',
    'Same nonzero W local extension jets and global obstruction debt',
    'Actual negative-class divided powers and regular-base Cech arrows',
    'Actual CM11 degree1323 and geometric A1 resolution',
    'Octic saturated overlaps and multiplicity-eight toric principalization',
    'Reviewed receiver routing, three checked services and exact adder cost',
    'All-order original-family conics and finite NS monodromy frontier',
]
groups=[(title,ns) for title,(_,ns) in zip(titles,inherited['groups'])]
assert len(groups)==20 and sorted(n for _,ns in groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id'] for ns in inherited['family_groups'] for n in ns}
assert len(families)==89
cadpath=D+'review-continuity/advisory-packet-v1.json'
cad=read(cadpath)
reviews=[D+'review-math-breadth/advisory-review-v1.json',D+'review-math-geometry/advisory-review-v1.json',
         D+'review-runtime/advisory-review-v1.json',D+'review-runtime/independent-runtime-reconstruction-v1.json',
         D+'review-publication/selected-records-review-v1.json',D+'review-publication/root-evidence-adoption-review-v1.json',
         D+'review-publication/local-binding-review-v1.json',D+'review-publication/selection-qualification-review-v1.json',
         H+'CM-textual-qualification-v1.json']
reviews.append(D+'review-runtime/advisory-review-v2.json')
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',
       D+'geometry/advisory-packet-v1.json',H+'marking/advisory-packet-v1.json',
       D+'runtime/advisory-packet-v3.json']
effspec=[
    ('Integral/group/recorder source constructions',95,35,D+'integral-history/effort-v1.json'),
    ('Analytic source constructions',108,45,D+'analytic/effort-v1.json'),
    ('Geometric source constructions',109,51,D+'geometry/effort-ledger-v1.json'),
    ('Root conic functions, torsion and family constructions',76,36,H+'marking/effort-v1.json'),
    ('Fresh breadth mathematical reconstruction',36,0,D+'review-math-breadth/advisory-review-v1.json'),
    ('Fresh geometry mathematical reconstruction',36,0,D+'review-math-geometry/advisory-review-v1.json'),
    ('Runtime and trajectory implementation',28,0,D+'runtime/effort-v1.json'),
    ('Receiver-local continuity adjudication',8,0,cadpath),
    ('Fresh runtime reconstruction',18,0,D+'review-runtime/independent-runtime-reconstruction-v1.json'),
    ('Fresh publication receiver review',6,0,D+'review-publication/selected-records-review-v1.json'),
    ('Root mathematical adjudication and integration',16,0,H+'mathematical-adjudication-v2.md'),
    ('Fresh blind benchmark mathematics',6,0,H+'blind-adjudication-v1.json'),
]
eff=[dict(lane=name,total=total,protected=protected,evidence=pin(path),
          estimate='Root retrospective normalized substantive research and implementation estimate, not elapsed-time telemetry or independent samples. Administrative serialization, pinning, unchanged replay and duplicate propagation are excluded.')
     for name,total,protected,path in effspec]
assert sum(e['protected'] for e in eff)*4>=sum(e['total'] for e in eff)
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh blind packet preceded source conditioning; current receiver-local constructions and bounded obstructions retain all broad gates.',
          blind_before_literature=True,clients=[c['client_id'] for c in conditioned['clients']],
          client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after']) for c in conditioned['clients']},
          conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'runtime/advisory-packet-v3.json')],
          hard_gates=15,hard_gates_closed=0,native_admissions=0)
scope=read(H+'execution-scope-v1.json')
prior=read(scope['complete_current_inputs']['source_followups']['path'])
sources=read(cad['source_followups']['path'])
added=sources['additional_source_followups'][len(prior['additional_source_followups']):]
sourceids={r['id']:r['consumer_test_ordinals'][0] for r in added}
source_pairs=len(read(cad['source_consumer_probes']['path'])['rows'])
source=dict(literal_source_actions=46,additional_source_followups=len(sources['additional_source_followups']),
            inherited_supplemental_prefix=len(prior['additional_source_followups']),new_supplemental_sources=list(sourceids),
            source_consumer_pairs=source_pairs,mirrors_read_only=True,
            authority='Retain all literal and supplemental source identities and every inherited consumer pair. Append only exact new source identities; paper aliases and source-free mechanism families do not inflate the census. Root-selected receiver mathematics is the admission boundary.',
            phase_evidence=[pin(p) for p in lanes],
            orthogonal_surprise='An order12 family character turns bounded conic jets into all-order original-a continuation. Literal divisor pullbacks identify the nine-point dual kernel and the distinct order81 graph. The full AS3 deck centralizer rules out all six fixed packages. The history-frontier adder has exact linear recorder cost. None of these closes its broader geometric, crystalline or physical receiver.')
contracts=read(H+'candidate-service-contracts-v1.json')
newservices=len(contracts['services'])
assert newservices==3
authority='Root-adjudicated separately callable checked instance on its declared receiver and finite bounds; not native composition or whole-parent completion.'
j=dict(schema='Theory412PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
       predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),
       record_count=89,new_checked_services=newservices,successor_test_count=89,first_work_number=capture['first_work_number'],
       new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,
       local_binding_independent_review=pin(D+'review-publication/local-binding-review-v1.json'),
       local_binding_completion_reason='Actual Eplus marking, geometric dual kernels, mixed congruences, all22 functions on36divisors, all-order local original-a conics, CM11 degree1323, refined chain inverse and bounded services become completed local inputs. No full original compound predicate closes:2299 pending bindings,131 completed inputs,562 facets,63 parents and5353 contexts persist with precise current residuals.',
       mathematical_adjudication=pin(H+'mathematical-adjudication-v2.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),
       reviews=[pin(p) for p in reviews],lane_advisories=[pin(p) for p in lanes],families=families,family_count=len(inherited['family_groups']),
       family_qualification='Conservative inherited shared-producer accounting of mixed consumer records; not independent experiments or a frozen ontology. Current trajectory families are separately reconstructed and reviewed.',
       work_groups=[dict(number=capture['first_work_number']+i,title=title,record_ids=[by[n]['id'] for n in ns]) for i,(title,ns) in enumerate(groups)],
       coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k] for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}] for r in records],
       effort_rows=eff,source_context=source,source_growth_records=sourceids,
       source_growth_reason='Append actual source mechanisms and mandatory consumers; preserve aliases as addenda and mechanism-only followups without fictitious new paper identities.',
       halo=halo,runtime_review=pin(D+'review-runtime/review-v2.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),
       publication_evidence_adoption=pin(H+'publication-evidence-adoption-v2.json'),
       checked_service_authorities={s['id']:authority for s in contracts['services']},
       checked_service_publication_metadata=dict(inherited_services=capture['previous_checked_service_count'],new_services=newservices,previous_registry=capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),
       optional_search_admission=None,historical_qualification_admission=pin(H+'historical-qualification-admission-v1.json'),
       peer_proof_pin_qualification=pin(D+'integral-history/peer-pin-reconciliation-v1.json'))
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions:',len(records),'records,',newservices,'services,',sum(e['protected'] for e in eff),'/',sum(e['total'] for e in eff),'protected units')
