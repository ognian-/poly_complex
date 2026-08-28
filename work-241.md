# Work 241 — Coherent Fibered Descent Theorem

Status: complete.

Date: 2026-08-28.

Twelfth work of the Coherent Fibered Descent campaign.

## 1. The promoted theorem

Let `F:C→A` and `G:D→B` be chain maps of bounded finite free integral
complexes, and let `R:C→D`, `S:A→B`, and a supplied degree-one `Q:C→B[1]`
satisfy

```text
GR - SF = d_B Q + Q d_C.
```

Define

```text
Fib(F)_n = C_n ⊕ A_(n+1),
d_Fib    = [[d_C,0],[-F,-d_A]].
```

The degree `-1` term `A_0` is retained. Then

```text
N_Q = [[R,0],[-Q,S]] : Fib(F) → Fib(G)
```

is a chain map. This is the exact derived replacement for the failed literal
map `ker(F)→ker(G)`.

For composable corrected squares,

```text
Q_21 = Q_2 R_1 + S_2 Q_1
```

and their fiber maps compose strictly. If a separately supplied degree-two
map `H` satisfies

```text
Q_direct - Q_paste = dH - Hd,
```

then direct and pasted fiber maps are chain-homotopic by the degree-one fiber
map whose sole nonzero off-diagonal block is `H`.

For every integral `u:Z^k→Z^l`, tensor upper data with `Z^k`, lower data with
`Z^l`, and `R,S,Q,H` with `u`. No invertibility is required. This coefficient
change preserves `N_Q`, commutes with correction pasting, and transports the
secondary fiber homotopy. Literal compatible sparse restrictions have a
unique union, and entrywise coefficient transport commutes with restriction
and gluing.

## 2. Proof spine

The fiber differential squares to zero by the chain law for `F`. In the
chain-map equation `d_G N=N d_F`, every block is a chain-map identity except
the lower-left one:

```text
-GR + d_B Q = -Q d_C - SF,
```

which is precisely the supplied homotopy-square equation. Matrix
multiplication forces the pasted correction and strict composition. Inserting
`Q_direct-Q_paste=dH-Hd` into the same lower-left block gives the boundary of
the fiber homotopy. Kronecker functoriality gives

```text
(XY)⊗(vu) = (X⊗v)(Y⊗u)
```

and

```text
(dH-Hd)⊗u = d(H⊗u) - (H⊗u)d.
```

Sparse gluing is unique entry by entry once role, type, and coefficient agree.

## 3. Two bounded semantic realizations

The theorem recurs independently in:

- a factor-resolution carrier using requested-block contractible coherence
  thickening, with a separately declared factor/ETP proof adapter and COPY
  conormal boundary;
- an EML/branch carrier using sheet-lifted EML occurrence diamonds and a
  rank-skipped branch filler, with explicit logarithm-domain and simultaneous
  deck guards.

Each has four closed observations in an ambient family of size `10^12`, never
enumerates the ambient family, retains nonzero `Q`, child provenance, and
nonzero `H`, and passes coefficient/pasting/secondary/restriction/gluing
interchange.

These are bounded carrier corollaries, not a generic sheaf or stack theorem.

## 4. Consequences without absorption

The HDAG/Work2 result says transition edges can resolve the fold fiber, while
missing historical fillers leave homology. The factor/ETP/COPY result says
proof transport follows the diagonal while the anti-normal exposes parity.
Support geometry gives useful discriminators but not semantics. Typed
extraction can now select direct, pasted, or full lazy representations under
a declared target cost.

None of these meanings follows merely from `Q` and `H`. They are structured
realizations over the theorem's common algebraic spine.

## 5. Retained boundaries

The theorem does not assert literal kernel naturality, automatic existence of
`H`, equivalence under arbitrary coefficient transport, generic semantic
descent, semantic reconstruction from chain data, strict equality of direct
and pasted corrections, metric classification, or a fixed
operation-per-dimension ontology.

This is the largest exact tournament survivor: a common higher operation on
typed complexes, with the differences that make each lineage meaningful kept
intact.
