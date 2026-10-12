from sage.all import *
from pathlib import Path
from itertools import product
import json,time
P=Path(__file__).parent;start=time.time();K=CyclotomicField(15);z=K.gen();bar=K.hom([z**-1]);H=diagonal_matrix(K,[2,2,3-2*(z+z**-1)])
def flat(M):return vector(QQ,sum((list(v)+[0]*(8-len(list(v)))for v in M.list()),[]))
A=[]
for i,j,k in product(range(3),range(3),range(8)):
 X=zero_matrix(K,3);X[i,j]=z**k;Y=X.transpose().apply_map(bar)*H+H*X
 A.append(list(flat(Y))+list(X.trace())+[0]*(8-len(list(X.trace()))))
Eq=matrix(QQ,A).transpose();d=Eq.denominator();L=(d*Eq).change_ring(ZZ).right_kernel().basis_matrix();assert L.nrows()==32
basis=[matrix(K,3,[K(list(row[8*j:8*(j+1)]))for j in range(9)])for row in L];piv=L.pivots();Li=L.matrix_from_columns(piv).inverse();br=[]
for i in range(32):
 for j in range(i):
  v=flat(basis[i]*basis[j]-basis[j]*basis[i]);c=vector(QQ,[v[k]for k in piv])*Li;assert c*L==v and c.denominator()==1;br.append(c)
B=matrix(ZZ,br);S=B.row_module().basis_matrix();assert S.nrows()==32
smith=list(map(int,S.elementary_divisors()));c3=max(ZZ(a).valuation(3)for a in smith);c5=max(ZZ(a).valuation(5)for a in smith)
rows=[]
for p,n,c in [(3,1,c3),(5,2,c5)]:
 m=max(n,c+1);rows.append({'prime':p,'inherited_native_depth':n,'Lie_bracket_cokernel_exponent_valuation':int(c),'Hensel_start_depth':int(m),'guaranteed_character_trivial_depth':int(2*m+c),'comparison_scalar_on_that_depth':1,'proof_guard':'p odd, actual lattice L={integral X:bar(X)^tH+HX=0,TrX=0}, logarithm atp^m; multi-commutator Jacobian containsp^cL and nonlinear error improves whenm>c'})
# Exact type audit of all degree19 cyclic three-branch curves and changed four-branch candidate.
phi={1,2,4,5,7,8,9,13,16};types={};hits=[]
for a,b in product(range(1,19),repeat=2):
 c=(-a-b)%19
 if not c:continue
 T=tuple(k for k in range(1,19)if ((-k*a)%19+(-k*b)%19+(-k*c)%19)==38);types.setdefault(T,[]).append([a,b,c])
 if set(T)==phi:hits.append([a,b,c])
assert not hits
# All4 branch triples a,b,c with fourth -sum; prescribed type multiplicity is not a simple CM summand certificate.
counts={};best=None
for a,b,c in product(range(1,19),repeat=3):
 d=(-a-b-c)%19
 if not d:continue
 hs=[-1+sum((-k*t)%19 for t in [a,b,c,d])//19 for k in range(1,19)]
 # r4 gives H1-eigenspace dimension2; target multiplicity requires h>=1 onPhi and <=1 offPhi.
 if all(hs[k-1]>=1 for k in phi)and all(hs[k-1]<=1 for k in range(1,19)if k not in phi):
  best={'exponents':[a,b,c,d],'h10_multiplicities':hs};break
print('Lie Smith',smith,'CM19 threebranch types',len(types),'fourbranch candidate',best,'sec',time.time()-start,flush=True)
out={'schema':'Theory393RamifiedCMTypes-v1','automatic_promotions':0,'CM15_ramified':{'actual_hermitian_form':str(H),'integral_Lie_basis':[[str(x)for x in row]for row in L],'bracket_lattice_basis':[[str(x)for x in row]for row in S],'bracket_Smith':smith,'ramified_comparison_bounds':rows,'K0_chart_lift_identified':False,'original_Betti_Hecke_H1_cup_serialized':False},'CM19_all_three_branch_audit':{'prescribed_type':sorted(phi),'exponent_triples_tested':306,'distinct_types':len(types),'type_catalogue':[{'type':list(k),'triples':v}for k,v in types.items()],'prescribed_type_hits':hits,'consequence':'No primitive factor of any genus9 cyclic19 cover ofP1 with3 branch points has the prescribed primitive type, up toGalois relabelling already included. This rejects all Fermat three-branch donors, not arbitrary Pryms.','four_branch_candidate':best,'remaining':'Compute monodromy/periods of an eligible higher-branch candidate or actual remaining original Prym; signatures do not supply a rational Hodge summand. Original slope number and genuinely mixed same-surface cup remain.'}}
P.joinpath('ramified-cm-types-v1.json').write_text(json.dumps(out,indent=2)+'\n')
