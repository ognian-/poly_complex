"""Whole3-amplitude three-star cone, original324/486/85 native receiver.

Every upper vertex is rationally reconstructed and checked; LP has no authority.
"""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from sage.all import matrix,vector,QQ
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));sys.path.insert(0,str(ROOT/'campaign-code/theory361/work2-frontier'))
import theory348_integral as N,theory349_integral as P,theory359_work2 as W,work2_probe as Probe
STARS=[W.star(i)for i in range(3)]
INTERNAL=set(a for i,j in combinations(range(3),2)for a in set(STARS[i])&set(STARS[j]))
LEAVES=[sorted(set(b)-INTERNAL)for b in STARS]
SUBSETS=[S for k in range(1,4)for S in combinations(range(3),k)]
CUTS=[N.add(*[(STARS[i],1)for i in S])for S in SUBSETS]
WEIGHTS=[sum(map(abs,c.values()))for c in CUTS]
FORMS=[tuple(Q(int(i in S),weight)for i in range(3))for S,weight in zip(SUBSETS,WEIGHTS)]
def base(a):return N.add(*[({j:b[j]*q/Q(6)for j in ls},1)for q,b,ls in zip(a,STARS,LEAVES)])
def enc(a):return [[int(i),str(v)]for i,v in sorted(a.items())if v]
def dec(a):return {int(i):Q(v)for i,v in a}
def forms(a):return [sum(q*v for q,v in zip(f,a))for f in FORMS]

def vertices():
 regions=[];union=set()
 for winner,f in enumerate(FORMS):
  inequalities=[tuple(Q(int(i==j))for i in range(3))for j in range(3)]
  inequalities +=[tuple(x-y for x,y in zip(f,g))for k,g in enumerate(FORMS)if k!=winner]
  found=set();nonsingular=0
  for active in combinations(range(len(inequalities)),2):
   M=matrix(QQ,[[1]*3]+[inequalities[k]for k in active])
   if not M.det():continue
   v=M.solve_right(vector(QQ,[1,0,0]));nonsingular+=1
   a=tuple(Q(str(x))for x in v)
   if all(sum(x*y for x,y in zip(a,row))>=0 for row in inequalities):found.add(a)
  union|=found
  regions.append(dict(winner=winner,subset=list(SUBSETS[winner]),active_system_count=nonsingular,vertices=[list(map(str,a))for a in sorted(found)]))
 return regions,sorted(union)

def certificate(a):
 f=base(a);proposal=Probe.solve(f,'three-star-vertex-'+str(a),Q(1))
 g=dec(proposal['g']);r=max(forms(a))
 assert N.inf_norm(g)==r and P.periods(g)==P.periods(f)
 h=P.arithmetic_dual_contraction(3,N.add((g,1),(f,-1)))
 assert P.arithmetic_delta(2,h)==N.add((g,1),(f,-1))
 return dict(a=list(map(str,a)),f=enc(f),g=enc(g),h=enc(h),radius=str(r),winning_regions=[i for i,v in enumerate(forms(a))if v==r],input_provenance='retained single-star proof needed as boundary input'if sum(v>0 for v in a)==1 else'new three-star uniform-leaf polytope boundary')

def construct(a,f,h0,J0,atoms):
 if type(a)not in(tuple,list)or len(a)!=3 or any(type(v)not in(int,Q)or v<0 for v in a):raise ValueError('literal3 nonnegative rational masses')
 if not 0<sum(a)<=Q(1,2):raise ValueError('centered total0<sum<=1/2')
 N.chain_guard(3,f,integral=False);N.chain_guard(2,h0,integral=False);N.chain_guard(3,J0,integral=True)
 if f!=N.add((base(a),1),(P.arithmetic_delta(2,h0),1),(J0,1)):raise ValueError('literal full inputf=uniformleafbase+delta h0+J0')
 vv=forms(a);win=max(range(7),key=lambda i:vv[i]);r=vv[win]
 pool=[row for row in atoms if win in row['winning_regions']]
 M=matrix(QQ,[list(map(Q,row['a']))for row in pool]).transpose();rhs=vector(QQ,a)
 prop=linprog(np.zeros(len(pool)),A_eq=np.array(M,dtype=float),b_eq=np.array(rhs,dtype=float),bounds=(0,None),method='highs')
 if not prop.success:raise ArithmeticError('supportproposal failed; no mathematical no-path')
 support=[i for i,v in enumerate(prop.x)if v>1e-9];coeff=M.matrix_from_columns(support).solve_right(rhs)
 if any(c<0 for c in coeff)or M.matrix_from_columns(support)*coeff!=rhs:raise ArithmeticError('exact nonnegative marginal reconstruction')
 chosen=[(pool[k],Q(str(c)))for k,c in zip(support,coeff)if c]
 g=N.add(*[(dec(row['g']),c)for row,c in chosen]);hb=N.add(*[(dec(row['h']),c)for row,c in chosen])
 h=N.add((hb,1),(h0,-1));J={i:-v for i,v in J0.items()}
 assert g==N.add((f,1),(P.arithmetic_delta(2,h),1),(J,1))
 assert all((P.periods(g)[k]-v).denominator==1 for k,v in P.periods(f).items())
 cycle=CUTS[win];phase=N.evaluate(f,cycle)
 assert not N.boundary(3,cycle)
 assert abs(P.centered(phase))/WEIGHTS[win]==r==N.inf_norm(g)
 return dict(a=list(map(str,a)),winner_subset=list(SUBSETS[win]),radius=str(r),f=enc(f),h0=enc(h0),J0=enc(J0),g=enc(g),h=enc(h),J=enc(J),dual=enc(cycle),dual_phase=str(phase),dual_weight=WEIGHTS[win],literal324equations=True,all85modularperiods=True,barycentric=[dict(a=row['a'],weight=str(c))for row,c in chosen])

