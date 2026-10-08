"""Support-preserving finite divisibility; abstract split is written existence."""
from copy import deepcopy
import theory329_completion as guard
import theory330_completion as arithmetic

BASELINE='3355aa3a12d488787c5e0efb7a75437ddb0d9ece'
MODES=('divisibility','abstract-split','comparison-complex')

def fixture(mode='abstract-split'):
    if mode not in MODES:raise ValueError('named ordinary divisibility mode')
    return dict(schema='Theory338OrdinarySplitInput-v1',baseline=BASELINE,mode=mode,
      input_sort='OrdinaryComparisonDivisibilityInput',category='ordinary-abstract-A-modules',
      parameter='compact-T;onto-only-for-declared-omega+1',
      coefficient='A=F_ell[[x]];D=direct-sum-inner-K/A',
      topologies='D_u-global-discrete;D_w-coordinate-discrete;W_w-product-subspace',
      choice='abstract-Baer-Zorn;no-selected-continuous-solid-or-canonical-section',
      ell=3,division_power=2,
      vector=[dict(copy_index=0,terms=[[-1,1],[-3,2]]),dict(copy_index=2,terms=[[-2,1]])])

def shift(v,n):
    return [dict(copy_index=r['copy_index'],terms=[[e-n,c] for e,c in r['terms']]) for r in v]

def times_x(v,n):
    return [dict(copy_index=r['copy_index'],terms=[[e+n,c] for e,c in r['terms'] if e+n<0])
            for r in v if any(e+n<0 for e,c in r['terms'])]

def receive_packet(p):
    if type(p) is not dict or p.get('mode') not in MODES:raise ValueError('literal ordinary split input')
    exp=fixture(p['mode']);variable={'ell','division_power','vector'}
    if set(p)!=set(exp) or any(type(p[k]) is not type(v) or p[k]!=v for k,v in exp.items() if k not in variable):
        raise ValueError('ordinary/category/choice/topology guards')
    ell=guard.prime(p['ell']);n=guard.integer(p['division_power'],1,8)
    v=arithmetic._rows(p['vector'],ell,negative=True);root=shift(v,n)
    back=times_x(root,n)
    if back!=v:raise ArithmeticError('actual Laurent division failed')
    d=[dict(copy_index=0,terms=[[-1,1]])]
    left=shift(times_x(d,1),1);right=times_x(shift(d,1),1)
    if left==right:raise ArithmeticError('missing A-linearity obstruction')
    return dict(accepted=True,analysis=dict(input=deepcopy(p),result=dict(
      output_sort='NativeOrdinaryAbstractComparisonSplit',vector=v,division_preimage=root,
      multiplied_back=back,copy_support_preserved=True,
      Rx_A_linearity_hostile=dict(d=d,Rx_xd=left,x_Rx_d=right,A_linear=False),
      modules_divisible='Xu,Xw,Wu,Ww,Y,Hu,Hw,Y/Wu,Xw/Xu,ImF',
      injectivity_authority='written-DVR-principal-ideal-Baer-and-Zorn-proof;not-finite-divisibility-test',
      kernel_split='kerF=(Y/Wu) direct-sum (Xw/Xu);inherited actual compact proof',
      abstract_normal_form='Hu=kerF+ImF;Hw=ImF+cokerF;F(k,i)=(i,0);chosen-abstract-A-linear-isomorphisms',
      comparison_complex='degree0 kerF;degree1 cokerF;contractible ImF--Id-->ImF',
      omega_plus_one_onto=True,general_compact_onto_guaranteed=False,
      chosen_infinite_A_linear_comparison_section_constructed=False,
      Rx_descends_as_k_linear_quotient_operator=True,
      Rx_is_A_linear_quotient_section=False,
      Rx_nonlinearity_scope='nonempty-T;zero-quotients-at-empty-T-are-excepted',
      canonical_effective_continuous_solid_or_unbounded_split=False)),automatic_promotions=0)

execute=analyze=receive_packet
def certificate():
    return dict(schema='Theory338OrdinarySplitEvidence-v1',cases={m:receive_packet(fixture(m)) for m in MODES},
      authority='finite-companion-plus-separately-written-abstract-proof',automatic_promotions=0)
