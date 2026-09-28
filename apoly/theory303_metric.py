"""Exact optimal probe in an equal-stiffness model; no noisy extraction claim."""
import sympy as s
from theory301_metric import positive

def optimal_equal_stiffness(m,a=1):
    if type(m)!=int or m<2:raise ValueError('at least two consecutive addressed codes required')
    a=positive(a);r=s.sqrt(m*(m-1))
    epsilon=1/r;gap=a/(2*m-1+2*r)
    return {'codes':tuple(range(1,m+1)),'stiffness':a,'epsilon':epsilon,'minimal_gap':gap,
      'receiver':'all stiffnesses equal a, addressed codes1..m','criterion':'maximize smallest pole separation',
      'not_claimed':['best noisy inverse','unknown incidence','optimal total experimental cost'],'automatic_promotions':0}

def receipt():
    e=s.symbols('e',positive=True);rows=[]
    for m in range(2,9):
        p=optimal_equal_stiffness(m);f=e/((1+(m-1)*e)*(1+m*e))
        assert s.simplify(s.diff(f,e).subs(e,p['epsilon']))==0
        assert s.simplify(f.subs(e,p['epsilon'])-p['minimal_gap'])==0
        rows.append({k:str(v) for k,v in p.items() if k in ('epsilon','minimal_gap')})
    return {'schema':'Theory303ProbeDesign-v1','uniform_negative_axis_bound':'199*epsilon/196',
      'fixed_geometry_distance':'3/7','optimal_models_m2_through8':rows,
      'authority':'written all-m equal-stiffness theorem and exact bounded symbolic checks','automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory303-metric.json',json_data(receipt()))
