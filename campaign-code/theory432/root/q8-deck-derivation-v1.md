# Literal quaternion lifts and the full genus49 cover

Use the connected normalized function fields and the retained radical phase
from Theory421 and Theory431. Put ζ=exp(2πi/3), r²=s³+1, p³=s³+2,
t_j²=s⁴(ζ^j p²−s²)/r², t0t1t2=−2s⁶/r², y=t0+t1+t2 and h²=r/y.
Here h is h_old; h_old=i h_current is still the required adapter.

The relation t0²+ζt1²+ζ²t2²=0 implies

    S_j=ζt_(j+1)−ζ²t_(j+2),
    S_j²=y(t_j−t_(j+1)−t_(j+2)).

Therefore the sign change fixing t_j and negating the other two lifts by
h↦y h/S_j. It preserves h² and every radical equation, including the retained
product. The factors are nonzero rational functions; their poles in these
coordinates do not remove points from the smooth compact normalization.
Each lift squares to the central h↦−h involution. With pullback composition,
g_j g_(j+1)=−g_(j+2) and the reverse product has the opposite sign.
The script reduces these identities exactly over Q(ζ12), with the three
quadratic terms and the full rational denominators retained. This realizes
the actual deck Q8, beyond the earlier abstract torsion Galois identification.

There are three further literal maps:

* η sends s↦ζs and t_j↦t_(j+1), fixing p,r,h.
* κ sends p↦ζp and t_j↦t_(j+2), fixing s,r,h.
* φ sends r↦−r and h↦ih, fixing s,p,t_j.

Both order3 maps preserve the radical squares and product. Their product
ηκ is central of order3. The order4 map φ is central and its square is
the central quaternion involution. Conjugation by η cycles the quaternion
generators. Thus the maps have normal forms
q η^e (ηκ)^c φ^f, with q∈Q8, e,c∈{0,1,2}, f∈{0,1}.
They are distinct: their action on p, s and r determines c, e and f,
and the remaining faithful radical/h action determines q. All144 fix u=s³.
The inherited tower has degree48 over C(s), hence degree144 over C(u).
Consequently these are its full complex function-field Galois group. It is
C3 times the central product of SL2(F3) with C4 along their involutions.
This is not an arithmetic Galois assertion over Q or an identification of
an old observer permutation group.

The Q8 quotient B has equations s³=u, p³=u+2, r²=u+1. The extension
C49/B is unramified by the actual genus calculation in Theory431. Over u,
the independent Kummer characters for s,p,r give degree18. Their only
branch points are 0,−2,−1,∞, with indices3,3,2,6 respectively: at infinity
the two cubic valuations generate the same local cubic ramification and
the quadratic one doubles it. The unramified top cover preserves these
indices. Riemann–Hurwitz independently gives
144(−2+2/3+2/3+1/2+5/6)=96=2·49−2.
Since φ² is the fixed-point-free top involution, φ acts freely and its
quotient has genus13. This differs from the genus13 κ quotient with12
fixed points; their equal genera do not identify their maps or markings.

The atlas search also returned the two-stage central-lift guard in
2609.34042, lines634–641. Its mapping-class input is different. Here the
analogous faithful central witness is the actual function h, not a claimed
integral homology matrix. That source is a comparison, not the proof of
these new rational functions. All98 original integral cycle actions,
polarization and the original Work2 quaternion comparison remain pending.

automatic_promotions=0; exact identities plus written argument await review.
