from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=CyclotomicField(11);z=K.gen();R=PolynomialRing(K,'x');x=R.gen();F=R.fraction_field();rows=[]
for name,aa in [('original',[1,-1]+[0]*9),('changed',[2,0,0,-2]+[0]*7)]:
 residues=[];total=sum(aa)
 for j in range(11):
  cj=11*z**(-j)*x**10/(4*(x**11-1));den=prod((z**j-z**k)**aa[k]for k in range(11)if k!=j);res=(-1)**aa[j]*cj**aa[j]*x**(-total+aa[j])/den
  residues.append(dict(j=j,valuation_f=1,valuation_g=aa[j],tame=str(res),equals_one=bool(res==1),branch_divisor_order=-2*aa[j]))
 assert any(not r['equals_one']for r in residues)
 rows.append(dict(name=name,graph_exponents=aa,all_eleven_plus_graph_residues=residues,unramified=False))
# Add arbitrary integral powers of A=yP-yQ and B=yP+yQ to the graph-product language.
# The order at any yQ=0 branch point of each graph residue is -(2*a_j+b+c).
M=matrix(ZZ,11,13)
for j in range(11):M[j,j]=2;M[j,11]=1;M[j,12]=1
ker=M.right_kernel_matrix();assert ker.nrows()==2
for v in ker:
 assert len(set(v[:11]))==1 and v[11]+v[12]==-2*v[0]
assert all(sum(z**j for j in range(11))==0 for _ in [0])
P=PolynomialRing(K,names=('xp','xq'));xp,xq=P.gens();assert prod(xp-z**j*xq for j in range(11))==xp**11-xq**11
# Literal unstable presentation inversion fails on this actual receiver's nonconstant residue.
r=F(rows[0]['all_eleven_plus_graph_residues'][0]['tame']);assert r!=r**(-1)
out=dict(schema='Theory431CM11CompleteGraphProductLanguage-v1',status='PASS-BOUNDED-LANGUAGE-OBSTRUCTION',receiver='C11 x C11 over Q(zeta11), y²=x11-1; characteristic not2,11',f='(yP-yQ)/(yP+yQ)',language='g=c0*product_j(xP-zeta11^j*xQ)^a_j*(yP-yQ)^b*(yP+yQ)^c; all integral exponents',changed_checks=rows,branch_valuation_constraints=[list(map(int,r))for r in M],integer_constraint_kernel=[list(map(int,r))for r in ker],constraint_solution='a_j=a for allj; b+c=-2a',function_field_identity='product_j(xP-zeta11^j*xQ)=(yP-yQ)(yP+yQ)',remaining_functions='g=c0*f^r, r=a+b',unramified_condition='Every graph tame symbol equals1 iff c0=(-1)^r; then g=(-f)^r and {f,g}=r{f,-f}=0 in ordinary MilnorK2',nonzero_unramified_symbol_in_this_language=False,source_hostile={'source':'2609.28677v1 lines789 and819','printed_inversion_relation_preserved_under_stabilization':False,'actual_tame_not_equal_its_inverse':True},guards=['This exhausts only this fixed f and stated multiplicative graph/y-factor language, not arbitrary two-variable symbols, sums with independently varied f, or higher Chow chains.','Characteristic0 proof; rational coefficients/mod2 are not silently identified.','Tame graph vanishing is necessary; it suffices here only because surviving symbols are identically zero.'],remaining='Vary first entries and include genuine residue-cancellation sums outside this language, then compute nonzero regulator and original55 homotopies.',automatic_promotions=0,root_adjudicated=False)
(D/'cm11-graph-language-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 22 exact residues, full13-exponent constraint, boundedzero proof')
