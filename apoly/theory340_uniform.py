"""Native ordinary augmented-splitting transport on cyclic principal parts.

Universal and actual infinite realization proofs: theory340-uniform.md.
"""
from copy import deepcopy
import theory329_completion as guard

BASELINE='e1264655d5101306ff0989996aa358b5b85b6a3a'
MODES=('transport-defect','gauge-square','loop-obstruction')

def fixture(mode='transport-defect'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal transport mode')
    return dict(schema='Theory340AugmentedSplittingTransportInput-v1',baseline=BASELINE,
      input_sort='AugmentedSplittingTransportInput',mode=mode,
      category='ordinary-A-modules-with-chosen-sections',
      realization='named-D_B-restriction-of-omega+1-comparison-arrows',
      choice='abstract-Baer-p-and-section-s;not-globally-executed',
      coefficient='A=F_ell[[x]];R_B=A/(x^B);module-linear-only',
      ell=3,B=2,f=dict(beta=[1,1],alpha=[2,0],h=[1,2]),
      g=dict(beta=[2,1],alpha=[1,1],h=[2,0]),
      gauges=[[1,0],[0,1],[2,1]],loop=dict(beta=[1,1],alpha=[1,0],h=[1,0]))

def add(a,b,ell):return [(x+y)%ell for x,y in zip(a,b)]
def neg(a,ell):return [(-x)%ell for x in a]
def mul(a,b,ell):
    B=len(a)
    return [sum(a[j]*b[n-j] for j in range(n+1))%ell for n in range(B)]
def compose(g,f,ell):
    return dict(beta=mul(g['beta'],f['beta'],ell),alpha=mul(g['alpha'],f['alpha'],ell),
      h=add(mul(g['beta'],f['h'],ell),mul(g['h'],f['alpha'],ell),ell))
def gauge(f,u,v,ell):
    return dict(beta=f['beta'][:],alpha=f['alpha'][:],
      h=add(add(f['h'],mul(f['beta'],u,ell),ell),neg(mul(v,f['alpha'],ell),ell),ell))
def action(f,k,v,ell):return add(mul(f['beta'],k,ell),mul(f['h'],v,ell),ell),mul(f['alpha'],v,ell)
def matrix(a,ell):
    B=len(a)
    return [[a[i-j] if i>=j else 0 for j in range(B)] for i in range(B)]
def block_matrix(f,ell):
    B=len(f['alpha']);b=matrix(f['beta'],ell);h=matrix(f['h'],ell);a=matrix(f['alpha'],ell)
    return [b[i]+h[i] for i in range(B)]+[[0]*B+a[i] for i in range(B)]

def loop_obstruction(f,ell):
    B=len(f['alpha']);c=add(f['beta'],neg(f['alpha'],ell),ell)
    r=next((i for i,x in enumerate(c) if x),B)
    low=f['h'][:r];solvable=not any(low);u=None
    if solvable:
        u=[0]*B
        for n in range(B-r):
            rhs=(-f['h'][r+n]-sum(c[r+j]*u[n-j] for j in range(1,n+1)))%ell
            u[n]=rhs*pow(c[r],-1,ell)%ell
        if any(gauge(f,u,u,ell)['h']):raise ArithmeticError('loop gauge solve')
    return dict(coefficient_difference=c,valuation=r,obstruction=low,
      section_preserving_gauge_exists=solvable,chosen_gauge=u,
      solution_torsor_dimension=r if solvable else None,
      solution_count=ell**r if solvable else 0,same_coefficient_action_loop=c==[0]*B,
      identity_action_loop=f['alpha']==f['beta']==[1]+[0]*(B-1))

def receive_packet(p):
    if type(p) is not dict:raise ValueError('literal augmented splitting packet')
    expected=fixture(p.get('mode'));variable={'ell','B','f','g','gauges','loop'}
    if set(p)!=set(expected) or any(type(p[k]) is not type(v) or p[k]!=v for k,v in expected.items() if k not in variable):
        raise ValueError('ordinary/module-linear/chosen-category guards')
    ell=guard.prime(p['ell']);B=guard.integer(p['B'],1,4)
    if ell>31:raise ValueError('literal finite prime cap')
    def poly(a):
        if type(a) is not list or len(a)!=B:raise ValueError('exact coefficient length')
        return [guard.integer(x,0,ell-1) for x in a]
    def arrow(a):
        if type(a) is not dict or set(a)!={'beta','alpha','h'}:raise ValueError('literal extension arrow')
        return {k:poly(a[k]) for k in ('beta','alpha','h')}
    f=arrow(p['f']);g=arrow(p['g']);loop=arrow(p['loop'])
    if type(p['gauges']) is not list or len(p['gauges'])!=3:raise ValueError('three chosen gauges')
    u,v,w=[poly(a) for a in p['gauges']]
    gf=compose(g,f,ell);left=compose(gauge(g,v,w,ell),gauge(f,u,v,ell),ell)
    right=gauge(gf,u,w,ell)
    if left!=right:raise ArithmeticError('actual gauge/transport square')
    return dict(accepted=True,analysis=dict(input=deepcopy(p),result=dict(
      output_sort='NativeAugmentedSplittingTransport',composite=gf,
      gauged_composite=left,direct_composite_gauge=right,
      actual_block_f=block_matrix(f,ell),actual_block_g=block_matrix(g,ell),
      actual_block_composite=block_matrix(gf,ell),loop=loop_obstruction(loop,ell),
      middle_gauge_cancels=True,End_A_dimension=B,End_k_dimension=B*B,
      global_Baer_retraction_or_section_executed=False,continuous_solid_or_canonical_claim=False,
      arbitrary_module_transport_proof='theory340-uniform.md;finite checks do not prove arbitrary class')),
      automatic_promotions=0)

execute=analyze=receive_packet
def certificate():return dict(schema='Theory340AugmentedSplittingTransportEvidence-v1',
  cases={m:receive_packet(fixture(m)) for m in MODES},
  authority='exact native finite restrictions + separately written ordinary-module proof',automatic_promotions=0)
