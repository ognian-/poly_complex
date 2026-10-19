# Actual same-W global off-diagonal summands

Baseline 5ba358b90. This is an advisory independent reconstruction. Let X=S×Eplus×Eomega be the original smooth projective fourfold, with S the original K3, and let f:N→X be the actual finite normalization map. Theory414 proved N smooth and f finite on the same W, including its twelve exceptional curves. Put F=f_*O_N. Work over the retained characteristic-zero coefficient field, extending to an algebraic closure only when labeling individual geometric points.

## Finite duality supplies a global model

The dualizing complexes of X and N are O_X[4] and omega_N[2]. Proper duality therefore gives f!O_X=omega_N[-2], and hence

RsheafHom_X(F,O_X)=Rf_*omega_N[-2].

Since X is regular, the coherent F is perfect. Consequently its internal derived endomorphism complex is its derived dual tensored with F. Derived projection/base change for the finite maps gives, writing Z=N×^L_XN, p1:Z→N and h=f p1,

RsheafHom_X(F,F)=Rh_*(Lp1*omega_N)[-2].

This statement does not replace F by a bundle and does not identify the algebra structure with pointwise multiplication. It is an equality of underlying derived O_X complexes, sufficient for additive summands and trace maps. Its derivation is the ordinary affine identity (f_*omega_N)⊗^L_OX(f_*ON), glued by the projection formula; no underived base-change assertion on the diagonal is used.

## The sixteen actual components are clopen

The eight transverse double points are the previously classified Eomega-origin points t^4−8t²+4=0 with the paired branches w=zeta3 ct and w=zeta3² ct. Their two normalization points are distinct. Each ordered pair (n1,n2), n1≠n2, belongs to the classical fiber product. The two smooth surface branches meet transversely in smooth X: the actual combined tangent determinant (k2−k1)(T2'−T1') is a unit on the entire reduced eight-point algebra, as checked anew in the supplied program.

Transversality implies that the intersection of these two local branches has a reduced isolated point and all positive Tor vanish there. Thus the ordered pair is an isolated reduced point of the classical fiber product and a classical point of its derived enhancement. It cannot meet the diagonal, because its coordinates are distinct; the known conductor pairs and ramification/diagonal components are outside a neighborhood of this transverse pair. In a noetherian scheme a reduced isolated point component which is not on another component is both open and closed. This is a topology statement, not an assertion that all conductor fibers are reduced. The idempotent decomposition of the structure sheaf lifts uniquely to the derived enhancement. The resulting sixteen point factors split Z globally, even though the remaining factor can have nontrivial higher Tor and nonsplit conductor structure.

On one point factor, Lp1*omega_N is the one-dimensional fiber of omega_N at n1. Therefore the displayed global internal Hom has a direct factor L_(n1,n2)⊗k_p[-2]. After derived global sections these are sixteen independent Ext² lines and no other Ext degrees. Their direct-factor inclusions give actual global classes; no local-to-global differential can kill them. Over the coefficient field the corresponding finite etale block has rank16. Choosing scalar generators requires trivializing the canonical fibers and choosing roots; the decomposition does not assert a canonical sixteen-element k-basis.

This proves survival for exactly these sixteen ordered local cross generators. It does not compute the diagonal or conductor Ext groups, all local-to-global differentials, or the missing explicit conductor/Cech cover.

## The exact codimension-two semiregularity component

For a smooth fourfold and locally free V, local duality or the four-variable Koszul resolution gives Ext_X^j(k_p,V)=0 for j<4. The global statement follows because the supported sheaf Ext is concentrated in degree4. The program checks all81 multidegrees in {-1,0,1}^4 of the Koszul cochain complex; tensor products of the one-variable resolution prove the unrestricted assertion. The dimension-three hostile case has Ext³≠0 and is explicitly rejected.

The first Atiyah/trace morphism is an O_X-linear derived morphism

RsheafHom_X(F,F) → Omega_X¹[1].

Its restriction to a point-line factor belongs to Hom_DX(k_p[-2],Omega¹[1])=Ext³_X(k_p,Omega¹)=0. Thus the actual global first Atiyah trace is zero on all sixteen lines, without fitting a finite residue numerator or choosing an arbitrary functional. This is a vanishing of the actual derived morphism restricted to a global direct summand.

Pridham1208.3111v4, semireg2.tex lines1052–1059, Proposition AJtgtprop2 and Remark cfBF, identifies xi_p^i with the (p−1)-st Atiyah/Lefschetz trace followed by the canonical truncated-deRham map. With p=2 and i=1 the precise composite is

Ext²(F,F) → H³(X,Omega¹_X) → hyperH⁴(X,O_X→Omega¹_X).

It is therefore zero on these sixteen lines. No explicit construction of the second arrow is needed to evaluate this composite at zero. This is the exact codimension-two component, not all components of the Abel–Jacobi character. For q=2 the analogous restricted trace can lie in Ext⁴_X(k_p,Omega²), which is nonzero; it remains uncomputed.

## Source guards and remaining research

Theorem A of2610.08776 has a genuinely satisfied ambient CY/Fujiki guard here: X is projective with trivial canonical bundle. Its bundle guard fails for the actual F, which has rankzero on X and nonzero surface support. A locally free sheaf of rankzero on connected X is zero, so F is not a holomorphic vector bundle. Replacing it by a perfect resolution does not verify the theorem's H²(End⁰E)=0 condition. On N, K_N²=36 also prevents torsion canonical. The source unobstructedness theorem consequently supplies no deformation conclusion for either substitution. Its Atiyah perspective helped select the correct actual object, but the global splitting proof above is independently reconstructed, not a theorem claimed in that source.

Source2610.20649, weighted-realization.tex lines31–47 and113–140, supplies a higher-obstruction hostile control: all proper subcollections may integrate and primary cups vanish while the specified full jet does not lift. Our conclusion concerns actual Ext² lines and a specified trace, never integration of sixteen tangent directions. No Ext¹ family, higher lift, unobstructedness, global retained choice, original Hodge/period marking or physical endpoint has been constructed. Those broader commitments remain pending. Explicit remaining conductor transitions are useful for the complete Ext algebra and actual deformation products even though they are no longer prerequisites for the additive survival and first-trace result proved here.
