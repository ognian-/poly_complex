"""Actual affine cofinal-filtration changes of an ordinary kernel splitting."""
from copy import deepcopy
import theory329_completion as guard
import theory330_completion as arithmetic
import theory335_uniform as old

BASELINE='9e06002200d13e8e014ff57dd8d13ed7409696e6'
MODES=('filtration-change','splitting-transport','eventual-equality')

def fixture(mode='filtration-change'):
    if mode not in MODES:raise ValueError('named filtration mode required')
    return dict(schema='Theory337FiltrationGaugeInput-v1',baseline=BASELINE,mode=mode,
      receiver='ordinary compact kernel split;cofinal inner filtration',
      coefficient='A=F_ell[[x]];D=direct-sum-inner-K/A',
      category='ordinary-abstract-A-section-modules',parameter='omega+1',
      topologies='D_u-global-discrete;D_w-coordinate-discrete;W_w-product-subspace',
      section='constant' if mode=='eventual-equality' else 'escape',
      ell=3,principal_part=[[-1,1]],constant_inner=3,
      phi=dict(slope=2,offset=0),psi=dict(slope=1,offset=0),chi=dict(slope=3,offset=1),
      point=2,outer_probes=[0,1,2,3,5])

def filtration(v):
    if type(v) is not dict or set(v)!={'slope','offset'}:raise ValueError('literal affine filtration')
    return dict(slope=guard.integer(v['slope'],1,4),offset=guard.integer(v['offset'],0,8))

def cutoff(f,r):return f['slope']*r+f['offset']

def value(d,section,constant_inner,n):
    if section=='constant':j=constant_inner
    elif n=='infinity':return []
    else:j=n
    return [dict(copy_index=j,terms=deepcopy(d))]

def projected(v,b):return [deepcopy(x) for x in v if x['copy_index']<=b]

def differences(v,fs,r,ell):
    ss=[projected(v,cutoff(f,r)) for f in fs]
    ts=[arithmetic._add(ss[0],ss[1],ell,-1),arithmetic._add(ss[1],ss[2],ell,-1),
        arithmetic._add(ss[0],ss[2],ell,-1)]
    if arithmetic._add(ts[0],ts[1],ell)!=ts[2]:raise ArithmeticError('native cocycle failed')
    return ss,ts

def receive_packet(p):
    if type(p) is not dict or p.get('mode') not in MODES:raise ValueError('literal filtration packet')
    expect=fixture(p['mode'])
    if set(p)!=set(expect):raise ValueError('exact native keys required')
    for k,v in expect.items():
        if type(v) is str and k!='section' and (type(p[k]) is not str or p[k]!=v):
            raise ValueError('declared receiver/category/topology required')
    if p['section'] not in ('constant','escape'):raise ValueError('exact entire section formula required')
    ell=guard.prime(p['ell']);d=old._principal(p['principal_part'],ell)
    ci=guard.integer(p['constant_inner'],0,32)
    fs=[filtration(p[k]) for k in ('phi','psi','chi')]
    n=p['point']
    if type(n) is not str or n!='infinity':n=guard.integer(n,0,128)
    rs=old._probes(p['outer_probes']);v=value(d,p['section'],ci,n);rows=[];witnesses=[]
    for r in rs:
        ss,ts=differences(v,fs,r,ell)
        y=[dict(copy_index=0,terms=deepcopy(d))] if n==r else []
        native=arithmetic._add(y,ss[1],ell)
        yphi=arithmetic._add(y,ts[0],ell,-1)
        rebuilt=arithmetic._add(yphi,ss[0],ell)
        if rebuilt!=native:raise ArithmeticError('actual splitting-coordinate transport failed')
        rows.append(dict(outer=r,point=n,cutoffs=[cutoff(f,r) for f in fs],
          splittings=ss,tau_phi_psi=ts[0],tau_psi_chi=ts[1],tau_phi_chi=ts[2],
          support_coordinate_psi=y,support_coordinate_phi=yphi,
          native_kernel_row=native,rebuilt_kernel_row=rebuilt,coordinate_transport_checked=True,
          cocycle_checked=True))
        a,b=[cutoff(f,r) for f in fs[:2]]
        if p['section']=='escape' and a!=b:
            wn=max(a,b);wv=value(d,'escape',ci,wn);ws,wt=differences(wv,fs,r,ell)
            assert wt[0]
            witnesses.append(dict(outer=r,point=wn,splittings=ws[:2],difference=wt[0]))
    nonzero=p['section']=='escape' and fs[0]!=fs[1]
    constant_bound=max(0,ci-min(f['offset'] for f in fs))
    return dict(schema='Theory337FiltrationGaugeReceipt-v1',input=deepcopy(p),result=dict(
      point_checks=rows,nonzero_row_witnesses=witnesses,
      actual_splittings='j_phi[c]=[(P_phi(r)c)_r];eventual-value projection is identity',
      correction='tau_phi,psi[c]=[S_phi(c)-S_psi(c)] in Y/Wu',
      pair_kernel_difference_nonzero=nonzero,
      verdict_authority='written entire affine/escape proof;not sampled quotient inference',
      affine_eventual_equality=fs[0]==fs[1],
      all_three_cocycle='tau_phi,psi+tau_psi,chi=tau_phi,chi on every row',
      coordinate_transport='(y,c)_psi maps to (y-tau_phi,psi(c),c)_phi',
      compact_pullback_natural=True,arbitrary_pullback_faithful=False,
      constant_pullback_kills_correction=True,
      constant_section_uniform_zero_after=constant_bound if p['section']=='constant' else None,
      finite_samples_decide_general_filtration=False,solid_adapter_supplied=False),automatic_promotions=0)

def certificate():
    cases={m:receive_packet(fixture(m)) for m in MODES}
    p=fixture();p['phi']=dict(slope=1,offset=1)
    cases['bounded-shift-nonzero']=receive_packet(p)
    p=fixture();p['phi']=deepcopy(p['psi'])
    cases['identical-filtration-zero']=receive_packet(p)
    return dict(schema='Theory337FiltrationGaugeEvidence-v1',cases=cases,automatic_promotions=0)
