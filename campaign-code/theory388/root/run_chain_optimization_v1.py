"""New constrained sections of the pinned addressed cube and source pilots."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json
import sys
from sage.all import QQ, matrix, vector

R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory387/root'))
from chain_metric_service_v1 import cancellation
from metric_profile_service_v1 import encode
from chain_optimum_service_v1 import optimize,positive_affine_minimum

HERE=Path(__file__).resolve().parent
def pin(path):
    raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def put(name,data):
    (HERE/name).write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
def M(x):return matrix(QQ,x)
def inp(degrees,small_degrees,D,d,G,p,i,h):
    return dict(schema='ChainSectionOptimizationInput-v1',degrees=degrees,small_degrees=small_degrees,
        boundary=encode(D),small_boundary=encode(d),metric=encode(G),projection=encode(p),
        inclusion=encode(i),homotopy=encode(h))

def source_instance(kappa,p=2,index=0):
    kappa=list(map(QQ,kappa));n=len(kappa);subsets=list(combinations(range(n),p))
    lam={I:sum(kappa[j] for j in I) for I in subsets}
    if not all(x>0 for x in lam.values()):raise ValueError('source positive p-sums required')
    B=matrix(QQ,[[int(j in I) for j in range(n)] for I in subsets])
    H0=B.transpose()*matrix.diagonal(QQ,[lam[I]**-2 for I in subsets])*B
    ds=[]
    for j in range(n):
        ds.append(0 if j==index else sum(1/(lam[tuple(sorted((*K,index)))]*lam[tuple(sorted((*K,j)))])
            for K in combinations([a for a in range(n) if a not in [index,j]],p-1)))
    H=H0+2*matrix.diagonal(QQ,ds)
    S=[sum(1/lam[I] for I in subsets if j in I) for j in range(n)]
    A=matrix(QQ,[[1]*n,S]);b=vector(QQ,[1,0])
    z,c=positive_affine_minimum(H,A,b)
    wrong,c0=positive_affine_minimum(H0,A,b)
    return dict(kappa=list(map(str,kappa)),p=p,index=index,full_metric=encode(H),
        constraints=encode(A),minimum=c['minimum'],minimizer=list(map(str,z)),
        certificate=c,omitted_spectral_terms_minimum=c0['minimum'],
        omitted_spectral_terms_changes_optimum=bool(wrong!=z or c0['minimum']!=c['minimum']))

def main():
    prior_path='campaign-code/theory387/root/native-cell-metric-v1.json'
    prior=json.loads((R/prior_path).read_text())
    labels=prior['cell_labels'];degrees=[x[0] for x in labels]
    D=M(prior['signed_boundary']);G=M(prior['declared_chain_metric'])
    stage=[];pfull=matrix.identity(QQ,D.nrows());ifull=pfull;hfull=matrix(QQ,D.nrows())
    Dcur,Gcur,degrees_cur,labels_cur=D,G,degrees,labels
    old=prior['unit_cancellations']
    locals_opt=[];global_opt=[]
    for k in range(3):
        if k<2:
            mu=labels_cur.index(old[k]['pivot_high_cell']);lo=labels_cur.index(old[k]['pivot_low_cell'])
        else:
            choices=[(a,b) for a in range(len(degrees_cur)) for b in range(len(degrees_cur))
                     if degrees_cur[a]==2 and degrees_cur[b]==1 and Dcur[b,a] in [1,-1]]
            assert choices;mu,lo=choices[0]
        out=cancellation(dict(schema='IntegralUnitChainMetricInput-v1',degrees=degrees_cur,
            boundary=encode(Dcur),metric=encode(Gcur),pivot_high=mu,pivot_low=lo))
        p,i,h=M(out['integral_projection']),M(out['integral_inclusion']),M(out['integral_homotopy'])
        d,Q=M(out['boundary']),M(out['metric']);sd=out['degrees']
        local_input=inp(degrees_cur,sd,Dcur,d,Gcur,p,i,h)
        local=optimize(local_input)
        hfull=hfull+ifull*h*pfull; pfull=p*pfull; ifull=ifull*i
        global_input=inp(degrees,sd,D,d,G,pfull,ifull,hfull)
        whole=optimize(global_input)
        assert M(whole['quotient_metric'])==Q
        stage.append(dict(stage=k+1,pivot_high=labels_cur[mu],pivot_low=labels_cur[lo],
            local=local,global_result=whole,global_projection=encode(pfull),
            global_inclusion=encode(ifull),global_homotopy=encode(hfull),
            remaining_cells=[labels_cur[a] for a in out['remaining_indices']],
            boundary=encode(d),metric=encode(Q)))
        locals_opt.append(M(local['optimal_chain_section']));global_opt.append(M(whole['optimal_chain_section']))
        put('chain-examples/stage'+str(k+1)+'-global-input-v1.json',global_input)
        put('chain-examples/stage'+str(k+1)+'-global-output-v1.json',whole)
        if k:
            composite=locals_opt[0]
            for T in locals_opt[1:]:composite=composite*T
            best=global_opt[-1];Qi=Q.inverse()
            gap=(Qi*(composite.transpose()*G*composite-best.transpose()*G*best)).trace()
            assert D*composite==composite*d and pfull*composite==matrix.identity(QQ,d.nrows())
            assert gap==(Qi*(composite-best).transpose()*G*(composite-best)).trace()>=0
            stage[-1]['sequential_optimal_section']=encode(composite)
            stage[-1]['sequential_equals_global']=bool(composite==best)
            stage[-1]['sequential_energy_gap']=str(gap)
        Dcur,Gcur,degrees_cur,labels_cur=d,Q,sd,stage[-1]['remaining_cells']
    # Adapted positive integral metric on the actual complete contraction.
    W=pfull.change_ring(__import__('sage.all',fromlist=['ZZ']).ZZ).right_kernel().basis_matrix().transpose()
    basis=ifull.augment(W)
    assert abs(basis.det())==1
    adapted=basis.inverse().transpose()*basis.inverse()
    changed=inp(degrees,degrees_cur,D,Dcur,adapted,pfull,ifull,hfull)
    adapted_result=optimize(changed)
    assert M(adapted_result['optimal_chain_section'])==ifull and adapted_result['integral_optimum']
    put('chain-examples/adapted-input-v1.json',changed)
    put('chain-examples/adapted-output-v1.json',adapted_result)
    # New source mechanism instance plus a changed dimension/curvature input.
    source=[source_instance([1,2,3]),source_instance([1,2,3,4],2,1)]
    hostile=[]
    for values in ([1,1,1],[-2,1,1]):
        try:source_instance(values)
        except ValueError as e:hostile.append(dict(kappa=values,status='guard-rejected',reason=str(e)))
        else:raise AssertionError('source hostile accepted')
    result=dict(schema='Theory388ChainOptimizationExperiment-v1',automatic_promotions=0,
        prior=pin(prior_path),stages=stage,adapted_metric=encode(adapted),adapted_result=adapted_result,
        adapted_basis_determinant=str(basis.det()),source_instances=source,source_hostiles=hostile,
        authority='Candidate exact computations and independent variational derivation; root admission follows skeptical review.',
        nonclaims=['Optimality is for the declared weighted trace objective, not Loewner order.',
            'Adapted metric is a changed retained choice, not the original physical metric.',
            'Integral homotopy and rational metric results alone do not produce a geometric collapse, equivariant cycle or a physical state map.'])
    put('chain-optimization-v1.json',result)
    print(json.dumps(dict(stages=[dict(stage=r['stage'],energy=r['global_result']['optimum_energy'],repair_gap=r['global_result']['repair_gap'],denominator=r['global_result']['optimum_denominator'],sequential_gap=r.get('sequential_energy_gap')) for r in stage],adapted_integral=adapted_result['integral_optimum'],source_minima=[s['minimum'] for s in source],hostiles=hostile)))

if __name__=='__main__':
    (HERE/'chain-examples').mkdir(exist_ok=True)
    main()
