# Full weight-five invariant jet transition on a ruled surface

Let E=C/(Z+tau Z), Im(tau)>0, and let L be the degree-one theta line bundle, with factors g_1(x)=1 and g_tau(x)=exp(-pi*i*tau-2*pi*i*x). Form the actual smooth projective ruled surface S=P(O_E directsum L). On the finite fibre chart the transitions are X=x+omega, Y=g_omega(x)y; the other fibre chart is Y=1/y. The factors satisfy the lattice cocycle (the extra exp(-2pi*i) is one). The following calculation therefore applies to an actual projective surface, not merely an abstract polynomial jet model.

Write first, second, and third derivatives as (v,w),(a,b),(c,d), using ordinary derivatives. Put W=vb-wa, A=v(vd-wc)-3aW, B=w(vd-wc)-3bW. A basis of E_{3,5} is

    v^(5-r) w^r (0<=r<=5),
    W v^(2-r) w^r (0<=r<=2), A, B.

The two infinitesimal unipotent reparametrizations are D_s=v∂a+w∂b+3a∂c+3b∂d and D_r=v∂c+w∂d. Each displayed polynomial is killed by both. In characteristic zero these locally nilpotent generators integrate to the unipotent reparametrization group, so their common kernel is the invariant space. The exact calculation in all30 weighted degree-five monomials gives kernel dimension11; the displayed independent11 vectors therefore form the full invariant module at this weight. This is an actual completeness calculation at weight five only, not at all weights or in positive characteristic.

Apply the total derivative to X=x,Y=g(x)y three times, substitute in all11 basis elements, and solve uniquely in this basis. `ruled-third-jet-weight-five-v1.json` retains both complete11x11 matrices, including every lower term, not just their highest symbol. The first nine basis vectors span E_{2,5}. The resulting top quotient has transition

    [[g,0],[g*g' * y,g²]]=det(J)*J,
    J=[[1,0],[g'*y,g]],

and at fibre infinity its transition is diag(-y^-2,y^-4). Both the generic g transition followed by its inverse and the fibre inversion applied twice are checked exactly on the full11x11 matrix. Ordinary functoriality of third jets gives the remaining overlap cocycle; the theta factors give the base lattice cocycle.

Consequently Q=E_{3,5}/E_{2,5} is Omega_S tensor K_S. This agrees with the pinned primary source's highest-third-derivative quotient Schur_(2,1)(Omega_S), but here the full lower/top transition is constructed on the actual ruled surface. On any ruling fibre F=P1, the cotangent exact sequence is 0->O_F->Omega_S|F->O_F(-2)->0. It splits because its extension class lies in H1(P1,O(2))=0. Since K_S|F=O(-2),

    Q|F=O(-2) directsum O(-4).

In particular Q, and hence E_{3,5}, is not ample: an ample bundle restricts to an ample bundle and has ample quotients, whereas these quotient lines have negative degree. No assertion that the full jet bundle itself splits globally is made.

Primary anchor: the pinned `2609.33710/source/order-three-obstruction.tex`, lines195–240 and300–332. This computation realizes the exact local geometric portion of the literal ruled-surface facet. The facet also asks for native376/EML adapters; none is inferred from this bundle calculation, so that existing facet remains pending with this completed local input. No new duplicate residual is necessary. Authority is independent polynomial and bundle proof plus exact symbolic checks; it is not a native theorem or a full all-weight result.
