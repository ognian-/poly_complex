"""Prepare the explicit 417 admission adapter from exact immutable 416 history."""
from pathlib import Path
R=Path(__file__).resolve().parents[3];P=R/'campaign-code/theory417/publication-prep'
s=(P/'native_admission_history_416_v1.py').read_text()
s=s.replace('native_admission_history_415_v1','native_admission_history_416_v1')
s=s.replace('Separate 416 continuation component with unchanged 389 and 415 history.','Separate 417 principal-product component with unchanged 389, 415 and 416 history.')
s=s.replace('416','417')
s=s.replace('native_admission_history_417_v1','native_admission_history_416_v1')
s=s.replace('native_recorder_continuation_extension','native_principal_product_extension').replace('RecorderContinuation114_417','PrincipalProduct417')
s=s.replace('baa561890e274b27768ff4500457632a16ee3d0f833026c60f60aa4cfdc93b7a','5f728bcd80be5cdfd57720d044e17e35590ca355b4e64fa8d989baaa4289c7b6')
a=s.index('RULE_BINDINGS=(');b=s.index('\n\n\ndef validate_native',a)
s=s[:a]+'''RULE_BINDINGS=(
 ('construct-full174-function417',('PrincipalRelation174_417',),'ConstructedFunction174_417','construct_function','t417-full174-actual-rational-function'),
 ('pullback-original-fixed-factor417',('ConstructedFunction174_417','OriginalFixedFactor417'),'OriginalProductPullback417','pullback_function','t417-flat-pullback-original-fixed-product'))
INTERFACE='Principal174-original-product417'
RAWS=['PrincipalRelation174_417','OriginalFixedFactor417']
INHERITED_KEYS=('native_composition_extension','native_recorder_principal_extension','native_recorder_continuation_extension')
REQUIRED_DEPENDENCIES={ENTRYPOINT,POLICY,IMPLEMENTATION,CANDIDATE_IMPLEMENTATION,
 'apoly/current_atlas_search_416.py','apoly/policy_bound_search_416.py',
 'apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py',
 'apoly/current_atlas_search_389.py','apoly/theory261_search.py',
 'AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md',
 'campaign-code/theory417/runtime/current_atlas_search_417.py',
 'campaign-code/theory417/runtime/common417_v1.py',
 'campaign-code/theory417/runtime/principal174-dependencies-v1.json',
 'campaign-code/theory417/runtime/product312-dependencies-v1.json',
 'campaign-code/theory417/root/marking/catalog_principal174_v2.py',
 'campaign-code/theory417/root/marking/principal174-compilation-v1.json',
 'campaign-code/theory417/root/marking/product312-compilation-v1.json'}''' +s[b:]
s=s.replace('reviewed continuation417','reviewed principal-product417').replace('preserve both inherited components','preserve all three inherited components')
a=s.index(' guards=[');b=s.index('\n rules=',a)
s=s[:a]+''' guards=['Full192 retained-place integral divisor and exact fixed K3 receiver; full174 integer kernel and actual rational-function DAG construction',
 'Original fixed S×Fj with exact factor ideal; all last18 divisor coefficients vanish before the original352-support pullback',
 'Only raw divisor/fixed-factor sorts; no caller-supplied constructed function, cross-component cast, or general AST/program interpreter',
 'Separate callback, matrix multiply-add, dependency-check and geometric-pullback costs; pre/post live snapshots do not certify atomicity or permanent ABA rejection']'''+s[b:]
s=s.replace("output_sort='PrincipalPower114_417'","output_sort='OriginalProductPullback417'")
s=s.replace("id='t416-", "id='t417-")
(P/'native_admission_v4.py').write_text(s)
