# The actual quotient is Kummer

Work over C. Put b=1+a² and d=u²−4a², with a≠0,±1. The inherited
Theory437 involution on Q_a has invariant equation

    v²=d(X³−(u−b)²).

The birational substitution x=dX, y=dv gives its actual minimal quotient

    Y_a: y²=x³−d³(u−b)².                         (1)

This is an identification of the function field of the resolved quotient,
not a newly selected surface with a matching determinant. The inherited map
f:Q_a⇢Y_a has degree2. The source S_a⇢Q_a has degree4.

## Fibres and torsion on this same model

At u=2a,−2a,b, the orders of the Weierstrass coefficient a6 are 3,3,2.
They are distinct since a≠0,±1. At infinity, t=1/u and
(x_inf,y_inf)=(t⁴x,t⁶y) give

    a6_inf=−t⁴(1−4a²t²)³(1−bt)².

All four valuations are below6, so these are minimal local equations.
Schütt–Shioda [SS, §4.5, Table1] gives I0*, I0*, IV, IV*. Their Euler numbers
sum to24. Their root lattices are D4,D4,A2,E6 and have total rank16 and
determinant4·4·3·3=144. The zero section and fibre supply U.

The Mordell–Weil torsion is zero for every permitted a. Here is a height
argument that does not assume rank0. If there were any nonzero finite torsion,
there would be a section P of prime order p. Its component image is a group
homomorphism [SS, Lemma7.4]. The component groups at I0*,IV,IV* are
(Z/2)²,Z/3,Z/3 [SS, Lemma7.3]. Thus for p=2, only the two I0* contributions
can be nonzero, each at most1. For p=3, only IV and IV* contribute, at most
2/3 and4/3. For any other prime all contributions are zero. In all cases
their sum is at most2. But [SS, §11.8, Table4] gives

    0=h(P)=4+2(P.O)−sum contr_v(P),

and distinct irreducible sections have P.O≥0. This contradiction excludes
torsion. The exact checker retains the prime/component restrictions; allowing
all four maximal contributions for the same prime would erase this argument.

## Integral quotient comparison on the nonisogenous locus

Assume E_{+,a} is not isogenous to E_omega. This is the inherited geometric
guard, not an exclusion of all CM fields. Theory437 proves
T(Q_a)=U⊕U(3), rho(Q_a)=18. A symplectic quotient preserves transcendental
rank, so rho(Y_a)=18. Shioda–Tate then gives MW rank0. Since torsion also
vanishes, NS(Y_a) is exactly its trivial lattice, with absolute determinant144.
Unimodularity of integral K3 cohomology gives det T(Y_a)=144.

Resolve f by the blow-up of its eight fixed points. The ordinary integral
proper pushforward of the lifted classes gives

    f_*: T(Q_a)(2) -> T(Y_a).

It lands in the transcendental lattice by adjointness against divisor classes.
The exceptional curves have zero pairing with transcendental classes. The
graph norm is f^*f_*=1+iota^*=2 on T(Q_a): a finite symplectic automorphism
acts trivially on T. Therefore the map is injective and its pairing is twice
the original pairing. These are actual integral maps on the resolved graph,
as in [M, §3], not a formal rescaling of rational vector spaces.

The source determinant is 2⁴·9=144. The index formula now proves index1:

    f_*: T(Q_a)(2) ≅ T(Y_a)=U(2)⊕U(6).          (2)

The determinant comparison is valid only after constructing this integral
inclusion. [M, Corollary4.4(ii), p.115] identifies a rank18 algebraic K3 as
Kummer precisely when its transcendental lattice is U(2)⊕T'(2) for an even
rank2 lattice T'. Here T'=U(3), which is even. Equivalently the primitive
embedding of U⊕U(3) into U³ from Theory437, scaled by2, supplies a primitive
embedding of T(Y_a) into U(2)³. Its maximal minors still have gcd1.

Consequently this actual involution is a Shioda–Inose involution on Q_a:
its actual quotient is Kummer and its integral pushforward is (2). The
composite S_a⇢Y_a has degree8. This improves the earlier abstract existence
of some Kummer quotient to equations for this specific quotient and map.

## Abelian consequences and explicit missing operands

Over C there is an abelian surface A_a with Km(A_a)=Y_a and
T(A_a)=T(Q_a). Its NS lattice is U(3), by the same binary-lattice argument
in Theory437. Its two primitive nef isotropic rays give elliptic subgroups
E,F with E.F=3. The addition map E×F→A_a has kernel of order3 and degree3.
It has graph kernel {(p,−p):p∈E∩F}, not a kernel of order9.

