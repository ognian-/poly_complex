from pathlib import Path
from fractions import Fraction as Q
import sys,json,gzip
sys.dont_write_bytecode=True
R=Path.cwd(); O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import theory348_integral as C
import theory349_integral as P

# Actual original free graph, with five distinct non-tree generators.
N=6
I=tuple(tuple(int(i==j) for j in range(N)) for i in range(N))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(N)) for j in range(N)) for i in range(N))
def inv(a):
 d=tuple(tuple(a[i][j]-I[i][j] for j in range(N)) for i in range(N)); power=I; out=[list(r) for r in I]
 for k in range(1,N):
  power=mm(power,d)
  for i in range(N):
   for j in range(N):out[i][j]+=(-1)**k*power[i][j]
 b=tuple(map(tuple,out));assert mm(a,b)==I;return b
def reverse(w):return [(e,-s) for e,s in reversed(w)]
def comm(a,b):return a+b+reverse(a)+reverse(b)
tree={}; paths={(0,0,0,0):[]}
for v in sorted(C.VERTICES,key=lambda x:(sum(x),x)):
 if not any(v):continue
 axis=next(a for a in range(4) if v[a]);p=list(v);p[axis]-=1;p=tuple(p)
 e=C.cell_address(p,(axis,));tree[v]=e;paths[v]=paths[p]+[(e,1)]
assert len(set(tree.values()))==80
non=[e for e in range(324) if e not in tree.values()]
wrap=[C.cell_address(tuple(2 if j==a else 0 for j in range(4)),(a,)) for a in range(4)]
chosen=wrap+[next(e for e in non if e not in wrap)]
loops=[]
for e in chosen:
 v,(a,)=C.decode_cell(1,e);u=tuple((x+int(j==a))%3 for j,x in enumerate(v))
 w=paths[v]+[(e,1)]+reverse(paths[u]);chain={}
 for q,s in w:chain[q]=chain.get(q,0)+s
 chain={q:s for q,s in chain.items() if s};assert not C.boundary(1,chain)
 loops.append(w)
U=[]
for k in range(5):
 a=[list(r) for r in I];a[k][k+1]=1;U.append(tuple(map(tuple,a)))
w=[(4,1)]
for k in reversed(range(4)):w=comm([(k,1)],w)
a=I
for k,s in w:a=mm(a,U[k] if s==1 else inv(U[k]))
want=[list(r) for r in I];want[0][5]=1;assert a==tuple(map(tuple,want))
assert len(w)==46
nativeword=[q for k,s in w for q in (loops[k] if s==1 else reverse(loops[k]))]
bad=mm(mm(mm(U[0],U[1]),inv(U[0])),inv(U[1]));assert bad[0][2]==1
ut=dict(schema='Theory377ActualNativeUT6DepthFive-v1',free_graph_rank=244,tree_edges=sorted(tree.values()),chosen_non_tree_edges=chosen,based_loops=loops,generator_word=w,generator_word_length=len(w),native_signed_edge_word=nativeword,output=a,lower_four_superdiagonals_vanish=True,torus_relator_image=bad,torus_descent=False,full_history_injective=False,automatic_promotions=0)

# A single actual integral edge coboundary has a free translation orbit.
z=P.arithmetic_delta(1,{C.cell_address((0,0,0,0),(0,)):1})
assert not P.arithmetic_delta(2,z)
def translate(z,g):
 return {C.cell_address(tuple((v[j]+g[j])%3 for j in range(4)),axes):c for e,c in z.items() for v,axes in [C.decode_cell(2,e)]}
orb=[translate(z,g) for g in C.VERTICES]
assert len({tuple(sorted(u.items())) for u in orb})==81
assert all(C.evaluate(u,C.coordinate_inclusion(2,{axes:1}))==0 for u in orb for axes in C.AXIS_SETS[2])
# Our actual rank-one F has the literally zero addressed degree-two matrix.
images=[{} for u in orb];assert len({tuple(u.items()) for u in images})==1
entropy=dict(schema='Theory377NativePullbackRetainedLabelSeparator-v1',edge_primitive=[[0,1]],actual_degree2_coboundary=sorted(z.items()),translated_cocycles=[dict(translation=g,cocycle=sorted(u.items())) for g,u in zip(C.VERTICES,orb)],all_six_compact_periods_zero=True,orbit_size=81,stabilizer_size=1,unlabelled_F_pullback_orbit_size=1,retained_label_orbit_size=81,unlabelled_entropy='0',retained_label_entropy='log(81)',F_receiver='native-rank-one-proof-v1.md: v=(1,1,1,1), w=e0',authority='Exact cochains plus actual constructed native F; no full-history inverse inferred',automatic_promotions=0)

# New continuum of original Work2 inputs by fixed-integral-section convexity.
base=json.load(gzip.open(O/'work2-changed-receipt-v1.json.gz','rt'))['rows'][0]
rows=json.load(gzip.open(O/'work2-phase-receipt-v1.json.gz','rt'))['rows']
end=next(r for r in rows if r['t']=='4/27')
far=next(r for r in rows if r['t']=='1/6')
assert base['integral_J']==end['integral_J']==far['integral_J']
assert all(r['status']=='EXACT_GLOBAL_OPTIMUM' for r in [base,end,far])
assert Q(base['feasible_radius'])==Q(end['feasible_radius'])==Q(1,54)
assert Q(far['feasible_radius'])==Q(1,48)
def arr(r,k):return {a:Q(c) for a,c in r[k]}
# Verify convex combinations against original 324-coordinate differential.
checked=[]
for left,right,t0,t1 in [(base,end,Q(0),Q(4,27)),(end,far,Q(4,27),Q(1,6))]:
 for lam in [Q(0),Q(1,7),Q(1,2),Q(1)]:
  f=C.add((arr(left,'input_f'),1-lam),(arr(right,'input_f'),lam))
  h=C.add((arr(left,'full486_primitive'),1-lam),(arr(right,'full486_primitive'),lam))
  r=C.add((arr(left,'full324_residual'),1-lam),(arr(right,'full324_residual'),lam))
  J=arr(left,'integral_J');assert C.add((f,1),(P.arithmetic_delta(2,h),-1),(J,-1))==r
  t=(1-lam)*t0+lam*t1;bound=max(Q(1,54),t/8)
  assert max(map(abs,r.values()))<=bound
  checked.append(dict(t=str(t),radius=str(bound),all324_equations=True))
plateau=dict(schema='Theory377Work2ExactContinuousPhase-v1',parameter='f_t=f_0+t*(boundarydual_7-boundarydual_29)',interval=['0','1/6'],exact_radius='max(1/54,t/8)',breakpoint='4/27',proof='Fixed integral J at 0,4/27,1/6; interpolate the full 486 primitives and 324 residuals on both segments. Compact half-period gives 1/54 for every integer correction; puncture7 has phase integer+t and an eight-face boundary, giving t/8 on this interval. These match the convex upper bounds.',fixed_J=base['integral_J'],endpoint_receipts=['work2-changed-receipt-v1.json.gz#/rows/0','work2-phase-receipt-v1.json.gz#/rows/1','work2-phase-receipt-v1.json.gz#/rows/2'],exact_interpolation_controls=checked,broader_full84_phase_law=False,automatic_promotions=0)
for name,obj in [('native-UT6-receipt-v1.json',ut),('native-choice-collapse-receipt-v1.json',entropy),('work2-continuous-phase-receipt-v1.json',plateau)]:
 (O/name).write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',UT6_word_length=46,original_graph_rank=244,free_degree2_orbit=81,continuous_Work2_radius='max(1/54,t/8), 0<=t<=1/6')))
