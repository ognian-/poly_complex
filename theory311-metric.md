# Theory311 — portable integral gluing and the ambient discriminant

Advisory metric packet pinned to closed310
`c07f455c2de5c5134b34cfaa85930a87b0232fbb`, atlas310/grammar310 and the actual
K7 carrier. Exact source and producer digests are in `theory311-metric.json`.
No corpus was consumed by this lane, no previous evidence was rewritten,
and no atlas or grammar was changed. `automatic_promotions=0`.

The portable extension is an actual lattice reconstruction for every
positive integral ambient metric, not a unimodular formula applied after
rescaling. If `H=Lambda/(L_o+L_h)` is the native glue inside the sum of
component discriminant groups, the missing correction is

    H^perp/H ~= D(Lambda).

Moreover an integer **dual load** generally raises to a state in
`Lambda*`, not in `Lambda`: its split discriminant class lies in `H^perp`
and need not lie in H. A two-state exact counterexample distinguishes
these classes. Three changed actual-K7 receivers are reconstructed, and
a port-order transfer comparison is frozen before computing its outcomes.

## 1. Portable theorem and complete proof

Let `Lambda=Z^n`, let G be symmetric positive definite with integer entries,
let K be a rational symmetric energy, and let E be integer dual-load columns.
Write `L=G^-1 K`. Let W be the rational Krylov span of `G^-1 E` under L,
and let `V=W-perp-G`. Since L is G-self-adjoint and W is invariant, V is
invariant too. Positivity gives `Q^n=W direct_sum V`. Define the saturated
intersection lattices

    L_o=Lambda intersect W, L_h=Lambda intersect V,
    M=L_o direct_sum L_h, H=Lambda/M.

Choose actual integer bases O,H_b of the intersections and put
`F=[O,H_b]`, `C=F^-1`, and `Q=F^t G F=diag(Q_o,Q_h)`.
Then `M subset Lambda subset Lambda* subset M*`; duals here use G.
The finite discriminant group `D(M)=M*/M` carries its nondegenerate
bilinear pairing with values in `Q/Z`.

**Theorem.** The embedded subgroup `H=Lambda/M` is bilinear-isotropic,
its annihilator is `H^perp=Lambda*/M`, and there is a canonical isometry
of bilinear discriminant groups

    (H^perp/H,b) ~= (Lambda*/Lambda,b_Lambda).          (1)

In particular, for `a=[Lambda:M]=abs(det F)`,

    |D(L_o)| |D(L_h)| = a^2 det G,
    |H^perp| = a det G,  |H^perp/H| = det G.           (2)

Projection of H into each component discriminant group is injective.
The two images have order a and are paired by a bilinear anti-isometry,
but they need not be the full component discriminant groups or have
nondegenerate restricted pairing. Full exhaustion of both components
holds when `det G=1`. The projector denominator is still exactly the
exponent of H, independently of the ambient discriminant correction.

**Proof.** Integrality of G means every pairing of native vectors is an
integer, so H is isotropic. A vector `y in M*` pairs integrally with
every element of H exactly when it pairs integrally with every vector
in Lambda. This is exactly `y in Lambda*`; hence its annihilator is
`Lambda*/M`. Quotienting by `Lambda/M` gives (1), with unchanged pairing.
Determinants or the index chain give (2).

For injectivity of the observed projection, if the W-projection of a
native x is in L_o, its complementary projection is an integral vector
in V and therefore is in L_h. Thus the kernel is M. The other projection
has the same argument. The sum of the two projected pairings is the
integral native pairing, which proves the stated anti-isometry modulo Z.
When `det G=1`, every integral functional on the primitive L_o extends
to Lambda and is represented by a native vector. Consequently the
observed projection of Lambda equals `L_o*`, and likewise for L_h.
This establishes exhaustion in the unimodular case without presuming it
for a general integral metric.

Finally `H ~= Pi Lambda/L_o`. Therefore `dH=0` exactly when
`d Pi Lambda subset L_o`, exactly when `d Pi` has integer entries.
This recovers the exponent statement, not an order statement. All steps
apply to the actual embeddings; invariant factors alone do not provide
the reconstruction.

## 2. Reconstructive coordinates and integer dual ports

The following exact lattices inside rational split coordinates are kept:

    M                   = Z^n,
    Lambda              = C Z^n,
    Lambda*             = B Z^n, where B=C G^-1,
    M*                  = Q^-1 Z^n.                    (3)

They carry readily checkable identities

    C^t Q C=G, C^t Q B=I, B^t Q B=G^-1,
    Q B=F^t, B^-1=G F.                                (4)

