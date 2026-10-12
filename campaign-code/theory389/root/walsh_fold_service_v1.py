"""Finite cylinder character algebra and a literal nonlinear entropy coupling."""
import argparse,json,sys
from pathlib import Path
from math import comb
from sage.all import QQ,ZZ,matrix,vector,RealIntervalField
from cantor_chain_service_v1 import haar,expectation
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import encode,need,no_duplicates

def execute(z):
    need(type(z) is dict and set(z)=={'schema','depth','coarse_amplitude','detail_amplitude'},'exact Walsh fold fields')
    need(z['schema']=='WalshRetainedFoldInput-v1','WalshRetainedFoldInput-v1 required')
    N=z['depth'];need(type(N) is int and 2<=N<=6,'depth2..6')
    need(all(type(z[k]) is str and len(z[k])<=64 for k in ('coarse_amplitude','detail_amplitude')),'literal bounded rational amplitudes')
    a,b=QQ(z['coarse_amplitude']),QQ(z['detail_amplitude'])
    need(abs(a)<1 and abs(b)<1+a,'strictly positive four-cylinder density')
    n=2**N;A,_,_=haar(N)
    # Bit position N-k in the integer word is the kth geometric prefix bit.
    W=matrix(ZZ,n,n,lambda word,mask:(-1)**((word&mask).bit_count()))
    levels=[0 if mask==0 else N-((mask&-mask).bit_length()-1) for mask in range(n)]
    Es=[expectation(N,k) for k in range(N+1)]
    L=sum((16**k*(Es[k]-Es[k-1]) for k in range(1,N+1)),matrix(QQ,n))
    need(W.transpose()*W==n*matrix.identity(ZZ,n),'exact Walsh orthogonality')
    need(L*W==W*matrix.diagonal(QQ,[0 if k==0 else 16**k for k in levels]),'same hierarchical level eigenspaces')
    need(all(all(W[x,u]*W[x,v]==W[x,u^v] for x in range(n)) for u in range(n) for v in range(n)),'literal XOR multiplication')
    C=A.change_ring(QQ).inverse()*W
    need(all(x in ZZ for x in C.list()),'Walsh lattice lies in Haar synthesis lattice')
    smith=[abs(int(x)) for x in W.smith_form()[0].diagonal()]
    need(smith==[2**j for j in range(N+1) for _ in range(comb(N,j))],'tensor-character Smith form')
    idx=2**(N*n//2-(n-1));need(abs(C.det())==idx,'relative integral index')
    # Two masks with the same maximal prefix index but distinct Hamming weight.
    mask1=1;mask2=1|(1<<(N-1))
    need(levels[mask1]==levels[mask2]==N and mask1.bit_count()!=mask2.bit_count(),'hierarchy and Boolean-noise symbols differ')
    R=RealIntervalField(160)
    def F(x):return ((1+x)*(1+x).log()+(1-x)*(1-x).log())/2
    density=[1+a+b,1+a-b,1-a,1-a]
    entropy=sum((R(x)*R(x).log() for x in density),R(0))/4
    decomposition=F(R(a))+R(1+a)/2*F(R(b/(1+a)))
    need((entropy-decomposition).contains_zero(),'conditional entropy identity interval consistency')
    local_hessian=1/(2*(1+a));base_hessian=QQ(1)/2
    return dict(schema='WalshRetainedFoldResult-v1',status='checked',automatic_promotions=0,depth=N,walsh_synthesis=encode(W),walsh_levels=levels,haar_to_walsh_coordinates=encode(C),walsh_smith_invariants=smith,walsh_index=str(2**(N*n//2)),haar_index=str(2**(n-1)),walsh_in_haar_index=str(idx),character_product='chi_A chi_B = chi_(A xor B)',same_hierarchical_operator=True,noise_comparison=dict(masks=[mask1,mask2],hierarchical_levels=[N,N],boolean_hamming_weights=[1,2]),density=list(map(str,density)),entropy_enclosure=[str(entropy.lower()),str(entropy.upper())],conditional_decomposition_enclosure=[str(decomposition.lower()),str(decomposition.upper())],child_entropy_hessian_at_zero=str(local_hessian),same_hessian_at_coarse_zero=str(base_hessian),dirichlet_energy=str(16*a*a+128*b*b),native_composable=False,guards=['Walsh and Haar diagonalize the same declared hierarchy but preserve different integral lattices.','Boolean noise uses Hamming weight, not maximal prefix index.','The entropy identity is proved analytically; interval agreement is only a computational consistency check.','Conditional KL increments depend on the coarse mass; nonlinear response is not a fixed independent scale cost.','No original fold-generator or Hodge H1 map follows.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(out,sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)
if __name__=='__main__':main()
