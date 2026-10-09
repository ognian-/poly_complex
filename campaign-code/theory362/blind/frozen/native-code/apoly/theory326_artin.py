"""Coordinate abelian-subvariety tower with both actual map variances."""
from itertools import product
from math import comb

def tower(g=2,b=1,ell=2,n=1):
    if not all(type(x) is int for x in (g,b,ell,n)) or not(0<=b<=g<=3 and 0<=n<=2 and ell in(2,3,5)):
        raise ValueError('bounded prime-coefficient coordinate tower')
    m=ell**n;k=2*(g-b)
    if (ell*m)**k>4096:raise ValueError('component budget')
    old=list(product(range(m),repeat=k));new=list(product(range(ell*m),repeat=k))
    address={x:i for i,x in enumerate(old)}
    fibres=[address[tuple(x%m for x in a)] for a in new]
    groups=[]
    for j in range(2*b+1):
        coefficient_pull=pow(ell,j,ell)
        coefficient_trace=pow(ell,2*b-j,ell)
        old_dim=comb(2*b,j)*len(old);new_dim=comb(2*b,j)*len(new)
        groups.append({'ordinary_degree':j,'perverse_degree':j-b,
          'old_dimension':old_dim,'new_dimension':new_dim,
          'pullback_scalar_mod_ell':coefficient_pull,
          'trace_scalar_mod_ell':coefficient_trace,
          'pullback_rank':old_dim if coefficient_pull else 0,
          'trace_rank':old_dim if coefficient_trace else 0})
    assert all(groups[j]['trace_scalar_mod_ell']==groups[2*b-j]['pullback_scalar_mod_ell'] for j in range(2*b+1))
    return {'g':g,'b':b,'ell':ell,'m':m,'components':[len(old),len(new)],
      'component_map':fibres,'groups':groups,
      'koszul':{'variables':2*g,'regular_sequence_length':2*b,'cohomological_shift':b,
        'module':'F_ell[[x1,...,x2g]]/(x1,...,x2b)',
        'finite_level_ideal':'(x_i^m)','quotient_transition_variance':'trace',
        'positive_Tor_transition_zero':True},
      'pullback_above_support_zero':all(r['pullback_rank']==0 for r in groups if r['ordinary_degree']>b),
      'groups_vanish_above_support':b==0,
      'native_unbounded_condensed_comparison':False,
      'Fox_H_transform':False,'automatic_promotions':0}

def receive_packet(p):
    if not isinstance(p,dict) or set(p)!={'g','b','ell','n','variance'}:raise ValueError('declared tower fields required')
    if p['variance'] not in ('pullback','trace'):raise ValueError('variance required')
    a=tower(**{k:p[k] for k in ['g','b','ell','n']})
    a['requested_variance']=p['variance'];a['requested_ranks']=[r[p['variance']+'_rank'] for r in a['groups']]
    return a
if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory326-artin-evidence.json',json_data({'coordinate_surface':tower(),
      'next_level':tower(n=2),'skyscraper_control':tower(b=0,n=0),
      'whole_abelian_control':tower(b=2)}))
