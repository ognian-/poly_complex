"""New positive hostiles to overly broad ring/permutation obstruction claims."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from itertools import combinations
import json
from check_ring_retraction_v1 import ROOT,HERE,pin,product,save_new

source=json.loads((HERE/'exact-receipt-v1.json').read_text())
degrees=[row['degree']for row in source['labelled_polynomial_degrees']]
labels=[row['v']for row in source['labelled_polynomial_degrees']]
assert len(degrees)==80 and sum(degrees)==569
blocks=[];offset=0
for d in degrees:
    blocks.append(list(range(offset,offset+d)));offset+=d
# A global integral left inverse invariant under the declared group which
# fixes each pivot root and permutes the other roots of its own block.
L=[[0]*569 for _ in range(80)]
for row,block in enumerate(blocks):L[row][block[0]]=1
assert all(sum(L[row][j]for j in block)==int(row==b)
           for row in range(80)for b,block in enumerate(blocks))
assert all(len({L[row][j]for j in block[1:]})==1
           for row in range(80)for block in blocks)
assert all(d>1 for d in degrees)
# Faithful ring injections in general can retract. Check i(s)=(s,eps(s))
# into S x Z on every basis product; projection to S is its left inverse.
basis=[('xi',I)for d in range(4)for I in combinations(range(4),d)]+[('beta',v)for v in labels]
unit=('xi',())
products=0
for a in basis:
    for b in basis:
        ab=product(a,b)
        epsilon_ab=ab.get(unit,0)
        epsilon_a=int(a==unit);epsilon_b=int(b==unit)
        assert epsilon_ab==epsilon_a*epsilon_b
        # i(ab)=(ab,eps(ab)); i(a)i(b)=(ab,eps(a)eps(b)).
        assert (ab,epsilon_ab)==(ab,epsilon_a*epsilon_b)
        products+=1
assert products==9025
receipt=dict(schema='Theory367NewUnguardedObstructionHostiles-v1',status='PASS',
    pins=[pin(HERE/'exact-receipt-v1.json'),pin(HERE/'check_ring_retraction_v1.py'),pin(Path(__file__).resolve())],
    actual_degree_blocks=80,actual_root_module_rank=569,
    global_nontransitive_group='Product_v Sym(d_v-1), fixing the chosen pivot of each root block',
    global_integral_equivariant_module_split_exists_for_this_group=True,
    all80_blocks_still_have_degree_greater_than_one=True,
    all6400_leftinverse_equations_checked=True,
    ring_positive_hostile='S embeds unitally into S x Z by s -> (s,epsilon(s)); first projection is a ring left inverse.',
    all_source_basis_product_checks=products,
    ring_factorization_hypothesis_retained_as_essential=True,
    declared_transitive_block_group_obstruction_refuted=False,
    specific_Milnor_factorized_ring_obstruction_refuted=False,
    actual_algebraic_Galois_action_claimed=False,actual_Q_CW_map_constructed=False,
    Source_instances=0,new_native_interfaces=0,automatic_promotions=0)
save_new('unguarded-hostiles-receipt-v1.json',receipt)
print(json.dumps(dict(status='PASS',global_nontransitive_split=True,
    general_ring_positive_hostile=True,basis_products=products,Source_instances=0),sort_keys=True))
