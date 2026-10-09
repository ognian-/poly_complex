"""New actual positive histories and a full simplex prism in one source branch."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory363/work2-fold'))
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import halfline_recorder as R
import heisenberg_probe as H
OUT=Path(__file__).resolve().parent
def tape(word):
 # Filled left halfline, finite positive-history prefix, separately empty right tail.
 return {j:(0,1 if j==-1 else 0,'#' if j<0 else word[j] if j<len(word) else 'perp') for j in range(-3,9)}
def run_scan(word):
 t=tape(word);control='Si0';head=0;trace=[]
 for k in range(11):
  win=tuple(t.get(head+j,(0,0,'#' if head+j<0 else 'perp')) for j in [-1,0,1])
  step=R.step(control,win);assert step is not None
  nxt,e,w,row=step
  for j,c in zip([-1,0,1],w):t[head+j]=c
  trace.append(dict(control=control,head=head,input_window=[list(c) for c in win],target_control=nxt,move=e,row=row))
  head+=e;control=nxt
  if row=='erase':break
 assert [x['row'] for x in trace]==['scan']*4+['append']+['return']*5+['erase']
 assert control=='Rq' and head==-1
 return trace
words=[('i0','i1','i1','i0'),('i1','i0','i0','i1')]
traces=[run_scan(w) for w in words]
products=[]
for w in words:
 g=H.E
 for c in w:g=H.mul(g,H.X if c=='i0' else H.Y)
 products.append(g)
assert products[0]==products[1]==(2,2,2)
# Actual right-track codes include the separately constant empty tail after4.
empty=R.CELLS.index((0,0,'perp'));emptydigit=1+3*empty
codes=[R.code(tuple((0,0,c) for c in w))+Q(emptydigit,48*R.B**4) for w in words]
assert codes[0]!=codes[1]
branch=R.branch('Rq',((0,0,'#'),(0,0,'i0'),(0,0,'perp')))
assert branch and branch['e']==1
sealed=json.load(open('campaign-code/theory363/work2-fold/halfline-full-branches-v1.json'))
matches=[(i,r) for i,r in enumerate(sealed,1) if r['control']==branch['control'] and r['input']==branch['input']]
assert len(matches)==1;index,old=matches[0]
assert old==branch
B=R.B;K=len(R.CONTROLS);sigma=Q(1,8*(K+1));terminal='Rh';order=[c for c in R.CONTROLS if c!=terminal]
def lower(c):return (Q(3,4),Q(1,4)) if c==terminal else (Q(1,8)+2*order.index(c)*sigma,Q(1,4))
source_lower=lower(branch['control']);target_lower=lower(branch['target_control'])
le=tuple(map(tuple,branch['source_left']));ri=tuple(map(tuple,branch['source_right']));tl=tuple(map(tuple,branch['target_left']));tr=tuple(map(tuple,branch['target_right']))
src0=(source_lower[0]+sigma*R.code(le),source_lower[1]+sigma*R.code(ri));tgt0=(target_lower[0]+sigma*R.code(tl),target_lower[1]+sigma*R.code(tr))
sizes=(sigma/Q(B**len(le)),sigma/Q(B**len(ri)));tsizes=(sigma/Q(B**len(tl)),sigma/Q(B**len(tr)))
pc=tuple(src0[j]+sizes[j]/2 for j in range(2));qc=tuple(tgt0[j]+tsizes[j]/2 for j in range(2));A=(Q(1,B),Q(B));trans=tuple(qc[j]-A[j]*pc[j] for j in range(2))
vs=[(src0[0]+sizes[0]*u,src0[1]+sizes[1]*v,Q(1,4)) for u,v in [(Q(1,3),Q(1,3)),(Q(2,3),Q(1,3)),(Q(1,3),Q(2,3))]]
image=[(A[0]*v[0]+trans[0],A[1]*v[1]+trans[1],Q(1,4)) for v in vs]
assert all(tgt0[j]<v[j]<tgt0[j]+tsizes[j] for v in image for j in range(2))
zi=Q(1,2)+Q(index,4*(len(sealed)+1));epsilon=sigma/Q(4*B**3);heightpad=Q(1,16*(len(sealed)+1))
def floor_digits(x,n):
 out=[]
 for j in range(n):
  x*=B;d=x.numerator//x.denominator;out.append(d);x-=d
 return out
floorchecks=[]
for v in vs:
 assert floor_digits((v[0]-source_lower[0])/sigma,1)==[1+3*R.NUM[c] for c in le]
 assert floor_digits((v[1]-source_lower[1])/sigma,2)==[1+3*R.NUM[c] for c in ri]
 floorchecks.append(dict(source=list(map(str,v)),target=list(map(str,image[len(floorchecks)])),decoded_actual_prefixes=True))
# Closed whole prefix rectangles have a real floor seam at their upper endpoints.
assert floor_digits(R.code(le)+Q(1,B),1)!=[1+3*R.NUM[c] for c in le]
def addchain(terms):
 d=defaultdict(int)
 for c,s in terms:
  for a,v in c.items():d[a]+=s*v
 return {a:v for a,v in d.items() if v}
def boundary(s):
 return addchain([({s[:i]+s[i+1:]:1},(-1)**i) for i in range(len(s))])
def prism(s):
 return addchain([({tuple((v,0) for v in s[:i+1])+tuple((v,1) for v in s[i:]):1},(-1)**i) for i in range(len(s))])
def chainboundary(c):return addchain([(boundary(s),v) for s,v in c.items()])
def chainprism(c):return addchain([(prism(s),v) for s,v in c.items()])
checks=[]
for n in range(5):
 s=tuple(range(n+1));lhs=addchain([(chainboundary(prism(s)),1),(chainprism(boundary(s)),1)])
 rhs={tuple((v,1) for v in s):1,tuple((v,0) for v in s):-1};assert lhs==rhs
 checks.append(dict(dimension=n,prism_simplex_count=n+1,boundary_identity=True))
actualprisms=[dict(sign=(-1)**i,ordered_prism_vertices=[dict(original_vertex=j,time=0) for j in range(i+1)]+[dict(original_vertex=j,time=1) for j in range(i,3)],singular_map='alpha -> H(sum alpha of upper vertices, sum alpha*actual_source_vertex)',source_simplex_vertices=[list(map(str,v)) for v in vs]) for i in range(3)]
out=dict(schema='Theory364ActualRecorderHistoryPrismMetric-v1',automatic_promotions=0,positive_history_pair=dict(words=[list(w) for w in words],common_initial_control='Si0',full_tape_guard='leftfilled# with unique mark at-1; currenthistory four i0/i1 records, rightemptyperp constanttail; workall0',full_actual_transition_traces=traces,right_codes=list(map(str,codes)),code_difference=str(codes[0]-codes[1]),Heisenberg_products=[list(g) for g in products],compression_faithful=False,initialized_source_machine_reachability_claim=False,faithfulness_obstruction='equal actual Heis product already untruncated; retained fullhistory digits differ, so every Heis-product-only observer forgets these two admitted states'),actual_branch=dict(branch=branch,retained_input_index=index,retained_input_branch_count=len(sealed),state_square_side=str(sigma),source_prefix_rectangle_lower=list(map(str,src0)),source_prefix_sides=list(map(str,sizes)),target_prefix_rectangle_lower=list(map(str,tgt0)),target_prefix_sides=list(map(str,tsizes)),source_center=list(map(str,pc)),target_center=list(map(str,qc)),linear=list(map(str,A)),translation=list(map(str,trans)),height=str(zi),padding=str(epsilon),height_padding=str(heightpad)),actual_simplex_floor_checks=floorchecks,actual_prisms=actualprisms,prism_boundary_checks=checks,metric=dict(Jacobian_determinant='1',full_Euclidean_pullback_metric=['1/2401','2401','1'],forward_and_inverse_energy_bound=['1/2401','2401'],linear_coordinate_tests_attain_bounds=True,not_metric_isometry=True),floor=dict(minimum_prefix_tail='1/48',maximum_prefix_tail='23/24',exact_first_difference_gap='33/(16*49^n)',sufficient_T_step_initial_precision='delta<1/(48*49^(T+2)) in normalized state charts',whole_closed_box_upper_endpoint_prefix_decode_rejected=True,alltime_uniform_precision=False),routing_scope='genuine mean-zero solenoidal neighborhood flow for selected branch; no simultaneous-all-box original-native-chain adapter',forcing_scope='selected cutoff flow has an actual general mean-zero force f=dtV+(V dot grad)V-nu Laplacian V, pressure0; this is a freely chosen force, not unforced dynamics or imposed-force solution',missing_maps=['original native cubical addresses to actual singular simplex and every full floor/seam boundary','simultaneous source machine initialized encoding/full native forcing/observer adapter','a free-history producer that separates positive order words, with chain comparison to the group receiver'])
(OUT/'recorder-history-prism-metric-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('positive history products',products,'code difference',codes[0]-codes[1],flush=True)
print('actual branch',index,'height',zi,'3 actual prism maps; dimensions0..4 boundary PASS',flush=True)
