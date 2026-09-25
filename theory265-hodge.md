# Theory265 — a semistable plane product and a detected regulator singularity

Scope: the named Theory248 plane/quotient family, over C near either t=±2
on t²+4R⁸=4; rational Chow and cohomology coefficients. The central base
point is removed when writing a unit R. This advances the local surface
receiver, not the octic fourfold or the classical Hodge conjecture.

## 1. Two models with different jobs

Let C and C' be the original regular semistable plane-curve models of
Theory249 (parameters t and −t). Each has six genus-three components and
eight nodes, dual graph K_{2,4}. Theory264 instead blew up their nodes to
make the maps to the resolved quotient finite flat. Those blowups add
multiplicity-two exceptional curves. They must not be called reduced
semistable models over the same parameter R.

Return to C×_B C'. Its only total-space singularities are the 8·8=64
node pairs. Étale locally, after naming the branches, the equations are

    xy=R=uv.

The conifold xy=uv is resolved by blowing up the component ideal (x,u).
Its two strict-transform charts are

    x=u a, v=a y:  (u,a,y), R=u a y;
    u=x b, y=b v:  (x,b,v), R=x b v.

On the overlap ab=1, x=u a and v=a y. Both total charts are smooth and
their central fibres are the three reduced coordinate planes. The exceptional
fibre over the node pair is a P¹, not an extra surface component. The other
diagonal is obtained by a different component blowup; no preferred diagonal
is intrinsic.

This local construction globalizes projectively without an unproved gluing
choice. Totally order the 36 smooth central component products. Blow up their
successive strict transforms in this order. A component is Cartier away
from unresolved node pairs, so the blowup is an isomorphism there. At an
unresolved pair, the first of its four incident components gives exactly one
of the displayed small resolutions. Once resolved, the total space is regular
and all remaining strict-transform components are Cartier. Later blowups
there are identities. This gives a projective regular model S→C×_B C',
unchanged on the punctured base, with a reduced simple-normal-crossing central
surface S₀. Shrink the base around the chosen collision as usual.

The dual complex is a triangulation of K_{2,4}×K_{2,4}. It has

    (vertices, edges, triangles)=(36,160,128),
    (b₀,b₁,b₂)=(1,6,9).

Indeed the square product has 36 vertices, 96 edges and 64 squares; each
small resolution adds one diagonal and replaces its square by two triangles.
Künneth for the two connected graphs gives the Betti numbers. Exact oriented
boundary matrices provide an independent check. This incidence complex is
not the cohomology of S₀ or of its generic surface fibre.

No equivariant resolution under every inherited involution is asserted.
The higher cycle is defined on the common generic family and its individual
terms are closed on S; it does not require a chosen resolution to carry τ.

## 2. Proper transport preserves the boundary without an invalid flat map

Let P=D×_B D' be Theory262's quotient product on the smaller r-base, r=R².
The original semistable plane factors already map to the unresolved
base-changed quotient: at a plane node the equations from Theory264 are

    z=w²/d, s=d a², r=R²=w²a²,
    W=[tV+w⁴(2a⁸−1)]/d²,

where d is a unit. The affine and finite-tail charts in Theory264 complete
this morphism. Thus S has a proper map F to the old quotient product P,
though we do not claim it is flat on the central fibres.