Thus the annihilator has an explicit lattice basis, not merely its order.
Indeed `C^t Q y=GFy` is integral exactly when `y in B Z^n`.
The packet supplies full Smith witnesses for both F and G. The F-witness
reconstructs native glue generators; the G-witness identifies the ambient
quotient in (1). Integer left inverses for O and H_b certify that the
chosen component lattices are saturated, not just denominator-cleared
rational spans. The source K,G,E and complete transformed matrices are
stored, so native reconstruction uses

    G=F^-t Q F^-1,
    K=F^-t (F^t K F) F^-1,
    E=F^-t (F^t E).                                    (5)

For a literal integer dual port ell, its transformed **dual** load and
its raised **state** coordinates are different objects:

    ell_s=F^t ell,
    x=G^-1 ell in Lambda*,
    x_s=F^-1 G^-1 ell=Q^-1 ell_s=B ell.                (6)

Its class lies in `H^perp`. It lies in H precisely when `G^-1 ell` is
native integral; equivalently its ambient discriminant class vanishes.
Only in that case may one use an H-label for its state. Treating ell as
a native state via `F^-1 ell` would be wrong when G is nonunit, even if
some ranks accidentally agree. Integer dual loads need no artificial
integral-state restriction: (6) is their correct execution path.

The full response is reconstructed where the pencil is regular. The
determinant relation remains

    det(F^t(K+zG)F) = a^2 det(K+zG).                    (7)

Normalizing by the transformed metric determinant produces the same
generalized characteristic polynomial. No hidden factor or state is
discarded. These are bilinear discriminant groups; no even-lattice
quadratic refinement modulo `2Z` is asserted.

## 3. Small complete hostile: native glue is not the dual-port class

Take the genuinely off-diagonal positive energy and nonunimodular metric

    G=diag(2,1), K=[[6,2],[2,2]], E=(2,1)^t.

Here `L=G^-1K=[[3,1],[2,2]]`. The observed line is generated by `(1,1)`,
with eigenvalue4, and the hidden line by `(1,-2)`, with eigenvalue1.
Thus

    F=[[1,1],[1,-2]], Q=diag(3,6), a=3.

The groups are `D(L_o)=Z/3`, `D(L_h)=Z/6`, `H=Z/3`,
`H^perp` has order6, and `H^perp/H=Z/2=D(Lambda)`.
All18 component discriminant classes are independently enumerated in the
literal test, which identifies all3 glue classes and all6 annihilator
classes by their actual pairings. This is a complete tiny quotient
certificate, not a determinant-only inference.

The integer dual port `ell=e0` raises to `(1/2,0)` and has split state
coordinates `(1/3,1/6)`. Its class lies in `H^perp` but not H, while its
double lies in H. Its transformed dual load is `(1,1)`. By contrast
`ell=e1` raises to `(0,1)` and has split coordinates `(1/3,-1/3)`, which
are a native glue class. Both ports open the hidden line. This falsifies
both full-component glue exhaustion without unimodularity and the
identification of integer dual loads with native integer state vectors.

## 4. Coupled receivers and what must be recomputed

For receivers `(K_i,G_i,E_i)`, the direct sum has metric `diag G_i`,
energy `diag K_i`, and the direct-sum native lattice. A spring coupling
`K_new=diag K_i+T R T^t`, with integral dual coupling columns T and
symmetric R, remains a rational symmetric energy; if each K_i is
positive and R is positive semidefinite, positivity is preserved.
An arbitrary positive integral changed G is also admitted by the theorem.
All observed spaces and primitive intersections are recomputed for that
actual receiver before applying (1)–(7).

For a fixed direct-sum metric and old split `[O,H_b]`, the old observed
and hidden spaces remain invariant under the coupled operator exactly
when

    O^t T R T^t H_b=0.                                 (8)

This follows by transforming the energy: the old energy already has
zero mixed block, and G has zero mixed block. The off-diagonal blocks
of the new self-adjoint operator vanish precisely when (8) does.
The sufficient condition `T^t H_b=0` says that coupling dual columns
raise into the old observed space. Even then the old observed space
need not remain cyclic for the old loads: eigenvalue collisions can
reduce cyclic rank. Invariance alone is not a no-recomputation license.
For off-diagonal metric changes one must use the new metric in the
orthogonality and dual-raising steps rather than reuse (8).

The actual22-state pilot adjoins a loaded scalar oscillator of energy3
and mass3 to the old21-state K7 receiver, scales its old masses by2,
and adds `(e1-e21)(e1-e21)^t` to the energy. This couples through a port
that was partly hidden; no blockwise old-glue composition is claimed.

## 5. Changed-native exact pilot and predeclared comparison

The experiment design was frozen before running the constructor, at
`theory311-metric-experiment-design.json`, SHA256
`29f7f35dde65333bd9eb8e7614776d62c968f9226ad9883ec61e1bd87b65d4fd`.
Both port-order strategies get exactly four full joint-hidden-Krylov
queries, one per selected prefix, and exactly four selected ports.
The inherited recurrence order is `[e1,e2,e7,e12]`; the symbolic
lexicographic comparator is `[e0,e1,e2,e3]`. No feedback changes either
order, and no score is computed for other candidate ports.

