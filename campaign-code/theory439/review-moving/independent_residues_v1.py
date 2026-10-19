"""Reconstruct full CI Jacobian, obstructions and original four-column marking."""
from sage.all import *
from pathlib import Path
import json,sys
import sympy as sp
R0=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
K=CyclotomicField(8,'z8');z0=K.gen();Tc=PolynomialRing(K,'c0');L=K.extension(Tc.gen()**2-z0-z0**3,'c');c=L.gen();z=L(z0)
R=PolynomialRing(L,6,'x');x=R.gens();A=x[0]*x[1];B=x[3]*x[4];U=x[0]**4+x[1]**4;V=x[3]**4+x[4]**4;t=c*c/(z-z**3)
f1=x[2]**2-c*A;g1=-sum((x[2]**2)**(3-j)*(c*A)**j for j in range(4))
f2=x[5]**2-c*B;g2=-sum((x[5]**2)**(3-j)*(c*B)**j for j in range(4))
f3=U-t*V;g3=U+t*V
F=x[0]**8+x[1]**8-x[2]**8+x[3]**8+x[4]**8-x[5]**8
assert f1*g1+f2*g2+f3*g3==F
Dci=matrix(R,[[h.derivative(v) for v in x] for h in [f1,g1,f2,g2,f3,g3]]).det()
Dci=R({e:q for e,q in Dci.dict().items() if max(e)<7})
phases=json.loads((R0/'campaign-code/theory436/octic/orbit-lattice-output-v1.json').read_text())['Aoki']['phases']
witness=json.loads((R0/'campaign-code/theory438/moving/central-integral-witness-output-v1.json').read_text())
def translate(w,swap=True):
 out={}
 for ex,co in Dci.dict().items():
  phase=z**(sum((a+1)*b for a,b in zip(ex,w))%8);dest=list(ex)
  if swap:dest[1],dest[3]=dest[3],dest[1]
  out[tuple(dest)]=(-1 if swap else 1)*co*phase
 return out
def mul(poly,indices):
 out={}
 for ex,co in poly.items():
  dest=list(ex)
  for i in indices:dest[i]+=4
  if max(dest)<7:out[tuple(dest)]=co
 return out
def add(a,b,m=1):
 out=dict(a)
 for e,v in b.items():out[e]=out.get(e,L(0))+m*v
 return {e:v for e,v in out.items() if v}
polys=[translate(w) for w in phases];kap=(1-2*(z+z**3))/3;types={'+1':0,'-1':0}
for p in polys:
 a,b=mul(p,[0,1]),mul(p,[3,4]);assert a and b and add(a,b,kap)
 if a==b:types['-1']+=1
 elif a=={e:-v for e,v in b.items()}:types['+1']+=1
 else:raise ValueError('Unexpected tangent kernel')
assert types=={'+1':64,'-1':64}
combined=[]
for row in witness['moving_plane_sparse_terms']:
 p={}
 for term in row:
  i=term['orbit_index'];assert term['phase']==phases[i]
  p=add(p,polys[i],ZZ(term['integer_coefficient']))
 a,b=mul(p,[0,1]),mul(p,[3,4]);assert not add(a,b,kap) and add(a,b,2)
 combined.append(dict(terms=len(row),actual_tangent_zero=True,changed_slope_two_nonzero=True))
# Use the historical exact residue frame, not the new component output.
sys.path.insert(0,str(R0));from apoly import theory293_hodge as old
S=old.special_cycles()['initial_residue_columns'];chars=[tuple(v) for v in old.CHARACTERS]
def evaluate(v):return sum(QQ(str(co))*c**i*z**j for (i,j),co in sp.Poly(sp.expand(v),old.a,old.ZETA).terms())
M=matrix(L,S.rows,S.cols,[evaluate(v) for v in list(S)]);inds=[i for i in range(M.nrows()) if any(M[i,j] for j in range(4))];M=M.matrix_from_rows(inds);chars=[chars[i] for i in inds]
J=matrix(ZZ,M.inverse()*diagonal_matrix(L,[z**a[4] for a in chars])*M)
expected=matrix(ZZ,[[0,0,0,-1],[0,0,1,0],[-1,0,0,0],[0,-1,0,0]])
assert J==expected and J**4==-matrix.identity(ZZ,4) and J**8==matrix.identity(ZZ,4)
V=matrix(ZZ,[[1,0],[0,1],[1,1],[-1,1]])
for delta in range(8):
 assert matrix(QQ,J**delta*V).column_space()==matrix(QQ,V).column_space() if delta%2==0 else matrix(QQ,J**delta*V).column_space()!=matrix(QQ,V).column_space()
out=dict(schema='Theory439IndependentMovingResidues-v1',status='PASS',actual_interleaved_CI_Jacobian_rebuilt=True,full_residual_terms=len(Dci.dict()),residuals_tested=len(polys),tangent_kernel_counts=types,full_integral_combination_checks=combined,original_residue_characters=[list(v) for v in chars],original_marking_J=[list(row) for row in J],exact_J_order=8,even_sheets_preserve_V1=True,odd_sheets_transport_to_other_plane=True,automatic_promotions=0)
(D/'independent-residues-output-v1.json').write_text(json.dumps(out,default=int,indent=2)+'\n');print(json.dumps({'status':'PASS','individual_obstructed':128,'combined':combined}))
