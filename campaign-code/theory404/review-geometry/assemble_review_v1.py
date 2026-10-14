"""Freeze advisory review, corrected service contract and conditioned halo."""
from pathlib import Path
import hashlib, json

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
GEO=P.parent/'geometry'
def pin(path):
    raw=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
def save(name,obj):
    (P/name).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def verify(row):
    path=Path(row['path'])
    if not path.is_absolute():path=ROOT/path
    actual=pin(path)
    assert actual['sha256']==row['sha256'] and actual['bytes']==row['bytes'],row['path']
    return actual

seal=json.loads((GEO/'seal-v1.json').read_text())
sealed=[verify(row) for row in seal['files']]
manifest=json.loads((GEO/'evidence-manifest-v1.json').read_text())
evidence=[verify(row) for row in manifest['files']]
tests=json.loads((GEO/'per-test-results-v1.json').read_text())['records']
assert len(tests)==29 and len({row['ordinal'] for row in tests})==29
assert all(row['automatic_promotions']==0 and not row['full_parent_closed'] for row in tests)

base_contract=json.loads((GEO/'reconstruction-service-contract-v1.json').read_text())
contract=dict(base_contract)
contract.update({'schema':'Theory404ReviewedGeometryServiceContract-v1',
    'entry':pin(P/'reconstruction_service_v3.py'),
    'validation':pin(P/'independent-geometry-reviewed-service-output-v1.json'),
    'mathematical_proof':pin(P/'review-v1.md'),
    'frozen_primary_contract':pin(GEO/'reconstruction-service-contract-v1.json'),
    'runtime_dependencies':[pin(ROOT/name) for name in [
        'campaign-code/theory404/geometry/reconstruction_service_v2.py',
        'campaign-code/theory404/geometry/equation-portfolio-v2.json',
        'campaign-code/theory403/geometry/reconstruction_service_v1.py',
        'campaign-code/theory403/geometry/equation-portfolio-v1.json']],
    'output_correction':'Graph-only token c becomes cube_root_3 with explicit per-ideal coefficient relations; local conic field c remains distinct.',
    'invocation':'python campaign-code/theory404/review-geometry/reconstruction_service_v3.py < campaign-code/theory404/geometry/reconstruction-positive-v1.json',
    'authority':'Independently reviewed and tested separately callable candidate; root admission required.',
    'native_composable':False,'automatic_promotions':0})
save('reconstruction-service-contract-v1.json',contract)

blind=json.loads((P.parent/'blind-halo/advisory-packet-v1.json').read_text())
clients=[]
for before in blind['clients']:
    cid=before['client_id'];after=json.loads(json.dumps(before['candidate_residual_ast']))
    if cid=='classical-hodge':
        after['children']=[x for x in after['children'] if x['type']!='MissingAntiDivisorProductEquations[16]']
        after['children'].append({'op':'missing-producer','type':'MissingOldUnspecifiedPoincareConventionComparison'})
        delta='All sixteen missing conic-product equations and complete40 signed construction available in either explicitly named sign convention; original unnamed convention and Betti/de Rham adapter remain. Separate octic resolution and smooth CM jump change their own effective/relative questions.'
        changed=True
    elif cid=='categorical-kahler':
        delta='Actual moment normal frame now global and metric checked, but original direction insertion/response/higher operations absent. The K3-product normalization kernel has a larger same-support deformation family and stronger Ext obstruction on its distinct carrier.'
        changed=True
    elif cid=='condensed-perfectoid':
        delta='Actual A5 rational torsion inertia and a separately typed torsion-to-free C11 zero-map obstruction sharpen receiver separation; neither changes the original singular-Witt/solid hard residual.'
        changed=False
    else:
        delta='No geometry output has the required equivariant coefficient-preserving building transition type; spec digest and all residuals unchanged.'
        changed=False
    clients.append({'client_id':cid,'baseline_spec_digest':before['baseline_spec_digest'],
        'spec_version':before['spec_version'],'spec_digest_unchanged':True,'local_mathematical_delta':changed,
        'conditioned_delta':delta,'residual_before':before['candidate_residual_ast'],
        'residual_after':after,'hard_gate_discharges':[],
        'authority':'Independent review advisory; no native route or atlas mutation supplied by this packet.',
        'reopening_condition':before['reopening_condition']})
halo={'schema':'Theory404GeometryConditionedHaloReview-v1','automatic_promotions':0,
    'blind_packet':pin(P.parent/'blind-halo/advisory-packet-v1.json'),
    'producer_seal':pin(GEO/'seal-v1.json'),'review':pin(P/'review-v1.md'),
    'standing_clients':4,'clients':clients,'original_hard_obligations_preserved':True,
    'reviewer_was_conditioned':True,'fresh_blind_pass_claim':False}
