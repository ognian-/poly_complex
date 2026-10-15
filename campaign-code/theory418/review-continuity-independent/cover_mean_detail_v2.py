"""Actual finite-cover local system; standalone exact Python, no Sage needed."""
from pathlib import Path
import hashlib, json
from itertools import combinations

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
def rd(p): return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
cover_path='campaign-code/theory418/root/marking/cover-tau-functions-output-v1.json'
loops_path='campaign-code/theory416/root/marking/anti-monodromy-candidate-v2.json'
cert_paths=['campaign-code/theory416/root/marking/anti-monodromy-certificate-v7.json','campaign-code/theory416/root/marking/anti-monodromy-outer-certificate-v1.json']
cover=rd(cover_path);loops=rd(loops_path)['results']
rr=cover['ordered_pair_phases'];pairs=[tuple(r['pair']) for r in rr];index={p:i for i,p in enumerate(pairs)}
phases=[(r['minus_phase'],r['plus_phase']) for r in rr]
n=len(pairs);ident=tuple(range(n))
gens=[tuple(index[(r['anti_conic_permutation'][i],r['anti_conic_permutation'][j])] for i,j in pairs) for r in loops]
def mul(g,h): return tuple(g[h[i]] for i in range(n))
group={ident};queue=[ident]
while queue:
 g=queue.pop()
 for h in gens:
  z=mul(g,h)
  if z not in group:group.add(z);queue.append(z)
assert len(group)==144
assert len({g[0] for g in group})==144
G=sorted(group,key=lambda g:g[0]);gidx={g:i for i,g in enumerate(G)}
table=[[gidx[mul(g,h)] for h in G] for g in G]
identity=gidx[ident]
N=frozenset(i for i,g in enumerate(G) if phases[g[0]]==phases[0])
assert len(N)==16
assert all(table[g][h] in N for g in N for h in N)
assert all(phases[G[h][i]]==phases[i] for h in N for i in range(144))
nonabelian=any(table[g][h]!=table[h][g] for g in N for h in N)
assert nonabelian
def subgroup(generators):
 out={identity};qq=[identity]
 while qq:
  g=qq.pop()
  for h in generators:
   z=table[g][h]
   if z not in out:out.add(z);qq.append(z)
 return frozenset(out)
def subgroups(H):
 seen={frozenset([identity])};todo=list(seen)
 while todo:
  K=todo.pop()
  for g in sorted(H-K):
   J=subgroup(list(K)+[g])
   if J not in seen:seen.add(J);todo.append(J)
 return seen
chain=[N];choices=[]
while len(chain[-1])>1:
 H=chain[-1];candidates=sorted([K for K in subgroups(H) if len(K)*2==len(H)],key=lambda K:tuple(sorted(K)))
 assert candidates
 choices.append({'parent_order':len(H),'index_two_subgroup_count':len(candidates),'chosen_subgroup_elements':sorted(candidates[0])})
 chain.append(candidates[0])

partitions=[]
for H in chain:
 unseen=set(range(144));blocks=[]
 while unseen:
  g=min(unseen);block={table[g][h] for h in H};assert block<=unseen
  blocks.append(sorted(block));unseen-=block
 # G[i][0]==i by sorting; these are the actual ordered-pair label indices.
 labels={v:j for j,b in enumerate(blocks) for v in b}
 for perm in gens:
  induced={}
  for j,b in enumerate(blocks):
   image={labels[perm[v]] for v in b};assert len(image)==1
   induced[j]=next(iter(image))
  assert len(set(induced.values()))==len(blocks)
 partitions.append({'subgroup_order':len(H),'rank':len(blocks),'blocks':blocks,'block_by_label':[labels[i] for i in range(144)]})
assert all(phases[i]==phases[j] for b in partitions[0]['blocks'] for i in b for j in b)
for coarse,fine in zip(partitions,partitions[1:]):
 assert all(len({coarse['block_by_label'][i] for i in b})==1 for b in fine['blocks'])

wrong=partitions[0]['block_by_label'].copy()
i=partitions[0]['blocks'][0][0];j=partitions[0]['blocks'][1][0]
wrong[i],wrong[j]=wrong[j],wrong[i]
hostile_defects=[]
for perm in gens:
 hostile_defects.append(sum((wrong[i]==wrong[j])!=(wrong[perm[i]]==wrong[perm[j]]) for i in range(144) for j in range(144)))
assert any(hostile_defects)

# Integer split: in each m-element block A=Z(1,...,1),D=sum-zero.
# The sum map induces Z^m/(A+D)=Z/m, since sum(A)=m Z.
integral_quotients=[{'block_size':p['subgroup_order'],'block_count':p['rank'],'quotient':f'(Z/{p["subgroup_order"]})^{p["rank"]}','index_power_of_two':p['rank']*(p['subgroup_order'].bit_length()-1)} for p in partitions[:-1]]
out={'schema':'Theory418ActualNSCoverMeanDetailCandidate-v1','status':'EXACT-FINITE-LOCAL-SYSTEM-CANDIDATE','advisory_only':True,'automatic_promotions':0,
 'inputs':[pin(cover_path),pin(loops_path)]+[pin(p) for p in cert_paths],
 'authority_dependency':'The numerical-proposal permutations are admitted only through the separately pinned416 interval certificates and417 selected-component identification. This probe does not recertify analytic paths.',
 'regular_group_order':len(G),'fiber_kernel_order':len(N),'fiber_kernel_nonabelian':nonabelian,
 'chain_choices':choices,'partitions':partitions,'average_ranks':[p['rank'] for p in partitions],
 'detail_ranks':[partitions[i+1]['rank']-partitions[i]['rank'] for i in range(4)],
 'exact_averaging_formula':'E_H[i,j]=1/|H| if the actual labels i,j lie in the same displayed block; otherwise0. E_H^2=E_H; nested E_H E_K=coarser E; every actual generator commutes with E_H.',
 'rational_decomposition':'Q^144=rank9 average plus mutually orthogonal details of ranks9,18,36,72. The four chosen subgroup inclusions each have index2.',
 'integral_quotients':integral_quotients,'top_integral_quotient':'Z^144/(pullback Z^9 + ker(fiber sum))=(Z/16)^9',
 'hostile_wrong_partition_commutator_nonzero_entry_counts':hostile_defects,
 'hostile_unnormalized_average':'For16-element blocks, the integer all-ones block matrix Q satisfies Q^2=16Q, not Q^2=Q. Normalizing requires division by16.',
 'guards':['Unramified base a notin{0,1,-1}; extension across0/infinity must retain ramification.','Counting-measure orthogonality on the finite permutation local system is not a geometric Hodge metric.','Binary subgroup choices are retained; the nonabelian order16 kernel supplies no canonical simultaneous character coordinates.','No original24 H4,rank4 transcendental,134 Work2 or period-operator adapter is constructed.','No integral unimodularity follows from rational orthogonal splitting.'],
 'next_test':'Construct the cellular boundary/branch extension for this actual selected cover, compute commutators with each retained E_H, and compare the resulting marked cochain maps with the NS18 module before attempting original transcendental or octic period transport.',
 'source_execution_credit':0}
(D/'cover-mean-detail-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','regular_group_order','fiber_kernel_order','fiber_kernel_nonabelian','average_ranks','detail_ranks','top_integral_quotient']}))
