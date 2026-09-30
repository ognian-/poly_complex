# Theory328 — blind orthogonal seed: the missing projective root chart

Advisory packet, not an atlas or grammar admission. Baseline commit
`be948d40a09af157bb23d0d8cbea1f9b420e8962` (Theory327 closure).
`automatic_promotions=0`. The packet was derived from the existing local
compiler contracts before exposure to Theory328 conclusions or corpus intake.
No mirror file was read or changed. Root integration remains authoritative.

## Frozen scope, provenance and non-claims

Question: can the literal Theory327 quartic compiler reconstruct an infinity
root without changing the target coefficient normalization or declaring every
degree drop to be missing native geometry?

Success criterion: an explicit source point, complete coefficient identity,
correct marking transition, and an exact hostile showing the first boundary
that still cannot be reconstructed in the same affine source.

Inputs actually inspected include AGENTS.md, benchmark-halo-protocol.md,
corpus-observatory.md, atlas-trajectory-synthesis-protocol.md,
mechanism-discovery-protocol.md, current/native-authority search-manual.md
sections, the Theory326/327 roadmap sections, and the following proof contracts:

| Input | SHA256 |
|---|---|
| theory327-geometric.md | `802397de5414af169e520670eede52d984397ca9034eb09f9db6f8a4657e196d` |
| theory327-trace.md | `19af39444c6dc63f9dbbc0c882d8464cb38f75285dae901c1f4dddae6a3d5b58` |
| theory327-artin-tower.md | `97aa6aee9f222d4c3d21899e6358491bfe4c66816ed8ce8baf1c7543b09065d4` |
| apoly/theory327_geometric.py | `e95e7327d1597cc892d20c3ab7e91e732e54a7e7715e54a4756342f7e478870d` |
| apoly/theory327_spectral.py | `df0deaf8dc0f6fd93e983e0cb67c33d775d2a551e51bd7e20d2d6162a95d93b2` |
| apoly/theory327_artin.py | `5121897a6d92328edd63349c3dfa90a730737d77ea80ec9642a81f7f36c23062` |

The inherited source provenance of the literal compiler is retained in
Theory326/327, but no general source theorem is needed below. Historical
compiler/source reviews were read only to retain their exceptional-claim and
native-realization guards. This packet neither audits nor advances the broader
source classification, constant-Jacobian consequences, monodromy, global
normalization, benchmark discharge, actual K3 metric, building globalization,
perfectoid site or ordinary/solid comparison.

## 1. The source map already has a projective root

Retain exactly

```text
p=1+xy,
Phi(T)=(1-yT)^3(pT-x)
       +(pT-x)^2[4y(yT+1/2)+z3(pT+x/2)+z4 T^2],
P(T)=qT^4+rT^3+cT^2+T-b.
```

Over characteristic zero, the source supplies the projective root
`[T:U]=[x:p]`; the coordinates never vanish simultaneously because x=0
forces p=1. On U!=0, the inherited marking is `t=x/p`, `a=1/p`.
On T!=0, put

```text
z=U/T=p/x=1/t,
A=a/t=1/x,
F(z)=q+r z+c z^2+z^3-b z^4.
```

On the overlap, `P(t)=t^4 F(1/t)`. Differentiating and using the root
equation gives `P'(t)=-t^2 F'(1/t)`. Hence the marking equation becomes

```text
F(z)=0,                A^2=-F'(z),
a=t A,                A=z a.
```

The minus sign is forced, not a free orientation choice. These equations glue
the supplied finite marking to an actual projective-root chart. No marking
can be inferred from an unmarked root or just a discriminant predicate.

## 2. A complete inverse on the marked projective chart A!=0

Given a target and supplied (z,A) obeying the two equations, set

```text
x=1/A,
y=z-A,
z3=6A^2-4Az-2bA^3,
z4=A^2 c+3A^3-A^2 z+A z^2-3bA^2 z^2.
```

Then p=z/A, so the reconstructed root and marking are exactly `[x:p]=[1:z]`
and A=1/x. The defining equations solve the remaining coefficients as

```text
r=-A^2-2cz-3z^2+4bz^3,
q=-rz-cz^2-z^3+bz^4.
```

Direct expansion of the literal compiler with these formulas gives every
coefficient of P. An alternate proof first matches its constant/quadratic
coefficients and fixed linear coefficient1; the two remaining projective
coefficient residuals are dq+dr z. Value and derivative at z force dr=0 and
dq=0, with determinant1. Unlike the finite chart's determinant -t^6, this
argument remains nonsingular at z=0.