def main():
 regions,vs=vertices();atoms=[]
 for a in vs:
  atoms.append(certificate(a));print('vertex',a,'radius',atoms[-1]['radius'],flush=True)
  (OUT/'multistar-vertices-v1.json').write_text(json.dumps(dict(regions=regions,atoms=atoms),indent=2)+'\n')
 fixtures=[]
 for k,a in enumerate([(Q(1,6),)*3,(Q(1,3),Q(1,15),Q(1,15)),(Q(1,20),Q(1,5),Q(1,5)),(Q(1,10),Q(3,20),Q(1,4)),(0,Q(1,5),Q(1,5))]):
  h0={i:Q((i*17+k)%37-18,71)for i in range(486)if(i*17+k)%37!=18}
  J0={i:(i*11+k)%19-9 for i in range(324)if(i*11+k)%19!=9}
  f=N.add((base(a),1),(P.arithmetic_delta(2,h0),1),(J0,1))
  fixtures.append(construct(a,f,h0,J0,atoms));print('densefixture',a,fixtures[-1]['radius'],flush=True)
 hostiles=[]
 a=(Q(1,6),)*3;h0={};J0={};f=base(a)
 for label,aa,ff in [('negative mass',(-Q(1,6),Q(1,6),Q(1,6)),f),('outside totalcentered guard',(Q(1,3),)*3,base((Q(1,3),)*3)),('uncompensated native coordinate',a,N.add((f,1),({313:Q(1,101)},1)))]:
  try:construct(aa,ff,h0,J0,atoms);raise AssertionError('hostileaccepted')
  except ValueError as e:hostiles.append(dict(label=label,rejection=str(e)))
 # New18-face cut strictly exceeds every one/two-star lower bound.
 a=(Q(1,6),)*3
 assert forms(a)[6]==Q(1,36)>max(forms(a)[:6])
 out=dict(schema='Theory365WholeThreeStarUniformLeafCone-v1',automatic_promotions=0,native_roots=[0,1,2],internal_faces=sorted(INTERNAL),literal_six_leaves=LEAVES,cut_subsets=[list(S)for S in SUBSETS],cut_weights=WEIGHTS,
  region_vertex_counts=[len(r['vertices'])for r in regions],distinct_vertices=len(vs),regions=regions,atoms=atoms,dense_fixtures=fixtures,hostiles=hostiles,
  exact_family='all nonnegative rational a,b,c,0<a+b+c<=1/2;uniformsixouterfaces perstar;literal fullf,h0,J0',
  exact_global_modular_radius='max(a/8,b/8,c/8,(a+b)/14,(a+c)/14,(b+c)/14,(a+b+c)/18)',
  naive_one_two_star_hostile=dict(a=list(map(str,a)),falsebound=str(max(forms(a)[:6])),actual=str(Q(1,36)),witness18facecycle=enc(CUTS[6])),
  nonclaims=['all18nonuniformamplitudes','arbitrary84phaseglobalradius','all-degreepolynomialhigherreceiver'],native_original_C4_added=0)
 (OUT/'multistar-whole-cone-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('whole3mass cone',len(vs),'vertices; counts',[len(r['vertices'])for r in regions],'PASS',flush=True)

if __name__=='__main__':main()
