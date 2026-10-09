"""Seal bounded independent Theory365 mathematical advice, append-only."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json,subprocess
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
def pin(p):
    p=Path(p); p=p if p.is_absolute() else ROOT/p
    return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())
def load(p):return json.loads((OUT/p).read_text())
proofs=[
 'campaign-code/theory365/clock-object/finite-foxh-pole-obstruction-proof-v1.md',
 'campaign-code/theory365/clock-object/fullmetric-variational-upper-proof-v1.md',
 'campaign-code/theory365/clock-object/selected-compact-Stein-proof-v1.md',
 'campaign-code/theory365/clock-object/tv-sampling-channel-proof-v1.md',
 'campaign-code/theory365/geometry/proofs/full-deck-common-resolution-proof-v2.md',
 'campaign-code/theory365/geometry/proofs/snc-same-open-comparison-proof-v1.md',
 'campaign-code/theory365/geometry/proofs/primitive-cm7-graph-surface-proof-v1.md',
 'campaign-code/theory365/geometry/proofs/compact-deck-integral-gluing-proof-v1.md',
 'campaign-code/theory365/geometry/proofs/hermitian-discriminant-gluing-proof-v1.md',
 'campaign-code/theory365/higher-history/advisory-proof-v1.md',
 'campaign-code/theory365/root/degeneration/CM7-triple-Rees-proof-v1.md',
 'campaign-code/theory365/root/orthogonal/closed-moment-correspondence-proof-v1.md',
 'campaign-code/theory365/root/orthogonal/twisted-native-exterior-proof-v1.md']
ckpaths=['exact-controls-receipt-v1.json','native-controls-receipt-v1.json','supplement-controls-receipt-v3.json','full-twist-receipt-v1.json']
receipts=[load(p) for p in ckpaths]
assert all(all(c['passed'] for c in r['checks']) for r in receipts)
assert sum(len(r['checks']) for r in receipts)==237
higher=ROOT/proofs[9]
assert sha256(higher.read_bytes()).hexdigest()=='732e8545c48f1dfa47f734447718aaf840f9d26b2d00b1f233764b5d232cf7e7'
affine='campaign-code/theory365/higher-history/affine-constraint-pullback-receipt-v2.json'
fixed=json.loads((ROOT/affine).read_text())
assert fixed['literal_branch_count']==14592 and fixed['contravariant_corner_equalities']==58368
assert all(r['target_relation']=='<=' and r['empty_target_relation']=='target_x>=empty_target_constraint' and r['equivalent_empty_target_halfspace']=='-target_x<=-empty_target_constraint' for r in fixed['fixtures'])
frozen=OUT/'frozen-reviewed-proofs-v1';frozen.mkdir(exist_ok=False)
inputs=[]
for p in proofs:
    src=ROOT/p;dest=frozen/src.name;dest.write_bytes(src.read_bytes())
    inputs.append(dict(author=pin(src),frozen_copy=pin(dest)))
ownkernel=OUT/'TrivalentWrapTwo.lean'
lean=dict(schema='Theory365SelectiveIntegralKernelReceipt-v1',status='PASS',exit_code=0,
 command='./lean-env.sh lake env lean /home/ogi-agent/github/poly_complex/campaign-code/theory365/review/math/TrivalentWrapTwo.lean',
 kernel=pin(ownkernel),Lean_version='4.33.0',Lean_commit='d8b18978322de05a8f3dba51ef03cf5461676c17',Lake_version='5.0.0',Mathlib_tag='v4.33.0',
 project_pins=[pin('env-lean/lean-toolchain'),pin('env-lean/lakefile.toml'),pin('lean-env.sh')],
 theorem_names=['Theory365.TrivalentWrapTwo.differential_contraction','Theory365.TrivalentWrapTwo.contraction_differential'],
 tactic='ordinary decide; no sorry, axioms or native_decide',
 authority='formally kernel-checked two exact integer3x3 inverse identities only',
 nonclaims=['formal native tensor comparison','formal full native homology','formal geometry','formal analytic bounds','formal imported foundations'],automatic_promotions=0)
(OUT/'selective-Lean-receipt-v1.json').write_text(json.dumps(lean,indent=2)+'\n')
packet=dict(schema='Theory365IndependentSkepticalMathematicsAdvisory-v2',status='SEALED_ADVISORY_ROOT_ADJUDICATION_PENDING',
 created_utc=datetime.now(timezone.utc).isoformat(),baseline_commit='f327d1b241c78a07a5a02bc30fb1e30521afd296',
 actual_head_at_seal=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),automatic_promotions=0,
 ownership='campaign-code/theory365/review/math/** only; no commit, atlas/grammar/native admission or Source runtime',
 complete_scope=pin('campaign-code/theory365/execution-scope-v1.json'),blind_sealed_before_review_corpus_read=pin('campaign-code/theory365/blind/freeze-manifest.json'),
 role='fresh independent skeptical reconstruction; changed hostile and complete finite identities; advice not promotion',
 summaries=[pin(OUT/'independent-reconstruction-v1.md'),pin(OUT/'independent-reconstruction-v2-addendum.md'),pin(OUT/'full-native-twist-reconstruction-v1.md')],
 exact_controls=[pin(OUT/p) for p in ckpaths],exact_check_count=237,formal_kernel=pin(OUT/'selective-Lean-receipt-v1.json'),formal_exact_matrix_theorems=2,
 reviewed_proof_versions=inputs,
 final_mathematical_failure_found=False,
 substantive_correction=dict(issue='Late empty-halfspace inequality direction omitted',required_direction='target_x>=upper_x+1, or negative-normal<= form',
   author_action='Explicit direction in final sealed proof and new receipt-v2; old receipt-v1/log preserved',corrected_receipt=pin(affine),guard_weakened=False),
 retained_source_qualification=dict(source='primary2609.12033',physically_verified_spans=[[280,338],[358,460]],
   issue='Printed generic m1²=m0 Id omits two curvedA∞ curvature insertions',
   result='central strictly unital curvature cancels in a single algebra; two-brane common potential remains a guard; m0=0 theorem not thereby rejected',
   physical_pin=receipts[2]['source_pin']),
 implementation_failures_preserved=[pin(OUT/'supplement-failed-attempt-v1.json'),pin(OUT/'supplement-failed-attempt-v2.json')],
 failure_resolution='exact coefficient normalization before Sympy equality; no mathematical or input guard bypass',
 additional_candidate=dict(id='root-accepted-question27-fullnative-twist',status='independently reconstructed written plus exact integral matrices; root admission pending',
   statement='Original δ+ξ0cup cohomology integrally H0=H1=H2=0,H3=Z81; auxiliary fourth cochain comparison only',
   guard='No original C4 attachment or integral flat local system; multiplier2 nonunit'),
 authority_classes=dict(candidate='Root alone changes candidate/atlas status',source_scoped='Printed primary theorem hypotheses remain imported and source-scoped',
   computational='237 exact finite controls, actual sparse matrices and Smith factors',independently_reconstructed='Written analysis/geometry/topology/asymptotic/receiver arguments conditional on admitted inputs',
   proved='Only root may admit reviewed written results',formally_verified='Only two stated3x3 integer matrix inverse equalities'),
 unchanged_clients=[dict(client=c,disposition='global residuals unchanged',reason=r) for c,r in [
   ('classical-hodge','Fixed C7 graph/divisor classes do not supply global target span/comparison'),
   ('categorical-kahler','Closed Lagrangian geometry does not supply nonlinear/Floer response maps'),
   ('discrete-lie','Central-killing/coefficient twist does not supply equivariant building/globalization'),
   ('condensed-perfectoid','No condensed, solid, perfectoid or tensor-limit comparison supplied')]],
 pending=['physical integral markings','MHS/period/native comparison and singular limiting cycles','native clock evaluation/sampling/entropy callbacks',
   'arbitrary18-amplitude/global higher/filler maps','computational encoder/decoder and prescribed-force identification','broader real-atom closure and native EML',
   'actual Floer branes/common potentials/continuation quilts','flat coefficient/subgroup cocycle/building maps','all standing benchmark gates'],
 review_limits=dict(full_Source_instances=0,author_checker_invocations=0,inherited_trust_replays=0,recurrent_lane='independent mathematics only; root owns conditioned halo/trajectory/current watches',
   future_changed_bytes='Review is frozen to listed versions; changed statements/guards require a new typed supplement'))
(OUT/'advisory-packet-v2.json').write_text(json.dumps(packet,indent=2)+'\n')
files=[p for p in OUT.rglob('*') if p.is_file() and p.name!='manifest-v2.json']
manifest=dict(schema='Theory365IndependentMathematicsManifest-v2',automatic_promotions=0,
   files=[pin(p) for p in sorted(files)],packet=pin(OUT/'advisory-packet-v2.json'))
(OUT/'manifest-v2.json').write_text(json.dumps(manifest,indent=2)+'\n')
assert all((ROOT/r['path']).stat().st_size==r['bytes'] and sha256((ROOT/r['path']).read_bytes()).hexdigest()==r['sha256'] for r in manifest['files'])
print(json.dumps(dict(status='PASS_SEALED_ADVISORY',checks=237,formal_matrix_theorems=2,manifest_files=len(files),proof_versions=len(proofs),packet_sha256=packet and pin(OUT/'advisory-packet-v2.json')['sha256'],manifest_sha256=pin(OUT/'manifest-v2.json')['sha256'])))
