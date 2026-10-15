from sage.all import *
from pathlib import Path
from itertools import permutations,combinations
import json
D=Path(__file__).parent
K=CyclotomicField(15);z=K.gen();units=[a for a in range(1,15)if gcd(a,15)==1];c=z**5-z**10;assert c*c==-3
# Galois trace of a literal exceptional eigen-tensor. Formal labels are actual cyclotomic projectors on the rational H1 factors.
def trans(pair,a):
 p=[a*j%15 for j in pair];return tuple(sorted(p)),1 if p[0]<p[1]else -1
terms={}
for a in units:
 xp,sx=trans((2,7),a);jp,sj=trans((9,12),a);coef=K.hom([z**a],K)(c)*sx*sj;terms[(xp,jp)]=terms.get((xp,jp),K(0))+coef
terms={k:v for k,v in terms.items()if v};assert len(terms)==4
for a in units:
 transformed={}
 for (xp,jp),v in terms.items():
  x,sx=trans(xp,a);j,sj=trans(jp,a);transformed[(x,j)]=transformed.get((x,j),K(0))+K.hom([z**a],K)(v)*sx*sj
 assert transformed==terms
assert all(sum(j<=7 for j in xp+jp)==2 for xp,jp in terms)
Tj=[(3,6),(3,9),(6,12),(9,12)];Tx=sorted(set(x for x,j in terms));assert len(Tx)==4
hodge=lambda p:sum(j<=7 for j in p)
assert sorted(map(hodge,Tj))==sorted(map(hodge,Tx))==[0,1,1,2]
# Cocharacter equality uses the full actual joint Hodge torus, not only the original complex embedding.
A=matrix(ZZ,[[1 if a*j%15<=7 else -1 for j in range(1,8)]for a in units]);col=lambda j:A.column(j-1)if j<=7 else -A.column(14-j)
assert all(sum((col(j)for j in xp+jp),vector(ZZ,[0]*8))==0 for xp,jp in terms)
# Scalar coefficient1 would cancel because stabilizer11 swaps the X pair but fixes the J pair.
bad={}
for a in units:
 xp,sx=trans((2,7),a);jp,sj=trans((9,12),a);bad[(xp,jp)]=bad.get((xp,jp),0)+sx*sj
assert all(v==0 for v in bad.values())
cm15=dict(schema='Theory414CM15KummerTarget-v1',status='PASS',actual_factors='primitive X15 dimension4 and actual J5 dimension2 inside J15 up to the retained factor isogenies',T_J5_pairs=Tj,T_X15_pairs=Tx,Hodge_numbers=[1,2,1],rational_tensor='Tr_Q(zeta15)/Q((zeta3-zeta3^2) e2 wedge e7 tensor e9 wedge e12)',nonzero_terms=[dict(X_pair=x,J_pair=j,coefficient=str(v))for(x,j),v in sorted(terms.items())],rationality='Explicit Galois invariance with wedge signs; eigenvectors are the cyclotomic projectors of the actual rational H1 actions.',conclusion='The four (2,2,0) exceptional targets give a rational Hodge isomorphism T(J5) -> the displayed rank4 sub-Hodge structure of H2(X15), by the Poincare pairing on T(J5).',geometric_reformulation='Resolve J5/[-1] to the actual Kummer K3 Km(J5); its standard degree2 graph gives a rational algebraic identification of transcendental H2 with T(J5), with pairing scaled by2. The four exceptional targets become a codimension2 correspondence problem on Km(J5) x X15.',hostile='Using coefficient1 cancels the Galois trace; retaining the quadratic coefficient zeta3-zeta3^2 is essential.',remaining='Construct an actual algebraic correspondence realizing this Hodge map, with equation/class verification. No polarization isometry, KS identification of X15, or cycle existence follows. The other eight (2,1,1) targets remain separate.',automatic_promotions=0,native_composable=False)
(D/'CM15-Kummer-target-output-v1.json').write_text(json.dumps(cm15,indent=2)+'\n')
# Weighted branch normalizers on the actual four-branch19 cover.
L=CyclotomicField(6);q=L.gen()
def cr(a,b,c,d):
 if d is None:return(a-c)/(b-c)
 if c is None:return(b-d)/(a-d)
 if b is None:return(a-c)/(a-d)
 if a is None:return(b-d)/(b-c)
 return(a-c)*(b-d)/((a-d)*(b-c))
rows=[]
for name,lam in [('generic',L(2)/3),('harmonic',L(1)/2),('equianharmonic',q)]:
 ps=[L(0),L(1),1/lam,None];base=cr(*ps);allp=[];weighted=[]
 for p in permutations(range(4)):
  if cr(*[ps[i]for i in p])!=base:continue
  allp.append(p)
  if any(all([1,-1,1,-1][p[i]]==eps*[1,-1,1,-1][i]for i in range(4))for eps in [1,-1]):weighted.append(p)
 rows.append(dict(parameter=name,lambda_value=str(lam),branch_stabilizer_order=len(allp),deck_normalizer_permutation_order=len(weighted),permutations=[list(p)for p in weighted]))
assert [(r['branch_stabilizer_order'],r['deck_normalizer_permutation_order'])for r in rows]==[(4,4),(8,8),(12,4)]
(D/'CM19-weighted-symmetry-output-v1.json').write_text(json.dumps(dict(schema='Theory414CM19WeightedSpecialPoints-v1',status='PASS',rows=rows,conclusion='The equianharmonic branch set gains order3 symmetries, but none lift to the actual weighted mu19 cover; its deck-normalizer quotient remains Klein4. Thus this specific automorphism-based isolated-donor shortcut supplies no new factor.',guard='No exclusion of isolated CM at those parameters or outside this deck normalizer. Harmonic wrong-CMtype result remains an input.',remaining='Actual isolated CM donor/type classification or another producer beyond weighted base automorphisms.',automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS actual CM15 rational rank4 Kummer target and CM19 weighted specialpoint symmetries')
