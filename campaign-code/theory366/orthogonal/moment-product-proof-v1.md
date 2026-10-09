# Global straightening of the actual closed moment correspondence

The fresh source/proposal freeze is `source-selection-v1.json` and
`constructor-proposals-v1.json`. Evans–Lekili, Lemma6.1.1, suggests the
relative homotopy calculation; the primary FOOO involution paper, Theorem1.5
and Corollary1.6, supplies separate Floer foundations. None of those sources
identifies our periodic-p receiver automatically. The following map is new
receiver-local mathematics, with the inherited signed carrier as its input.

Let X=T²(q,p)×S²_y^-×S²_z, p period M>4, sphere area4π, rotation R_q,
μ(y)=−cosθ_y, and ω_X=−dp∧dq−ω_y+ω_z. The compact spin Lagrangian is
L0={(q,μ(y),y,R_qy)}. Define the global smooth map

    F(q,p,y,z)=(q,p−μ(z),y,R_{−q}z).
    F^{-1}(q,p',y,z')=(q,p'+μ(z'),y,R_qz').

Both maps respect the q and p periods. Rotation preserves μ and
(q,z)↦R_{−q}z pulls ω back to ω_z−dμ(z)∧dq. Consequently

    F*ω_X=−d(p−μ(z))∧dq−ω_y+ω_z−dμ(z)∧dq=ω_X.

Thus F is an ACTUAL global symplectomorphism, not merely a tangent identity.
It sends L0 to the product C0×ΔS², where C0={p'=0} in T². The second fixed
component L1={p=μ(y)+M/2,z=R_qy} maps to C1×ΔS², C1={p'=M/2}.
The inherited involution conjugates to (q,p',y,z')↦(q,−p',z',y).
Its two fixed components are retained. Translation by M/2 is symplectic;
no Hamiltonian isotopy between C0 and C1 is claimed (it has nonzero flux).

The sphere map on π2 is Z→Z², a↦(a,a), and π1(Lj)=Z injects into
π1(X)=Z² by a↦(a,0). The exact relative homotopy sequence therefore gives

    π2(X,Lj)=Z²/diag Z≅Z,       [a,b]↦b−a.

This calculation keeps sphere orientations fixed: the first sphere has
reversed symplectic/compatible-complex orientation. On an absolute sphere
(a,b), area=4π(b−a), c1=2(b−a). The relative Maslov map on the image of
an absolute sphere is twice c1, and the sphere map is surjective. Hence

    area([a,b])=4π(b−a),       Maslov([a,b])=4(b−a).

Both descend through the diagonal quotient. The minimal positive Maslov
number is4, and area=π·Maslov. A nonconstant compatible-J holomorphic disc
has positive area, so it cannot have Maslov0 or2. These are geometric
facts; existence or counts of particular Maslov4 discs are not inferred.
Changing sphere areas independently would destroy this quotient area map
and monotonicity; the equality of the two actual sphere forms is essential.

Take the product spin structure on S1×S², background class0, trivial rank-one
local system, and Z/4 Maslov grading. The spin choices on the circle remain
explicit choices. In the standard monotone relatively-spin Floer construction
over a characteristic-zero Novikov field, curvature is the Maslov2 disc
potential. There are no such classes, so both potentials are0 and b=0
passes the monotone common-potential guard. This is an application of the
declared Floer foundation, not a native response implementation or a Lean
proof of virtual counts. The full FOOO statement initially concerns the
entire fixed set; our direct relative-class/monotone argument works on each
component and avoids silently changing its connectedness hypothesis.

The factorization gives a precise successor response target. The diagonal
sphere factor has the primary-source diagonal quantum-cohomology target;
the aspherical essential circle has no relative disc classes. A verified
Floer product/Künneth construction would give H*(S1)⊗QH*(S²), rank4,
with the sphere generator's square weighted by area4π. That product,
continuation/quilt maps, virtual-regularity choices and its typed original
poly/object response adapter are STILL pending. They are not promoted by
rank agreement or by the symplectic factorization alone. In particular no
standing categorical-Kähler benchmark is discharged.

The exact control script checks the differential-form matrix, inverse,
conjugated involution, diagonal quotient and area/Maslov descent. Global
periodicity, sphere orientations and the written homotopy argument supply
the geometric authority. Automatic promotions=0.
