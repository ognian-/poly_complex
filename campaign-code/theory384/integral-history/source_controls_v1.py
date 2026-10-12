from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from hashlib import sha256
import json,gzip,runpy
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('\nws=')],ns);schedule=ns['schedule']
seen={};collision=None
for w in product((3,-1),repeat=8):
 r=schedule(w)[-1];k=(r['I'],r['O']);status=tuple(r['accepted'])
 if k in seen and seen[k][1]!=status:collision=(seen[k][0],w);break
 seen[k]=(w,status)
assert collision
score=[dict(word=w,trajectory=schedule(w),continued=schedule(w+(-1,-1,3,-1)))for w in collision]
inside=[list(combinations(range(3*b,3*b+3),2))for b in(0,1)];cross=list(product(range(3),range(3,6)));law={}
for e0,e1 in product(*inside):
 for cs in combinations(cross,4):
  es=[e0,e1]+list(cs);deg=[[0,0]for _ in range(6)]
  for i,j in es:deg[i][j//3]+=1;deg[j][i//3]+=1
  nxt=tuple(0 if a>b else 1 if b>a else i//3 for i,(a,b)in enumerate(deg));profile=tuple(deg[0]);law.setdefault(profile,Counter())[nxt]+=1
profiles=[dict(profile=k,count=sum(v.values()),Pr_next0_block1=str(Q(sum(n for z,n in v.items()if z[0]==1),sum(v.values()))))for k,v in sorted(law.items())];assert len({r['Pr_next0_block1']for r in profiles})>1
# Literal clique-supported paths in a genuinely changed chordal graph.
edges={(0,1),(1,2),(0,2),(1,3),(2,3),(3,4)};tree={(0,1),(1,2),(2,3),(3,4)};paths={str(e):list(range(e[0],e[1]+1))for e in edges};checks=[]
for e,path in paths.items():
 clique=all(tuple(sorted(p))in edges for p in combinations(path,2));assert clique;checks.append(dict(edge=e,tree_path=path,supporting_clique=path))
source=[]
for p,l,h in [('/home/ogi-agent/github/openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',145,285),('/home/ogi-agent/github/openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex',654,760)]:
 raw=Path(p).read_bytes();source.append(dict(path=p,sha256=sha256(raw).hexdigest(),start_line=l,end_line=h,text='\n'.join(raw.decode().splitlines()[l-1:h])))
(D/'source376-exact-reads-v1.json.gz').write_bytes(gzip.compress(json.dumps(source).encode(),mtime=0))
out=dict(schema='Theory384LiteralChangedControls-v1',score_collision=score,graph_common_event=dict(within_edges_each=1,cross_edges=4,profiles=profiles,total_graphs=sum(r['count']for r in profiles)),tree_clique_spanner=checks,dual_tree_graph_edges=[[[0,1],[1,2]],[[1,2],[2,3]]],HSI_projective_hostile=dict(equal_pairs=[[2,1],[4,2]],naive_componentwise_xpowerx_values=[4,64],conclusion='Projective equality alone is not a congruence for naive componentwise variable power; a value-level operation withdomain/branch data isrequired.'),AS17_integral_character=dict(group_order=17,norm_element_square='N^2=17N',trivial_character_projector='N/17',integral_group_ring_projector=False,cyclotomic_discriminant='17^15',coefficient_guard='Characteristiczero character decomposition requires cyclotomic extension and division17 for averaging; this isnot the originalcharacteristic17 field noran integral directsum.'),incoming_d2=dict(matrix=[[2,2,0],[0,6,0],[0,0,0]],kernel_rank=1,cokernel='Z plus Z/2 plus Z/6',smith=[2,6,0],target_cokernel_distinct_from_source_kernel=True,actual_SL2_filtration=False),attaching_Fox=dict(words=['[x,y]z^-1','z^-1'],ordinary_exponent_rows=[[0,0,-1],[0,0,-1]],first_Fox_x='1-xyx^-1',second_Fox_x='0',group_ring_derivative_distinguishes=True),nonlinear_prior=dict(chart='x=u/(1-u)',J='1/(1-u)^2',inverseJ='1/(1+x)^2',uniform_source_interval=['1/4','1/3'],source_density=12,target_interval=['1/3','1/2'],target_density='12/(1+x)^2',exact_normalization=1,original_Fermat_map=False),source312_freeface=dict(actual_X3_power=2,degree3_cube_image_multiplicity=8,rank_preserving_generator_map=False,extra_attaching_datum='Eight summands and an ordinarychain equation are not a single polygraphic generator or a freeface pair.'),automatic_promotions=0)
(D/'source-controls-v1.json').write_text(json.dumps(out,indent=2));print('fresh source controls',len(profiles),len(checks))
