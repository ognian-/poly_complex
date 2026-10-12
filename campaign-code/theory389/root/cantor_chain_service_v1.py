"""Exact retained finite cylinder complex, with rational Haar and integral choices."""
import argparse, json, sys
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import encode, need, no_duplicates

def expectation(depth, level):
    n=2**depth;s=2**(depth-level)
    return matrix(QQ,n,n,lambda a,b:QQ(1)/s if a//s==b//s else 0)

def haar(depth, anchored=False):
    n=2**depth;cols=[vector(ZZ,[1]*n)];levels=[0];addresses=['']
    for k in range(1,depth+1):
        block=2**(depth-k+1);half=block//2
        for w in range(2**(k-1)):
            cols.append(vector(ZZ,[int(w*block+half<=j<(w+1)*block) if anchored else int(w*block<=j<w*block+half)-int(w*block+half<=j<(w+1)*block) for j in range(n)]))
            levels.append(k);addresses.append(format(w,'0'+str(k-1)+'b') if k>1 else '')
    return matrix(ZZ,cols).transpose(),levels,addresses

def execute(z):
    need(type(z) is dict and set(z)=={'schema','depth','coefficient','retained_detail'},'exact finite Cantor input fields')
    need(z['schema']=='RetainedCantorChainInput-v1','RetainedCantorChainInput-v1 required')
    N=z['depth'];need(type(N) is int and 1<=N<=6,'depth1..6')
    need(z['coefficient']=='Q','orthogonal Haar comparison requires Q; integral indices are reported, not inverted over Z')
    need(z['retained_detail'] is True,'all genuine degree-zero detail must be retained')
    n=2**N;I=matrix.identity(QQ,n);A,levels,addresses=haar(N);U,_,_=haar(N,True)
    G=I/n;inverse=A.change_ring(QQ).inverse();Es=[expectation(N,k) for k in range(N+1)]
    Ds=[Es[0]]+[Es[k]-Es[k-1] for k in range(1,N+1)]
    B=(-I).stack(I);E0s=[matrix.block_diagonal(E,E) for E in Es]
    need(all(B*E==E0*B for E,E0 in zip(Es,E0s)),'graded boundary/expectation commutation')
    need(all(E*E==E and E.transpose()*G==G*E for E in Es),'weighted conditional projections')
    need(all(Es[a]*Es[b]==Es[min(a,b)] for a in range(N+1) for b in range(N+1)),'tower law')
    need(all(Ds[a]*Ds[b]==(Ds[a] if a==b else 0) for a in range(N+1) for b in range(N+1)),'orthogonal levels')
    L=sum((16**k*Ds[k] for k in range(1,N+1)),matrix(QQ,n))
    need(inverse*L*A==matrix.diagonal(QQ,[0 if k==0 else 16**k for k in levels]),'exact scale diagonalization')
    snf=[abs(int(x)) for x in A.smith_form()[0].diagonal()]
    expected=[2**j for j in range(N) for _ in range(2**(N-j-1))]+[2**N]
    need(snf==expected and abs(A.det())==2**(n-1),'full integral Smith lattice')
    need(abs(U.det())==1,'chosen-child integral basis')
    R=matrix(QQ,n,n//2,lambda a,b:int(a//2==b));Gcoarse=matrix.identity(QQ,n//2)/(n//2)
    adj=Gcoarse.inverse()*R.transpose()*G
    need(adj==R.transpose()/2 and adj*R==matrix.identity(QQ,n//2),'refinement weighted adjoint')
    need(R*adj==Es[-2],'average versus replication')
    need(B.transpose()*matrix.block_diagonal(G,G)*B==2*G,'incidence Laplacian remains scalar2')
    need(B.rank()==n,'independent interval boundaries')
    h=A.column(2) if N>=2 else A.column(1)
    square=vector(QQ,[x*x for x in h]);sqcoords=inverse*square
    return dict(schema='RetainedCantorChainResult-v1',status='checked',automatic_promotions=0,depth=N,cylinder_count=n,coefficient='Q',haar_synthesis=encode(A),haar_analysis=encode(inverse),levels=levels,addresses=addresses,weighted_haar_gram=encode(A.transpose()*G*A),smith_invariants=snf,index=str(2**(n-1)),chosen_child_synthesis=encode(U),chosen_child_determinant=str(U.det()),expectations=[encode(E) for E in Es],hierarchical_operator=encode(L),boundary=encode(B),refinement=encode(R),weighted_refinement_adjoint=encode(adj),all_graded_scale_identities=True,homology=dict(H0_rank=n,H1_rank=0,constant_only_rank=1,lost_H0_rank=n-1,detail_acyclic=False),nonlinear_square=dict(input_column=2 if N>=2 else 1,haar_coefficients=list(map(str,sqcoords)),detail_not_subalgebra=True),spectral_multiplicities=[2**(k-1) for k in range(1,N+1)],incidence_laplacian='2I',native_composable=False,authority='Exact finite construction; infinite domains, original generators and cycle realization require separate operands.',guards=['Haar inverse is rational; the integral lattice index is retained.','The anchored integral basis chooses a child and is not the symmetric orthogonal splitting.','Dropping detail loses actual H0.','The hierarchical operator is additional structure, not B*B.','Nonlinear products can couple scales.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:
        z=json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates)
        out=execute(z)
    except (ValueError,TypeError,KeyError) as e:
        out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(out,sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)
if __name__=='__main__':main()
