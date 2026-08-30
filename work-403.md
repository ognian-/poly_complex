# Work 403 — Local Milnor and Thimble Transport

Status: complete. Date: 2026-08-30.

The analytic right-equivalence now reaches topology literally.  Choose a
small base Milnor tube `T_0` inside the image of Work 398's guarded chart and
define

```text
T_t = Psi_t^(-1)(T_0).
```

Since `f_0 o Psi_t=f_t` and the Jacobian never vanishes there, `Psi_t`
restricts to an orientation-preserving analytic biholomorphism from every
pulled-back current fiber to the corresponding base fiber.  This replaces the
previously external `mu`-constant transport leg for this family.  The boundary
is the pulled-back Milnor-tube boundary; it is not silently identified with
the same round Euclidean sphere.

The diagonal basepoint now has all twelve oriented `C3 x C4` product rays and
the 72 symbolic periods of the six Jacobian modes.  They have the form

```text
Gamma((i+1)/3) Gamma((j+1)/4)
u^((i+1)/3+(j+1)/4) / 12
```

times the appropriate cyclic character.  Thirty-six exact character
orthogonality equations give rank six without numerical integration.

Each ray has a literal transported **local sector germ** under
`Phi_t=Psi_t^(-1)`, and every finite chain in the pulled-back tube obeys exact
change of variables with Jacobian `U*S^(-3/4)`.  Work 400 identifies the
resulting cohomological action with the existing Gauss–Manin gauge, so no new
transport matrix is invented.

The discovery also sharpens the live boundary.  A local coordinate germ need
not continue along an unbounded rapid-decay ray: the global divisors `U=0`
and `S=0` may intervene.  Consequently zero complete noncompact thimbles are
claimed transported.  The basepoint join-to-Milnor comparison remains the
classical Sebastiani–Thom arrow, and the Laplace comparison remains external.

```text
report  Coh_poly/work403-e6-moser-thimble-transport/v1
digest  c787cf62fb0f6984e67937c296ece0266c5beaabc1f7a52128168cfdc44e31b6
source  f8836062b53a92dcc77c75e28e00cabf9df0867ae31287dc1eefd038167e6548
```

> **Freeze evidence, not ontology.**
