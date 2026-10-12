from sage.all import *
from pathlib import Path
from collections import Counter
import os,json,sys,itertools,time
os.chdir('/home/ogi-agent/github/poly_complex');P=Path('campaign-code/theory390/geometry');sys.path.insert(0,'campaign-code/theory385/geometry');import cm11_blocks_v1 as b
old=json.load(open('campaign-code/theory389/geometry/CM11-divisor-relation-v1.json'))
def canon(f):return tuple(sorted(tuple(a)for a in f))
r1={canon(t['factors']):t['coefficient'] for t in old['relation_terms']}
def swap(label):
 n,k=label
 return (n,(k+2)%11 if n in ['P13','P23'] else k)
r2={canon(swap(a)for a in m):c for m,c in r1.items()}
# The chosen second relation is actual zeta^2 pullback on third factor, independent translated relation.
def f(label):
 n,k=label
 if n.startswith('L'):return b.form(b.D[k],10*(int(n[1])-1))
 return b.cross(int(n[1])-1,int(n[2])-1,k)
def permform(F):
 out={}
 for I,c in F.items():
  J=tuple(i+10 if i<10 else i-10 if i<20 else i for i in I)
  inv=sum(J[i]>J[j]for i in range(len(J))for j in range(i+1,len(J)))
  K=tuple(sorted(J));out[K]=out.get(K,0)+(-1)**inv*c
 return {I:c for I,c in out.items()if c}
assert r1 != r2
best=max(((sum((Counter(a)&Counter(c)).values()),a,c)for a in r1 for c in r2),key=lambda z:z[0]);shared,p1,p2=best;assert shared>=2
lcm=Counter(p1)|Counter(p2)
def quotient(p):return tuple(sorted((lcm-Counter(p)).elements()))
def monmul(a,c):return canon(a+c)
left={monmul(m,quotient(p1)):-r1[m]/QQ(r1[p1])for m in r1 if m!=p1};right={monmul(m,quotient(p2)):-r2[m]/QQ(r2[p2])for m in r2 if m!=p2}
res={m:left.get(m,0)-right.get(m,0)for m in left.keys()|right.keys()};res={m:c for m,c in res.items()if c};assert res
cache={}
def evalmon(m):
 if m not in cache:
  v={():1}
  for label in m:v=b.wedge(v,f(label))
  cache[m]=v
 return cache[m]
second={}
for m,c in r2.items():
 for I,a in evalmon(m).items():second[I]=second.get(I,0)+c*a
assert all(a==0 for a in second.values())
vec={}
for m,c in res.items():
 for I,a in evalmon(m).items():vec[I]=vec.get(I,0)+c*a
assert all(a==0 for a in vec.values())
overlap={'first_multidegree':[3,2,1],'new_second_multidegree':[3,2,1],'new_second_relation_terms':[{'factors':list(m),'coefficient':int(c)}for m,c in r2.items()],'selected_pivots':[list(p1),list(p2)],'critical_LCM':list(sorted(lcm.elements())),'shared_factors':shared,'raw_rewrite_polynomial_residue_terms':len(res),'raw_residue_nonzero':True,'cohomology_residue_all_coordinates_zero':True,'checked_coordinate_count':len(vec),'residue_terms':[{'factors':list(m),'coefficient':str(c)}for m,c in res.items()],'confluence_claim':False,'result':'Two valid integral rewrites reach distinct raw polynomials whose full ordinary-product vectors agree; a further rewrite completion is required for syntactic confluence','cross_fibre_use':'New degree2 specialization supplied separately; full high-product Betti marking still missing'}
# A new actual higher-degree operation of the proper A6 isogeny: exterior square.
p=json.load(open('campaign-code/theory386/geometry/character-proper-projector-v1.json'));T=matrix(QQ,p['deck_H1']);N=matrix(QQ,p['primitive6_numerator']);I=matrix(QQ,N.row_space().basis_matrix());U=matrix(QQ,[I.solve_left(r)for r in I*(2+3*T)]);Ud=matrix(QQ,[I.solve_left(r)for r in I*(2+3*T.inverse())]);idx=list(itertools.combinations(range(4),2))
wedge2=lambda A:matrix(QQ,6,6,lambda i,j:A.matrix_from_rows_and_columns(idx[i],idx[j]).det())
U2=wedge2(U);Ud2=wedge2(Ud);assert U2*Ud2==19**2*identity_matrix(QQ,6) and U2!=1
higher={'actual_operation':'Graph of actual u=2+3tau on A6 induces exterior-square pullback on H2(A6)','full_H2_matrix':[[str(x)for x in r]for r in U2],'full_H2_adjoint':[[str(x)for x in r]for r in Ud2],'norm_scalar':361,'H2_determinant':str(U2.det()),'character_sectors':['chi^2','trivial','chi^-2'],'marked_basis_guard':'Inherited rational primitive factor marking; quotient projector denominator6 remains','gauge_identity_hostile_rejected':True,'original_higher_Gale_target_map_produced':False,'missing':'Proper correspondence A6→specified original higher Gale receiver and a full target-cycle marking; graphu supplies only its own A6 H2'}
P.joinpath('CM11-second-overlap-and-Gale-H2-v1.json').write_text(json.dumps({'schema':'Theory390CM11CriticalPairGale-v1','automatic_promotions':0,'CM11_critical_pair':overlap,'Gale_H2':higher},indent=2)+'\n');print('PASS changed critical overlap',len(res),'raw terms;',len(vec),'zero coordinates; Gale H2 norm361')
