# Independent batch reuse and mathematical reconstruction

This is an advisory review. No live owner was instantiated, no historical
module was patched, and no atlas admission is performed here.

## Batch plan equivalence

The candidate specializes only `VerifiedPinSnapshot._batch`. Its initializer
first builds a frozen lexical plan and then invokes the unchanged inherited
initializer. The parent still authorizes the complete input, hashes every pin,
authorizes again, and compares the final metadata batch with the hashed
bindings. The parent `_stable_hash` and `check` methods are inherited without
modification, including descriptor flags, complete SHA256, the two initial
metadata batches, changed-route rehashing, the final coherence batch, runtime
callbacks on both sides, expected-map checks, and permanent poison.

For each absolute requested path, the plan executes precisely the lexical
no-symlink branch of the original tracer: start at `/`, join each ordinary
component, and append the parent again on `..`. `Path.parts` processes `.`
exactly as the original does. The literal requested string, repeated route
nodes, and resolved lexical string are retained. The plan stores no stat
result, timestamp, inode, mode, ownership, link count, or link target. Its
immutable object identity and expected path tuple are checked every batch.

During a batch, each unique planned node receives a fresh `lstat`, an optional
`readlink`, and a second fresh `lstat`. All nine signature fields are compared.
Non-directory intermediate nodes and non-regular final nodes are rejected.
If any symlink appears, the candidate discards its observations and runs the
literal inherited `traced_binding` algorithm for the entire expected map,
with a new batch-local cache. Thus a symlink's target is never resolved using
the lexical plan. In the no-symlink case, the immutable route shapes and fresh
RouteNodes yield the same Binding values as the historical tracer. All
observed metadata is local to the batch and discarded afterward. The ordinary
inherited snapshot entries still exist because they are the actual baseline
against which the transaction checks for changed routes.

This equivalence uses the same explicit reliable-filesystem and no adversarial
concurrent writer assumptions as the original. It is not a new cryptographic
authorization argument. Between-batch metadata changes remain visible because
no observed metadata is reused. Coherence under the inherited transaction is
unchanged. Plan tampering through object replacement adds a rejection boundary;
trusted-process assumptions still apply to arbitrary memory corruption.

## Measured bounds and adversaries

The profile map has 7,841 logical occurrences and 7,834 physical requested
paths. Seven identical-digest aliases collapse exactly as in the inherited
physicalization routine; no conflicting alias exists. The initial comparator
incorrectly required these counts to be equal and failed before any batch.
That failed driver is preserved with an explicit input correction. The V2
comparison uses the inherited physicalization, including uncollapsed `..`.

Four paired trials alternate execution order. Every returned Binding map is
exactly equal. Original batch times are 0.518–0.558 seconds; candidate times
are 0.079–0.082 seconds on this run, roughly a factor of 6.6. The candidate
has 8,816 unique lexical nodes, each freshly observed twice. This supports
a metadata-batch speed claim only. It does not establish a cold-owner or
full-query speedup. Both comparators deliberately bypass initialization and
are unusable as authorized snapshots; they do not claim full pin-content
authorization.

The real inherited initializer and check transaction were tested separately
on isolated temporary fixtures: 16 inherited cases and 17 candidate cases
passed. They include changed bytes, missing pins, pin-map changes, runtime
callback rejection, relative/absolute symlink target replacement, ancestor
symlinks, repeated `..` nodes, a write during hashing, and a FIFO substitution
after descriptor opening. Repair after rejection never heals either class.
Candidate plan replacement also permanently poisons the snapshot. Symlink
fixtures, double-slash requests, and repeated ancestors return exactly equal
Binding values.

A stable same-bytes rewrite is accepted after a full SHA refresh by the
original and the candidate. A stable ancestor replacement that retains the
same requested physical path and expected bytes is also accepted after
rehashing. These are inherited behaviors, not omissions: the verifier freezes
expected content and coherent binding, not every historical timestamp forever.
A symlink that switches to a different physical target is rejected even when
both targets contain the same bytes. The runtime callbacks represent rows,
postings, policy, and callables as isolated callback controls; they do not
replace testing the actual live owner guards after installation.

Recommendation: suitable for a new reviewed snapshot/backend version, with
the historical implementation untouched. Before declaring operational
improvement, run the same actual full questions on the new owner, compare
complete normalized results, check its full inherited pin map and native
registry/contracts, and exercise actual runtime row/posting/POLICY/callable
mutation and permanent-poison controls. Do not eliminate the inherited full
initial SHA pass or the three-batch transaction.

## Actual powers and the Frobenius obstruction

