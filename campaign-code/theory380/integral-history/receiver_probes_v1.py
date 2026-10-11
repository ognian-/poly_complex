from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
import runpy,json,gzip
D=Path(__file__).resolve().parent;M=runpy.run_path(str(D/'cubical_power_homotopy_v1.py'))
def centered(q):return q-((q+Q(1,2)).numerator//(q+Q(1,2)).denominator)
def center(v):return{i:centered(q)for i,q in v.items()if centered(q)}
pull=M['pull'];add=M['add'];h={i:Q((i*29+380)%71-35,41)for i in range(486)};ph=pull(h,2,0,3);carry=add((pull(center(h),2,0,3),1),(center(ph),-1));assert carry and all(x.denominator==1 for x in carry.values());p9=pull(ph,2,0,3);carry9=add((pull(pull(center(h),2,0,3),2,0,3),1),(center(p9),-1));rhs=add((pull(carry,2,0,3),1),(pull(center(ph),2,0,3),1),(center(p9),-1));assert carry9==rhs
# Exact changed conditional fibre:5crossedges withoneinternal edge ineachblock.
edges=list(combinations(range(6),2));blocks=[0,0,0,1,1,1];inside=[[e for e in edges if blocks[e[0]]==blocks[e[1]]==b]for b in[0,1]];cross=[e for e in edges if blocks[e[0]]!=blocks[e[1]]];law=Counter();examples={}
for e0,e1 in product(*inside):
 for cs in combinations(cross,5):
  es=[e0,e1]+list(cs);degrees=[[0,0]for _ in range(6)]
  for i,j in es:degrees[i][blocks[j]]+=1;degrees[j][blocks[i]]+=1
  nxt=tuple(0 if a>b else 1 if b>a else blocks[i]for i,(a,b)in enumerate(degrees));law[nxt]+=1;examples.setdefault(nxt,es)
assert sum(law.values())==1134 and len(law)>1
# Source DP observer: retain source tie and pending-last-letter convention.
def state(word):
 O=0;I=None;C=set();A=set()
 for i,(a,b)in enumerate(zip(word,word[1:]),1):
  score=3 if a+b=='EH'else-1;old=O;oi=I;C=(C|{i})if oi is not None and oi>=old-4 else A|{i};I=max(old-4,oi if oi is not None else-10**6)+score
  if I>=old:A=set(C)
  O=max(old,I)
 return[O,max(-4,I-O if I is not None else-10**6),word[-1],sorted(C),sorted(A)]
seen={};pair=None
for w in map(''.join,product('EH',repeat=12)):
 z=state(w);key=tuple(z[:3])
 if key in seen and seen[key]['state'][-1]!=z[-1]:pair=[seen[key],dict(word=w,state=z)];break
 seen[key]=dict(word=w,state=z)
assert pair
# Changed inseparable source input: F11 three independent reducedclasses.
leading=[max(d for c,d in zip(cs,[12,13,14])if c)for cs in product(range(11),repeat=3)if any(cs)];assert len(leading)==1330 and all(d%11 for d in leading)
# Concrete nonmultiplicative K is new while its differential repairs the exact defect.
pos=json.loads((D/'homotopy-positive-output-v1.json').read_text());changed=json.loads((D/'homotopy-changed-output-v1.json').read_text())
out=dict(schema='Theory380LiteralChangedReceiverProbes-v1',power3_carry=dict(nonzero_entries=len(carry),max_absolute=str(max(map(abs,carry.values()))),composition_power9_exact=True,carry=[[i,str(q)]for i,q in sorted(carry.items())]),conditioned_graph_fibre=dict(edge_counts=[1,1,5],fine_count=1134,law=[dict(next=list(k),count=v,denominator=1134)for k,v in sorted(law.items())],two_examples=[dict(edges=examples[k],next=list(k))for k in list(examples)[:2]]),DP_length12=pair,Artin_Schreier_F11=dict(reduced_degrees=[12,13,14],nonzero_combinations=1330,cover_degree=1331,Frobenius_derivative=0,prime_to11_mod2_grade=1),Henon_probability_control=dict(initial_state='Uniform probability on[0,1]^2',map='(x,y)->(y,12y^2-x)',common_event='second coordinate<0',initial_probability='0',pushed_probability='1/(3*sqrt(3))',rational_bounds=['1/6','1/5'],Jacobian=1,normal_probability_state_preserved=False),Henon_heat_control=dict(test='second coordinate',target_Laplacian=0,pulled_Laplacian=24,nonlinear_Gamma_clock_intertwining=False),source_divided_power_guard=dict(Heisenberg_integral_binomial='b(b-1)/2 is integral-valued for allintegerb',EML_division2_licensed=False,polynomial_over_Z_with_same_values=False),native_power3_producer=dict(pi1_index=81,compact_H1_H2_H3=[3,9,27],all16_sign_characters_preserved=True,original_H4=0,vertices_all_map_to_origin=True,selected_distinct_vertex_pair_collapses=True),multiplicative_homotopy=dict(positive_nonzero_defect=len(pos['multiplicative_defect']),changed_nonzero_defect=len(changed['multiplicative_defect']),full_A_infinity_operations=False),automatic_promotions=0)
(D/'receiver-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('probes',len(out),'carry',len(carry),'graphlaws',len(law))
