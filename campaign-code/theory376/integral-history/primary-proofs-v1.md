# Signed native maps and retained translation histories

These are new advisory receiver-local derivations. They are not atlas admissions.
The question packet precedes current-atlas and primary-source exposure and the
constructors. The input is the actual native three-skeleton X of the product
3-grid of R^4/Z^4, with cells c(v,I), v in {0,1,2}^4 and increasing I. Its
counts are 81,324,486,324. The full comparison torus has 81 four-cubes; none
is attached to X. The established injective lifted d4 identifies pi3(X) with
M=R^81, R=Z[t0^+-1,...,t3^+-1]. That particular prior identification is a
necessary mathematical input, not a replayed trust check.

## Signed monomial construction on every native cell

Let sigma be a permutation of {0,1,2,3}, m_i nonzero integers, and b in Z^4.
Set A e_i=m_i e_sigma(i), and f(x)=Ax+b/3. The Theory375 carrier theorem
ensures this is cellular on the actual X, since each fixed grid coordinate
remains a fixed grid coordinate. This hypothesis excludes nonsingular shears,
singular constant-row carrier maps that are not cellular, and nongrid shifts.

For an increasing source axis tuple I define J=sort(sigma(I)) and

    epsilon_I = sgn(sigma restricted to I) product_(i in I) sign(m_i).

For 0<=w_i<|m_i|, set y=Av+b and

    o_sigma(i)=y_sigma(i)+min(0,m_i)+w_i   (i in I),
    o_j=y_j                             (j not in sigma(I)).

The actual lifted chain map is

    F_(A,b)c(v,I)=epsilon_I sum_w t^floor(o/3)c(o mod3,J),
    F_(A,b)(a c)=phi_A(a) F_(A,b)c,
    phi_A(t_i)=t_sigma(i)^m_i.

All floors are coordinatewise integer floors, also for negative integers.
This matters at every seam. A negative interval traverses the positively
oriented microedges with origins m,m+1,...,-1 and coefficient -1; writing
0,...,|m|-1 would give the wrong endpoints. Tensoring these edge maps and
putting the permuted axes in increasing order produces epsilon_I.

The one-dimensional boundary telescopes from y to y+m. The signed tensor
product differential then proves dF=Fd in all degrees of the comparison
resolution. Restriction to degrees0..3 is the actual native cellular map.
The action on deck translations is exactly phi_A, so this is a semilinear
chain map with the declared based lift, not an ordinary R-linear matrix.

The literal lifts compose exactly:

    F_(B,c) F_(A,b)=F_(BA,Bb+c).

Indeed the oriented partitions of each image interval concatenate to the
same oriented interval, and the two coefficient substitutions compose.
If b is replaced by b+3u, the lift changes by t^u. Consequently normalizing
translations modulo3 requires retaining the resulting deck cocycle; it
cannot be erased from a marked higher or history calculation.

The checker covers six signed/permuted/translated specifications with 7290
boundary squares, four compositions with 5184 cell equalities, and all84
marked integral H3 basis images. The hostile omission of the negative shift
fails already on an edge. Omitting the permutation sign fails on a two-cell.
These finite checks corroborate the general tensor derivation.

## Full higher map and extension class

Put D=|det A|=product |m_i| and R_A=phi_A(R), a Laurent ring with generators
t_sigma(i)^m_i. Regard the source coefficient ring as R_A through phi_A and
restrict the target M to R_A. Source rank is81 and target rank is81D.

Choose target residue basis (native four-cube, deck exponent modulo |m_i|
in the paired target axis). Equivalently use all microcube origins in a
fundamental parallelepiped for 3A Z^4. The 81 source cubes partition that
parallelepiped into translated signed rectangular blocks, each with D basis
positions. Every position belongs to exactly one block. Each F column has
one coefficient equal to the common orientation sign times an R_A unit at
each of its D positions. Pick one position per block, multiply by the inverse
of its coefficient, and discard the other positions. This is an explicit
R_A-linear left inverse. Within each block, elementary subtraction of the
chosen coordinate makes the remaining D-1 basis vectors a free complement.
Thus, without rationalization,

    F_(A,b): M -> phi_A^* M is split injective over R_A,
    coker is free of rank81(D-1) over R_A.