On the punctured R-base use the same class as Theory264,

    Ξ_C=(φ×φ')* ( E[Γ_j]·{R} ),  E=(1−τ₁*)/2,

with degree-eight maps on both curve factors. Define β_S=∂Ξ_C using
homological higher-Chow localization for S. Proper functoriality, or direct
closure of each unit graph and pushforward of its divisor, gives

    F₀* β_S = 64 β,

where β is the nonzero boundary of Theory262 on the r-model. The factor is
64, not128: each curve-product pull/push gives64, while the norm of R for
R²=r is −r, whose valuation on the r-base is one. This also follows by
the common proper refinement with Theory264's finite-flat model and
Theory263's equality f₀* β̃=β. Hence β_S≠0 in CH₁(S₀)_Q.

An R^k unit multiplies both sides by k. Constants have zero boundary.
This argument changes the geometric receiver while retaining the actual
generic cycle and proper comparison. It does not postulate flat pullback
between reduced singular fibres.

## 3. The missing monodromy detector can be constructed

The higher-cycle regulator is decomposable, but its singularity need not
vanish. Write V=H¹(D_R,Q), and use the involution τ:(X,Y)↦(−X,Y).
For a smooth genus-three fibre, dX/Y, X dX/Y, X² dX/Y show that

    dim V⁻=4,  dim V⁺=2.

At the semistable quotient degeneration, τ fixes both components and both
nodes. It acts by (z,s)↦(−z,−s) near a node, preserving the orientation of
the annular vanishing cycle. Picard–Lefschetz therefore puts Im N inside
V⁺. Since τ commutes with N, this proves N|V⁻=0. The same argument applies
after R-base change (which multiplies N by2) and after inserting rational
bridges. No assertion that N vanishes on the entire H¹ is made.

The reciprocal isomorphism j intertwines τ and τ'. The primitive H¹⊗H¹
part γ_D of cl(EΓ_j) lies in V⁻⊗V'⁻ and is nonzero: under the graph/action
identification it is the isomorphism induced by j on the four-dimensional
odd part. Horizontal and vertical graph classes are killed by E.

Let P_{--}=((1−τ)/2)⊗((1−τ')/2) on H²(D_R×D'_R,Q). Then

    P_{--} γ_D=γ_D≠0,       P_{--} N=0.

The second equality holds on the whole H², by Künneth, functoriality and
N|V⁻=N|V'⁻=0. Consequently γ_D is not in Im N. This supplies the exact
coinvariant detector that a Chow-nonvanishing argument alone did not supply.

On the plane product let γ_C=(φ×φ')*γ_D. Finite maps of smooth projective
curves supply trace maps, natural for local monodromy, and

    Π_* Π^* γ_D =64 γ_D,  Π=φ×φ',

where Π_* is proper pushforward and Π^* is pullback. Thus γ_C cannot lie in
Im N_C: pushing such an equality would contradict the preceding detector.
The actual detector can be written P_{--}Π_* and sends γ_C to64γ_D.

## 4. A genuine, but deliberately decomposable, regulator conclusion

Use the positive loop around R=0 and the Kummer normalization in which
{R} has branch increment1. The product regulator of Ξ_C has local lift
log(R)/(2πi) times the algebraic flat class γ_C, with the standard Tate
twists restored as

    sing₀(ν_{Ξ_C})=[γ_C]
      in Hdg(Coker(N_C:H²_lim(S_R,Q(2))→H²_lim(S_R,Q(1)))).

Here the equality uses the indicated Kummer/Tate identification; it is not
a claim that the unnormalized Deligne-current formula has no 2πi factors.
The same nonvanishing can be read topologically in Coker(T−1), since for a
unipotent operator Im(T−1)=Im N over Q. The projector-trace detector above
annihilates that image and is nonzero on the branch increment. Therefore
the singularity is nonzero for k≠0 and scales by k for the unit R^k.

The admissible-normal-function and cycle-class compatibility is source-scoped:
Sasaki, *Limits and Singularities of Normal Functions*, arXiv:1809.05633,
Proposition `cd for sing` and Corollary `Cor for sing`. Its hypotheses hold
for the constructed projective semistable surface model with p=2,n=1,d=2
(the guard p≥d is satisfied). The global higher cycle is fibrewise primitive:
for n=1 its generalized Hodge-class target on a smooth projective fibre
vanishes by weight. The source's primitivity/admissibility result therefore
supplies an admissible normal function, not merely a multivalued expression.
Its support-cohomology diagram identifies the
same singularity with the appropriate cycle-class image of β_S. The local
Kummer calculation and the explicit odd projector detect that image; we are
not inferring it solely from β_S≠0. Foundational regulator/LMHS theorems are
not reproved here. The vanishing-residue limit formula in that paper is
inapplicable to this nonzero boundary.

This does not show an indecomposable regulator, an irrational period, an
algebraic cycle on the singular octic, or a proof of a global Hodge benchmark.
The useful new chain is: actual semistable surface → actual higher cycle →
monodromy-compatible detector → nonzero local regulator singularity.

## 5. Controls, portability and remaining receiver

For a nilpotent N, being nonzero and N-invariant is NOT enough: a vanishing
cycle can belong to Ker N∩Im N. The executable linear pilot includes this
hostile. The odd-projector equation P N=0 is the additional input that
separates our class. The proof is portable to any supplied correspondence
with a monodromy-annihilating detector and nonzero detected branch increment.

The next geometric receiver is the resolved octic join and its compatible
nearby/trace map. No injectivity of that pushforward is established here.
The 36/160/128 incidence coordinate belongs only to the chosen semistable
surface dual complex, and carries the resolution-order choice explicitly.
