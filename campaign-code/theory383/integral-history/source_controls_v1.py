from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from hashlib import sha256
import json,gzip,runpy
D=Path(__file__).resolve().parent
# Literal score/status recursion, now test propagation of the completed collision into future states.
def schedule(w):
 O=0;I=-10**9;C=set();A=set();rows=[]
 for i,a in enumerate(w,1):
  C=(C if I>=O-4 else A)|{i};newI=max(O+a-4,I+a);A=C.copy()if newI>=O else A;I=newI;O=max(O,I);rows.append(dict(position=i,I=I,O=O,candidate=sorted(C),accepted=sorted(A)))
 return rows
ws=[(3,-1,-1,3,-1,-1),(3,-1,-1,-1,3,-1)];cont=[]
for tail in[(-1,),(3,),(-1,3),(3,3),(-1,-1,3,3)]:
 rr=[schedule(w+tail)for w in ws];assert(rr[0][-1]['I'],rr[0][-1]['O'])==(rr[1][-1]['I'],rr[1][-1]['O']);cont.append(dict(tail=tail,trajectories=rr,old_position1_status=[1 in z[-1]['accepted']for z in rr]))
assert any(r['old_position1_status'][0]!=r['old_position1_status'][1]for r in cont)
# Compare actual conditional laws on retained degree-profile fibres of the source's common graph event.
inside=[list(combinations(range(3*b,3*b+3),2))for b in(0,1)];cross=list(product(range(3),range(3,6)));law={}
for e0,e1 in product(*inside):
 for cs in combinations(cross,5):
  es=[e0,e1]+list(cs);deg=[[0,0]for _ in range(6)]
  for i,j in es:deg[i][j//3]+=1;deg[j][i//3]+=1
  nxt=tuple(0 if a>b else 1 if b>a else i//3 for i,(a,b)in enumerate(deg));profile=tuple(deg[0]);law.setdefault(profile,Counter())[nxt]+=1
profiles=sorted(law);different=[]
for a,b in combinations(profiles,2):
 pa=Q(sum(v for k,v in law[a].items()if k[0]==1),sum(law[a].values()));pb=Q(sum(v for k,v in law[b].items()if k[0]==1),sum(law[b].values()))
 if pa!=pb:different.append(dict(profile_a=a,profile_b=b,Pr_next_vertex0_block1=[str(pa),str(pb)]))
assert different
# Source376 current actual coded states, not merely points in the enclosing rectangle.
M=runpy.run_path(str(D/'source376_projective_branch_v1.py'));coded=[]
for control,read,write,d,R in [('A_r',1,3,1,[1,48]),('F_q',1,5,-1,[1,48]),('L_q',3,1,0,[145,2352])]:
 inp=dict(schema='Source376ProjectiveBranchInput-v1',radix=49,left_digit=1,read_digit=read,write_digit=write,direction=d,left=[1,48],right=R);out=M['execute'](inp);coded.append(dict(input=inp,output=out,control=control,left_tail='digit1 repeated forever',right_tail='read digit then digit1 repeated forever',complete_alphabet='Sigma={0,1}, four instruction records;G={E,P,[r0],[r1],[r2],[r3]};mark{0,1};24symbols,B49',digit_decode={'1':[0,'E',0],'3':[0,'E',1],'5':[0,'P',0]}))
# source376 source chart density and common selected event, retaining radix scaling.
prior=dict(B=49,source_rectangle=['[1/49,2/49]','[1/49,2/49]'],source_area='1/2401',source_uniform_density=2401,normalized_cube_to_source_jacobian='1/2401',right_branch_jacobian=1,target_area='1/2401',common_event='R<=3/(2*49)',event_probability='1/2',conditional_density=4802,target_event='Rprime<=1/2',original_Fermat_map_supplied=False)
# characteristic17 observation of the actual previously established AS degree17^4 cover.
char=dict(original_reduced_AS_degrees=[18,19,20,21],degree=17**4,Galois_group='(Z/17)^4',new_guard='Every multiplicative character into any characteristic17 field is trivial: z^17=1 implies(z−1)^17=0 and z=1. In particular17 never divides17^m−1.',finite_extension_gcd_checks=[(m,(17**m-1)%17)for m in range(1,9)],char0_mu17_observer_distinct=True,original_field_changing_Milnor_square_supplied=False)
# new literal incoming d2 target, with no claim to instantiate the source's full filtration.
ss=dict(incoming_d2=[[2,1],[0,3]],kernel_rank=0,determinant=6,cokernel='Z/6',smith_nonzero=[1,6],target_cokernel_not_kernel=True,actual_SL2_filtration_supplied=False)
# Source signed incidence cannot decide attaching maps, even with a formal cohomology receiver.
attach=dict(first='Two1-cells a,b, one2-cell attached along[a,b]:torus,pi1=Z2',second='Same cell numbers and zeroordinaryd2, constant2-cell attachment:wedgeS1,S1,S2,pi1=F2',same_incidence=True,same_homology=True,actual_attaching_words_different=True,extension_to_original_X3_not_inferred=True)
out=dict(schema='Theory383LiteralSourceControls-v1',score_future_status=cont,conditional_graph_profile_laws=[dict(profile=k,count=sum(law[k].values()),law=[dict(next=x,count=v)for x,v in sorted(law[k].items())])for k in profiles],conditional_law_falsifiers=different,coded_source376_states=coded,source376_common_event_density=prior,Artin_Schreier_character_guard=char,incoming_d2=ss,attaching_map_control=attach,automatic_promotions=0)
(D/'source-controls-v1.json').write_text(json.dumps(out,indent=2))
# Freeze actual further source reads and pins (read-only mirrors).
paths=[('/home/ogi-agent/github/openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',145,265),('/home/ogi-agent/github/openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',654,714),('/home/ogi-agent/github/openai/math/lean/OAI/Analysis/BoxTransport/Expressions.lean',1,200)]
source=[]
for p,l,h in paths:
 b=Path(p).read_bytes();source.append(dict(path=p,sha256=sha256(b).hexdigest(),start_line=l,end_line=h,text='\n'.join(b.decode().splitlines()[l-1:h])))
(D/'source376-exact-reads-v1.json.gz').write_bytes(gzip.compress(json.dumps(source,sort_keys=True).encode(),mtime=0));print('source controls',len(cont),len(profiles),len(coded))
