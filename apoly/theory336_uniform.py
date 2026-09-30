"""Finite-factor entire approximation formulas, with two retained producers."""
from copy import deepcopy
import theory335_uniform as old
import theory329_completion as arithmetic_guard
import theory330_completion as arithmetic
import theory334_uniform as product

BASELINE='3ce7f0e559c0edfaf59bebc8e2f060825c047b4e'
MODES=('weighted-lift','producer-interaction','one-factor-control')

def fixture(mode='weighted-lift'):
    if mode not in MODES:raise ValueError('named finite-factor mode required')
    return dict(schema='Theory336FiniteFactorInput-v1',baseline=BASELINE,mode=mode,
      receiver='ordinary compact section comparison;marked finite coordinate factor',
      coefficient='A=F_ell[[x]];D=direct-sum-inner-K/A',category='ordinary-abstract-A-section-modules',
      parameter='T=(omega+1)^omega',topologies='D_u-global-discrete;D_w-coordinate-discrete',
      authority='entire entered formula;point receipts not quotient decision',ell=3,
      coordinates=[0] if mode=='one-factor-control' else [0,1],
      factors=[dict(weights=[1] if mode=='one-factor-control' else [1,1],offset=0,terms=[[-1,1]])],
      product_point=dict(prefix=[3,0],tail=dict(kind='infinity')),outer_probes=[0,1,2,3,5])

def read(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:raise ValueError('literal finite-factor mode')
    expected=fixture(packet['mode'])
    if set(expected)!=set(packet):raise ValueError('exact native keys required')
    for k,v in expected.items():
        if type(v) is str and packet[k]!=v:raise ValueError('declared topology/category/carrier required')
    ell=arithmetic_guard.prime(packet['ell'])
    cs=packet['coordinates']
    if type(cs) is not list or not 1<=len(cs)<=4:raise ValueError('one to four marked coordinates')
    cs=[arithmetic_guard.integer(x,0,8) for x in cs]
    if len(set(cs))!=len(cs):raise ValueError('distinct marked coordinates')
    fs=packet['factors']
    if type(fs) is not list or not 1<=len(fs)<=4:raise ValueError('one to four factors')
    out=[]
    for f in fs:
        if type(f) is not dict or set(f)!=set(('weights','offset','terms')):raise ValueError('literal factor required')
        if type(f['weights']) is not list or len(f['weights'])!=len(cs):raise ValueError('weight dimension')
        out.append(dict(weights=[arithmetic_guard.integer(w,1,8) for w in f['weights']],
          offset=arithmetic_guard.integer(f['offset'],0,32),terms=old._principal(f['terms'],ell)))
    if len({f['offset'] for f in out})!=len(out):raise ValueError('distinct origin offsets')
    if packet['mode']=='producer-interaction' and (cs!=[0,1] or out!=[dict(weights=[1,1],offset=0,terms=[[-1,1]])]):
        raise ValueError('nonzero-kernel witness is scoped to entered two-coordinate unit factor')
    if packet['mode']=='one-factor-control' and (len(cs)!=1 or len(out)!=1 or out[0]['weights']!=[1] or out[0]['offset']!=0):
        raise ValueError('one-factor exact equality guard')
    return ell,cs,out

def values(fs,ns,r,ell):
    q=[];bound=(1+max(sum(f['weights']) for f in fs))*r+max(f['offset'] for f in fs)
    if any(n=='infinity' for n in ns):return q,[],[],[],[],bound
    for f in fs:
        j=r+f['offset']+sum(w*n for w,n in zip(f['weights'],ns))
        q=arithmetic._add(q,[dict(copy_index=j,terms=deepcopy(f['terms']))],ell)
    box=deepcopy(q) if all(n<=r for n in ns) else []
    proj=[deepcopy(v) for v in q if v['copy_index']<=bound]
    wb=arithmetic._add(q,box,ell,-1);wp=arithmetic._add(q,proj,ell,-1)
    return q,box,proj,wb,wp,bound

def receive_packet(packet):
    ell,cs,fs=read(packet);point=product.read_point(packet['product_point'])
    ns=[product.point_coordinate(point,c) for c in cs];rows=[]
    for r in old._probes(packet['outer_probes']):
        q,box,proj,wb,wp,b=values(fs,ns,r,ell)
        y=arithmetic._add(proj,box,ell,-1)
        assert arithmetic._add(box,wb,ell)==q==arithmetic._add(proj,wp,ell)
        rows.append(dict(outer=r,parameters=ns,bound=b,q=q,box_lift=box,projection_lift=proj,
          box_residual=wb,projection_residual=wp,producer_difference=y,decompositions_checked=True))
    witnesses=[]
    if packet['mode']=='producer-interaction':
        for r in old._probes(packet['outer_probes']):
            if r<1:continue
            q,box,proj,wb,wp,b=values(fs,[r+1,0],r,ell)
            assert not box and proj==q and q and 2*r+1<=b
            witnesses.append(dict(outer=r,parameters=[r+1,0],inner=2*r+1,bound=b,
              box=box,projection=proj,nonzero_difference=True))
    if packet['mode']=='one-factor-control':assert all(not x['producer_difference'] for x in rows)
    return dict(schema='Theory336FiniteFactorReceipt-v1',input=deepcopy(packet),result=dict(
      point_checks=rows,nonzero_row_witnesses=witnesses,
      entire_formula='q_r=sum_l e_(r+c_l+sum_j w_lj n_j)a_l;zero if any n_j=infinity',
      box_producer='u_r=q_r if all n_j<=r;zero otherwise',
      projection_producer='u_r=P_((1+max_l sum_j w_lj)r+max_l c_l) q_r',
      both_lifts_native=True,target_class_nonzero=True,
      kernel_summand='Y/Wu;eventual value zero',
      nonzero_kernel_difference=True if packet['mode']=='producer-interaction' else False if packet['mode']=='one-factor-control' else None,
      kernel_difference_status='proved-nonzero' if packet['mode']=='producer-interaction' else 'proved-zero' if packet['mode']=='one-factor-control' else 'not-adjudicated-in-general',
      nonzero_authority='written all-r varying-point proof;only specified two-coordinate factor',
      one_factor_equality=True if packet['mode']=='one-factor-control' else None,
      natural_pullback='actual continuous compact parameter map;constant pullback can kill kernel',
      finite_checks_decide_infinite_quotient=False,solid_adapter_supplied=False),automatic_promotions=0)

def certificate():return dict(schema='Theory336FiniteFactorEvidence-v1',families={m:receive_packet(fixture(m)) for m in MODES},automatic_promotions=0)
