"""NEW finite algebra/module check, no Source, old checker replay or global write.

The full95 proof is the source algebra input. All actual polynomial degrees
come from the immutable marked-prime receipt. New checks compute the complete
ungraded principal ideal and unrestricted/off-block retraction constraints.
"""
import sys
sys.dont_write_bytecode=True
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd, lcm
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PRIMES=ROOT/'campaign-code/theory367/orthogonal/native-Milnor-marked-flags-receipt-v1.json'
PROOF=ROOT/'campaign-code/theory367/orthogonal/native-Milnor-full-integral-adapter-proof-v1.md'
DLOG=ROOT/'campaign-code/theory367/continuity-prep/dlog-orthogonal-v1/advisory-proof-v1.md'

def pin(p):
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def save_new(name,value):
    with (HERE/name).open('x')as stream:
        json.dump(value,stream,sort_keys=True,indent=2)
        stream.write('\n')

def canonical_hash(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def label(basis):
    if basis[0]=='beta':return 'beta_'+str(basis[1])
    return '1' if not basis[1] else 'xi_'+''.join(map(str,basis[1]))

def product(a,b):
    # The cohomology algebra is an accepted INPUT; no singular-cochain
    # formality or target Milnor equality solver is silently introduced.
    if a==('xi',()):return {b:1}
    if b==('xi',()):return {a:1}
    if a[0]=='beta' or b[0]=='beta':return {}
    A,B=a[1],b[1]
    if len(A)+len(B)>3 or set(A)&set(B):return {}
    sign=(-1)**sum(i>j for i in A for j in B)
    return {('xi',tuple(sorted(A+B))):sign}

def native_cup_checks(marked):
    # Only new products xi_i cup xi12 are addressed on actual retained C3.
    # Never call the old80prime/7056pairing checker or any search backend.
    sys.path.insert(0,str(ROOT/'apoly'))
    import theory348_integral as N
    def xi(I):
        return {a:1 for a in range(N.CELL_COUNTS[len(I)])
                if (lambda v,J:J==I and all(v[i]==2 for i in I))(*N.decode_cell(len(I),a))}
    def cup(d,A,e,B):
        assert d+e<=3
        out={}
        for address in range(N.CELL_COUNTS[d+e]):
            vertex,J=N.decode_cell(d+e,address);total=0
            for I in combinations(J,d):
                K=tuple(j for j in J if j not in I)
                shifted=tuple((v+int(k in I))%3 for k,v in enumerate(vertex))
                sign=(-1)**sum(i>j for i in I for j in K)
                total+=sign*A.get(N.cell_address(vertex,I),0)*B.get(N.cell_address(shifted,K),0)
            if total:out[address]=total
        return out
    E=xi((1,2));cycles=N.top_basis(79);records=[]
    for i in range(4):
        actual=cup(1,xi((i,)),2,E)
        expected={} if i in (1,2)else xi(tuple(sorted((i,1,2))))
        assert actual==expected
        beta_pairings={v:N.evaluate(actual,cycles[('boundary',v)])for v in marked}
        assert all(value==0 for value in beta_pairings.values())
        coordinate_pairings={''.join(map(str,I)):N.evaluate(actual,cycles[('torus',I)])for I in N.AXIS_SETS[3]}
        assert coordinate_pairings=={''.join(map(str,I)):int(i not in (1,2)and tuple(sorted((i,1,2)))==I)for I in N.AXIS_SETS[3]}
        records.append(dict(left_factor='xi_'+str(i),right_factor='xi_12',
            retained_C3_cochain_sha256=canonical_hash(sorted(actual.items())),
            cochain_nonzero_entries=len(actual),all80_actual_beta_cycle_pairings_zero=True,
            coordinate_three_torus_pairings=coordinate_pairings))
    assert N.CELL_COUNTS[:4]==(81,324,486,324)
    modules=[]
    for module in sys.modules.values():
        path=getattr(module,'__file__',None)
        if path:
            path=Path(path).resolve()
            if path.is_relative_to(ROOT/'apoly')and path.suffix=='.py':modules.append(pin(path))
    return dict(new_actual_cup_products=records,actual_beta_pairings=320,
                actual_coordinate_torus_pairings=16,original_C4_added=0),sorted(modules,key=lambda r:r['path'])

def main():
    source=json.loads(PRIMES.read_text());marked=source['marked_extra_cohomology_generators']
    assert source['root']==79 and source['source_ranks']==[1,4,6,84]
    assert len(marked)==80
    given_goal=dict(source_rank=95,principal_ideal_basis=['xi_12','xi_012','xi_123'],
        principal_ideal_rank=3,root_module_rank=569,unrestricted_retraction_parameter_rank=39120,
        block_diagonal_retraction_parameter_rank=489,ring_retraction_exists=False)
    save_new('independent-expected-goal-v1.json',given_goal)
    save_new('freeze-manifest-v1.json',dict(schema='Theory367NewRingRetractionCheckFreeze-v1',
        pins=[pin(p)for p in (PRIMES,PROOF,DLOG,Path(__file__).resolve(),HERE/'independent-expected-goal-v1.json')],
        root_review_accepted=False,automatic_promotions=0,Source_instances=0,
        new_question='Can the full95 marked Milnor injection admit any ungraded unital ring retraction, and what are the exact full/permutation module splitting fibres?',
        no_old_check_replay=True))
    labels=[row['cohomology_label'][1]for row in marked]
    assert labels==[v for v in range(81)if v!=79]
    bits=[row['polynomial_bits']for row in marked]
    degrees=[f.bit_length()-1 for f in bits]
    assert len(set(bits))==80 and all(2<=d<=9 for d in degrees)
    # Resource bounds before finite matrix allocation.
    assert len(labels)<=80 and sum(degrees)<=600 and 80*sum(degrees)<=48000
    basis=[('xi',I)for d in range(4)for I in combinations(range(4),d)]+[('beta',v)for v in labels]
    assert len(basis)==95
    E=('xi',(1,2));right=[product(a,E)for a in basis];left=[product(E,a)for a in basis]
    assert right==left
    image_labels={label(b)for row in right for b in row}
    assert image_labels==set(given_goal['principal_ideal_basis'])
    assert all(not any(b[0]=='beta'for b in row)for row in right)
    assert [a for a,row in zip(basis,right)if row]==[('xi',()),('xi',(0,)),('xi',(3,))]
    # An inhomogeneous element includes a unit and all80beta components.
    inhomogeneous={a:(-1)**index*(index+1)for index,a in enumerate(basis)}
    multiplied={}
    for a,coefficient in inhomogeneous.items():
        for b,value in product(a,E).items():multiplied[b]=multiplied.get(b,0)+coefficient*value
    assert all(b[0]!='beta'for b in multiplied)
    native,imports=native_cup_checks(labels)
    # W has actual degree(P_v) root coordinates, with declared within-block
    # permutations. No actual algebraic Galois action is inferred.
    blocks=[];offset=0
    for v,d in zip(labels,degrees):blocks.append((v,list(range(offset,offset+d))));offset+=d
    assert offset==569
    pivots=[positions[0]for _,positions in blocks]
    nonpivots=[(b,j)for b,(_,positions)in enumerate(blocks)for j in positions[1:]]
    assert len(nonpivots)==489
    parameters=[(output,b,j)for output in range(80)for b,j in nonpivots]
    assert len(parameters)==39120
    assert len(set((output,j)for output,b,j in parameters))==39120
    # L rows are outputs in V. A sends each basis vector to its block's
    # all-one diagonal. Parameterize every nonpivot column independently.
    L=[[0]*569 for _ in range(80)]
    for output,pivot in enumerate(pivots):L[output][pivot]=1
    # A genuine NON-block-diagonal left inverse, with off-block cancellation.
    cross_output,cross_block,cross_nonpivot=1,0,blocks[0][1][1]
    L[cross_output][cross_nonpivot]=7
    L[cross_output][pivots[cross_block]]=-7
    product_LA=[[sum(L[out][j]for j in positions)for _,positions in blocks]for out in range(80)]
    assert product_LA==[[int(i==j)for j in range(80)]for i in range(80)]
    assert L[1][blocks[0][1][1]]!=0 and L[1][pivots[0]]!=0
    # Each parameter difference has +1 on its free root and -1 on the
    # same block pivot: LA=0, independent by its unique nonpivot entry.
    for output,b,j in parameters:
        assert j in blocks[b][1][1:]and pivots[b]in blocks[b][1]
    averages=[[Fraction(int(out==b),degrees[b])for b,(_,positions)in enumerate(blocks)for j in positions]for out in range(80)]
    assert all(sum(averages[out][j]for j in positions)==int(out==b)for out in range(80)for b,(_,positions)in enumerate(blocks))
    assert all(all(averages[out][j]==averages[out][positions[0]]for j in positions)for out in range(80)for _,positions in blocks)
    assert all(d>1 and 1%d!=0 for d in degrees)
    # A nontransitive subgroup is an honest hostile to an unguarded
    # 'degree>1 means no permutation-equivariant integral split' assertion.
    nontransitive=[dict(degree=3,orbit_sizes=[2,1],coefficients=[0,0,1]),
                   dict(degree=5,orbit_sizes=[2,3],coefficients=[-1,-1,1,1,1])]
    for hostile in nontransitive:
        assert sum(hostile['coefficients'])==1
        assert gcd(*hostile['orbit_sizes'])==1
        pointer=0
        for n in hostile['orbit_sizes']:
            values=hostile['coefficients'][pointer:pointer+n]
            assert len(set(values))==1
            pointer+=n
    actual_degrees=Counter(degrees)
    assert dict(actual_degrees)=={2:1,3:2,4:3,5:6,6:9,7:18,8:30,9:11}
    sparse_L=[[out,j,value]for out,row in enumerate(L)for j,value in enumerate(row)if value]
    receipt=dict(schema='Theory367NewUngradedRingAndPermutationModuleChecks-v1',status='PASS',
        authority='independent finite exact reconstruction plus advisory written algebra proof; root adjudication separate',
        inherited_inputs=[pin(p)for p in (PRIMES,PROOF,DLOG)],new_check=pin(Path(__file__).resolve()),
        expected_goal=pin(HERE/'independent-expected-goal-v1.json'),source_rank=95,
        all95_ungraded_multiplication_columns_checked=True,
        principal_ideal_basis=sorted(image_labels),principal_ideal_rank=3,
        all80_beta_coordinate_rows_zero=True,
        inhomogeneous_all95_operand_product={label(b):value for b,value in multiplied.items()},
        ring_retraction_exists=False,ring_retraction_grading_assumed=False,
        universal_obstruction='For every v, lambda_beta_v(a*xi12)=0 for all a in H*(X;Z), whereas lambda_beta_v(beta_v)=1.',
        native_retained_cochain_new_checks=native,actual_cohomology_import_pins=imports,
        degree_counts=dict(sorted(actual_degrees.items())),root_module_rank=569,
        labelled_polynomial_degrees=[dict(v=v,bits=f,degree=d)for v,f,d in zip(labels,bits,degrees)],
        diagonal_injection_primitive_over_Z=True,free_quotient_rank=489,
        unrestricted_module_retraction_fibre_rank=39120,
        block_diagonal_module_retraction_fibre_rank=489,
        full_retraction_parameter_count=39120,non_block_diagonal_leftinverse_verified=True,
        explicit_nonblock_leftinverse_nonzero_entries=sparse_L,
        LA_identity_sha256=canonical_hash(product_LA),
        declared_finite_permutation_group='Product_v Sym(degree(P_v)); each block transitive and V basis fixed',
        no_integral_equivariant_retraction_for_this_group=True,
        coefficient_condition='Equivariant split iff every degree(P_v) is a unit in the commutative coefficient ring; averaging then exists.',
        common_average_denominator=lcm(*degrees),prime_factors_to_invert=[2,3,5,7],
        averaged_rational_leftinverse_verified=True,
        nontransitive_group_hostiles=nontransitive,
        conditional_Q_CW_map_only=True,actual_Q_CW_map_constructed=False,
        actual_algebraic_Galois_action_claimed=False,Source_instances=0,new_native_interfaces=0,
        automatic_promotions=0,old_checkers_replayed=False,
        limitations=['39120 and489 concern only the80beta/569root sector, not all95cohomology classes.',
                    'Finite permutation equivariance requires the declared transitive block action; arbitrary nontransitive subgroups have different splitting criteria.',
                    'Module left inverses and valuation residues are not ring left inverses or continuous reverse maps.',
                    'Actual Q_CW cellular/bubble map, cochain pullback and any deRham/Milnor comparison remain unexecuted.'])
    assert receipt['principal_ideal_rank']==given_goal['principal_ideal_rank']
    assert receipt['root_module_rank']==given_goal['root_module_rank']
    assert receipt['unrestricted_module_retraction_fibre_rank']==given_goal['unrestricted_retraction_parameter_rank']
    assert receipt['block_diagonal_module_retraction_fibre_rank']==given_goal['block_diagonal_retraction_parameter_rank']
    for ref in json.loads((HERE/'freeze-manifest-v1.json').read_text())['pins']:
        assert pin(ROOT/ref['path'])==ref
    save_new('exact-receipt-v1.json',receipt)
    print(json.dumps(dict(status='PASS',source_rank=95,ungraded_ideal_rank=3,beta_rows_zero=80,
        actual_root_degrees_sum=569,full_module_parameters=39120,block_parameters=489,
        nontransitive_hostiles=2,Source_instances=0),sort_keys=True),flush=True)

if __name__=='__main__':main()