save('conditioned-halo-v1.json',halo)

qualifications=[]
for row in tests:
    qualifications.append({'id':row['id'],'ordinal':row['ordinal'],
        'review_status':'Accept scoped written result with specified exact independent subset; root adjudication required.',
        'full_literal_guards_preserved':True,'remaining_exact_operand':row['remaining_exact_operand'],
        'whole_binding_coverage_from_this_review_alone':False,'full_parent_closed':False,'automatic_promotions':0})
save('reviewed-qualifications-v1.json',{'schema':'Theory404GeometryReviewedQualifications-v1',
    'source_records':pin(GEO/'per-test-results-v1.json'),'records':qualifications,'count':29,
    'service_output_override':pin(P/'reconstruction-service-contract-v1.json'),
    'octic_jet_output_override':pin(P/'octic-moving-reviewed-output-v1.json'),
    'test88_old_unspecified_sign_pending':True,'test89_original_rational_matrix_pending':True,'automatic_promotions':0})

packet={'schema':'Theory404IndependentGeometryReviewPacket-v1','status':'PASS_WITH_TWO_REVIEWED_OUTPUT_CORRECTIONS',
    'automatic_promotions':0,'role':'Fresh skeptical geometry reviewer, independent finite reconstruction and source check',
    'baseline_campaign_commit':'a422971a8a9454d7eb0282a2e448d67731021dd6',
    'observed_review_start_commit':'274abe2d1cfc3c17142fc58618446d82b7d4496c',
    'producer_seal':pin(GEO/'seal-v1.json'),'producer_seal_files_verified':len(sealed),
    'producer_evidence_files_verified':len(evidence),'producer_bytes_unchanged':True,
    'read_depth':{'fully_read':['ten-section geometry derivation','primary final service and portfolio','root marking derivation','inherited integral descent and anti-lattice proof'],
        'all_29_records':'receiver/result/residual/authority inspection; broader inherited predicates retained through frozen exact records',
        'primary_sources_read':['Ozeki crystalline rank-one character proposition and display','Huybrechts nef square-zero K3 proposition'],
        'not_replayed':['512Gamma or other analytic period continuation','historical graph Groebner elimination','all historical literature','full95 physical receiver','every CM11 finite gauge']},
    'independent_tests':{'service_positive_each_version':96,'service_hostile_each_version':368,
        'exact_conics':8,'pencil_root_decompositions':7,'octic_leaf_charts':8,
        'inertia_actual_orbit_partitions':[{'modulus':3,'orbits':5},{'modulus':9,'orbits':17}],
        'CM19_changed_donors':[4,5,11],'octic_corrected_jet_order':8},
    'corrections':[{'issue':'Unbound graph c under the merged cube_root_3 field label',
        'resolution':'Reviewed version renames graph coefficient tokens and adds defining relations.',
        'operative':pin(P/'reconstruction-service-contract-v1.json'),'frozen_primary_retained':True},
        {'issue':'A valid order8 jet was printed with incorrect extra degree14/15 coefficients and O(u^16)',
         'resolution':'Exact falsifier retained and every output jet truncated to independently verified O(u^9).',
         'operative':pin(P/'octic-moving-reviewed-output-v1.json'),'falsifier':pin(P/'octic-precision-review-v1.json'),
         'frozen_primary_retained':True}],
    'reviewed_preseal_correction':'CM19 elliptic wording corrected by producer to E-linear rank-one CM abelian factor of dimension9.',
    'review':pin(P/'review-v1.md'),'qualifications':pin(P/'reviewed-qualifications-v1.json'),
    'conditioned_halo':pin(P/'conditioned-halo-v1.json'),
    'no_formal_proof_claim':True,'native_composable':False,'authoritative_mutations':0,
    'full_parent_closed':False,'root_adjudication_required':True}
save('advisory-packet-v1.json',packet)

files=[pin(path) for path in sorted(P.iterdir()) if path.is_file() and path.name!='seal-v1.json']
save('seal-v1.json',{'schema':'Theory404IndependentGeometryReviewSeal-v1',
    'status':'ready for root adjudication','automatic_promotions':0,'files':files,
    'producer_seal':pin(GEO/'seal-v1.json'),'producer_unchanged':True})
print('PASS',len(sealed),'primary seal files,',len(evidence),'evidence files,29 qualified tests,4 conditioned clients; review seal',pin(P/'seal-v1.json')['sha256'])
