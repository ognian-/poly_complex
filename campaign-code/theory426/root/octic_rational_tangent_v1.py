"""Generic curved-branch rational kernel, using actual full residue polynomials."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
# Load definitions without rerunning or overwriting the numerical campaign probe.
src=(D/'octic_full_tangent_v1.py').read_text().split('results=[]')[0]
exec(compile(src,str(D/'octic_full_tangent_v1.py'),'exec'))
V=PolynomialRing(E,'k');kk=V.gen();L=V.fraction_field();k=L(kk)
terms=sorted(set(e for c in columns for q in [qs,qt]for e in reduce(q*c).dict()))
Ms=matrix(E,[[reduce(qs*p).dict().get(e,0)for p in columns]for e in terms]);Mt=matrix(E,[[reduce(qt*p).dict().get(e,0)for p in columns]for e in terms])
kap=-(1+a*a*k)/(1-a*a*k);M=Ms.change_ring(L)+kap*Mt.change_ring(L)
sqrt2=2*z-a*a;assert sqrt2**2==2
vec=vector(L,[1,1-sqrt2,k*(2-sqrt2),-k*sqrt2]);assert M*vec==0 and M.rank()==3
rows=M.transpose().pivots();cols=M.pivots();minor=M[list(rows),list(cols)].det();assert minor
num=minor.numerator();den=minor.denominator()
facnum=list(num.factor());facden=list(den.factor())
print('rank3minor',minor,'num',facnum,'den',facden,flush=True)
# Restrict the actual E-valued response to rational coefficients at changed k.
N=E.absolute_field('u');fromN,toN=N.structure()
def qqcoords(t):return list(toN(E(t)))
tests=[]
for kval in [QQ(1),QQ(2),QQ(-1),QQ(1)/2,QQ(0)]:
 T=Ms+E(-(1+a*a*kval)/(1-a*a*kval))*Mt
 Qmat=matrix(QQ,[[qqcoords(T[i,j])[c]for j in range(4)]for i in range(T.nrows())for c in range(8)])
 tests.append(dict(k=str(kval),complex_rank=int(T.rank()),rational_rank=int(Qmat.rank()),rational_kernel=[list(map(str,row))for row in Qmat.right_kernel().basis_matrix()]))
 assert Qmat.rank()==(2 if kval==0 else 4)
out=dict(schema='Theory426OcticGenericRationalTangent-v1',status='PASS',full_generic_rank=3,full_generic_kernel=list(map(str,vec)),sqrt2_expression=str(sqrt2),minor_rows=list(rows),minor_columns=list(cols),minor_row_monomials=[list(terms[i])for i in rows],minor=str(minor),numerator_factors=[(str(f),int(e))for f,e in facnum],denominator_factors=[(str(f),int(e))for f,e in facden],changed_rational_restrictions=tests,automatic_promotions=0,root_adjudicated=False,interpretation='For rational nonzero k, provided the displayed rank minor stays nonzero, the normalized complex kernel contains no nonzero rational vector because its second coordinate is1-sqrt2. Selected Vk still has rational dimension2; no contradiction with projected relative cycles.')
(D/'octic-rational-tangent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
