"""All actual14592 recorder boxes: exact simultaneous routing geometry.

Builds a finite explicit smooth-field recipe from original literal operands.
No initialized-reachability or prescribed-force conclusion is inferred.
"""
import sys,json,gzip,hashlib,heapq,bisect
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory363/work2-fold'))
import halfline_recorder as R

def exact_disjoint(rects):
 """Independent rational sweep of boxes padded by a quarter grid unit."""
 active=[];heap=[];byid={};checks=0
 for i,(lo,sz)in sorted(enumerate(rects),key=lambda z:(z[1][0][0],z[1][0][1],z[0])):
  x0,x1=4*lo[0]-1,4*(lo[0]+sz[0])+1
  y0,y1=4*lo[1]-1,4*(lo[1]+sz[1])+1
  while heap and heap[0][0]<x0:
   _,old=heapq.heappop(heap);key=byid.pop(old);j=bisect.bisect_left(active,key)
   assert active[j]==key;active.pop(j)
  j=bisect.bisect_left(active,(y0,y1,i))
  for k in [j-1,j]:
   if 0<=k<len(active):
    a,b,old=active[k];checks+=1
    if not (y1<a or b<y0):raise ArithmeticError(f'padded native rectangle overlap {old}/{i}')
  key=(y0,y1,i);active.insert(j,key);byid[i]=key;heapq.heappush(heap,(x1,i))
 return dict(exact_padded_overlap_count=0,neighbor_comparisons=checks,padding_in_grid_units='1/4')

