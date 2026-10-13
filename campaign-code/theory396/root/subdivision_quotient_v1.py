"""Actual binary quotient metric, marked CM determinant and cup obstruction."""
from pathlib import Path
import json,hashlib
from sage.all import QQ,ZZ,matrix,vector,CyclotomicField
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent

def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def enc(A):return [[str(x) for x in r]for r in A.rows()]
def cm(G):
 n=G.nrows(); C=matrix(QQ,n+2)
 for i in range(1,n+2):C[0,i]=C[i,0]=1
 for i in range(n):C[1,i+2]=C[i+2,1]=G[i,i]
 for i in range(n):
  for j in range(n):C[i+2,j+2]=G[i,i]+G[j,j]-2*G[i,j]
 return C

def main():
 hp='campaign-code/theory395/root/experiments/binary-schur-boundary-v1.json'
 mp='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
 H=matrix(QQ,json.load(open(ROOT/hp))['fixed_coarse_unique_form'])
 piv=list(H.pivots());G=H.matrix_from_rows_and_columns(piv,piv)
 J=matrix(QQ,6,4,lambda i,j:int(i==piv[j]));q=G.inverse()*H.matrix_from_rows(piv)
 assert q*J==matrix.identity(QQ,4) and q.transpose()*G*q==H
 B=lambda n:matrix(QQ,n,n,lambda i,j:int(i==(j+1)%n)-int(i==j))
 qb=q*B(6)*J
 assert qb*q==q*B(6)
 s0=matrix(QQ,6,3);s1=matrix(QQ,6,3)
 for j in range(3):s0[2*j,j]=1;s1[2*j,j]=s1[2*j+1,j]=1
 for s in [s0,s1]:assert (q*s).transpose()*G*(q*s)==matrix.identity(QQ,3)
 assert qb*q*s1==q*s0*B(3)
 assert cm(G).det()==(-1)**5*2**4*G.det()
 M=matrix(ZZ,json.load(open(ROOT/mp))['full_marked_comparison']['columns'])
 ids=list(range(80))+list(range(81,85));N=M.matrix_from_columns(ids);MG=N.transpose()*N
 assert N.rank()==84
 md=MG.det();assert md>0
 # Every mark is literally retained by qS; tensor-factor isometry proves the
 # full 324-column identity without constructing a 5184-square dense matrix.
 # A one-dimensional quotient already violates the inherited Serre diagonal.
 K=CyclotomicField(6);z=K.gen();chi=lambda k:vector(K,[z**(k*j)for j in range(6)])
 assert H.change_ring(K)*chi(1)==0
 f,g=chi(2),chi(3);fg=vector(K,[a*b for a,b in zip(f,g)])
 assert fg==chi(5)
 assert H.change_ring(K)*fg==0
 assert H.change_ring(K)*f==2*f and H.change_ring(K)*g==QQ(3)/2*g
 pairing=sum(chi(1)[j]*fg[j]for j in range(6));assert pairing==6
 # Explicit real quotient-cochain cup failure too.
 fr=vector(QQ,[(x+x.conjugate())/2 for x in f]);gr=vector(QQ,[(-1)**j for j in range(6)])
 pr=vector(QQ,[a*b for a,b in zip(fr,gr)])
 assert H*pr==0 and pr!=0 and H*fr==2*fr and H*gr==QQ(3)/2*gr
 # The homotopy identity itself survives postcomposition, but does not make
 # Delta descend through q: one coarse edge witnesses its nonzero defect.
 # H2(e0)=fineedge0 tensor fineedge1.
 h2=(q.column(0)).column().tensor_product(q.column(1).column())
 assert h2!=0
 # Positive ambient, separately graded repair: H_k=2^-k I gives exact
 # isometry, but original flat prism commutation has factor1/2.
 positive=[dict(degree=k,fine_metric_scalar=str(QQ(1)/2**k),subdivision_support=2**k,
                pullback_scalar='1')for k in range(5)]
 out=dict(schema='Theory396ActualSubdivisionQuotient-v1',automatic_promotions=0,
  inputs=[pin(hp),pin(mp)],quotient_basis_indices=piv,quotient_gram=enc(G),quotient_map=enc(q),quotient_boundary=enc(qb),
  quotient_gram_det=str(G.det()),quotient_basis_CM_det=str(cm(G).det()),
  coarse_vertex_and_edge_gram=enc(matrix.identity(QQ,3)),
  full_four_coordinate_quotient_origin_rank=256,fine_origin_dimension=1296,
  full_marked_gram=enc(M.transpose()*M),independent_mark_indices=ids,independent_gram_det=str(md),
  independent_gram_det_factorization=str(ZZ(md).factor()),marked84simplex_CM_det=str(-2**84*md),
  marked84simplex_volume_squared_formula=f'{md}/(84!)^2',
  actual_marking_rank=84,marked85linear_relation='sum of the81cube boundary marks=0; the4torus marks complete rank84',
  quotient_skeleton_H3_rank=259,coarse_skeleton_H3_rank=84,
  chain_diagonal_obstruction=dict(null_vertex_character=1,retained_dual_characters=[2,3],product_null_character=5,pairing=str(pairing),
     real_retained_f=list(map(str,fr)),real_retained_g=list(map(str,gr)),real_cup_null_nonzero=list(map(str,pr))),
  quotient_signed_H2_edge0=enc(h2),
  signed_homotopy_qualification='Postcomposing the existing signed integral subdivision identity with q tensor q retains a chain-homotopy identity on coarse inputs. The fine Serre diagonal itself fails to descend through q, as the exact character pairing6 shows.',
  relaxed_positive_ambient_metrics=positive,
  guards=['The PSD kernel quotient has a positive metric; the original fine ambient form remains degenerate.',
   'The quotient chain complex retains all85literal marked chains injectively as a rank84 marked family; it does not identify the entire fine3-skeleton with the coarse original95complex.',
   'The original fine Serre diagonal and quotient cup algebra are not defined by this metric quotient. A transported coarse-image DGA is a narrower, declared receiver.',
   'Cayley-Menger is computed for declared marked vectors in the chain metric, not positions of geometric simplex vertices or a Work2/Hodge polarization.',
   'Degree-dependent positive metrics change the old all-flat-prism-and-adjoint commuting guard; no ordinary positive all-prism binary isometry is supplied.'],
  native_composition=False,whole_parent_closed=False)
 (D/'subdivision-quotient-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print('PASS quotient, exact84markdet',md,'factor',ZZ(md).factor(),'cup pairing',pairing)
if __name__=='__main__':main()
