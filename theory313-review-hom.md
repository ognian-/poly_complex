# Theory313 — independent skeptical review of the nonminimal Hom receiver

Fresh geometry/source agent reviewing the separate Hom lane. No Hom source,
tests or proofs were edited by this reviewer. Verdict: favorable at the
written rational, split-contraction, fixed-f1, ternary scope. No all-arity
strictification or integral/native-geometric consequence is inferred.
`automatic_promotions=0`.

## General Hom identity and complete ambiguity

I reconstructed the signed tensor contraction independently on paper.
The prefix sign of k is the Koszul sign of a degree-minus-one operation.
In D K_n+K_n D the mixed slots cancel; the same-slot terms telescope to
1-e^tensor n. Normalization kills both orders in K_n squared. Consequently
the supplied formula H(U)=k_W U+(-1)^|U| e_W U K_n is correct: the first
part of delta H+H delta gives (1-e_W)U, the second e_W U(1-E), totaling
U-I P U. Source differential terms cannot be dropped in this proof.

For closed R, the obstruction is genuinely P R, not raw R. If P R=0 then
H R is a primitive. Every other primitive differs by a closed z, and the
identity z=I Pz+delta Hz proves the complete parameterization, with exact
gauges retained and nonunique. This is conditional on the supplied checked
SDRs; it is not an assertion that arbitrary Z-complexes split.

For the ternary lower operator, Hom's composition differential gives
delta(g B2S)=delta(g) B2S, while differentiating b2T(1 tensor g+g tensor1)
contributes a minus sign because b2T has degree1. This verifies
delta L_q=L_(q+1) delta, including the prefix sign in 1 tensor g.
Thus exact binary gauges change the actual residual by an exact ternary
cochain, and its primitive by L_-1(lambda). They do not disappear before
projection. The complete affine obstruction formula P R3(f2^0)+P L_0 I(theta)
therefore correctly includes all lower solutions, at fixed f1 and arity3.
Nothing in that argument linearizes higher-arity nonlinear lower moduli.

## Native tables, positive repair, and all-arity source guard

The 14-dimensional S,T tables really have nonzero differential du=v.
The extra products ub=v and (only in T) aa=v are compatible with Leibniz,
since v annihilates positive inputs. They are associative: any triple using
an extra positive product vanishes after that product, and a product of two
positive H classes cannot be the degree-one b needed for ub. The unit cases
reduce to the specified unit laws. They are not graded-commutative DGAs.

With D=-d, R2(a,a)=v forces f2(a,a)=-u up to closed additions. The ub
interaction gives R3(a,a,b)=-v for the strict source, and f3(a,a,b)=u is its
actual repair. Hence the contractible pair is active, not a direct-sum
decoration. For the inherited nonformal b3 source the same calculation gives
ac-v and -bc; only the v component is exactly removable.

The extension b_n^S=i b_n^H p^tensor n for n>=3 has a valid all-arity
argument under the written positive augmentation guard. Pure-H words use
the inherited transferred identities. On a word containing u/v, an inner
higher operation meeting that input is zero. An inner b1/b2 meeting it
stays in the acyclic span and is killed by outer higher operations. The
remaining possibility is an outer binary operation with u/v and a pure-H
higher output. Such output has unshifted degree at least2, while the only
extra positive binary product requires b of degree1, so it vanishes.
Strict units are handled by normalized extension and unit cancellation.
This proves the extension at every finite arity; it would fail without the
positive-degree/output-annihilation guard. It is not an extrapolation from
the finite arity2/3 computation.

## Independent finite reconstruction and full lower moduli

I ran all10 focused tests successfully with system Python. Separately,
without importing the Hom producer, I reconstructed H from exterior masks
0..15 excluding c,ab,ct,abt, ordered by degree. The reduced shifted degree
list plus the acyclic pair is

    (0,0,0,1,1,1,1,2,2,2,3,0,1).

I built every binary Hom coordinate using degree(output)=degree(word)+q
and formed its differential directly from D(u)=-v. Exact sparse Fraction
elimination gives

    dim C^-1=538, rank(delta:C^-1->C^0)=117,
    dim C^0=449,  rank(delta:C^0->C^1)=77,
    dim H^0=255,  dim ker(delta:C^0->C^1)=372=255+117.

This reconstruction does not call the producer's differential, Hom basis,
rank routine, or receipt. Different degree-compatible basis ordering does
not alter these ranks.

On aab and bba every closed binary-slot variation has output in span(a,b,t),
because a,b are cycles and u is not. Conversely these values extend via I
to global closed maps. Only the t coefficients in slots ab,aa,ba,bb affect
the projected detecting pair. In rows(at_first,bt_first,at_second,bt_second)
and those four columns the independent matrix is

    [[1,0,0,0], [0,-1,0,0], [0,0,0,-1], [0,0,1,0]].

Its rank is4. There is no ac or bc row, so detecting those two rows yields
(1,-1) on the native residual for every cohomological lower choice. Exact
gauges vanish on those binary cycle slots (there are no degree-one
boundaries), and their effects elsewhere are already covered by the signed
transport identity. Thus the negative result is lower-component-complete,
not merely a failure of the chosen f2 primitive. Allowing unnormalized
components does not change this positive-input obstruction.

I additionally tested the generic Hom identity on117 elementary maps in
arities1,2,3 for DIFFERENT source/target SDRs with non-coordinate projectors.
Starting from a three-state du=v split model, I conjugated the source by

    B=[[1,1,0],[1,2,0],[0,0,1]], source degrees=(0,0,1),

and the target by

    C=[[1,0,1],[0,1,0],[1,0,2]], target degrees=(1,0,1).

The cohomology degrees are0 and1 respectively. The conjugations preserve
degrees and use integral determinant-one changes of basis. All117
delta-squared and delta-H-plus-H-delta identities passed, exercising
non-diagonal e, different input/output gradings and odd signs beyond the
producer's own coordinate-projector client. These checks support the
written general proof; they do not replace it.

## Authority and retained debt

The Lean file was read: it formalizes conditional additive-group projection
and primitive identities, not tensor signs, all-arity transfer, the native
DGA tables or exact matrix ranks. I did not rerun Lean in this lane; parent
formal validation remains separate. The displayed source hashes are pinned
in the companion JSON. No mathematical defect was found requiring a Hom
edit. The precise unresolved next step remains higher-arity nonlinear
obstruction families, relative contractions preserving external boundary,
changes of f1, and actual geometric comparison where requested.
