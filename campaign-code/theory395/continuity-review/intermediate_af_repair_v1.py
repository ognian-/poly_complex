"""Construct the actual rank-one incidence factorization by labelled paths."""
from common_v1 import *
from sage.all import matrix,ZZ,QQ
from itertools import product
from collections import defaultdict,Counter
import sys
sys.path.insert(0,str(ROOT/'campaign-code/theory393/root'))
from phase_prefix_inclusions_v1 import ros,stage,mass,lam
vs=list(product(ros[0][0],ros[1][0]));vi={v:i for i,v in enumerate(vs)}
tails={v:[(i,j,(e[1],f[1])) for i,e in enumerate(ros[0][1]) for j,f in enumerate(ros[1][1]) if e[0]==v[0] and f[0]==v[1]]for v in vs}
A=matrix(ZZ,35)
for v,tt in tails.items():
 for b,r,w in tt:A[vi[v],vi[w]]+=1
C=A**3
# Actual three-step words ordered lexicographically within each endpoint pair.
words={}
for v in vs:
 todo=[(v,(),())]
 for _ in range(3):todo=[(w,p+(b,),q+(r,)) for z,p,q in todo for b,r,w in tails[z]]
 for w,p,q in todo:words.setdefault((v,w),[]).append((p,q))
for key in words:words[key].sort()
for v,w in product(vs,repeat=2):assert len(words.get((v,w),[]))==C[vi[v],vi[w]]
groups=[];seen=set()
for i,v in enumerate(vs):
 if i in seen:continue
 inds=[j for j in range(35)if C[i,j]];seen.update(inds);groups.append(inds)
assert len(groups)==9 and seen==set(range(35))
p0,g0=stage(3);p1,g1=stage(6)
key=lambda p:(p['degree'],p['start'],p['blue'],p['red'])
lookup={key(p):j for j,p in enumerate(p1)}
records=[];partition=[];pf_checks=0;embedding_checks=0;dA=0;dB=0
for gi,ids in enumerate(groups):
 vj=[int(C[ids[0],j])for j in ids]
 assert sum(vj)==6 and all([int(C[i,j])for j in ids]==vj for i in ids)
 dims=[len(g0[vs[i]])for i in ids];cs=[QQ(d)/v for d,v in zip(dims,vj)];assert len(set(cs))==1 and cs[0] in ZZ
 c=int(cs[0]);oldids=[u for i in ids for u in g0[vs[i]]];bsize=len(oldids);assert bsize==6*c
 # B0 matrix index is one actual old path regardless of endpoint.
 # Its copy q in target j uses q-th actual path from that old endpoint.
 images={}
 for j,mult in zip(ids,vj):
  for q in range(mult):
   im=[]
   for u in oldids:
    p=p0[u];bb,rr=words[p['end'],vs[j]][q]
    target=lookup[((p['degree'][0]+3,p['degree'][1]+3),p['start'],p['blue']+bb,p['red']+rr)]
    im.append(target);partition.append(target)
    # On a fixed phase block the PF eigenvector mass at endpoints is constant.
    assert p1[target]['weight']==p0[u]['weight']/6
    pf_checks+=1
   assert len(set(im))==bsize
   images[j,q]=im
  assert len(g1[vs[j]])==bsize*mult
 # Image of each B unit is sum over exactly six disjoint copies; source,
 # target and product labels alone check all units without huge dense matrices.
 copies=list(images.values())
 assert len(copies)==6 and all(len(im)==bsize for im in copies)
 for u in range(bsize):
  assert len({im[u]for im in copies})==6
  assert sum(p1[im[u]]['weight']for im in copies)==p0[oldids[u]]['weight']
  embedding_checks+=1
 # Actual A3 units share one endpoint. Restricting B embedding therefore
 # gives exactly the original complete three-step tail inclusion.
 for i in ids:
  for u in g0[vs[i]]:
   image_from_B={im[oldids.index(u)]for im in copies}
   p=p0[u];direct=set()
   for j in ids:
    for bb,rr in words[p['end'],vs[j]]:
     direct.add(lookup[((p['degree'][0]+3,p['degree'][1]+3),p['start'],p['blue']+bb,p['red']+rr)])
   assert image_from_B==direct
 dA+=sum(d*d for d in dims);dB+=bsize*bsize
 records.append(dict(component=gi,vertex_indices=ids,endpoint_multiplicities=vj,old_matrix_sizes=dims,c=c,intermediate_matrix_size=bsize,next_matrix_sizes=[len(g1[vs[j]])for j in ids],intermediate_to_next_copies=sum(vj),actual_path_copy_indices=[dict(target_vertex=j,copy=q,path_indices=im)for (j,q),im in images.items()]))