Here phi_A^* denotes restriction of the target action; it does not replace
the native deck action by a trivial one. This statement extends positive
scalar powers to all nonsingular signed monomial maps, with grid translation.

For b=0 the exact signed Koszul square has coefficient

    sgn(sigma|I) product_(i in I) N_(m_i)(t_sigma(i)),
    N_m(t)=(t^m-1)/(t-1),
    N_m=sum_(r=0)^(m-1)t^r if m>0,
    N_m=-sum_(r=m)^(-1)t^r if m<0.

With the inherited subdivision q, F q_I equals q_J times this coefficient
as literal chains. The identity (t-1)N_m=t^m-1 proves the Koszul chain
equation. The checker checks the 16 squares for each untranslated sample.
For nonzero b, q lands at the translated vertex and the based augmentation
lift must retain its whisker; the untranslated displayed square is not claimed.

The full four-extension is

    0 -> M -> C3 -> C2 -> C1 -> C0 -> Z -> 0.

Its pushed source and restricted target are compared by the actual F in
degrees0..3 and its induced M map. Thus their Yoneda classes agree in

    Ext_R^4(Z,phi_A^*M)
      = M / sum_i(t_sigma(i)^m_i-1)M = Z^(81D).

The source cocycle is sum_v e_v. Applying F tiles the full translated
parallelepiped. Modulo the indicated deck relations its representative has
coefficient sgn(det A) in every one of the81D residue positions. It is
primitive and nonzero, independently of b modulo the translated residue
permutation. The checker computes this actual vector for every sample.

Augmentation forgets both the twist and the deck-cocycle history. The induced
map on the compact H3 quotient is Lambda^3 A. The full marked H3 map can
add puncture components to chosen compact lifts when translating a transverse
slice. The receipt preserves all84 columns instead of claiming a block-diagonal
matrix on an arbitrarily chosen splitting.

An independent cup argument says no unpunctured T4->X can induce this
nonsingular A on pi1: the four H1 generators of X have zero fourfold product,
whereas their pullback product is det(A) times the nonzero torus top class.
The twisted extension gives the separate primitive integral obstruction.
Neither argument obstructs the constructed X->X maps. Full Postnikov descent,
physical C5 comparison, source-field higher fillers and original receiver
maps are separate obligations.

## Translation cocycle cannot be removed from geometric based lifts

Let T_i be translation by e_i/3. It has order3 as an actual unbased map of X.
Its chosen lift translates the universal cubical coordinates by one microedge.
Consequently

    F_Ti^3=t_i Id

in all lifted chain degrees and on M, while downstairs it becomes the identity.
The receipt checks this on 5184 addressed cells over four axes. The equality
can also be read directly from adding three microedge translation vectors.

Every other geometric lift of this same T_i differs by an integer deck
translation t^u. Since translations commute with the deck group, its cube is

    (t^u F_Ti)^3=t^(3u+e_i) Id.

No u in Z^4 makes 3u+e_i zero. Since M is a nonzero free Laurent module, the
nontrivial monomial acts nontrivially. Thus these geometric based lifts cannot
give a strict action of G81=(Z/3)^4 on M with the prescribed deck marking.
They instead exhibit the extension Z^4 -> (1/3)Z^4 -> G81 and its carry cocycle.
This is a statement about geometric lifts and based-whisker choices. It makes
no claim against unrelated abstract finite actions on a free module, nor
against the strict unbased G81 action on X or its ordinary cochains.

Changing bases conjugates F_Ti and leaves the cube t_i Id unchanged; changing
the geometric lift yields exactly the already excluded 3u+e_i alternatives.
This supplies actual retained-history data: three visible returns have a
nontrivial based transport. It does not construct an original Fold or recorder
transition, and it does not turn the spatial skeleton into an H-space.

