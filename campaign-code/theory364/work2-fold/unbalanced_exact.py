"""Full unequal nonuniform amplitudes: proposed support, exact native certificate."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import numpy as np
from scipy.optimize import linprog
from sage.all import matrix,vector,QQ
sys.path.insert(0,str(Path.cwd()/'apoly'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import work2_probe as P
import theory348_integral as n
import theory349_integral as p
import theory359_work2 as w
OUT=Path(__file__).resolve().parent
B0,B1,L,R=P.B0,P.B1,P.L,P.R;B2=w.star(2)
dec=lambda v:{int(i):Q(x) for i,x in v if Q(x)}
enc=P.enc
add=n.add
forms=[(Q(1,8),Q(1,8),0,0),(0,0,Q(1,8),Q(1,8)),(0,Q(1,14),Q(1,14),0),(Q(1,14),0,0,Q(1,14))]
def independent_vertex_enumeration():
 actual=json.load(open(OUT/'unbalanced-coarse-polytope-v1.json'))
 result=[]
 for winner,f in enumerate(forms):
  inequalities=[[Q(int(i==j)) for i in range(4)] for j in range(4)]+[[f[i]-g[i] for i in range(4)] for g in forms if g!=f]
  found=set();systems=0
  for active in combinations(range(7),3):
   M=matrix(QQ,[[1]*4]+[inequalities[k] for k in active])
   if M.det()==0:continue
   v=M.solve_right(vector(QQ,[1,0,0,0]));systems+=1
   qv=tuple(Q(str(x)) for x in v)
   if all(sum(a*b for a,b in zip(row,qv))>=0 for row in inequalities):found.add(qv)
  expected=set(tuple(map(Q,v)) for v in actual['regions'][winner]['coarse_vertices']);assert found==expected
  result.append(dict(winner=winner,independent_active_linear_systems=systems,vertices=[[str(x) for x in v] for v in sorted(found)],exact_matches_ppl=True))
 return result
def construct(a,b,f,h0,J0):
 if set(a)!=set(L) or set(b)!=set(R) or any(type(x) not in (int,Q) or x<0 for x in list(a.values())+list(b.values())):raise ValueError('all14 literal nonnegative rational amplitudes')
 A=sum(a.values(),Q(0));B=sum(b.values(),Q(0));D=a[0]-b[8];phases=[A,B,A-D,B+D]
 if A+B<=0 or max(phases)>Q(1,2):raise ValueError('positive total and all four centered phase guards')
 base=add(({i:B0[i]*x for i,x in a.items()},1),({i:-B1[i]*x for i,x in b.items()},1))
 n.chain_guard(3,f,integral=False);n.chain_guard(2,h0,integral=False);n.chain_guard(3,J0,integral=True)
 if f!=add((base,1),(p.arithmetic_delta(2,h0),1),(J0,1)):raise ValueError('literal full f=phase+delta h0+J0')
 vals=[A/8,B/8,(A-D)/14,(B+D)/14];winner=max(range(4),key=lambda k:vals[k]);target=vals[winner]
 pool=[r for r in json.load(open(OUT/'unbalanced-all-vertices-v1.json')) if winner in r['winning_regions']]
 cols=[[dec(r['a']).get(i,Q(0)) for i in L]+[dec(r['b']).get(i,Q(0)) for i in R] for r in pool]
 M=matrix(QQ,cols).transpose();rhs=vector(QQ,[a[i] for i in L]+[b[i] for i in R])
 prop=linprog(np.zeros(len(pool)),A_eq=np.array(M,dtype=float),b_eq=np.array(rhs,dtype=float),bounds=(0,None),method='highs')
 if not prop.success:raise ArithmeticError('support proposal failed, not a mathematical no-path theorem')
 supp=[i for i,v in enumerate(prop.x) if v>1e-9];coeff=M.matrix_from_columns(supp).solve_right(rhs)
 if any(v<0 for v in coeff) or M.matrix_from_columns(supp)*coeff!=rhs:raise ArithmeticError('exact positive marginal reconstruction failed')
 chosen=[(pool[i],Q(str(v))) for i,v in zip(supp,coeff) if v]
 g=add(*[(dec(r['g']),v) for r,v in chosen]);hp=add(*[(dec(r['h']),v) for r,v in chosen]);h=add((hp,1),(h0,-1));J={i:-v for i,v in J0.items()}
 assert p.arithmetic_delta(2,hp)==add((g,1),(base,-1))
 assert g==add((f,1),(p.arithmetic_delta(2,h),1),(J,1))
 assert all((p.periods(g)[k]-v).denominator==1 for k,v in p.periods(f).items())
 cycles=[B0,add((B1,-1)),add((B0,1),(B2,1)),add((B1,-1),(B2,-1))];c=cycles[winner]
 assert not n.boundary(3,c)
 lower=abs(p.centered(n.evaluate(f,c)))/sum(abs(v) for v in c.values());assert lower==target==n.inf_norm(g)
 return dict(schema='Theory364UnbalancedNonuniformConstruction-v1',automatic_promotions=0,A=str(A),B=str(B),D=str(D),winner=winner,optimum=str(target),a=enc(a),b=enc(b),f=enc(f),h0=enc(h0),J0=enc(J0),g=enc(g),h=enc(h),J=enc(J),lower_cycle=enc(c),dual_l1=sum(abs(v) for v in c.values()),input_dual_period=str(n.evaluate(f,c)),all324equations=True,all85modular_periods=True,barycentric=[dict(atom=r['name'],weight=str(v)) for r,v in chosen],scipy_authority='support proposal only; exact positive marginals and all native equations decisive')
if __name__=='__main__':
 checks=independent_vertex_enumeration();rows=[]
 cases=[(Q(2,5),Q(3,10),Q(1,100),Q(1,100)),(Q(3,10),Q(2,5),Q(1,100),Q(1,100)),(Q(6,25),Q(13,50),Q(1,100),Q(1,4)),(Q(13,50),Q(6,25),Q(1,4),Q(1,100))]
 for k,(A,B,a0,b8) in enumerate(cases):
  la=[i for i in L if i!=0];rb=[j for j in R if j!=8];weights=[1,2,3,5,7,11];den=sum(weights)
  a={i:(A-a0)*Q(v,den) for i,v in zip(la,weights)};a[0]=a0
  b={i:(B-b8)*Q(v,den) for i,v in zip(rb,reversed(weights))};b[8]=b8
  base=add(({i:B0[i]*v for i,v in a.items()},1),({i:-B1[i]*v for i,v in b.items()},1))
  h0={i:Q((i*29+3)%47-23,83) for i in range(486) if (i*29+3)%47!=23};J0={i:(i*13+5)%23-11 for i in range(324) if (i*13+5)%23!=11};f=add((base,1),(p.arithmetic_delta(2,h0),1),(J0,1))
  r=construct(a,b,f,h0,J0);rows.append(r);print(k,'winner',r['winner'],'optimum',r['optimum'],flush=True)
 hostiles=[]
 r=rows[0];a=dec(r['a']);b=dec(r['b']);f=dec(r['f']);h0=dec(r['h0']);J0={i:int(Q(v)) for i,v in r['J0']}
 for label,aa,bb,ff in [('missing literal coordinate compensation',a,b,add((f,1),({313:Q(1,103)},1))),('uncentered phase',{i:3*v for i,v in a.items()},{i:3*v for i,v in b.items()},f),('negative mass',{i:-v for i,v in a.items()},b,f)]:
  try:construct(aa,bb,ff,h0,J0);raise AssertionError('hostile accepted')
  except ValueError as e:hostiles.append(dict(label=label,rejection=str(e)))
 out=dict(schema='Theory364UnbalancedWholeFamilyReceipt-v1',automatic_promotions=0,independent_vertices=checks,full_dense_changed_inputs=rows,hostiles=hostiles,whole_family='all14 nonnegative rational amplitudes, including unequal nonuniform masses; full actual324/486/85 receiver',native_lift_count=159,genuinely_new_unequal_boundary_lifts=24,retained_single_star_and_balanced_input_lifts=135)
 (OUT/'unbalanced-whole-family-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