On the nonzero finite overlap this inverse agrees with Theory327's formulas:
`x=t/a=1/A`, `y=(1-a)/t=z-A`; substituting these into the old z3,z4
formulas gives the displayed expressions. Thus it is a genuine chart
extension, not an unrelated replacement receiver.

### Simple infinity roots are native affine source points

At z=0 the equations are

```text
q=0,                   A^2=-r.
```

For r!=0 both markings A exist over C and each has the finite source point

```text
(x,y,z3,z4)=(1/A,-A,6A^2-2bA^3,A^2c+3A^3),   p=0.
```

The fibre-variable Jacobian of `(F,A^2+F')` in `(z,A)` is
`[[r,0],[2c,2A]]` at infinity. Its determinant is `2Ar=-2A^3!=0`.
Infinity here is neither ramification nor absence of native geometry.
The source's affine coordinates remain finite; only its old t chart fails.

A rational hostile-to-chart-erasure target is
`P(T)=-4T^3+3T^2+T-5`. The two infinity markings and source points are

```text
A= 2:  ( 1/2,-2,-56, 36),
A=-2:  (-1/2, 2,104,-12).
```

Both compiler residuals are identically zero; their projective markings
distinguish the two points. The inherited q!=0 finite receiver rejects this
target for a declared receiver limitation, not because these points cannot
exist. For a squarefree cubic target, the projective marked-root scheme has
eight reduced points over C: six finite plus these two infinity points.
This is a completion census, not yet a full affine-source fibre census;
finite critical/zero-opposite-marking guards must still be enforced.

## 3. Cheapest exact obstruction: double infinity cannot use this source

At any finite source point mapping to infinity, p=0 implies x!=0,
y=-1/x. Expand the compiler on that stratum:

```text
q=0,                   r=-1/x^2 != 0.
```

Therefore a target with q=r=0 has no finite source point on its infinity
root. This is an exact universal obstruction for the fixed affine source
class, not a bounded rational search and not a theorem about every possible
compactification or altered compiler.

The cheapest target is `P(T)=T^2+T`. Its projective polynomial is
`F(z)=z^2+z^3`; its infinity root is double, with A=0. The same chart's
fibre determinant vanishes there. A proposed extension that reconstructs
every infinity root, divides by A=0, or labels this point unramified fails
immediately. Reopening requires a new source compactification/blowup or an
explicit different producer, with a comparison to the retained affine
source—not a larger search budget or a coefficient-only alias.

The inherited finite omitted point `(t,a)=(0,-1)` and finite critical
markings remain separate guards; this new chart does not repair them.

## 4. Exact checks and bounded handoff

A new independent Sage10.9 fraction-field expansion, without importing the
Theory327 geometric module, obtained zero for the generic projective-chart
compiler residual. It also checked a nonzero-overlap rational point and both
displayed rational infinity markings. A separate polynomial-in-T computation
confirmed q=0, r=-1/x^2, and the fixed linear coefficient1 on p=0.
The exact generic identity—not the number of rational pilots—is the evidence.

Environment note: plain system Python had no SymPy. The documented Sage/glibc
launcher succeeded. One first Sage run completed its generic and rational
identities, then failed only while formatting an extra coefficient extraction;
the separate polynomial-in-T rerun completed that extraction. No failed
diagnostic is hidden as mathematical evidence. Temporary Sage files were
isolated in fresh task-specific directories under the existing disk-backed
cache; no repository code or source mirror was edited.

Candidate input sort: `ProjectiveMarkedQuarticRoot` with literal target
coefficient order `(q,r,c,b)`, chosen chart `T!=0`, supplied exact z,A,
characteristic-zero coefficient field, projective-root/marking equations and
omitted/critical-sheet retention. Candidate output: actual reconstructed
affine source point plus full compiler residual, source marking and fibre
Jacobian; or the exact A=0/native-infinity obstruction. A rational companion
must reject float/bool slots, wrong marking/sign, unknown coefficients and
unsupported algebraic fields. An algebraically closed full-fibre enumerator
would require a separate exact factorization/etale-algebra implementation.

Hypothesis proposed to root: replace the single q!=0/infinity receiver debt
by the exact split between a *missing chart* (q=0,r!=0, repaired here) and a
*missing native producer* (q=r=0 infinity). Authority in this packet is a
written independently reconstructed construction/obstruction with exact
symbolic companions, advisory until receiver-local integration and review.
No atlas, grammar, runtime interface, halo verdict or promotion is changed.

Orthogonal lane ran; mirror/literature lane intentionally deferred until the
blind freeze; trajectory export and authoritative integration belong to root.
