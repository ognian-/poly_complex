"""Seal the independent review supplement without altering earlier evidence."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import json

D=Path(__file__).parent
R=D.parent/'root'/'marking'
def read(p):return json.loads(Path(p).read_text())
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())

old=read(D/'advisory-packet-v1.json')
new_receipts=[D/n for n in ['principal-pencil-checks-v3.json',
    'principal-pencil-receiver-bindings-v1.json','final-continuation-adoption-v1.json']]
for receipt in [old]+[read(p) for p in new_receipts]:
    for p in receipt.get('inputs',[])+receipt.get('outputs',[])+receipt.get('pins',[]):
        assert pin(p['path'])['sha256']==p['sha256'],p['path']
adoption=read(new_receipts[-1])
assert adoption['status']=='COMPLETED_RECEIPTS_MATCH_REVIEWED_PROOF_AND_MARKING'
assert read(R/'anti-monodromy-certificate-v7.json')['status']=='ALL_THREE_LOOPS_CERTIFIED'
assert read(D/'service-cli-checks-v1.json')['status']=='PASS_PUBLIC_INVOCATIONS'

input_paths={str(Path(p['path']).resolve()) for f in new_receipts for p in read(f).get('pins',[])
    if D.resolve() not in Path(p['path']).resolve().parents}
input_paths.add(str((D/'advisory-packet-v1.json').resolve()))
input_paths.add(str((D/'mathematical-review-v1.md').resolve()))
output_names=['mathematical-review-v2.md','principal-pencil-review-v1.md',
    'principal_pencil_checks_v3.py','principal-pencil-checks-v3.json','principal-pencil-checks-v3.log',
    'principal-pencil-receiver-bindings-v1.json','service_cli_checks_v1.py',
    'service-cli-checks-v1.json','service-cli-checks-v1.log',
    'final_continuation_adoption_v1.py','final-continuation-adoption-v1.json',
    'final-continuation-adoption-v1.log',Path(__file__).name]
output_paths=[D/n for n in output_names]+sorted(D.glob('cli-*-v1.json'))
out=dict(schema='Theory416IndependentMarkingAdvisoryPacket-v2',
    status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,
    root_adjudicated=False,created_utc=datetime.now(timezone.utc).isoformat(),
    campaign_baseline=old['campaign_baseline'],
    append_only_to=pin(D/'advisory-packet-v1.json'),
    earlier_packet_and_outputs_unchanged=True,
    inputs=[pin(p) for p in sorted(input_paths)],outputs=[pin(p) for p in output_paths],
    final_certificate_present_and_verified=True,
    recommendations=[
      dict(claim='Completed finite and outer transport on all96 actual labels',
        disposition='reviewed_proof_plus_completed_digest_bound_execution_receipts',
        checks='All384 endpoint labels, integral NS18 matrices, reviewed source/input pins, strict positive margins and exact winding/orientation; no full continuation replay'),
      dict(claim='Retained NS monodromy image144, rank10kernel16, explicit geometric Q8 subgroup',
        disposition='independently_reconstructed_exact_algebra_now_bound_to_completed_paths',
        scope='Retained rank18 NS local system; no transcendental marking assertion'),
      dict(claim='Minimal retained NS marking cover degree144 and compact genus49',
        disposition='written_topological_and_Riemann_Hurwitz_derivations_reviewed',
        cross_check='Relative degree16 over degree9 tau genus1 cover, relative inertia2 at twelve points'),
      dict(claim='Bounded principal114 linear-combination service',
        disposition='exact_compilation_and_changed_inputs_independently_reconstructed',
        scope='Entire integral132 subcatalog kernel; full192 residual60 remains'),
      dict(claim='20 cofactor cases yield14 distinct primitive genus1 fiber classes, index2, frame determinant576',
        disposition='written_geometric_proof_and_exact_integral_lattice_checks',
        scope='Inherited full rho18 NS identification; actual named bisections; no section-dependent frame or Mordell-Weil transfer'),
      dict(claim='Effective residual R=F-C116 with multiplicity1 for C116',
        disposition='independent_ample_degree_and_primitivity_argument_plus_exact_class_checks',
        scope='R.H=2, R^2=-2, R.C116=2; irreducibility and equation open')],
    new_checks=dict(direct_service_cases=23,new_dense_signed_combinations=6,
      new_fiber_pair_inputs=2,public_cli_cases=4,completed_loop_endpoint_label_identifications=384,
      finite_accepted_segments=55642,outer_accepted_segments=8904,
      original_receiver_Gram_and_class_matrix_bindings=True,source_body_and_window_pins=True),
    cumulative_qualifications=old['qualifications']+[
      'The finite-path pending condition in v1 is discharged only by the new completed adoption receipt.',
      'Principal and pencil services are separately callable bounded recipes, not native grammar composition.',
      'Index2/no section uses the inherited full NS lattice, not merely a primitive rank18 sublattice.',
      'Four paired fibers are complete; their Gram matrices do not decide I2 versus III.',
      'No irreducibility or explicit equation of R, complete singular-fiber list or Jacobian equation is supplied.'],
    pending=[
      'Root receiver-local promotion/publication decision.',
      'Remaining60 catalog principal functions and original312-product/broader CH2 consumers.',
      'Original Work2 geometric cochain, face, transgression, cup and de Rham comparisons.',
      'Theory417: compute lambda=f(C116), saturate the ambient pencil by fixed opposite sheets and C116, and adjudicate the residual ideal.',
      'Generic-fiber/Jacobian equations, complete singular fibers and coefficient-field descent.'],
    effort=dict(unit='estimated substantive campaign task-unit',cumulative_v1_and_v2=True,
      total=18,source_protected=0,
      breakdown=dict(section_cofactor_lattice=3,all96_family_parameter_source_guards=3,
        Rouche_proof_hostiles_outer=2,Q8_global_cocycles_variance_cover=3,
        principal_service=3,genus_one_geometry_frame=3,completed_receipt_adoption=1),
      accounting='Cumulative independent review estimate; do not add v1 percentage shares again. Source-protected0 is conservative. No new source-first-origin or native constructor credit is claimed by this reviewer.'),
    source_credit_assessment='The reviewed Kummer and pencil transfers have pinned primary source mechanisms and explicit receiver-local guards. Internal cofactor, ansatz, Rouche and Q8 work receives no reviewer source-protected credit. The numerical root effort estimate and publication-wide source-consumer counts are outside this review.',
    authority='Independent advisory reconstruction, written mathematical review, exact and interval computations, and completed root execution receipt adoption. Root remains sole promotion authority; no formal verification claim.',
    modifications='Only campaign-code/theory416/review-marking; no global edits, source-mirror writes or commits.')
assert sum(out['effort']['breakdown'].values())==out['effort']['total']
target=D/'advisory-packet-v2.json'
assert not target.exists(),'Append-only packet already exists'
target.write_text(json.dumps(out,indent=2)+'\n')
print('PASS-ADVISORY: sealed v2; all earlier pinned evidence unchanged; independent review18 task-units, source-protected0')