Every NS class of A_a has square divisible by6. Thus this A_a admits no
principal polarization: such a polarization would have square2. In
particular identifying Y_a with a Kummer of a generic genus2 Jacobian by
guessing an auxiliary sextic is impossible on this locus. This supplies a
useful geometric guard for equation searches. It does not exclude isogenies
to principally polarized surfaces.

The equation and maps above are defined over the field of a in characteristic0.
This alone does not descend the Kummer presentation, its abelian surface,
the elliptic donor equations, the chosen cyclic3 gluing, or their H1 marking.
Those are separate pending construction problems. No explicit abelian
equations or donor identification is claimed here. Object-level novelty
requires further comparison; the lattice criteria and general SI construction
are established literature.

## The same actual Shioda–Inose quotient at rank jumps

The rank4 Gram formula is restricted to the nonisogenous locus. The actual
Kummer and Shioda–Inose identifications extend to every a≠0,±1 as follows.

Fix a small simply connected analytic disk in this parameter domain. The
four Weierstrass fibre types are constant. Their ADE singularities are
analytically trivial after local roots of the nonzero coefficient units;
after a finite local base change if necessary, take simultaneous minimal
resolutions. The birational involution extends uniquely to the minimal K3
models. Its fixed points are eight disjoint local sections: r=±a, the zero
section and the three y=0 points on each of these smooth fibres. Their cubic
constants a⁶(a∓1)⁴ are nonzero throughout the disk. Blow up these eight
sections and take the quotient. This relative graph defines integral
pushforward/pullback maps of the smooth proper cohomology local systems.

Let N_Q be the rank18 divisor lattice generated by the trivial fibre lattice
and its global order3 section, and N_Y the rank18 trivial fibre lattice.
At any nonisogenous point these are the entire NS lattices, hence primitive
in integral H². Their divisor classes persist, so primitivity and their
embeddings remain constant topologically on the disk. Such a point exists
in every disk: j(E_+) is nonconstant, whereas the set of elliptic curves
isogenous to the fixed CM curve E_omega is countable. Put M_Q=N_Q^perp and
M_Y=N_Y^perp. These are rank4 integral Hodge local systems. At a nonisogenous
point the graph map is the isomorphism M_Q(2)→M_Y established in (2).
The same map is therefore an integral isomorphism of these local systems
throughout the disk, since an integral matrix in flat bases is constant.

For a special fibre s, write V_Q=(NS(Q_s)⊗Q)∩(M_Q,s⊗Q), and similarly V_Y.
The inverse graph map is a rational Hodge map and an integral inverse on M;
the Lefschetz (1,1) theorem therefore identifies V_Q with V_Y. Since N is
nondegenerate, NS_s⊗Q=N_s⊗Q ⊕ V_s and

    T(Q_s)=V_Q^perp ∩ M_Q,s,
    T(Y_s)=V_Y^perp ∩ M_Y,s.

The pairing similitude hence restricts to an integral Hodge isometry
T(Q_s)(2)≅T(Y_s). The latter is a primitive sublattice of M_Y,s, which is
topologically U(2)⊕U(6) and has the explicit primitive embedding in U(2)³.
Composition stays primitive. The general criterion in the proof of
[M, Corollary4.4] now proves Y_s is Kummer, and the actual quotient map is
Shioda–Inose, at the rank-jump fibres as well.

This is a written geometric family argument. It gives no rank4 formula at
a rank jump, no specific rank2 Gram matrix, no abelian equations, and no
descent of the chosen Kummer presentation. The finite service intentionally
applies the rank4 lattice theorem only when its nonisogeny certificate passes.

## Source mechanism execution

[SS] M. Schütt and T. Shioda, *Elliptic surfaces*, arXiv:0907.0298v3,
§§4.5,7.2–7.4,11.6–11.10; exact coefficient-order, component-group and height
tables are instantiated on (1), including its infinity chart.

[M] D. Morrison, *On K3 surfaces with large Picard number*, Invent.Math.75
(1984), 105–121, §3, Corollary4.4 and Definition6.1. The scanned p.115 was
visually read; its rank18 criterion needs the explicit U(2) summand and an
even remaining half-lattice. Both are present in (2).

The finite checker certifies identities and lattice arithmetic. The geometric
classification, cohomological maps, Kummer criterion and family argument are
written mathematics requiring source and independent review. They are not
kernel-checked formal proofs or new native grammar rules.
