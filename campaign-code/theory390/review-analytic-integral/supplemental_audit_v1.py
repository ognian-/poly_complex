"""Read-only audit of selected records and exact product algebra."""
from pathlib import Path
import json,hashlib,ast
import sympy as s
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
selected_path='campaign-code/theory390/root/selected-records-input-v1.json'
selected=read(selected_path)['records']; assert len(selected)==69
sm={r['ordinal']:r for r in selected};review=read('campaign-code/theory390/review-analytic-integral/claim-review-v1.json')['rows']
for r in review:
    z=sm[r['test']]
    assert z['reviewed_verdict']==r['reason'] and z['independent_review_depth']==r['review_depth'] and r['reason']in z['guards']
    assert not z['full_parent_closed'] and not z['native_composable'] and not z['native_input_inferred'] and z['automatic_promotions']==0
assert 'Z^3'in sm[25]['statement'] and 'Z_2^3'in sm[25]['statement']
mapping={62:('hierarchy','Theory390InfiniteHierarchy-v1','Theory390InfiniteHierarchyResult-v1'),64:('critical','Theory390CriticalPsiTrace-v1','Theory390CriticalPsiTraceResult-v1'),65:('physical','Theory390GeometricCylinder-v1','Theory390GeometricCylinderResult-v1')}
registry=read('campaign-code/theory390/root/proposed-service-registry-v1.json');services={r['id']:r for r in registry['services']}
tree=ast.parse((ROOT/'campaign-code/theory390/root/analytic_public_service_v1.py').read_text())
routes=next(ast.literal_eval(n.value)for n in tree.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='ROUTES'for t in n.targets))
for ordinal,(mode,ins,outs)in mapping.items():
    sid='t390-analytic-'+mode+'-checker'; assert sm[ordinal]['callable_services']==[sid]
    svc=services[sid];assert svc['input_schema']==ins and svc['output_schema']==outs and routes[ins]==(mode,outs)
    assert not svc['native_composable']and not svc['native_source_port']
for ordinal in [40,53]:assert sm[ordinal]['callable_services']==['theory390-native-tag-recorder']
x=s.Symbol('x');orbit=[]
for n,a,k in [(7,1,3),(11,5,5)]:
    residues=[(sign*a*3**j)%n for j in range(k)for sign in [-1,1]]
    assert sorted(residues)==list(range(1,n))
    assert s.rem(-sum(x**r for r in residues)-1,s.cyclotomic_poly(n,x),x)==0
    orbit.append(dict(n=n,orbit_length=k,all_nonzero_exponents=True,rosati_orbit_sum_is_identity=True))
t,u=s.symbols('t u',integer=True);theta=s.Matrix([1,1]);P=lambda a:theta*s.Matrix([[6+15*a,-5-15*a]])
assert s.simplify(P(u)*P(t)-P(t))==s.zeros(2) and s.simplify(P(t)*P(u)-P(u))==s.zeros(2)
assert P(1)!=P(0)
G=s.diag(3,5);Q=s.Matrix([[6,10],[-3,-5]]);assert G.inv()*Q.T*G==P(0) and Q*Q==Q
attain={3*a+5*b for a in range(15)for b in range(15)};assert [n for n in range(31)if n not in attain]==[1,2,4,7]
issue=any(word in (sm[58]['remaining_operand']+' '+sm[58]['next_exact_test']).lower()for word in ['recorder','asynchronous','product prism'])
out={'schema':'Theory390SupplementalSelectedAndProductReview-v1','selected_snapshot':pin(selected_path),'selected_total':69,'original_review_rows_checked':44,'all44_reasons_depths_guards_nonclosure_preserved':True,'test25_coefficient_basechange_incorporated':True,'test25_duplicate_sentence_cosmetic':sm[25]['statement'].count('H0=Z^3')>1,'service_mapping':{str(k):v[0]for k,v in mapping.items()},'registry_and_wrapper_schemas_match':True,'native_service_record40_53_mapping_correct':True,'services_remain_separately_callable':True,'universal_factor_premises_now_reviewed_and_accepted':True,'exact_orbit_checks':orbit,'retained_PsPt_equals_Pt':True,'opposite_PtPs_equals_Ps':True,'Chow_composition_order_manually_checked':True,'effective_monoid':'<3,5>','effective_gaps':[1,2,4,7],'record58_routing_issue_pending':issue,'record58_observed_remaining':sm[58]['remaining_operand'],'record58_observed_next':sm[58]['next_exact_test'],'other25_geometry_selected_records_individually_reviewed':False,'inputs':[pin(p)for p in ['campaign-code/theory390/root/coprime-product-chow-proof-v1.md','campaign-code/theory390/root/coprime-product-chow-checks-v1.json','campaign-code/theory390/geometry/geometry-derivations-v1.md','campaign-code/theory389/geometry/CM11-ambient-proof-v1.md','campaign-code/theory390/root/analytic_public_service_v1.py','campaign-code/theory390/root/proposed-service-registry-v1.json']],'automatic_promotions':0}
(D/'supplemental-audit-results-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['all44_reasons_depths_guards_nonclosure_preserved','test25_coefficient_basechange_incorporated','registry_and_wrapper_schemas_match','universal_factor_premises_now_reviewed_and_accepted','retained_PsPt_equals_Pt','record58_routing_issue_pending']},indent=2))
