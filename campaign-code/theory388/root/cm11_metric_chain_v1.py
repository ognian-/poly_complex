"""Actual enlarged CM11 divisor lattice: C5, metric splitting, integral chains."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from sage.all import QQ,ZZ,matrix,block_matrix,vector,lcm
from chain_optimum_service_v1 import optimize

R=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory387/root'))
from metric_profile_service_v1 import encode,psd_rank

def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,d):(HERE/p).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')

def main():
    path='campaign-code/theory388/geometry/CM11-integral-composition-v1.json'
    frozen=pin(path);z=json.loads((R/path).read_text())
    G=matrix(QQ,z['norm_gram']);F=matrix(ZZ,z['norm_action']).transpose();n=25
    I=matrix.identity(ZZ,n);N=sum((F**a for a in range(5)),matrix(ZZ,n))
    assert F**5==I and F.transpose()*G*F==G
    psd_rank(G,strict=True)
    K=(F-I).right_kernel().basis_matrix().transpose()
    A=N.right_kernel().basis_matrix().transpose()
    B=K.augment(A)
    assert K.ncols()==5 and A.ncols()==20 and abs(B.det())==3125
    assert K.transpose()*G*A==0
    p=(K.transpose()*G*K).inverse()*K.transpose()*G
    Reynolds=N/5
    assert K*p==Reynolds and p*K==matrix.identity(QQ,5) and p*F==p
    assert lcm(q.denominator() for q in p.list())==5
    S,U,V=K.smith_form()
    assert [S[j,j] for j in range(5)]==[1]*5
    p0=V*U[:5,:]
    assert p0*K==matrix.identity(ZZ,5)
    cocycles=[p0*F**a-p0 for a in range(5)]
    assert all(c*K==0 for c in cocycles)
    assert all(cocycles[(a+b)%5]==cocycles[a]*F**b+cocycles[b] for a in range(5) for b in range(5))
    coboundary_witness=5*(p0-p)
    assert all(q in ZZ for q in coboundary_witness.list()) and coboundary_witness*K==0
    assert coboundary_witness*F-coboundary_witness==5*cocycles[1]
    assert cocycles[1]!=0
    bad=next((a,b) for a in range(5) for b in range(n) if p[a,b] not in ZZ)
    W=p0.right_kernel().basis_matrix().transpose();C=K.augment(W)
    assert abs(C.det())==1
    G0=C.inverse().transpose()*C.inverse()
    Gavg=sum(((F**a).transpose()*G0*F**a for a in range(5)),matrix(QQ,n))
    assert all(q in ZZ for q in G0.list()+Gavg.list())
    assert F.transpose()*G0*F!=G0 and F.transpose()*Gavg*F==Gavg
    assert (K.transpose()*G0*K).inverse()*K.transpose()*G0==p0
    assert (K.transpose()*Gavg*K).inverse()*K.transpose()*Gavg==p
    # Literal two-term C5 coefficient complex C1=L --F-I--> C0=L.
    d1=F-I;S1,U1,V1=d1.smith_form();rank=d1.rank()
    nonzero=[S1[j,j] for j in range(rank)]
    assert rank==20 and nonzero==[1]*20
    keep=list(range(rank,n));q0=U1.matrix_from_rows(keep);i0=U1.inverse().matrix_from_columns(keep)
    q1=V1.inverse().matrix_from_rows(keep);i1=V1.matrix_from_columns(keep)
    split=matrix.diagonal(QQ,[1]*rank+[0]*(n-rank))
    hh=V1*split*U1
    D=block_matrix(QQ,[[matrix(QQ,n),d1],[matrix(QQ,n),matrix(QQ,n)]])
    proj=block_matrix(QQ,[[q0,matrix(QQ,5,n)],[matrix(QQ,5,n),q1]])
    inc=block_matrix(QQ,[[i0,matrix(QQ,n,5)],[matrix(QQ,n,5),i1]])
    hom=block_matrix(QQ,[[matrix(QQ,n),matrix(QQ,n)],[hh,matrix(QQ,n)]])
    metric=block_matrix(QQ,[[G,matrix(QQ,n)],[matrix(QQ,n),G]])
    zero=matrix(QQ,10)
    assert D*hom+hom*D==matrix.identity(QQ,50)-inc*proj
    assert D*inc==0 and proj*D==0 and proj*inc==matrix.identity(QQ,10)
    request=dict(schema='ChainSectionOptimizationInput-v1',degrees=[0]*25+[1]*25,
        small_degrees=[0]*5+[1]*5,boundary=encode(D),small_boundary=encode(zero),metric=encode(metric),
        projection=encode(proj),inclusion=encode(inc),homotopy=encode(hom))
    result=optimize(request)
    T=matrix(QQ,result['optimal_chain_section'])
    g=block_matrix(QQ,[[F,matrix(QQ,n)],[matrix(QQ,n),F]])
    assert g*T==T
    expected_low=G.inverse()*q0.transpose()*(q0*G.inverse()*q0.transpose()).inverse()
    assert T[:25,:5]==expected_low and T[25:,5:]==i1
    assert lcm(q.denominator() for q in expected_low.list())==5
    fixed_period=q0*K
    assert abs(fixed_period.det())==3125 and all(x in ZZ for x in fixed_period.list())
    put('chain-examples/cm11-cyclic-input-v1.json',request)
    put('chain-examples/cm11-cyclic-output-v1.json',result)
    assert pin(path)==frozen
    put('cm11-metric-chain-v1.json',dict(schema='Theory388CM11MetricChain-v1',automatic_promotions=0,
        actual_divisor_input=frozen,column_action=encode(F),positive_rosati_gram=encode(G),
        fixed_basis=encode(K),augmentation_basis=encode(A),fixed_augmentation_index=3125,
        fixed_projection=encode(p),reynolds=encode(Reynolds),projection_denominator=5,
        nonintegrality_witness=dict(row=bad[0],column=bad[1],value=str(p[bad])),
        integral_retraction=encode(p0),retained_choice_cocycle=[encode(c) for c in cocycles],
        five_times_cocycle_coboundary=encode(coboundary_witness),cocycle_exact_order=5,
        adapted_integral_metric=encode(G0),averaged_integral_metric=encode(Gavg),
        adapted_metric_is_C5_invariant=False,averaged_metric_recovers_nonintegral_projection=True,
        cyclic_differential_smith=[int(q) for q in nonzero]+[0]*5,
        cyclic_homology_ranks=[5,5],cyclic_homology_torsion=[],
        fixed_vectors_to_coinvariant_periods=encode(fixed_period),
        fixed_to_coinvariant_smith=[int(x) for x in fixed_period.smith_form()[0].diagonal()],
        optimum_equivariant=True,optimum_low_section_denominator=5,
        cyclic_optimization=result,
        interpretation='The actual coefficient complex has free integral homology and an integral nonequivariant contraction. Its unique declared metric-optimal chain section is C5 fixed but has denominator5 in degree0. No equivariant integral section of the coinvariant map exists; every fixed vector has periods in an index5^5 sublattice.',
        authority='Candidate exact local computation and group-cocycle argument; independent review required.',
        nonclaims=['This is the literal C5 coefficient complex of the actual enlarged divisor lattice, not a cellular model of the variety or a Chow complex.','Neither the metric splitting nor free homology proves full NS saturation or Chow descent.']))
    print(json.dumps(dict(fixed_augmentation_index=3125,cocycle_order=5,cyclic_rank=int(rank),
        integral_homology=[5,5],fixed_coinvariant_smith=[int(x) for x in fixed_period.smith_form()[0].diagonal()],
        energy=result['optimum_energy'],repair_gap=result['repair_gap'],optimal_denominator=result['optimum_denominator'])))

if __name__=='__main__':main()
