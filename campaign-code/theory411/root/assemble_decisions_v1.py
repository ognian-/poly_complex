"""Serialize root's explicit Theory411 mathematical and publication decisions."""
import ast
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory411/'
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
    'Next transverse Work2 chamber and exact resistance dimension',
    'Minimal cap release and actual integral elliptic marking',
    'Quaternion order-eight cocycle and filtered Bockstein products',
    'Signed higher-cell repair and remaining integral relations',
    'Bounded arbitrary-partition recorder and physical-clock obstructions',
    'All-shape selected normalization and adaptive observer charts',
    'Actual elliptic Betti labels and local period transport',
    'State-corrected smooth UCP maps and modular obstruction',
    'Coupled scale entropy and changed AF boundary receiver',
    'Retained cup constructor and conditional finite computation',
    'Non-two-torsion theta gluing and guarded Tate-twisted comparison',
    'CM donor sieve, balanced enlargement and actual cubic surface',
    'Moment holonomy and categorical response guards',
    'Explicit principal functions for the saturated conic relation lattice',
    'Same nonzero W second chart and Atiyah transition',
    'Intrinsic Nygaard products and ordinary versus derived Witt forms',
    'CM11 Hermitian degree candidates and geometric Kummer centers',
    'Octic normal-cone transition and global marked-column debt',
    'Complete current receiver routing and four checked services',
    'Actual joint conic family and original-parameter transport frontier',
]
groups=[(title,ns) for title,(_,ns) in zip(titles,inherited['groups'])]
assert len(groups)==20 and sorted(n for _,ns in groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id'] for ns in inherited['family_groups'] for n in ns}
assert len(families)==89
cadpath=D+'review-continuity/advisory-packet-v1.json'
cad=read(cadpath)
reviews=[D+'review-math-breadth/advisory-review-v1.json',D+'review-math-geometry/advisory-review-v1.json',
         D+'review-runtime/advisory-review-v1.json',D+'review-runtime/independent-runtime-reconstruction-v1.json',
         D+'review-publication/selected-records-review-v1.json',D+'review-publication/root-evidence-adoption-review-v1.json']
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',
       D+'geometry/advisory-packet-v2.json',H+'marking/advisory-packet-v1.json',
       H+'marking/odd-character-advisory-v1.json',D+'runtime/advisory-packet-v3.json']
effspec=[
    ('Integral/group/recorder source constructions',90,47,D+'integral-history/effort-ledger-v1.json'),
    ('Analytic source constructions',90,40,D+'analytic/effort-v1.json'),
    ('Geometric source constructions',90,42,D+'geometry/effort-ledger-v1.json'),
    ('Root conic functions, torsion and family constructions',66,30,H+'marking/effort-v1.json'),
    ('Root odd-character exact gluing probe',2,0,H+'marking/odd-character-advisory-v1.json'),
    ('Fresh breadth mathematical reconstruction',24,0,D+'review-math-breadth/advisory-review-v1.json'),
    ('Fresh geometry mathematical reconstruction',22,0,D+'review-math-geometry/advisory-review-v1.json'),
    ('Runtime and trajectory implementation',24,0,D+'runtime/effort-v1.json'),
    ('Receiver-local continuity adjudication',8,0,cadpath),
    ('Fresh runtime/publication reconstruction',12,0,D+'review-runtime/independent-runtime-reconstruction-v1.json'),
    ('Root mathematical adjudication and integration',16,0,H+'mathematical-adjudication-v1.md'),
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
            orthogonal_surprise='The conic Betti cokernel identifies with an actual genus-two isotropic torsion plane; odd-character gluing exposes a distinct order81 quotient. A historical audit restores175 completed addresses and two omitted runtime followups. A trivial boundary centralizer obstructs applying the cited AF source on the original Cantor carrier.')
contracts=read(H+'candidate-service-contracts-v1.json')
newservices=len(contracts['services'])
assert newservices==4
authority='Root-adjudicated separately callable checked instance on its declared receiver and finite bounds; not native composition or whole-parent completion.'
j=dict(schema='Theory411PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
       predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),
       record_count=89,new_checked_services=newservices,successor_test_count=89,first_work_number=capture['first_work_number'],
       new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,
       local_binding_independent_review=pin(D+'review-publication/selected-records-review-v1.json'),
       local_binding_completion_reason='Exact integral elliptic markings, marked finite torsion comparison, explicit subcatalog functions, a declared joint conic family and bounded computational services become completed local inputs. No full original compound predicate closes:2299 pending bindings,131 completed inputs,562 facets,63 parents and5353 contexts persist with precise current residuals.',
       mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),
       reviews=[pin(p) for p in reviews],lane_advisories=[pin(p) for p in lanes],families=families,family_count=len(inherited['family_groups']),
       family_qualification='Conservative inherited shared-producer accounting of mixed consumer records; not independent experiments or a frozen ontology. Current trajectory families are separately reconstructed and reviewed.',
       work_groups=[dict(number=capture['first_work_number']+i,title=title,record_ids=[by[n]['id'] for n in ns]) for i,(title,ns) in enumerate(groups)],
       coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k] for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}] for r in records],
       effort_rows=eff,source_context=source,source_growth_records=sourceids,
       source_growth_reason='Append actual source mechanisms and mandatory consumers; preserve aliases as addenda and mechanism-only followups without fictitious new paper identities.',
       halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),
       publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),
       checked_service_authorities={s['id']:authority for s in contracts['services']},
       checked_service_publication_metadata=dict(inherited_services=capture['previous_checked_service_count'],new_services=newservices,previous_registry=capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),
       optional_search_admission=None,historical_qualification_admission=pin(H+'historical-qualification-admission-v1.json'),
       peer_proof_pin_qualification=pin(cad['peer_proof_pin_qualification']['path']))
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions:',len(records),'records,',newservices,'services,',sum(e['protected'] for e in eff),'/',sum(e['total'] for e in eff),'protected units')