| Actual receiver | Observed + hidden | Native glue | Ambient discriminant order |
| --- | --- | --- | ---: |
| K,E unchanged; G=2I21 | 11+10 | `(Z/2)^5 + Z/48` | 2097152 |
| K,E unchanged; only G[1,1]=2 | 18+3 | `Z/56` | 2 |
| Coupled22-state receiver above | 19+3 | `Z/56` | 6291456 |

The component Gram determinant pairs are respectively
`(3145728,1572864)`, `(112,56)`, and `(44040192,448)`.
Their products equal `a^2 det G` exactly, not `a^2`.
In particular **unchanged energy does not imply unchanged observation**:
the one-mass change reopens seven old hidden dimensions without altering K
or E. Scaling all masses preserves the subspaces, but changes dual raising
and the ambient discriminant.

| Receiver | Lexicographic newly observed hidden dimensions | Recurrence-transfer newly observed hidden dimensions |
| --- | --- | --- |
| Scaled metric | 0,7,8,8 | 7,8,9,10 |
| One mass changed | 0,0,1,1 | 0,1,2,3 |
| Coupled scaled receiver | 0,0,1,1 | 0,1,2,3 |

Transfer reaches full reopening by query4 in all three cases; the
comparator's four-query endpoint leaves two dimensions hidden in each.
But the changed-mass hidden operator is exactly `12I3`, and the coupled
hidden operator exactly `6I3`. Thus three new scalar ports are necessary
and sufficient there, achieved by `[e2,e7,e12]`; transfer's first e1
is wasted. These exact operator identities also give an independent
lower bound, not just an observed failure of one-port search.

This is a finite, temporally frozen, **same-lineage** transfer pilot.
There is one training family and no whole-lineage holdout; these three
companions are not three independent learning samples. The scaled case
is especially close to training. Equality of budget concerns online
exact-checker calls: the historical cost of discovering Theory310's
four-port order is not charged here and is not claimed equal. There is
no learned model, training,
RL readiness, global search-gain, arbitrary-port optimality, or broad
benchmark improvement claim. A no-path result for the lex order is only
failure of that four-prefix schedule, not absence of suitable ports.

## 6. Checks, scope, and strongest successor

The code is `apoly/theory311_metric.py`. It reuses the reviewed exact
primitive-intersection constructor but adds a fresh ambient-discriminant
reconstruction and general metric-aware dual-port path. Bounds remain
1..24 states and1..8 initial loads. The port helper rejects wrong-length,
nonliteral, boolean, float, and out-of-budget entries; metric and loads
must be integral, the metric exact positive, and the energy symmetric
rational. These are implementation guards, not theorem restrictions on n.

Eight audited-Python tests check source pins, native changed dependencies,
primitive and Smith certificates, complete two-state group enumeration,
matrix reconstruction, independent Fraction hidden-Krylov profiles, and
the named-receiver service including warm-call dependency rejection.
Two additional direct-Sage tests rebuild every selected prefix's full
native Krylov matrix independently of the split producer and attack the
constructor's coefficient, positivity and literal-input guards, including
all-observed and zero-observed one-state boundary cases. All ten tests
pass in the direct Sage host; audited Python passes eight and explicitly
skips the two Sage tests.

The pure exact entry point is
`apoly.theory311_metric_service.changed_receiver_port_certificate` with
literal schema

    {"coefficient":"Z", "receiver":"native_one_mass_changed",
     "ports":[[twenty-one integers]]}

The other named receivers are `native_scaled_metric` (21 entries) and
`coupled_scaled_receiver` (22 entries). One to four dual ports with entries
in -8..8 are accepted. Every call freshly verifies the packet bytes and
source/producer hashes. Results retain both dual and metric-raised state
coordinates, ambient Smith labels, and native glue labels only when the
raised state is actually integral. This bounded named-receiver service
does not pretend to accept arbitrary changed matrices.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python /home/ogi-agent/github/poly_complex/apoly/test_theory311_metric.py -v
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import runpy, sys; sys.argv=['/home/ogi-agent/github/poly_complex/apoly/test_theory311_metric.py','-v']; runpy.run_path(sys.argv[0], run_name='__main__')"
```

Authority is receiver-local proof plus exact finite computation, not a
Lean-kernel proof or a native CW/regular-polyhedral realization. The old
21-state carrier is not reduced; the explicitly adjoined receiver has22
states. A metric/energy/load change is a new receiver, not a retroactive
change to Theory310. Campaign benchmark, literature, trajectory and main
publication remain separate parent responsibilities.

The strongest successor is a genuinely held-out family of coupled
receivers with predeclared adaptive port policies under equal exact-
checker budgets, accompanied by the full `H subset H^perp` lattice
certificate. The present evidence supports that experiment; it does not
supply independent-family generalization or an automatic construction
promotion boundary.
