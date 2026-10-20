"""Independent exact checks of the paper's new lattice/adjoint dependencies.

No K3 theorem, monodromy assertion or geometric algebraicity is inferred from
these finite calculations. Run with Sage Python; output goes to stdout.
"""
from sage.all import QQ, ZZ, matrix, vector, diagonal_matrix
from itertools import combinations, product
import json

pairs=list(combinations(range(4),2))
def exterior(M):
    return matrix(QQ,6,6,lambda i,j:M.matrix_from_rows_and_columns(pairs[i],pairs[j]).det())
# Homology columns of A in product B coordinates: g=(e1+f1)/3,e2,f1,f2.
L=matrix(QQ,[[QQ(1)/3,0,0,0],[0,1,0,0],[QQ(1)/3,0,1,0],[0,0,0,1]])
Q=L.inverse().transpose()  # q* on integral H1(A), in dual B basis.
assert Q == matrix(QQ,[[3,0,-1,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]])
Q2=exterior(Q)
# Pure coordinates are alpha1 alpha2 and beta1 beta2, positions0,5.
constraints=Q2.matrix_from_rows([0,5])
assert constraints == matrix(QQ,[[3,0,0,1,0,0],[0,0,0,0,0,1]])
# Integral kernel: x3=-3x0,x5=0, giving exactly the following mixed image.
K=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[0,0,1,0],[-3,0,0,0],[0,0,0,1],[0,0,0,0]])
image=(Q2*K).matrix_from_rows([1,2,3,4])
assert abs(image.det()) == 27
assert sorted(matrix(ZZ,image).elementary_divisors()) == [1,3,3,3]
G=matrix(ZZ,[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
M=diagonal_matrix(QQ,[1,1,1,QQ(1)/3])
Agram=3*M.transpose()*G*M
assert Agram.det() == 9 and (2*Agram).det() == 144
assert matrix(ZZ,image).column_module() == diagonal_matrix(ZZ,[3,3,3,1]).column_module()
# Abstract D3 representation verifies the new adjoint arithmetic.
tau=matrix(ZZ,[[0,-1],[1,-1]]);kappa=matrix(ZZ,[[0,1],[1,0]])
pplus=matrix(ZZ,[[1],[1]]);pminus=matrix(ZZ,[[1],[-1]])
assert pplus*pplus.transpose()+pminus*pminus.transpose()==2*matrix.identity(ZZ,2)
assert (pplus.transpose()*tau*pplus)[0,0] == -1
assert (pplus.transpose()*tau.inverse()*pplus)[0,0] == -1
norm=(pplus.transpose()*tau.inverse()*pminus*pminus.transpose()*tau*pplus)[0,0]
assert norm==3
# Discriminant form H-perp/H for Q: exact 3-primary finite computation.
c=vector(QQ,[-QQ(4)/3,-QQ(4)/3,-QQ(2)/3,-QQ(2)/3]);h=vector(ZZ,[1,1,1,1]);v=vector(ZZ,[0,1,0,1]);w=vector(ZZ,[0,2,2,0])
def dot(x,y):return sum(c[i]*x[i]*y[i] for i in range(4))
assert (dot(h,h)/2).denominator() == 1
assert dot(h,v).denominator()==dot(h,w).denominator()==1
assert (dot(v,v)/2).denominator()==(dot(w,w)/2).denominator()==1 and (dot(v,w)-QQ(1)/3).denominator()==1
span={tuple((aa*v+bb*w+cc*h)%3) for aa,bb,cc in product(range(3),repeat=3)}
assert len(span)==27
orth={a for a in product(range(3),repeat=4) if dot(h,a).denominator()==1}
assert span==orth
print(json.dumps({'schema':'Theory441IndependentK3Lattice-v1','q_pullback_H1':[[str(x) for x in r] for r in Q.rows()],'mixed_pullback_index':27,'divided_pullback_extension_index':3,'A_gram':[[int(x) for x in r] for r in Agram.rows()],'A_determinant':9,'Y_determinant':144,'elliptic_isogeny_adjoint_norm':int(norm),'Q_discriminant_quotient_order':9,'Q_discriminant_is_U3':True,'authority':'Exact finite linear algebra only; manuscript supplies actual maps, monodromy, Hodge and good-reduction arguments.','automatic_promotions':0},indent=2))
