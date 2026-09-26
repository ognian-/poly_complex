"""Independent ordinary algebra companions; no author imports/native simulation."""
import sympy as s
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    x,y=s.symbols('x y');rows=[]
    for n in range(1,7):
        basis=[x**i*y**j for i in range(n) for j in range(n)]
        target=[x**i*y**j for i in range(n+1) for j in range(n+1)]
        M=s.Matrix([[s.Poly(s.expand((x-y)*b),x,y).coeff_monomial(m) for b in basis] for m in target])
        assert M.rank()==n*n
        rows.append({'degree_box':n,'rank':n*n})
    # omega^2-omega+4, over Q; left/right regular multiplication on F tensor F.
    w=s.Matrix([[0,-4],[1,1]]);I=s.eye(2)
    A=s.kronecker_product(w,I);B=s.kronecker_product(I,w)
    e=(A+B-s.eye(4))*(2*B-s.eye(4)).inv()
    assert e*e==e and (A-B)*e==s.zeros(4) and e.rank()==2
    assert (A-B).rank()==2 # algebraic hostile: injectivity would be false.
    # Actual coefficient-kernel tower: t maps t^{-(m+1)}f to t^{-m}f.
    transitions=[]
    for m in range(1,9):
        T=s.zeros(m,m+1)
        for j in range(m):T[j,j]=1
        assert T.rank()==m
        transitions.append({'m':m,'surjective_reduction_rank':m})
    paths=['theory282-solid.md','theory281-solid.md','theory280-solid.md',
      '../poly-assist/sources/arxiv/2403.08472v3/source/general_solid.tex','apoly/theory282_solid_review.py',
      'theory282-solid-review.md']
    install('theory282-solid-review.json',json_data({'schema':'Theory282IndependentSolidReview-v1',
      'verdict':'accept scoped written native mapping proof','pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'polynomial_injectivity_boxes':rows,'quadratic_projector_rank':2,'algebraic_hostile_rank':2,
      'kernel_reductions':transitions,'author_imports':False,
      'authority':'independent mathematical/source review plus finite algebra, not formal native category',
      'automatic_promotions':0}))
    print({'injectivity_boxes':len(rows),'separability_rank':2,'reduction_checks':len(transitions)})
if __name__=='__main__':build()
