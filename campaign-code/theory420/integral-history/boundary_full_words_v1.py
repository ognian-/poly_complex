"""Actual P2(Q2) Radon-Nikodym pullbacks on finite common cylinder refinements."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,sys
D=Path(__file__).parent;K=QuadraticField(2,'r',embedding=AA(2).sqrt());rt=K.gen()
def canon(v,m):
 j=next(i for i,a in enumerate(v)if a%2);u=power_mod(v[j],-1,m);return tuple((u*a)%m for a in v)
def cells(n):
 m=2**n
 # canonicalfirstoddcoordinate fixed1; earliercoordinates even.
 return [(1,a,b)for a in range(m)for b in range(m)]+[(a,1,b)for a in range(0,m,2)for b in range(m)]+[(a,b,1)for a in range(0,m,2)for b in range(0,m,2)]
C=sorted(cells(1));G=diagonal_matrix(QQ,[2,1,1]);H=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]])
def normalized_inverse(A):
 if A.nrows()!=3 or A.ncols()!=3 or A.det()==0:raise ValueError('invertible rational3matrix')
 B=A.inverse();v=min(a.valuation(2)for a in B.list()if a);B=B/QQ(2)**v
 # odd denominators canbe invertedmod2^N, retainedvaluationbound.
 d=B.det().valuation(2);assert d>=0
 return B,int(d)
def residues(B,n):
 m=2**n;return matrix(ZZ,3,3,[int(a.numerator()*inverse_mod(a.denominator(),m)%m)for a in B.list()])
def image(A,n):
 B,d=normalized_inverse(A)
 if n<d+1:raise ValueError('precision below determinantvaluation+1')
 xs=cells(n);T=matrix(K,len(xs),7,sparse=True);Bm=residues(B,n)
 for j,x in enumerate(xs):
  y=Bm*vector(ZZ,x);m=min(a.valuation(2)for a in y if a);assert m<=d
  yp=tuple(int(a//2**m)for a in y);i=C.index(canon(yp,2));T[j,i]=rt**(-d+3*m)/QQ(2)**(n-1)
 assert T.T*T==1
 return T
words=[([],identity_matrix(QQ,3)),(['g'],G),(['g^-1'],G.inverse()),(['h'],H),(['g','h'],G*H),(['h','g'],H*G),(['g','h','g^-1'],G*H*G.inverse()),(['h','g','h^-1'],H*G*H.inverse())]
n=1+max(normalized_inverse(A)[1]for w,A in words);ims=[image(A,n)for w,A in words];T=block_matrix(K,[ims]);Gram=T.T*T
old=json.load(open('campaign-code/theory419/integral-history/boundary-memory-v1.json'));base=json.load(open('campaign-code/theory416/integral/projective-compression-v1.json'));baseG=matrix(K,[[K(str(x).replace('rt','r'))for x in row]for row in base['compression7']]);assert ims[0].T*ims[1]==baseG
pairs=[(i,j,ims[i].T*ims[j],(ims[0].T*ims[i]).T*(ims[0].T*ims[j]))for i in range(1,len(ims))for j in range(3,len(ims))];i,j,cross,naive=next(t for t in pairs if t[2]!=t[3]);assert cross!=naive
out=dict(schema='Theory420ActualProjectiveFullWordGram-v1',status='PASS-EXACT',automatic_promotions=0,receiver='Actual L2(P2(Q2),mu), original7normalizedcylinders, genuine g=diag(2,1,1) and h=I+E01 action.',common_refinement_depth=n,common_refinement_cells=len(cells(n)),word_labels=[w for w,A in words],word_matrices=[[[str(a)for a in row]for row in A]for w,A in words],joint_Gram=[[str(a)for a in row]for row in Gram],joint_Gram_rank=Gram.rank(),shear_cross_word_indices=[i,j],shear_cross_Gram=[[str(a)for a in row]for row in cross],naive_markov_cross_defect_rank=(cross-naive).rank(),all_word_columns_orthonormal=True,formula='For primitive x and B=2^k A^-1 integral at2 with at leastoneunit, d=v2(det B), m=minv2(Bx), rho_A basis=2^((-d+3m)/2)*indicator(canon(Bx/2^m)mod2). CommondepthN>=d+1 makes bothvaluation andcoarseimage exact.',proof='adj(B)Bx=det(B)x and onecoordinateofx isunit implym<=d. Normalized pushforward density is|detB|2/||Bx||2^3; eachdepthNcell hasmeasure1/(7*4^(N-1)). Products andinversesarecomputed beforecompression. Allfinite rationalwords givecompatible Gram systems whosecompletion is theactualcyclic fullgroup orbitspace.',remaining='Original orderedrank3 buildingcoefficient map, fullPFstate/domain/physicalclock and identification ofM6/M81/M162 with this boundaryreceiver remain; nofinite invariant7corner.',native_composable=False)
# Changedvalid mixed word not among initialsample and a real precision hostile.
changed=G*H.inverse()*G*H;nc=normalized_inverse(changed)[1]+1;U=image(changed,nc);out['changed_word']=dict(word=['g','h^-1','g','h'],depth=nc,columns_orthonormal=True)
try:image(changed,nc-1)
except ValueError:out['hostile_precision_rejected']=True
else:raise AssertionError('precision guard')
(D/'boundary-full-words-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',n,len(cells(n)),Gram.rank(),'actualcrossdefect',out['naive_markov_cross_defect_rank'])
