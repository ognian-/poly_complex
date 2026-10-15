# The selected octic correspondence has an exact rational inverse

Status: receiver-local argument submitted for independent review and root
adjudication. The companion is an exact finite character computation, not a
formal proof. This strengthens the inverse construction on the inherited
rank24 sector; it does not reopen Theory295–296 cycle existence.

Let q:Ytilde→Y and p:Ytilde→X be the actual Theory404 resolution of the
Theory295 degree64 map, over B={(s,t):(s²−4)(t²−4)≠0}. All actions below
are the literal lifted diagonal automorphisms recorded there. Write e for
the target rational projector, and e_Y for its lift on the source. Let d be
the average of the two commuting order8 deck groups. Define E=e_Y d on Y
and on every stage of the resolution. The base ideals and the successive
unions of centers are invariant, so these actions lift functorially. No
choice of individual components or labels is needed to define the blowups.

For one blowup along a smooth invariant center Z of codimension c, its
degree-four decomposition is

    H4(Bl_Z Y,Q)=q*H4(Y,Q) ⊕ H2(Z,Q)(−1)
                           ⊕ H0(Z,Q)(−2)  [the latter if c≥3].

The summand maps are j_* h^(i−1) π_E*, h=c1(O_E(1)). These maps are
equivariant: pullback and complex-oriented Gysin commute with holomorphic
automorphisms, and O_E(−1)=O(E)|E is carried to itself. Thus no normal
character twists these cohomological summands. If components are permuted,
their entire permutation representations must be retained. This also follows
from Schreieder's thesis, Theorem2.4.1 and the invariant-h argument in §2.4.2,
pages42–44, https://www.math.uni-bonn.de/people/schreied/thesis.pdf.
The reference supplies the blowup mechanism; the following receiver exclusion
and the actual four-center resolution are local work.

At the Fermat fiber, write characters on (x,y,z;u,v,w;A,B,C,D) as
(s0,s1,s2;t0,t1,t2;f0,f1,f2,f3). E selects exactly

    (t0,t1,f2,f3)=(-n,-n,2n,2n), n odd,
    s2+f0=0, t2+f1=0 mod8.

The companion exhausts the actual order512 group to obtain its annihilator,
rather than presuming these equations. Plane Fermat H1 characters have three
nonzero entries summing to zero; primitive surface H2 characters have four.
The ambient surface H2 line is trivial. The finite z=0 divisor has the eight
permutation characters (a,−a,0), and similarly for w=0. The finite A=B=0
divisor on T has (0,0,c,−c). These include the trivial characters.

The first center is the product of those two eight-point divisors with T.
The deck equations force f0=f1=0, excluding primitive H2(T), and the minus
projector kills its remaining ambient line. Its 19,328 exceptional dimensions
therefore contribute zero. The second w=B=0 center has eight components
C_s×(T∩{B=0}). Its finite w=0 character has t0+t1=0, whereas E requires
−2n, which is nonzero for odd n. All14,128 dimensions are excluded. For
the second z=A=0 center, the nontrivial Kunneth term is H1(C_t)⊗H1(T_A).
Its equations give t2=2n, f1=−2n and f2=f3=2n; the three surface-curve
entries sum to2n, contrary to the character equation. The other two H2
Kunneth lines are trivial under the C action and killed by the minus
projector. This excludes all14,128 dimensions.

The first blowup restricts on either second center to a blowup in a Cartier
divisor. That is canonically the original center, equivariantly. The final
center consists of512 projective lines over the triple finite intersection.
The second blowups modify their endpoints by Cartier blowups, again identities.
Every projective-line automorphism acts trivially on H0 and H2; the action
can permute the512 lines and all permutations are included. The finite w=0
character again contradicts odd n, excluding both codimension-three summands,
of total dimension1,024. Hence E ker(q_*)=0 in H4.

This calculation holds throughout B. Each union of centers is smooth and
proper over B, as are the ambient successive blowups. The coordinate actions
exist over the entire base; applying their rational projectors to the smooth
proper local systems has locally constant rank. B is connected, so the zero
exceptional rank at its Fermat fiber persists. This is not a claim about
singular fibers or an unrestricted diagonal character decomposition away
from the Fermat point.

Set Γ*=q_*p* and Γ_*=p_*q*. For v in e H4(X,Q), equivariance and the fact
that the decks fix p give E p*v=p*v. Since the selected exceptional kernel
vanishes and q_*q*=id, we obtain p*v=q*Γ*v. The projection formula for the
proper generically finite morphism p then gives

    Γ_*Γ*v = p_*q*q_*p*v = p_*p*v =64v.

This identity is justified by the zero exceptional summand, not merely by
the generic degree of a rational map. The selected main source has dimension24:
the companion enumerates all533,334 dimensions of H4(Y), finds24 selected
characters, and identifies their target coordinate tuples with the original
Theory293 list. The same local-system argument gives rank24 throughout B.
Thus Γ* is an isomorphism onto E H4(Y,Q), with inverse Γ_*/64, and

    Γ*Γ_* =64 id on E H4(Y,Q).

The intersection forms obey (Γ*v,Γ*w)_Y=64(v,w)_X. Indeed q* preserves
the pairing, and p* scales it by64. Equivalently, (Γ_*a,Γ_*b)_X=64(a,b)_Y
for selected source classes a,b. The actions are finite-order isometries and
the rational projector E is self-adjoint, so these restricted forms are
nondegenerate. These are rational cohomological identities, with integral
and denominator conditions still to be computed in the original marking.

The tests retain useful hostile bounds. Omitting the second deck guard gives
32 surviving exceptional dimensions; omitting the minus projector gives68.
Omitting only the first deck still gives zero, so it is not claimed to be an
individually necessary guard for this particular vanishing result.

For a rational cycle Z on Y, this theorem controls Γ_* E[Z]. It does not
automatically identify the direct strict-transform cycle used in Theory418
with q*[Z] in the Chow ring. Total pullback and strict transform can differ
by exceptional classes. Their selected cohomological difference is zero
because the selected exceptional summand is zero; equality of Chow classes,
or equality without E, needs a separate argument. Nor does the result prove
that E[D×D_j] is nonzero. Computing that component and its initial A,B,C,D
coordinates, followed by the original24 period/Pham normalization, remains
the decisive next marked-cycle test. The new actual elliptic de Rham map
from the analytic lane can enter that comparison, with its retained branch
and source/target basis conventions.
