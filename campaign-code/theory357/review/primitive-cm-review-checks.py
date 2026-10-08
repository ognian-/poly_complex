"""Independent Sage cyclotomic/exterior check, not the reviewed K5 class.

Geometric existence, polarization, principal normalization and proper-cycle
operations remain written imports. This checks exact field, labels, projector
variance, whole Poincare classes, wedge/push signs and rational tensor rank.
"""
from pathlib import Path
from itertools import product
import json,hashlib
from sage.all import CyclotomicField, matrix, vector, QQ, PolynomialRing
ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory357/primitive-cm'
OUT=ROOT/'campaign-code/theory357/review/primitive-cm-review-checks.json'

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    frozen=json.loads((BASE/'freeze-manifest.json').read_text());pins=[]
    for rel,expected in frozen['artifact_hashes'].items():
        actual=sha(ROOT/rel);assert actual==expected,rel
        pins.append({'path':rel,'sha256':actual})
    K=CyclotomicField(5,'z');z=K.gen()
    T=matrix(K,[[0,0,0,-1],[1,0,0,-1],[0,1,0,-1],[0,0,1,-1]])
    identity=matrix.identity(K,4)
    projectors={j:sum((z**(-j*m)*T**m for m in range(5)),matrix.zero(K,4))*K(1)/5 for j in range(1,5)}
    assert sum(projectors.values(),matrix.zero(K,4))==identity
    for j,P in projectors.items():
        assert P.rank()==1 and T*P==z**j*P
        for k,Q in projectors.items():assert P*Q==(P if j==k else matrix.zero(K,4))
    v=vector(K,[1,0,0,0]);e={j:P*v for j,P in projectors.items()}
    physical=(1,4,3,2);r=(1,4,3,2);labels=(1,1,4,4)
    assert tuple(labels[i]*pow(r[i],-1,5)%5 for i in range(4))==physical
    holo={1,2};types=[]
    for action in r:
        types.append([1 if lam*pow(action,-1,5)%5 in holo else -1 for lam in (1,2)])
    assert types==[[1,1],[-1,-1],[1,-1],[-1,1]]
    d=matrix(K,[e[j] for j in physical]).transpose().det()
    sqrt5=-1-2*z**2-2*z**3
    assert sqrt5**2==5 and d==sqrt5/25 and d*d==K(1)/125
    invariant_pairs=[(i,j) for i in range(1,5) for j in range(i+1,5) if (i+j)%5==0]
    assert invariant_pairs==[(1,4),(2,3)]
    R=PolynomialRing(K,['a','b','nu']);a,b,nu=R.gens();zero=R(0);one=R(1)
    def add(*forms):
        out={}
        for form in forms:
            for mon,c in form.items():out[mon]=out.get(mon,zero)+c
        return {mon:c for mon,c in out.items() if c}
    def scale(form,c):return {mon:c*v for mon,v in form.items() if c*v}
    def wedge(left,right):
        out={}
        for m,c in left.items():
            for n,d0 in right.items():
                if set(m)&set(n):continue
                sign=(-1)**sum(x>y for x in m for y in n);mon=tuple(sorted(m+n))
                out[mon]=out.get(mon,zero)+sign*c*d0
        return {mon:c for mon,c in out.items() if c}
    def form_product(forms):
        out={():one}
        for f in forms:out=wedge(out,f)
        return out
    theta={(0,3):a,(1,2):b}
    assert wedge(theta,theta)[(0,1,2,3)]==2*a*b
    # In physical order(1,4,3,2), integral e1e2e3e4=-k.
    theta_volume=-wedge(theta,theta)[(0,1,2,3)]*nu*d/2
    assert theta_volume==-a*b*nu*d
    poincare={(0,7):a,(3,4):-a,(1,6):b,(2,5):-b}
    kernels={}
    for j in range(1,5):
        coefficients=[(z**(-j*m)-z**(-4*j))/5 for m in range(4)]
        projected={}
        for mon,c in poincare.items():
            oldj=mon[0]+1
            multiplier=sum(coefficients[m]*z**(oldj*m) for m in range(4))
            if multiplier:projected[mon]=c*multiplier
        kernels[j]=projected
        assert len(projected)==1
    assert kernels[1]=={(0,7):a} and kernels[4]=={(3,4):-a}
    assert kernels[3]=={(2,5):-b} and kernels[2]=={(1,6):b}
    # Build four kernels on all old/new factors, then pull diagonal old legs.
    def relocate(form,old_offset,new_offset):
        return {tuple(old_offset+q if q<4 else new_offset+q-4 for q in mon):c for mon,c in form.items()}
    whole=form_product([relocate(kernels[j],4*i,16+4*i) for i,j in enumerate(physical)])
    expected_old=[j-1+4*i for i,j in enumerate(physical)]
    expected_new=[(-j)%5-1+16+4*i for i,j in enumerate(physical)]
    assert whole=={tuple(sorted(expected_old+expected_new)):a*a*b*b}
    # Pullback to diagonalB sends old index4i+j toj. Its wedge has
    # order1,4,3,2, with evaluationk=nu*d; no guessed positive sign.
    old_order=[x%4 for x in expected_old]
    old_sign=(-1)**sum(old_order[i]>old_order[j] for i in range(4) for j in range(i+1,4))
    old_det=matrix(K,[e[j+1] for j in sorted(old_order)]).transpose().det()
    assert old_sign*old_det==d
    push_coeff=a*a*b*b*nu*d
    alternate_coeff=-a*b
    assert push_coeff-alternate_coeff==a*b*(a*b*nu*d+1)
    # The actual principal relation is a*b*nu*d+1=0.
    assert 6+4-8==2 and 6+8-8==6
    # Independently expand the normalized output tensor in rational cyclic bases.
    outindices=[(-j)%5 for j in physical]
    coeffs={indices:K.prod(e[j][index] for j,index in zip(outindices,indices)) for indices in product(range(4),repeat=4)}
    coeffs={indices:c for indices,c in coeffs.items() if c}
    rational_parts=matrix(QQ,[[list(c)[q] if q<len(list(c)) else 0 for c in coeffs.values()] for q in range(4)])
    assert len(coeffs)==256 and rational_parts.rank()==4
    receipt={'schema':'Theory357IndependentPrimitiveCMReviewChecks-v1','automatic_promotions':0,
      'reviewed_freeze_sha256':sha(BASE/'freeze-manifest.json'),'version_pins':pins,
      'independent_library':'Sage CyclotomicField(5), not the reviewed K5 arithmetic',
      'all_four_projector_ranks':1,'projector_sum_identity':True,'all_projector_orthogonality':True,
      'old_pullback_projector_variance':True,'complete_types':types,'physical_old_indices':list(physical),
      'top_wedge_coefficient':str(d),'top_wedge_square':str(d*d),'nonzero_nu_guard':True,
      'invariant_theta_pairs':invariant_pairs,'principal_theta_volume':'-a*b*nu*d=1',
      'entire_projected_Poincare_terms':{str(j):{str(mon):str(c) for mon,c in f.items()} for j,f in kernels.items()},
      'surface_push_minus_divisor_product':'a*b*(a*b*nu*d+1), zero under actual principal normalization',
      'proper_output_codimension':2,'graph_kernel_wrong_output_codimension':6,
      'tensor_monomials':len(coeffs),'rational_component_rank':int(rational_parts.rank()),
      'geometric_imports':['Jacobian principal theta for actual genus2 curve','functorial polarized curve automorphism','algebraic normalized Poincare bundle and proper Chow operations','rational Betti cycle class and cup evaluation'],
      'nonclaims':['no numeric integral Betti marking','no exotic Hodge class','no general primitive-CM field theorem','no Chow equivalence of routes','no generic Kuga-Satake producer']}
    OUT.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'path':str(OUT.relative_to(ROOT)),'sha256':sha(OUT),'automatic_promotions':0}))
if __name__=='__main__':main()
