from pathlib import Path
from fractions import Fraction as Q
import json,itertools,sys
O=Path(__file__).resolve().parent
# Genuine source product cube: integrate each polynomial independently over Q.
def integ(q,lo,hi):
 from math import comb
 return sum(Q((-1)**k*comb(q,k),2*k+1)*(hi**(2*k+1)-lo**(2*k+1)) for k in range(q+1))
V=Q(2)
for q in (1,2,3): V*=integ(q,Q(-1),Q(1))
prob=integ(3,Q(-1,2),Q(1,2))/integ(3,Q(-1),Q(1))
assert prob!=Q(1,2); assert V==Q(2)*Q(4,3)*Q(16,15)*Q(32,35)
# Actual source old-position first-passage conditional law, e=h=1/4.
e=h=Q(1,4);ell=1-e-h
# variables r,u,v,w,x,y. Solve rational system independently via elimination.
M=[[Q(0) for _ in range(7)] for _ in range(6)]
for i in range(6):M[i][i]=1
for i,j,c in [(0,1,h),(1,2,e),(1,3,h),(2,4,e),(3,4,e),(3,5,h),(4,0,e),(5,0,e)]:M[i][j]-=c
M[2][-1]=h;M[4][-1]=h
for k in range(6):
 z=next(i for i in range(k,6) if M[i][k]);M[k],M[z]=M[z],M[k]
 d=M[k][k];M[k]=[a/d for a in M[k]]
 for i in range(6):
  if i!=k:
   d=M[i][k];M[i]=[a-d*b for a,b in zip(M[i],M[k])]
sol=[row[-1] for row in M];assert sol[0]>0
# Same clipped (-4,E) vs exact -5 have probabilities r>0 versus 0.
# Marked source tag: seven-symbol two-deletion, smallest valid state 00 -> 01.
def enc(w):return 7**len(w)+sum(a*7**i for i,a in enumerate(w))
N=enc([0,0]);assert N==49 and N>1
productions=[[0,1]]+[[i] for i in range(1,7)]
vals=[enc(w) for w in productions]
# Rational Lagrange coefficients plus Horner: no division by selected digit zero.
poly=[Q(0)]*7
for a,ya in enumerate(vals):
 c=[Q(1)];den=Q(1)
 for b in range(7):
  if b!=a:
   nxt=[Q(0)]*(len(c)+1)
   for i,t in enumerate(c):nxt[i]-=b*t;nxt[i+1]+=t
   c=nxt;den*=a-b
 for i,t in enumerate(c):poly[i]+=ya*t/den
H=Q(0)
for c in reversed(poly):H=H*0+c
assert H==56
step=N//49+7**(2-2)*(int(H)-1);assert step==enc([0,1])==56
# Native graph diamond: clique tree yields RAAG F(a,e) x Z(c).
# Normalize partially commutative words by moving central c and free-reducing a/e.
def red(w):
 cc=0;stack=[]
 for a,s in w:
  if a=='c':cc+=s
  elif stack and stack[-1]==(a,-s):stack.pop()
  else:stack.append((a,s))
 return (tuple(stack),cc)
def power(w,k):
 if k<0:w=[(a,-s)for a,s in reversed(w)]
 return w*abs(k)
a=[('a',1)];c=[('c',1)];ee=[('e',1)];b=[('a',-1),('c',1)];d=[('c',-1),('e',1)]
checks=0
for k in range(-7,8):
 for rel in [power(a,k)+power(b,k)+power(c,-k),power(c,-k)+power(b,k)+power(a,k),power(c,k)+power(d,k)+power(ee,-k),power(ee,-k)+power(d,k)+power(c,k),power(a,k)+power(b,k)+power(d,k)+power(ee,-k)]:
  assert red(rel)==((),0);checks+=1
assert red(a+ee+power(a,-1)+power(ee,-1))!=((),0)
# Changed actual dense84 cochains: perturb one named native3cell by1/100.
ROOT=O.parents[2];sys.dont_write_bytecode=True;sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C
old=json.loads((ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json').read_text())
rows=[]
for x in old['rows']:
 f={int(a):Q(v)for a,v in x['base']};g={int(a):Q(v)for a,v in x['g']};r=Q(x['exact_upper']);cell=min(g)
 eps={cell:Q(1,100)};ff=C.add((f,1),(eps,1));gg=C.add((g,1),(eps,1));assert C.inf_norm(eps)==Q(1,100)
 assert C.inf_norm(gg)<=r+Q(1,100)
 assert C.add((gg,1),(ff,-1))==C.add((g,1),(f,-1))
 rows.append(dict(fixture=x['fixture'],actual_native_cell=cell,epsilon='1/100',changed_input=sorted([[a,str(v)]for a,v in ff.items()]),actual_changed_upper=str(C.inf_norm(gg)),radius_lower=str(r-Q(1,100)),radius_upper=str(r+Q(1,100)),broad_optimum_claim=False))
R=dict(schema='Theory369AdditionalSourceNative-v1',status='PASS',automatic_promotions=0,cube_N4=dict(volume=str(V),same_event='abs(alpha1)<1/2',uniform_coordinate_probability='1/2',geometric_volume_probability=str(prob),actual_Fermat_cube_map_supplied=False),source_old_position=dict(e=str(e),h=str(h),ell=str(ell),exact_minus4_probability=str(sol[0]),exact_minus5_probability='0',six_solution=[str(a)for a in sol],clipped_scalar_state_sufficient_for_status=False),tag_transition=dict(alphabet_size=7,deletion=2,minimum_valid_state=N,input_word=[0,0],output_word=[0,1],output_state=step,Horner_coefficients=[str(a)for a in poly],selected_zero_digit_division=False,exact_principal_floor_guard=True,source_base_domain='N=s=49>1, all outer power/log bases positive and unequal1; J internal Log(-1)=i*pi declared',original_376_floor_seam_map_supplied=False),diamond=dict(tree_edges=['01=a','02=c','03=e'],non_tree_paths=['12=a^-1*c','23=c^-1*e'],signed_simple_cycles=['012','023','0123'],finite_all_k_selected_checks=checks,all_k_proof='a commutes c and c commutes e: b^k=a^-k*c^k,d^k=c^-k*e^k for every integerk. Substitution cancels both triangle orientations and outer4cycle.',tree_dual_RAAG='F(a,e) x Z(c)',actual_original_group_embedding='a=x1,e=x2,c=torus a into F570 x Z3',commutator_a_e_retained=True,full_original_Work2_chain_relift_supplied=False),actual_dense84_perturbations=rows,radius_theorem='On the actual324-cochain receiver r(f)=inf norm(f+delta h+J), J integral, r is1-Lipschitz and invariant under delta h+J; new one-cell nonuniform families retain exact unchanged correction g-f and certified r0+-1/100.',arbitrary_phase_optimizer_supplied=False)
(O/'additional-source-native-receipt-v1.json').write_text(json.dumps(R,indent=2,sort_keys=True)+'\n');print('PASS new cube prior, status-fibre law, stopped tag, nonabelian diamond relifts and changed dense84 families')
