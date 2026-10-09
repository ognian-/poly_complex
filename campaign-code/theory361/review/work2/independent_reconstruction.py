"""Fresh exact receiver reconstruction; no theory-native imports; writes owned review only."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations, product
from collections import defaultdict, deque
import hashlib, json
from sage.all import matrix, QQ, ZZ, GF
R=Path(__file__).resolve().parents[4]
SRC=R/'campaign-code/theory361/work2-frontier'
OUT=Path(__file__).resolve().parent
assert hashlib.sha256((SRC/'manifest.json').read_bytes()).hexdigest()=='66aef5df2e84f5557e84ad1e0fc408a0f39a0649d9dc9a8e940ad22c1df25091'
manifest=json.loads((SRC/'manifest.json').read_text())
for pin in manifest['files']:
 b=(R/pin['path']).read_bytes()
 assert len(b)==pin['bytes'] and hashlib.sha256(b).hexdigest()==pin['sha256'],pin['path']
axes={d:tuple(combinations(range(4),d)) for d in range(5)}
def vec(a,d):
 address,slot=divmod(a,len(axes[d]));v=[]
 for place in (27,9,3,1): v.append(address//place%3)
 return v,axes[d][slot]
def address(v,aa):return sum(v[i]*3**(3-i) for i in range(4))*len(axes[len(aa)])+axes[len(aa)].index(tuple(aa))
def faces(d,a):
 v,aa=vec(a,d); out=defaultdict(int)
 for j,k in enumerate(aa):
  z=v.copy();z[k]=(z[k]+1)%3;sub=aa[:j]+aa[j+1:]
  out[address(z,sub)]+=(-1)**j;out[address(v,sub)]-=(-1)**j
 return {k:v for k,v in out.items() if v}
faces3=[faces(3,a) for a in range(324)]
def D(h):return {a:t for a,row in enumerate(faces3) if (t:=sum((h.get(k,0)*v for k,v in row.items()),F(0)))}
def add(*terms):
 out=defaultdict(F)
 for v,t in terms:
  for a,c in v.items():out[a]+=c*t
 return {a:c for a,c in out.items() if c}
def decode(x):return {int(a):F(c) for a,c in x}
def norm(v):return max((abs(c) for c in v.values()),default=F(0))
def pair(v,c):return sum((v.get(a,0)*t for a,t in c.items()),F(0))
def center(v):return v-(v+F(1,2))//1
def boundary(c):return add(*[(faces3[a],v) for a,v in c.items()])
periodrows=[faces(4,a) for a in range(81)]
for aa in axes[3]:
 periodrows.append({address([q[aa.index(i)] if i in aa else 0 for i in range(4)],aa):1 for q in product(range(3),repeat=3)})
def periods(v):return tuple(pair(v,c) for c in periodrows)
b0,b1,b2=periodrows[:3];L=sorted(set(b0)-{4});T=sorted(set(b1)-{4})
assert L==[0,1,2,3,13,38,111] and T==[5,6,7,8,17,42,115]
full=json.loads((SRC/'full-constraints.json').read_text())
assert [decode(r) for r in full['all85_period_rows']]==periodrows
assert [decode(r) for r in full['all324_primitive_equation_rows']]==faces3
P=matrix(QQ,[[c.get(a,0) for a in range(324)] for c in periodrows]);assert P.rank()==84
certificates=[]
active={r['name']:r for r in json.loads((SRC/'uniform-boundary-certificates-v2.json').read_text())}
mixed={tuple(map(int,r['name'].split('-')[-2:])):r for r in json.loads((SRC/'mixed-pair-certificates.json').read_text())}
for family,rows in [('active-V2-uniform',active.values()),('mixed49',mixed.values())]:
 for row in rows:
  base,g,h=map(lambda k:decode(row[k]),('base','g','h'))
  assert g==add((base,1),(D(h),1)),row['name']
  assert periods(g)==periods(base) and norm(g)==F(row['exact_upper'])
  assert set(g)<=set(range(324)) and set(h)<=set(range(486))
  certificates.append(row['name'])
good={key for key,row in mixed.items() if norm(decode(row['g']))==F(1,8)}
assert good=={(0,8)}|set(product([i for i in L if i!=0],[j for j in T if j!=8]))
for key in good:
 g=decode(mixed[key]['g']);assert all(g.get(a,0)==c*F(1,8) for a,c in b0.items());assert all(g.get(a,0)==-c*F(1,8) for a,c in b1.items())
C=matrix(QQ,[[1]*7+[-1]*7,[int(i==0) for i in L]+[-int(j==8) for j in T]])
phase=matrix(QQ,[[row.get(i,0)*b0[i] for i in L]+[-row.get(j,0)*b1[j] for j in T] for row in periodrows]);mixedrank=(phase*C.right_kernel_matrix().transpose()).rank();assert mixedrank==12
uniformphase=matrix(QQ,[[sum(row.get(i,0)*b0[i] for i in L)/QQ(7),sum(row.get(j,0)*b1[j] for j in T)/QQ(7)] for row in periodrows]);assert uniformphase.rank()==2
# Complete source f/h0/J0 operands are newly generated, not borrowed fixtures.
h0={i:F((11*i)%31-15,97) for i in range(486) if (11*i)%31!=15};J0={i:(7*i)%19-9 for i in range(324) if (7*i)%19!=9}
def exact_input(base,g,h,cycle):
 f=add((base,1),(D(h0),1),(J0,1));actualh=add((h,1),(h0,-1));actualJ=add((J0,-1))
 assert g==add((f,1),(D(actualh),1),(actualJ,1))
 assert all((a-b).denominator==1 for a,b in zip(periods(g),periods(f)))
 assert not boundary(cycle) and all(F(v).denominator==1 for v in cycle.values())
 lower=abs(center(pair(f,cycle)))/sum(abs(v) for v in cycle.values());assert lower==norm(g)
 return {'norm':str(norm(g)),'all324_equations':True,'full486_primitive_operands':True,'all85_modular_periods':True,'cycle_l1':int(sum(abs(v) for v in cycle.values())),'input_period':str(pair(f,cycle)),'centered_period':str(center(pair(f,cycle)))}
uniformchecks=[]
for A,B in [(F(2,21),F(1,91)),(F(1,6),F(1,8)),(F(1,8),F(1,6)),(F(1,4),F(1,4)),(F(1,19),F(-3,17)),(F(3,17),F(-1,19)),(F(1,2),F(-1,2))]:
 if B<0:
  if -B<=A:terms=[('A1B0',A+B),('A1Bm1',-B)];cycle=b0
  else:terms=[('A1Bm1',A),('A0B1',A+B)];cycle=add((b1,-1))
 elif 4*B<=3*A:terms=[('A1B0',A-4*B/3),('A1B3q4',4*B/3)];cycle=b0
 elif 4*A<=3*B:terms=[('A0B1',B-4*A/3),('A3q4B1',4*A/3)];cycle=b1
 else:terms=[('A1B3q4',16*(A-3*B/4)/7),('A3q4B1',16*(B-3*A/4)/7)];cycle=add((b0,1),(b1,1))
 g=add(*[(decode(active[name]['g']),t) for name,t in terms]);h=add(*[(decode(active[name]['h']),t) for name,t in terms]);base=add(({i:b0[i]*A/7 for i in L},1),({j:b1[j]*B/7 for j in T},1))
 check=exact_input(base,g,h,cycle);expected=max(A/8,B/8,(A+B)/14) if B>0 else max(A,-B)/8;assert norm(g)==expected
 uniformchecks.append({'A':str(A),'B':str(B),'formula':str(expected),**check})
# New 12-parameter dense common-sink cone: unequal marginals, positive and balanced.
left={i:F(k+2,137) for k,i in enumerate(L)};right={j:F(8-k,137) for k,j in enumerate(T)};right[8]=left[0];right[115]+=F(3,137)
assert sum(left.values())==sum(right.values())==F(35,137)
aa=left.copy();bb=right.copy();coupling=[(0,8,aa.pop(0))];bb.pop(8)
for i in aa:
 for j in bb:
  t=min(aa[i],bb[j])
  if t:coupling.append((i,j,t));aa[i]-=t;bb[j]-=t
assert not any(aa.values()) and not any(bb.values())
g=add(*[(decode(mixed[i,j]['g']),t) for i,j,t in coupling]);h=add(*[(decode(mixed[i,j]['h']),t) for i,j,t in coupling]);base=add(({i:b0[i]*v for i,v in left.items()},1),({j:-b1[j]*v for j,v in right.items()},1));mixedcheck=exact_input(base,g,h,b0);assert norm(g)==F(35,1096)
# Exact changed 14-cut from independent incidence, with no LP assertion.
r=json.loads((SRC/'mixed-new-cut-hostile.json').read_text());base=add((decode(r['base']),F(r['scale'])));g=decode(r['g']);h=decode(r['h']);assert g==add((base,1),(D(h),1));cycle=add((b1,-1),(b2,-1));assert cycle==decode(r['dual_cycle']) and not boundary(cycle);assert sum(abs(v) for v in cycle.values())==14 and pair(base,cycle)==F(1,5);assert norm(g)==F(1,70)>F(1,80)
# Graph marking recovered from literal retained incidence and source tree.
inc=json.loads((R/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence'];edges=[tuple(e) for e in inc['face_endpoints']]
native=json.loads((SRC/'heisenberg-central-native.json').read_text())['original_work2'];tree=native['source_tree'];chords=native['source_chords'];assert len(edges)==54 and len(tree)==40 and len(chords)==14
adj=defaultdict(list)
for e in tree:
 u,v=edges[e];adj[u].append((v,e+1));adj[v].append((u,-e-1))
def path(u,v):
 queue=deque([(u,[])]);seen={u}
 while queue:
  p,w=queue.popleft()
  if p==v:return w
  for q,l in adj[p]:
   if q not in seen:seen.add(q);queue.append((q,w+[l]))
 raise AssertionError('tree disconnected')
actualwords=[]
for e in chords:
 u,v=edges[e];actualwords.append(path(29,u)+[e+1]+[-l for l in reversed(path(29,v))])
c4=json.loads((SRC/'chordless-ordered-central-comparison.json').read_text())
assert actualwords==[r['native_based_edge_word'] for r in c4['actual_original_Work2_comparison']['basis_words']]
def reduceword(w):
 out=[]
 for l in w:
  if out and out[-1]==-l:out.pop()
  else:out.append(l)
 return out
em={int(k):v for k,v in c4['actual_original_Work2_comparison']['native_edge_map'].items()}
for w,r in zip(actualwords,c4['actual_original_Work2_comparison']['basis_words']):
 target=[]
 for l in w:target+=em[abs(l)-1] if l>0 else [-v for v in reversed(em[abs(l)-1])]
 assert reduceword(target)==r['C4_presentation_word']
# Fresh exact group/bar/power controls.
identity=(0,0,0);x=(1,0,0);y=(0,1,0);z=(0,0,1)
def mul(g,h):a,b,c=g;d,e,f=h;return a+d,b+e,c+f+a*e
def inv(g):a,b,c=g;return -a,-b,a*b-c
def power(g,k):a,b,c=g;return k*a,k*b,k*c+k*(k-1)*a*b//2
def fold(gs):
 out=identity
 for g in gs:out=mul(out,g)
 return out
def word(w):return fold([([x,y][abs(l)-1] if l>0 else inv([x,y][abs(l)-1])) for l in w])
ks=[-23,-2,0,1,2,37]
for k in ks:
 assert fold([power(g,k) for g in [x,y,inv(y),inv(x)]])==identity
 assert fold([power(g,k) for g in [x,y,identity,inv(mul(x,y))]])==power(z,k*(k-1)//2)
assert fold([x,y,inv(x),inv(y)])==z
cyclepacket=json.loads((SRC/'infinite-heisenberg-cover-cycle.json').read_text());walk=[identity];chain=defaultdict(int)
for l in cyclepacket['relator_word']:
 g=[x,y][abs(l)-1]
 if l>0:chain[(walk[-1],l)]+=1;walk.append(mul(walk[-1],g))
 else:nextv=mul(walk[-1],inv(g));chain[(nextv,-l)]-=1;walk.append(nextv)
chain={k:v for k,v in chain.items() if v};assert walk[-1]==identity and len(chain)==8 and sum(abs(v) for v in chain.values())==8
assert [list(v) for v in walk]==cyclepacket['walk'];assert chain=={(tuple(row['vertex']),row['generator']):row['coefficient'] for row in cyclepacket['cycle']}
heights={v[2] for v,l in chain};assert max(heights)-min(heights)==2
translated=[{(mul(power(z,3*i),v),l) for v,l in chain} for i in [-23,-2,0,1,37]]
assert all(not a&b for a,b in combinations(translated,2))
polychecks=[]
for g,h in [((3,-2,7),(-5,4,-11)),((-7,8,-3),(2,-9,13)),((0,1,-5),(11,0,6))]:
 q=lambda t:t[0]*t[1]+2*t[2];a,b,c=g;d,e,f=h;value=q(h)-q(mul(g,h))+q(g);assert value==-3*a*e-d*b
 polychecks.append({'g':g,'h':h,'delta_q':value})
q=lambda t:t[0]*t[1]+2*t[2];assert q(mul(y,x))-q(mul(x,y))==-2
# A minimal negative-exponent unit probe; valuation proof decides every degree.
unitchecks=[]
for r,a,b in [(5,-7,4),(8,11,-9),(13,-23,-17)]:
 mod=2**r;unit=pow(3,a,mod)*pow(5,b,mod)%mod;assert unit%2==1
 unitchecks.append({'modulus':mod,'a':a,'b':b,'character':unit})
# Build exterior signs rather than trusting stored matrix.
def wedge(i,j):
 if i&j:return 0,0
 s=(-1)**sum(1 for a in range(3) for b in range(3) if (i>>a)&1 and (j>>b)&1 and a>b)
 return s,i|j
M=matrix(ZZ,8,16)
for half,generator in [(0,3),(1,6)]:
 for j in range(8):
  coefficient,out=wedge(generator,j);M[out,half*8+j]=coefficient*(2 if half==0 else 1)
ext=json.loads((SRC/'nonkoszul-integral-exterior.json').read_text());assert M==matrix(ZZ,ext['matrix'])
K=matrix(ZZ,ext['full_integral_kernel_basis']);assert K.nrows()==13 and K.rank()==13 and not (M*K.transpose());assert K.row_module()==M.right_kernel(), 'full integral kernel lattice reconstructed'
S=M.smith_form()[0];smith=[int(abs(S[i,i])) for i in range(8) if S[i,i]];assert smith==[1,1,2]
assert M.rank()==3 and matrix(GF(2),M).rank()==2
result={'schema':'Theory361FreshIndependentReconstruction-v1','automatic_promotions':0,'sealed_manifest_files_verified':len(manifest['files']),'incidence_imports_native_modules':False,'cochain_count':324,'primitive_count':486,'period_rows':85,'period_rank':int(P.rank()),'independently_checked_unit_atoms':len(certificates),'good_mixed_atoms':len(good),'mixed_phase_rank':int(mixedrank),'uniform_phase_rank':int(uniformphase.rank()),'fresh_uniform_full_inputs':uniformchecks,'fresh_mixed_full_input':mixedcheck,'mixed_cut_hostile':{'weight':14,'period':'1/5','optimum':'1/70','false_claim':'1/80'},'source_based_native_words_rebuilt':14,'all54_native_edge_images_composed':True,'new_power_checks':ks,'infinite_cycle_nonzero_edges':8,'infinite_cycle_height_range':2,'fresh_group_polynomial_pairs':polychecks,'fresh_negative_unit_probes':unitchecks,'bar_stokes':-2,'integral_exterior_kernel_rank':13,'integral_exterior_smith':smith,'mod2_kernel_rank':14,'all_degree_claims':'written reconstruction in independent-review.md, never inferred from finite samples','formal_verification':False}
(OUT/'independent-exact-checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in ['fresh_uniform_full_inputs','fresh_mixed_full_input','fresh_group_polynomial_pairs','fresh_negative_unit_probes']},indent=2))
