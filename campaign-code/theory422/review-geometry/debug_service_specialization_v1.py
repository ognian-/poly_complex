from pathlib import Path
from itertools import product
import json
code=Path('campaign-code/theory422/geometry/probe_moment_arity4_v2.py').read_text().split('# Determine sign')[0]
ns={'__file__':'campaign-code/theory422/geometry/probe_moment_arity4_v2.py'}
exec(compile(code,'operand-definitions','exec'),ns)
K=ns['K'];value=ns['QQ']('-3/2');T=ns['matrix'](K,[[1,value],[0,1]])
original={name:ns[name] for name in ['dtab','l2','l3']}
for name in original:ns[name]={key:ns['vector'](K,[K(c)(g=value) for c in vv]) for key,vv in original[name].items()}
ns['ad']=lambda a:T*a*T.inverse()
data=json.load(open('campaign-code/theory422/geometry/moment-arity4-output-v2.json'))
l4={tuple(zip(r['degrees'],r['basis_indices'])):ns['vector'](K,[K(c)(g=value) for c in r['value']]) for r in data['arity4_nonzero_values']}
for xx in product(ns['basis'],repeat=4):
    obs=ns['inner_outer'](xx,2,ns['l2'],ns['l3'])+ns['inner_outer'](xx,3,ns['l3'],ns['l2'])
    v=ns['dt'](l4,xx,-2)+obs
    if v:
        print('first failure',xx,'residual',v,'l4',l4.get(xx),'obs',obs)
        print('T',T,'dtab',ns['dtab'])
        break
print('sample substitution',[(str(c),str(K(c)(g=value)),str(K(c).subs(g=value))) for c in ['1/g','g','g^2','1/(2*g)','-g/2']])