Independently reconstruct the one-dimensional map by counting intervals. Its
column indexed by v has entries counting `mv+k mod 3`, for `0<=k<m`.
The boundary telescopes to the endpoints, and the four-dimensional cellular
chain map is its signed tensor product. The coordinate tori are invariant
and carry multiplication by m in each active direction.

For m=3q+1 the matrix is qJ+I. For m=3q+2 it is qJ+A2, where A2 has row
and column sum 2, determinant -2, and determinant -1 on the rational sum-zero
plane. The constant eigenvalue is m; hence the determinants are m and -m.
For m=3q the matrix is qJ. The tensor matrix M on 81 ambient cubes has
determinant `(det A)^108=m^108` when 3 does not divide m. Its invariant
primitive constant line has eigenvalue m^4. The cube-boundary module is the
integral quotient by that line: the long exact sequence of `(T4,X)` gives
`0→Z→Z81→H3(X)→Z4→0`, with the first map the primitive sum of cubes.
Thus the quotient determinant is m^104. This uses an integral adapted basis;
the rational eigenspace calculation determines the determinant but introduces
no rational projector into the receiver. For 3 dividing m all entries of M
are q^4, so the quotient matrix is zero. The four invariant coordinate tori
then give full determinant m^116 in the nondegenerate case and rank four in
the degenerate case. The root-79 formula subtracts row 79 because
`B79=-sum_(w!=79) Bw`, so its signs and variance are consistent.

An independent integer Bareiss check verifies the one-dimensional matrices
for m=1,…,30 and the entire 80-dimensional quotient for m=2,3,5. It recovers
`C2[1,0]=1`, contradicting the corresponding zero entry of `8 id`. In
cohomology the matrix is transposed, but the stated pairing is exactly
`beta1(f2(B0))=1`, so the contradiction is unaffected by that variance.

In a characteristic-two Milnor receiver, arithmetic Frobenius acts on every
degree-d symbol by 2^d, by multilinearity, and hence on the whole Milnor group
by the same scalar. An injective degree-preserving map intertwining the actual
f2 pullback with Frobenius would force `f2*=8 id` on H3. The pairing above
contradicts this. It excludes any such injective equivariant embedding, not
only the retained polynomial marking. Arithmetic iterates on the stated
characteristic-two field correspond solely to m=2^s; other m comparisons are
formal degree-weighted ring endomorphisms. The root's qualification correctly
records that distinction.

The genuine covering receiver is also correctly separated: the inverse image
of the grid-3 three-skeleton under the torus multiplication map is the grid-3m
three-skeleton, since at least one coordinate must lie in its refined grid.
Its H3 rank is `3+(3m)^4`. The original self-map factors through inclusion
into that refined receiver. It cannot be treated as the degree-m^4 covering
of the original three-skeleton. No transfer, geometric realization, or Hodge
cycle follows from the present argument.

## Fixed-cut Witt completion

For any fixed positive a in a complete Witt DVR W, the derived reduction of
the supplied free cone is `[W_n --p^a→ W_n]`. Direct valuation gives
`K_n=p^max(n-a,0)W_n` and `Q_n=W/p^min(a,n)`. For n>=a, the map
`W_a→K_n`, `b↦p^(n-a)b`, is an isomorphism. Reducing the same expression
from n+1 multiplies its W_a coordinate by p. It is not the identity map.
Reducing from n+a kills the kernel because its representatives are divisible
by p^n. This holds uniformly for every n, including n<a.

The product shift S for the kernel tower therefore satisfies `S^a=0`.
Consequently `1-S` has inverse `1+S+…+S^(a-1)` on the product, proving both
the inverse limit and lim1 vanish directly. The quotient tower is surjective
and eventually W_a with identity maps, so its limit is W_a and its lim1 is
zero. The cohomological Milnor exact sequence yields precisely the complete
cone's zero kernel and W_a cokernel. Alternatively, the two termwise Witt
towers are surjective and their derived limits are W, recovering the free
two-term complex. Frobenius untwisting is compatible because the residue field
is perfect; the domain twist must remain visible in the geometric statement.

An independent finite arithmetic sentinel checks 32 families over W(F2) and
W(F3), a,n=1,…,4, including the actual stable-coordinate p maps, uniform
pro-zero composites, and quotient surjectivity. These checks illustrate the
written DVR argument and make no finite cardinality claim about the actual
geometric residue field.

The projective power pullback D^i commutes with integer multiplication p^a,
coefficient reductions, and Witt Frobenius. Its geometric sector action uses
the already supplied marked crystalline hyperplane classes. The proof keeps
r,s finite and fixed. It does not establish infinite Nygaard iteration,
arbitrary tensor-limit exchange, solid realization, or the original-poly
prismatic comparison. No mathematical obstruction to these two qualified
root arguments was found in this bounded independent reconstruction.