assert sorted(partition)==list(range(len(p1)))
assert dA==104436 and dB>dA
# B0 -> B1 is precisely a permutation of six copies: B1 index runs through
# all next paths in its phase component. The above copy partition supplies
# that permutation and groups it as binary x ternary, with equal PF weight.
out=dict(schema='Theory395ActualIntermediateAFRepair-v1',question_freeze=pin(OUT/'crossline-question-freeze-v1.json'),previous_global_guard=pin(OUT/'crossline-probe-v2.json'),input=pin('campaign-code/theory393/root/phase_prefix_inclusions_v1.py'),actual_stages=[3,6],A0_dimension=dA,B0_dimension=dB,finite_kernel_correction_rank=dB-dA,B0_center_dimension=9,all_nine_actual_components=records,actual_next_paths=len(p1),all_paths_partitioned=True,PF_weight_checks=pf_checks,prefix_copy_checks=embedding_checks,stagewise_formula='A_n=directsum_i M_(c_n v_i) -> B_n=M_(6c_n) by block diagonal -> A_(n+1)=directsum_j M_(6c_n v_j) by v_j copies, in each of the nine actual phase components; c_(n+1)=6c_n.',B_tower='B_n -> B_(n+1) is six copies with the serialized actual path permutation, hence permits binary2 then ternary3 refinement. It is a cofinal interleaved tower A_n subset B_n subset A_(n+1), not an A0-tensor identification.',state='Every actual extension has PF weight1/6 of its prefix. Retained density is already in A0 and remains in B0; all intermediate algebras are modular invariant and their phi-preserving expectations exist.',comparison=dict(alpha='log6/log16',source_on_B='Use binary eigenvalues(26*6^k-6)/5 and ternary eigenvalues(46*6^k-6)/5 in actual B tower.',base_correction='F=6(E_B0-E_A0), a finite-rank positive operator.',form_bound='(1/9) L_A^alpha <= F+L_source,B <= (23/15) L_A^alpha',bound_qualification='Valid constants from interleaving; optimality on the full original receiver is not claimed.',operator_domains='Dom(L_source,B)=Dom(L_B^alpha)=Dom(L_A^alpha); finite-rank F does not change domain. Use two separate commuting projection comparisons; L_source,B need not commute with L_A.',kernel='F+L_source,B has kernel A0; uncorrected L_source,B has kernel B0.',cp_guard='Adding F to L_source,B is an increasing positive martingale-weight expansion: weights6 on B0/A0, then source firstbinary4 are NOT increasing. Thus normal UCP is not established for this coefficient6 correction. For a Markov correction choose beta in[0,4], beta(E_B0-E_A0); beta>0 repairs kernel with adjusted lower constant min(beta/6,1/9).',markov_repair='Choose beta=4. Then ordered eigenvalues0,4,4,8,30,54,... are nondecreasing along A0 subset B0 subset binary1 subset B1...; the corrected semigroup is normal unital CP and phi-preserving, kernel A0, same domains and heat abscissa2.',markov_form_bound='(1/9)L_A^alpha <= 4(E_B0-E_A0)+L_source,B <= (23/15)L_A^alpha'),source_authority='Actual path reconstruction plus written all-stage factorization; advisory pending root review.',automatic_promotions=0,native_composition=False,root_adoption_required=True,whole_parent_closed=False)
save('intermediate-af-repair-v1.json',out)
print('PASS actual intermediate AF:',dA,'->',dB,'finite defect',dB-dA,'PF checks',pf_checks)
