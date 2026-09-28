# Theory309 integral lane — independent metric-lane review

Reviewed at baseline `fd7af636cec781b0cde058b4a7b7681dde48c351`.
Advisory review only; no atlas/grammar mutation, corpus intake, or
automatic promotion. Reviewer did not produce the integral theorem or its
546 certificates. `automatic_promotions=0`.

## Verdict

Accept the scoped nonlinear native-equivariant sharp-section theorem for
main-agent adjudication. I found no blocking mathematical or implementation
defect. The proof establishes a section of actual finite coset classes,
not a linear section or an equivariant choice of minimum vectors.

The following reviewed artifacts are pinned:

| Artifact | SHA256 |
| --- | --- |
| `theory309-integral.md` | `73b5ce699e1cd8b42f181266578dc54a2c72c058e92eda1eacef5f0cd18c23ef` |
| `theory309-integral.json` | `ac4736e922d97f362f34868bc8f5bc4ccf7dd3eb04434b829d60e199a3b397f9` |
| `apoly/theory309_integral.py` | `29c1a4d1b4fd7fa92b9809416c7cb50b774ccd906e6629f0f9132e8857a1f453` |
| `apoly/theory309_selection.py` | `d13b63e38305945976e6cc17c4c13798217c14f8fd9ff5d9c938b60c18b3fcf1` |
| `apoly/test_theory309_selection.py` | `763a60e28844ed4eb35fb79e856d978bd1eecc6dba40b2fb20d29ea24e9c2906` |
| `apoly/test_theory309_integral.py` | `4e577a3364831559dfa1461fe402fe8848ad00fc864e7d5163e82968897e2727` |

## Mathematical audit

The inherited Theory308 sharpness theorem identifies exactly the classes
above a code tail p that attain `4 wt(p)`: their carries lie in the span
W(p) of the support syndromes. This is a necessary input, not a new
minimum oracle. The action retains the actual sign carry
`Delta_g p`; forgetting it would change the stabilizer-fixed-fiber problem.

For an equivariant surjection of finite G-sets, fixedness under each tail
stabilizer is exactly the condition needed to transport one choice from
each orbit representative. The proof of independence from the transport
uses `g'^{-1}g` in the stabilizer and is valid in characteristic two;
averaging by the group order is neither used nor available.

The reduction to pairs (K,W) is complete. The subgroup list and subspace
list each contain the trivial object and are closed under adjoining every
possible generator. This implies exhaustiveness by induction on finite
generating lists; the numbers 30 and 67 are not accepted merely because
they match familiar counts. The 1,464 rejected pairs carry explicit
nonstability witnesses and cannot occur for K=G_p and W=W(p).

For a stable pair, `L(K,W)` is the entire invariant codeword space with
support syndromes in W. An affine carry solution linear in coefficients
of L proves fixedness for every member of this space. Importantly, W can
be larger than an individual tail's support span during this universal
test, but the final existence proof substitutes the EXACT W(p). Thus the
resulting carry is sharp; no enlargement-of-fiber loophole is present.

The finite-group law extends generator fixedness to subgroup fixedness.
Both the supplied verifier and my independent calculation below also
check all subgroup elements directly. The canonical least-tail/least-
fixed-carry rule then gives a global equivariant set section without
enumerating `2^44` tails.

For representatives, solving `H_support t=k` and setting `w=p-2t` yields
the declared carry. Relative to the canonical address, the difference
has frame coefficient `t+A k`, whose syndrome vanishes. Thus it is an
integral lattice correction, not merely a matching real norm. The pinned
frame identity then gives exact norm `4 wt(p)`. The full175 and full123
records retain the native realization. The proof carefully declines to
make the chosen representative vectors equivariant.

The explicit nonadditivity witness is consistent with the actual carry
law `H(p AND q)`. It exhibits failure of this canonical section to be
additive; the stronger universal no-additive-section assertion still
comes from the separately pinned Theory308 contradiction. Those are
properly distinguished.

## Fresh independent exact reconstruction

I executed a separate direct-Sage reconstruction using only the frozen
JSON packet, not `invariant_support_test`, `all_subgroups`, the producer's
orbit basis, or the Sage-free verifier's binary elimination routine.

For every one of the 546 stable pairs I did the following:

1. Decode H and actual signed permutations. Form permutation matrices
   P_g and negative-sign matrices N_g, reconstructing `Delta_g=H N_g`.
2. Form the 48-variable constraint matrix by stacking H, unit equations
   for forbidden coordinates, and `P_g-I` for EVERY g in K.
3. Compute its full right kernel over GF(2). Its column space equals the
   frozen L column space for every case.
4. Independently choose a basis B of W. Stack `(V_g-I)B` and `Delta_g L`
   for EVERY g in K. Check coefficient/augmented rank equality, solve
   the whole matrix equation afresh, and verify the resulting identity.

The command completed with exit code 0 and exact output:

    Independent Sage full-coordinate nullspace and fresh all-subgroup affine solves: 546/546

The essential independently executed Sage code is preserved here; `p`
is the parsed pinned `theory309-integral.json`:

```python
import json, base64, zlib
def unpack(r):
    rows = json.loads(zlib.decompress(base64.b64decode(r['data'])))
    return matrix(GF(2), r['rows'], r['columns'], sum(rows, []))
H = unpack(p['pure_selection_receiver']['parity_check_matrix'])
synd = [sum(int(H[a,j])*2**a for a in range(4)) for j in range(48)]
groups = []
for g in p['group_elements']:
    P = zero_matrix(GF(2),48)
    N = zero_matrix(GF(2),48)
    for j,(dest,sign) in enumerate(g['signed_permutation']):
        P[dest,j] = 1
        N[dest,j] = int(sign < 0)
    groups.append((P, unpack(g['syndrome_action']), H*N))
count = 0
for r in p['finite_fixed_fiber_certificate']['receipts']:
    W = set(r['syndrome_subspace_words'])
    B = matrix(GF(2), [[(w >> a) & 1 for a in range(4)]
                       for w in sorted(W)]).row_space().basis_matrix().transpose()
    forbidden = [j for j in range(48) if synd[j] not in W]
    equations = [H, identity_matrix(GF(2),48).matrix_from_rows(forbidden)]
    for g in r['subgroup_indices']:
        equations.append(groups[g][0]-identity_matrix(GF(2),48))
    M = block_matrix(GF(2), [[m] for m in equations])
    L = M.right_kernel().basis_matrix().transpose()
    assert L.column_space() == unpack(r['invariant_code_basis']).column_space()
    left = block_matrix(GF(2),
        [[(groups[g][1]-identity_matrix(GF(2),4))*B]
         for g in r['subgroup_indices']])
    right = block_matrix(GF(2),
        [[groups[g][2]*L] for g in r['subgroup_indices']])
    assert left.rank() == left.augment(right).rank()
    Y = left.solve_right(right)
    assert left*Y == right
    count += 1
assert count == 546
```

This new reconstruction checks all cases, not a sample of the 44-bit
domain. The finite-family-to-all-tails implication remains the written
proof above, not a numerical inference or a source-proximity promotion.

## Scope retained

No statement here assigns exact minima to the 201,316,599 nonattaining
frame classes. The 63 zero-tail directions, including the 59 outside the
carry subgroup, remain unchanged; no new cycle, ambient saturation,
orthogonal integral split, or unrestricted additive section is supplied.
Source/corpus and benchmark connections must still be adjudicated by the
main campaign. This review supplies independent mathematical and exact
computational support, not Lean kernel verification.