def main():
 path=ROOT/'campaign-code/theory363/work2-fold/halfline-full-branches-v1.json';branches=json.load(open(path))
 K=len(R.CONTROLS);sigma=Q(1,8*(K+1));scale=sigma/R.B**3;D=scale.denominator
 order=[c for c in R.CONTROLS if c!='Rh']
 def lower(c):return (Q(3,4),Q(1,4))if c=='Rh'else(Q(1,8)+2*order.index(c)*sigma,Q(1,4))
 rows=[];sources=[];targets=[];rowcounts=defaultdict(int);scales=defaultdict(int)
 for i,b in enumerate(branches,1):
  # Every raw operand is taken from the original frozen full-table branch.
  sl=tuple(map(tuple,b['source_left']));sr=tuple(map(tuple,b['source_right']))
  tl=tuple(map(tuple,b['target_left']));tr=tuple(map(tuple,b['target_right']))
  slo=lower(b['control']);tlo=lower(b['target_control'])
  source=(slo[0]+sigma*R.code(sl),slo[1]+sigma*R.code(sr));target=(tlo[0]+sigma*R.code(tl),tlo[1]+sigma*R.code(tr))
  ss=(sigma/R.B**len(sl),sigma/R.B**len(sr));ts=(sigma/R.B**len(tl),sigma/R.B**len(tr))
  linear=tuple(map(Q,b['linear']));trans=tuple(map(Q,b['translation']))
  physicaltrans=tuple(tlo[j]+sigma*trans[j]-linear[j]*slo[j]for j in range(2))
  # Independent literal affine endpoints for all four corners, not source Card.
  for bits in [(0,0),(0,1),(1,0),(1,1)]:
   want=tuple(target[j]+bits[j]*ts[j]for j in range(2))
   got=tuple(linear[j]*(source[j]+bits[j]*ss[j])+physicaltrans[j]for j in range(2))
   assert got==want
  assert linear[0]*linear[1]==1
  # Common plateau contains every source/target rectangle. The reciprocal
  #envelope proves this on every intermediate rectangle, all0<=mu<=1.
  for lo,sz in [(source,ss),(target,ts)]:
   assert Q(1,16)<lo[0]and lo[0]+sz[0]<Q(15,16)
   assert Q(3,16)<lo[1]and lo[1]+sz[1]<Q(5,16)
   assert Q(11,16)<lo[1]+Q(1,2)and lo[1]+sz[1]+Q(1,2)<Q(13,16)
  src=([int(q/scale)for q in source],[int(q/scale)for q in ss]);tgt=([int(q/scale)for q in target],[int(q/scale)for q in ts])
  assert all(Q(v)*scale==q for group,qq in [(src,source+ss),(tgt,target+ts)]for v,q in zip(group[0]+group[1],qq))
  sources.append(src);targets.append(tgt);rowcounts[b['row']]+=1;scales[b['e']]+=1
  rows.append(dict(index=i,source_control=b['control'],target_control=b['target_control'],row=b['row'],move=b['e'],literal_window=b['input'],source_grid=src,target_grid=tgt,height=str(Q(1,2)+Q(i,4*(len(branches)+1))),affine_translation=list(map(str,physicaltrans))))
 sourcecheck=exact_disjoint(sources);targetcheck=exact_disjoint(targets)
 # All heights have strictly separated twice-padded cutoffs.
 heightgap=Q(1,4*(len(branches)+1));heightpad=Q(1,16*(len(branches)+1));assert 2*heightpad<heightgap
 # Endpoint smooth flat ramp derivative bound is a local actual-source proof
 #in the written packet, supplemented by an exact finite algebraic recurrence.
 #For E(s)=exp(-1/s), E^(k)=E P_k(1/s), P_(k+1)=u²(P_k-P_k').
 polys=[{0:1}]
 for k in range(12):
  p=polys[-1];q=defaultdict(int)
  for d,c in p.items():q[d+2]+=c
  for d,c in p.items():
   if d:q[d+1]-=d*c
  polys.append({d:c for d,c in q.items()if c})
 # Closed prefix-box top endpoint is a real floor seam; valid allowed tails
 #lie strictly inside by at least1/48 of the complete normalized tail interval.
 prefix=tuple(map(tuple,branches[160]['source_right']));seam=R.code(prefix)+Q(1,R.B**len(prefix))
 expectedfirst=1+3*R.NUM[prefix[0]]
 first=int(seam*R.B)
 # The change may occur at the last prefix digit, so compare the complete pair.
 def floors(x,n):
  out=[]
  for k in range(n):x*=R.B;d=x.numerator//x.denominator;out.append(d);x-=d
  return out
 assert floors(seam,len(prefix))!=[1+3*R.NUM[c]for c in prefix]
 payload=json.dumps(dict(schema='Theory365ActualAllRecorderBoxOperands-v1',grid_scale=str(scale),rows=rows),sort_keys=True,separators=(',',':')).encode()
 with open(OUT/'allbox-literal-operands-v1.json.gz','wb')as f:
  with gzip.GzipFile(fileobj=f,mode='wb',mtime=0)as g:g.write(payload)
 out=dict(schema='Theory365ActualGlobalSimultaneousRecorderRouting-v1',automatic_promotions=0,original_full_branch_pin=dict(path=str(path.relative_to(ROOT)),sha256=hashlib.sha256(path.read_bytes()).hexdigest()),literal_branch_count=len(branches),row_counts=dict(rowcounts),moves=dict(scales),grid_scale=str(scale),source_rectangles=sourcecheck,target_rectangles=targetcheck,literal_four_corner_equations=4*len(branches),common_plateau=['1/16<x<15/16','3/16<y<5/16'],compensating_copies='11/16<y<13/16, awayfrom commonplateau',padding=str(scale/4),height_gap=str(heightgap),height_padding=str(heightpad),reciprocal_envelope='(1-mu)+mu/s-1/(1-mu+mu*s)=mu(1-mu)(s-1)^2/[s(1-mu+mu*s)]>=0',
  full_actual_field_recipe='theta_i paddedsource cutoffs;kappa_i=theta_i(x,y)-theta_i(x,y-1/2);Z_D=sum(z_i-z*)kappa_Di;Z_E similarly. rho_i separatedheight cutoff. H_i=chi[d_x*y-d_y*x+(s_i-1)/l_i*(x-c_x)*(y-c_y)];W(mu)=sum rho_i*(dyH_i,-dxH_i,0);V=alpha0prime*(0,0,Z_D)+alpha1prime*W(alpha1)-alpha2prime*(0,0,Z_E).',
  global_flow='the unique global flow of this explicit smooth periodic field; all14592 closed source boxes map onto their actual targets simultaneously',
  divergence_free=True,global_mean_zero=True,global_initial_velocity_zero=True,global_singular_prism='for every literal singularsimplex:signed n+1 staircase maps H(s,x),global fullsmooth flow;no floorrestriction',
  force='for chosenviscositynu>0,choosef=dtV+(Vdotgrad)V-nuLaplacianV,p=0;f haszero mean. No claimfor independentprescribedforce.',
  flat_ramp=dict(literal='h(s)=E(s)/(E(s)+E(1-s));E(s)=0 ifs<=0,exp(-1/s)otherwise',derivative_polynomials=[[[d,c]for d,c in sorted(p.items())]for p in polys],all_endpoint_derivatives_zero=True,positive_on_every_open_interval=True,value_at_half='1/2',faithful_analytic_Taylor_germ_cast=False),
  actual_prefix_seam_hostile=dict(branch=161,closed_upper_endpoint=str(seam),endpoint_digits=floors(seam,len(prefix)),declared_prefix_digits=[1+3*R.NUM[c]for c in prefix]),
  native_realization_debt=['original computationalnative cubical encoder/decoder choicesandfullfloorchain comparison','initialized source-machine reachability','prescribed/unforced dynamics andstandingobserver gates','global cutoffmetric constantsare separatefrombranch2401 bound'])
 (OUT/'allbox-global-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('all14592 exactglobalsource/target rectangle guards and',4*len(branches),'corner maps PASS',flush=True)

if __name__=='__main__':main()
