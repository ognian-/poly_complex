# Independent Theory294 native algebra and Work2 review

Role: skeptical mathematical reviewer, separate from the main author of
`theory294-solid.md` and `theory294-work2.md`. Automatic promotions remain0.
Reviewed the actual inherited Theory286 scalar construction, Theory291
alternating receivers and Theory293 explicit admissible F, because they are
necessary inputs to the new claims. No unrelated historical replay occurred.
File hashes of the initially reviewed versions are retained in the JSON.

## Solid: claims pass, with an additional native factorization

The scalar argument is sound. Theta is in L\F, hence outside T=L's
intersection partner, and its degree-two polynomial remains irreducible over
T. The inherited s lies in T(theta), so uniquely s=a+b theta with a,b in T.
The nontrivial T-conjugation gives g=a+b(1-theta), hence
b=(h-2s)/(1-2theta). If b were algebraic over L, then g=s+b(1-2theta)
would be algebraic over L, contradicting the native infinite-series proof.
In particular b is nonzero and outside L.

The selected beta fixes T and moves s, so it must induce this nontrivial
quadratic conjugation. Alpha fixes L and therefore theta and s. These facts
give exactly the same rho1 coefficient formulas used in the proof. Since
rho1 kills the whole I², not just powers of a chosen commutator, the argument
really proves left-L linear independence of [c],[d] in I/I². It does not
mistake numerical matrix symbols for the native fields or make L central.

The two series noncontainments also pass. Augmentation first kills the
constant coefficient. Rho1 then kills every term of degree at least two;
c in E[[d;tau]] would force its first coefficient b into E⊂L, and d in
the separated left-L c-series module would force1/b into L. Both contradict
the field argument. Jacobi gives [c,theta]=[d,s] with the displayed sign,
and its leading receiver coefficient is nonzero.

The review additionally reconstructs a stronger NATIVE relation that is not
visible in the initial reviewed draft:

    s=Psi(a)+Psi(b)theta,
    c=[Psi(h),s]=Psi(b)[Psi(h),theta]=Psi(b)d.               (1)

Indeed Psi is additive, Psi(s)=s, and its actual right L-linearity gives
Psi(b theta)=Psi(b)theta. The elements h,a,b lie in T, so Psi(h) commutes
with both Psi(a) and Psi(b) by the native field embedding, BEFORE any matrix
receiver is invoked. Since b≠0, Psi(b) is a unit and
d=Psi(b)^(-1)c. Hence A c=A d as principal left ideals; the generated
two-sided ideals also coincide. This does not contradict left-L conormal
independence: the multiplier Psi(b) is not an L coefficient and is not
asserted central. Neither of the two series inclusions follows. The main
author was notified and retains integration ownership.

This distinction is an important scope guard: “different native conormal
directions” means independent over the specified coefficient field L, not
nonassociation over all of A. A complete joint presentation, all-A
separatedness, full common kernel and continuous solid comparison remain
unproved even after(1).

## Work2: genuine external products and correct integral signs

The new curve C is the irreducible graph of the actual morphism
t↦(t+1)²/(t-1)². Its numerator and denominator are coprime; their difference
is4t. Thus the t=0 and t=infinity first faces have second coordinate1 and
are excluded. The second-zero face is t=-1 with multiplicity exactly two;
the second-infinity face is t=1, excluded from the first cube factor. No
corner lies on the graph. This proves admissibility and dC=-2[-1] with the
inherited cubical orientation. The point[-1] is not the excluded point1 or
a degenerate codimension-one cycle.

The product is external over Spec C, not an unproved intersection operation
on X. For every product face, face intersections factor into the two actual
face intersections, with additive codimension. Parent exceptional and
vertical components therefore remain part of the raw product geometry.
Degenerate factors stay degenerate after coordinate concatenation, so the
construction descends to the normalized quotient without deleting raw
components prematurely.

The parity bookkeeping is exact:

    d(F×eta)=2Z×eta,
    d(Z×C)=-Z×(-2eta)=2Z×eta,
    d(-F×C)=-2Z×C+2F×eta=2W.

Consequently W=F×eta-Z×C is closed and its homology class is annihilated
by2. The document correctly does not prove W nonzero or exact order two;
the native primitive Z is not filled. Its restricted claim is approved.
The free-chain code is a sign companion, not a geometric admissibility
checker, and the written proof correctly carries that authority.

## Independent checks and formal boundary

An independently written Koszul differential checked d²=0 on all340 words
of lengths1..4 in the four generators F,Z,C,eta and recomputed W and2W.
SymPy independently checked the double zero of the rational graph and the
Jacobi identity for an arbitrary3×3 matrix X with the specified commuting
diagonal S,Theta, without calling the author's section/audit functions.
The five author tests for solid and Work2 then passed with the pinned audit
Python via the explicit glibc loader (SymPy1.14.0).

The system Python lacked SymPy, and direct execution of the audit Python
could not resolve its dynamic interpreter; neither was a mathematical
failure. The corrected loader invocation succeeded. No dependency was
installed or changed.

`EnvLean/Theory294Core.lean` now kernel-checks four reusable algebraic
lemmas: commutator factorization(1)'s ring identity, commuting-coefficient
Jacobi, field-extension coefficient separation, and the signed-Leibniz
secondary filler identity. The last theorem explicitly assumes the three
relevant even/odd product differential laws. Native embeddings,
transcendence, geometric admissibility, topology and cycle nontriviality
remain outside Lean. The compile receipt and exact authority boundaries
are in `theory294-formal.md/.json`. No `sorry`, invented axiom or truth-only
placeholder is used.
