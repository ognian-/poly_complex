"""Check the retained original l1,l2,l3,l4 on a rational parameter.
Usage: sage -c "import sys;sys.argv=['service','request.json'];exec(open('.../moment_arity4_service_v1.py').read())"
The symbolic operation constructor is reused; each requested fiber is checked anew.
"""
from pathlib import Path
import json,sys
D=Path('campaign-code/theory422/geometry')
def compute(req):
 if req.get('receiver')!='original-moment-cellular':raise ValueError('Exact original cellular receiver required')
 if req.get('coefficient_ring')!='Q':raise ValueError('This service certifies rational coefficients; no integral or divided refinement')
 if req.get('arity')!=4:raise ValueError('Only arity four is supplied')
 # Import only the operation definitions, before probe execution and output mutation.
 code=(Path(__file__).parent/'probe_moment_arity4_v3.py').read_text().split('# Determine sign')[0]
 ns={'__file__':str(Path(__file__).parent/'probe_moment_arity4_v3.py')};exec(compile(code,'retained-operation-constructor','exec'),ns)
 QQ=ns['QQ'];value=QQ(str(req['g']));basis=ns['basis'];product=ns['product'];Z=ns['Z'];K=ns['K'];g=ns['g'];vec=ns['vector']
 for name in ['dtab','l2','l3']:
  ns[name]={key:vec(K,[K(c)(g=value) for c in vv])for key,vv in ns[name].items()}
 # Differential's matrix presentation must use the actual requested g as well.
 T=ns['matrix'](K,[[1,value],[0,1]]);ns['ad']=lambda a:T*a*T.inverse()
 data=json.load(open(D/'moment-arity4-output-v2.json'))
 quad=list(product(basis,repeat=4));obs={xx:ns['inner_outer'](xx,2,ns['l2'],ns['l3'])+ns['inner_outer'](xx,3,ns['l3'],ns['l2']) for xx in quad}
 if value==0:
  witnesses=[dict(inputs=xx,value=list(map(str,v)))for xx,v in obs.items()if v]
  assert witnesses and all(not v for v in ns['dtab'].values())
  return dict(status='REJECTED-SUPPLIED-LOWER-OPERATIONS',g='0',reason='At g=0 differential vanishes but supplied l2,l3 have nonzero arity-four obstruction',nonzero_obstructions=len(witnesses),first_witness=witnesses[0],alternative_lower_operations_open=True,automatic_promotions=0)
 l4={tuple(zip(r['degrees'],r['basis_indices'])):vec(K,[K(c)(g=value)for c in r['value']])for r in data['arity4_nonzero_values']}
 assert all(ns['dt'](l4,xx,-2)+obs[xx]==0 for xx in quad)
 # Changed hostile operation: zero l4 fails exactly when the constructed obstruction is nonzero.
 failures=sum(bool(v)for v in obs.values());assert failures>0
 return dict(schema='Theory422MomentArity4CheckedInstance-v1',status='PASS',g=str(value),identity_tests=len(quad),zero_l4_hostile_failures=failures,nonzero_l4_entries=len(l4),authority='Exact rational arity-four checked instance',remaining='Arity five and higher, integral/divided operations, original Floer maps and six insertions',native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 try:print(json.dumps(compute(json.load(open(sys.argv[1]))),indent=2))
 except ValueError as e:print(json.dumps(dict(status='REJECTED-GUARD',reason=str(e),automatic_promotions=0)));sys.exit(2)
