# The actual quotient is Kummer: candidate for independent review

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

## Rank jumps: a further proposed extension, not used by the finite service

The four fibre types are constant on a∈C\{0,±1}. Locally the minimal resolved
models form smooth proper families (resolve the constant ADE types after a
finite local base change if needed). Their trivial divisor lattices, and the
order3 torsion gluing on Q, persist. At a nonisogenous point these produce
the full rank18 NS lattices. The rank4 perpendicular integral lattices thus
form local systems, and the graph pushforward between them is an integral
isomorphism with pairing scaled by2 by (2). It remains such throughout a
connected disk, since its integral determinant is locally constant.

At a rank-jump point the actual transcendental lattices are the primitive
Hodge sublattices inside these rank4 lattices. The same map and its inverse
are Hodge maps, so they identify the actual T(Q)(2) with T(Y). A primitive
sublattice of the generic U(2)⊕U(6) remains primitively embedded in U(2)³.
The general Kummer criterion in the proof of [M, Corollary4.4] therefore
suggests that every smooth member has this same actual SI quotient, although
the rank4 lattice formula itself must stay restricted to the nonisogenous
locus. Independent review must check the simultaneous-family and primitive
specialization argument before promotion. No pointwise rank-jump Gram matrix
or abelian field descent follows from it.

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
