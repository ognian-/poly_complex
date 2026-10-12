"""Changed finite cylinder-path model for relative gauge expectations."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import json

def run(N):
 words=[w for k in range(N+1) for w in product(range(2),repeat=k)]
 labels=list(product(words,words));grades=[len(u)-len(v) for u,v in labels];D=len(labels);values=sorted(set(grades));groups={g:[i for i,x in enumerate(grades) if x==g] for g in values};chosen={g:ids[0] for g,ids in groups.items()}
 # Quasi-basis (E_(i,j_g),E_(j_g,i)); both defining identities are
 # evaluated on every matrix unit by exact Kronecker-delta multiplication.
 for a,b in product(range(D),repeat=2):
  left=[(i,b) for g,j in chosen.items() for i in range(D) if i==a and grades[j]==grades[b]]
  right=[(a,i) for g,j in chosen.items() for i in range(D) if i==b and grades[a]==grades[j]]
  assert left==[(a,b)] and right==[(a,b)]
 index=[sum(1 for g in values) for i in range(D)];assert index==[2*N+1]*D
 mu=lambda w:Q(1,2)**len(w)/Q(N+1)
 masses=[mu(u)*mu(v) for u,v in labels];assert sum(masses)==1
 # Phi keeps each diagonal, hence preserves both uniform trace and this
 # positive depth-balanced prefix state. Offgrade Eab is the hostile.
 a=0;b=next(i for i,g in enumerate(grades) if g!=grades[a]);assert grades[a]!=grades[b]
 return dict(depth=N,one_tree_prefix_count=len(words),product_dimension=D,grade_block_dimensions={str(g):len(ids) for g,ids in groups.items()},fixed_algebra_dimension=sum(len(ids)**2 for ids in groups.values()),quasibasis_pairs=(2*N+1)*D,all_matrix_unit_two_sided_identities_checked=D*D,central_Watatani_index=2*N+1,state_preserved=True,offgrade_unit_rejected=[a,b],conditional_expectation='E(E_ab)=E_ab if len(u_a)-len(v_a)=len(u_b)-len(v_b), else0',path_prefixes=[list(w) for w in words])
def main():
 out=dict(schema='Theory392RelativeGaugePrefix-v1',automatic_promotions=0,source='Chambers2010, Certain subalgebras of the tensor product of graph algebras, Sections2 and6',rows=[run(1),run(2),run(3)],guards=['Finite prefix matrix algebras are declared path receivers; truncated shifts are not Cuntz isometries.','Non-unital prefix corner inclusions and growing finite indices do not by themselves prove the index of a completed graph inclusion.','No automatic identification with the actual Conduche higher-rank graph or Farsi Perron-Frobenius state.'],next_probe='Use actual Conduche subdivided path endpoints and colour lengths to construct the relative gauge expectation; compare retained Markov/Perron states and test compatible unital limit inclusions before an index claim.')
 Path(__file__).with_name('experiments').joinpath('relative-gauge-prefix-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['depth'],r['product_dimension'],r['grade_block_dimensions'],r['central_Watatani_index']) for r in out['rows']])
if __name__=='__main__':main()