## Anisotropic cochain choice fibres and entropy excess

Let J_a, a in (Z/3)^3, be the established27 unit compact-period cocycles on
the I012 family: coefficient1 on faces whose first three origins equal a,
and0 elsewhere. The transverse coordinate is arbitrary. Each has zero
puncture charges and compact profile(1,0,0,0). For a diagonal signed map
m=(m0,m1,m2,m3), the pulled cochain is a product of the three signed
one-dimensional visit-count functions. Grid translation only shifts labels.

If3 divides m_i, each interval visits every target residue |m_i|/3 times;
the signed count is m_i/3, independent of a_i. If3 does not divide m_i,
the three count functions are distinct as functions of the source vertex:
write |m_i|=3q+s, s=1 or2. Each is q plus a cyclically translated nonempty
proper interval indicator, times the orientation sign. Multiplication by
m_i permutes source residues, so those three translates remain distinct.

Let r be the number among m0,m1,m2 not divisible by3. The tensor products
therefore produce exactly3^r distinct pulled cochains, each with exactly
3^(3-r) input labels. For completeness, no further tensor collisions occur:
summing each factor over its three source vertices gives the nonzero m_i;
summing the product over the other two coordinates recovers the remaining
factor times a fixed nonzero integer. Equality of tensors therefore forces
equality of each nonconstant factor.

All outputs have compact period k=m0 m1 m2 and zero puncture charges. Their
uniform image law is invariant under actual source grid translations and
has entropy r log3. A target coordinate permutation simply reindexes the
active axes and supplies the corresponding increasing-axis orientation sign.
This loss concerns contravariant cochains, although the higher pushforward
above is always split injective over its changed coefficient ring.

This natural pullback law need not minimize entropy on its output profile.
Using the established Theory375 ray minimum log(27/gcd(27,k)):

* m=(9,1,1,1) has9 outputs and3 labels per output, but its period9 profile
  admits minimum orbit3. Its natural pullback has entropy excess log3.
* m=(27,1,1,1) still has9 outputs, while period27 admits a deterministic
  invariant integer representative. Its entropy excess is log9.
* m=(3,3,1,1) has3 outputs on period9 and attains the minimum.

Thus determinant or compact-period agreement does not determine the retained
choice fibre or its entropy. The checker verifies all27 atoms for eight
signed anisotropic samples against all81 puncture and four compact periods.
The new full four-tuple entropy derivation belongs to root; this comparison
uses only the previously proved one-ray input, so it does not duplicate or
assume root's theorem. No generic Work2 minimax optimum follows from these laws.

## Source and receiver boundaries

The complete physical source exposure retains19117 occurrences and all788
literal requests. The native question retrieved an intersection-complex
definition requiring product quasi-isometries along each compatible elevated
face chain (2609.25140, lines417..444); that is a source-scoped comparison
recipe, not these integral chain maps. A Lawson cycle passage (2609.30022,
lines832..866) explicitly separates boundary cancellation from nonvanishing
after full indeterminacy, providing a useful independent higher-shadow guard.
Neither supplies the native Laurent formula.

The orthogonal source Frobenius algorithm (2609.30236, algorithm lines142..173)
multiplies sigma-twisted matrices successively. It independently stresses why
coefficient substitution belongs in composition. Its smooth p-adic curve,
second-kind residues, nondegenerate cup matrix and precision hypotheses do
not hold merely because our Laurent cellular matrices are explicit. The
mechanism is retained as an analogy plus a local algebraic composition check,
with no crystalline receiver promotion.

The literal22 source actions have44 freshly read pinned spans, including the
three actions whose anchors require resolving their original source_refs.
Their actual source/target tests and every binding's full guards are in the
advisory coverage artifacts. Original EML, object, Fold, recorder, force,
Work2, filtered/prismatic, higher-fillers and all standing benchmark parents
remain pending. automatic_promotions=0 and native_ports=0.
