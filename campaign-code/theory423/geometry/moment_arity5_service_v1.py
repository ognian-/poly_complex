"""Exact rational arity5 service on the retained original cellular receiver."""
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent
def compute(req):
 if req.get('receiver')!='original-moment-cellular':raise ValueError('Exact original cellular receiver required')
 if req.get('coefficient_ring')!='Q':raise ValueError('Rational coefficients only; no integral/divided refinement')
 if type(req.get('arity'))is not int or req['arity']!=5:raise ValueError('Only arity5')
 code=(D/'probe_moment_arity5_v1.py').read_text().split('from functools import lru_cache')[0];ns={'__file__':str(D/'probe_moment_arity5_v1.py')};exec(compile(code,'retained-operations','exec'),ns)
 value=ns['QQ'](str(req['g']))
 if value==0:raise ValueError('Supplied loweroperations already have nonzeroarity4 obstruction atg0; alternative loweroperations remainopen')
 if max(abs(value.numerator()),value.denominator())>10**6:raise ValueError('Declared rational input height cap1000000 exceeded')
 K=ns['K'];vec=ns['vector'];basis=ns['basis'];product=ns['product'];Z=ns['Z']
 for name in ['dtab','l2','l3']:ns[name]={key:vec(K,[K(c)(g=value)for c in vv])for key,vv in ns[name].items()}
 T=ns['matrix'](K,[[1,value],[0,1]]);ns['ad']=lambda a:T*a*T.inverse()
 def readtable(path,key):return{tuple(zip(r['degrees'],r['basis_indices'])):vec(K,[K(c)(g=value)for c in r['value']])for r in json.load(open(path))[key]}
 l4=readtable('campaign-code/theory422/geometry/moment-arity4-output-v2.json','arity4_nonzero_values');l5=readtable(D/'moment-arity5-output-v1.json','arity5_nonzero_values');tests=0;badzero=0
 for xx in product(basis,repeat=5):
  ob=ns['inner_outer'](xx,2,ns['l2'],l4)+ns['inner_outer'](xx,3,ns['l3'],ns['l3'])+ns['inner_outer'](xx,4,l4,ns['l2']);assert ns['dt'](l5,xx,-3)+ob==0;badzero+=bool(ob);tests+=1
 assert badzero>0
 return dict(schema='Theory423MomentArity5CheckedInstance-v1',status='PASS',g=str(value),identity_tests=tests,zero_l5_hostile_failures=badzero,nonzero_table_entries=len(l5),authority='Exactrationalarity5checkedinstance',remaining='Arity6+, integral/dividedmodel, genuineambientFloer/brane/quilt/Novikov andsixinsertions',native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 try:print(json.dumps(compute(json.load(open(sys.argv[1]))),indent=2))
 except (ValueError,KeyError,TypeError)as e:print(json.dumps(dict(status='REJECTED-GUARD',reason=str(e),automatic_promotions=0)));sys.exit(2)
