"""Exact toric certificates for the guarded interior semistable construction."""
import sympy as s
from theory257_adjudication import install, json_data

def toric_packet(m):
    if type(m) is not int or not 1 <= m <= 32:
        raise ValueError('integer weight 1..32 required by this finite checker')
    e=[s.eye(4)[:,i] for i in range(4)]
    rays={f'e{i}':v for i,v in enumerate(e)}
    for k in range(1,m):
        rays[f'v{k}']=s.Matrix([s.Rational(k,m)]+[s.Rational(m-k,m)]*3)
    remaining=['e0','e1','e2','e3'];cones=[];stages=[]
    for k in range(m-1,0,-1):
        before=m*abs(s.det(s.Matrix.hstack(*(rays[x] for x in remaining))))
        new=f'v{k}';created=[]
        for j in range(1,4):
            c=remaining.copy();c[j]=new;cones.append(c);created.append(c)
        remaining=[new,'e1','e2','e3']
        after=m*abs(s.det(s.Matrix.hstack(*(rays[x] for x in remaining))))
        assert (before,after)==(k+1,k)
        stages.append({'ray':new,'before_index':int(before),'remaining_index':int(after),'new_regular_cones':created})
    cones.append(remaining)
    indices=[int(m*abs(s.det(s.Matrix.hstack(*(rays[x] for x in c))))) for c in cones]
    assert len(cones)==3*m-2 and all(i==1 for i in indices)
    height={name:int(v[0]+v[3]) for name,v in rays.items()}
    assert all(h in (0,1) for h in height.values())
    assert all(height[f'v{k}']==1 for k in range(1,m))
    h={name:0 if name.startswith('e') else -int(name[1:])*(m-int(name[1:])) for name in rays}
    forms=[s.Matrix([-m*(m-1),0,0,0])]
    for k in range(1,m):
        for j in range(1,4):
            ell=s.zeros(4,1);ell[0]=-(m-k)*(m-k-1);ell[j]=-k*(k+1);forms.append(ell)
    for ell in forms:
        assert (ell[0]-sum(ell[1:]))%m==0
        assert all((ell.dot(v)<=h[name]) for name,v in rays.items())
    if m>1:
        assert all(any(set(c)=={name for name,v in rays.items() if ell.dot(v)==h[name]} for ell in forms) for c in cones)
    return {'m':m,'lattice_index':m,'rays':{k:[str(x) for x in v] for k,v in rays.items()},
      'stages':stages,'cones':cones,'normalized_indices':indices,'maximal_cones':len(cones),
      'R_multiplicities':height,'support_heights':h,'integral_convex_support_checked':True,
      'scope':'finite certificate for named quotient; all-m argument in theory268-hodge.md'}

def chart_checks():
    U,V,z,w,R,eta,ss,a,b,u,v,t,c=s.symbols('U V z w R eta ss a b u v t c')
    C=1+eta**8;m=4;f=U*V-z**8-w**8+R**8*C
    expected={'z':u*v-1-a**8+b**8*C,'R':u*v-a**8-b**8+C,'U':v-a**8-b**8+c**8*C}
    substitutions={'z':{U:ss**m*u,V:ss**m*v,z:ss,w:ss*a,R:ss*b},
      'R':{U:ss**m*u,V:ss**m*v,z:ss*a,w:ss*b,R:ss},
      'U':{U:t**m,V:t**m*v,z:t*a,w:t*b,R:t*c}}
    for chart,sub in substitutions.items():
        factor=t**8 if chart=='U' else ss**8
        assert s.expand(f.subs(sub)-factor*expected[chart])==0
    assert s.gcd(C,s.diff(C,eta))==1
    bad=u*v-a**8-b**8+eta**2
    origin={q:0 for q in (u,v,a,b,eta)}
    assert bad.subs(origin)==0 and all(s.diff(bad,q).subs(origin)==0 for q in origin)
    return {'exact_strict_transforms':True,'simple_coefficient_roots':8,
      'double_zero_hostile_singular':True,'actual_octic_m':4,
      'interior_lines':16,'covered_distinguished_points':128,'endpoints_unresolved':8,
      'global_resolution_claimed':False,'central_Chow_nonvanishing_claimed':False}

def build():
    d={'schema':'Theory268InteriorSemistable-v1','fan':toric_packet(4),
       'weight_controls':[{'m':m,'cones':toric_packet(m)['maximal_cones']} for m in range(1,10)],
       'charts':chart_checks(),'automatic_promotions':0}
    install('theory268-hodge.json',json_data(d));print({'fan_cones':10,'checks':'passed'})

if __name__=='__main__':build()
