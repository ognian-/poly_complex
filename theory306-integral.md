# Theory306 — a native integral S4 action and a norm-aware quadratic fold

Baseline `7167b0488ef73250facf822c724368dd04055ffe`. Inputs are the complete
240-curve intersection presentation and rank175 primitive integral basis of
Theory304, and the exact finite quadratic data of Theory305. Their digests
are frozen in the companion JSON. No older evidence is rewritten. Automatic
promotions are zero; main-agent mathematical adjudication remains required.

## 1. Native permutations preserve the lattice, but not the selected curves

Let h be the hyperplane class of the fixed Fermat octic surface. The selected
48 degree-eight curves have addresses (s,t), where s is a permutation of the
four coordinate slots with s1<s2 and t=0,1,2,3. Their equations are

    q_(s,t)=x_s0^2-a*zeta8^t*x_s1*x_s2,
    p_(s,t)=x_s3^4-i*((-1)^t*x_s1^4+x_s2^4).

Coordinate permutations preserve the Fermat surface and permute all192
lines, as checked by the exact phase addresses. For a degree-eight curve,
apply a permutation sigma to its slots and sort the two middle slots back
into the convention. If no sort is needed, the image is the selected curve
with those slots and the same t. If sorting is needed, q is unchanged and
the quartic becomes

    R-i*(x_s1^4+(-1)^t*x_s2^4).

For even t this is the selected factor p again; for odd t it is its cofactor
p'=R+i*((-1)^t*x_s1^4+x_s2^4). On the quadric q=0,

    F = p*p',

because a^4=2 and zeta8^(4t)=(-1)^t. The divisor identity on that quadric
therefore gives, with actual scheme multiplicities,

    [C(q,p)]+[C(q,p')] = 2h in CH^1(S).                    (1)

Consequently the image class is C' for the ordinary branch and **2h-C'**
for the odd sorted branch. The h used in this formula is itself the sum of
the eight explicitly addressed lines0,...,7. This proves geometrically
that every coordinate permutation preserves the full generated **integral**
curve module M, not merely its rational span. The inverse permutation gives
the reverse inclusion. Degrees and h are preserved, so its integral degree
kernel N is preserved too. This is a native automorphism of the receiver,
not an abstract automorphism of the finite quadratic quotient.

The tempting action that sorts slots but always substitutes C' is wrong:
for each adjacent transposition, it changes512 entries of the full240 by240
Gram. This hostile control detects precisely the erased cofactor branch.

## 2. Actual integral action matrices

The receipt gives the original-basis column matrices S_01,S_12,S_23 for the
three adjacent coordinate transpositions. If G is the240-generator Gram,
E is the175 by240 integral lift of the primitive basis, and A is the native
generator action proved above, define

    T = E*A*G*E^t*B^-1,     B=E*G*E^t,     S=T^t.

The checker establishes that every entry of T is an integer and
(E*A-T*E)*G=0. Because G's radical is exactly the relation kernel of the
actual integral curve span, this is the action on that span, not a projection
onto a selected independent subset. The matrices satisfy

    S_i^t B S_i=B,   S_i^2=I,
    (S_01*S_12)^3=(S_12*S_23)^3=I,  S_01*S_23=S_23*S_01.

All three determinants are1. Exact closure has24 distinct matrices, proving
the integral representation is faithful. This does not claim S4 is the full
geometric or lattice automorphism group. In particular no arbitrary diagonal
phase action is imported without proving that it preserves M.

## 3. The12-dimensional quadratic quotient retains111 norm-bearing fibers

Use the pinned Theory305 unimodular reduction U, B_red=U^t B U and the
123 by175 complete binary kernel lift V. Let K be the integral0/1 matrix
whose first12 columns are the pinned nonsingular complement and whose final
111 columns are the pinned radical basis. K is invertible **modulo2**;
no claim that its integer determinant is a unit is needed. Define

    L=V^t K,           H=-L^t B_red L.

The new receipt freezes L and the full123 by123 positive norm numerator H,
not only its12 by12 quotient corner. For a binary word a=(u,r), with
u in F2^12 and r in F2^111, every representative of the associated coset
has norm

    n(a,z)=(L*a+2z)^t*(-B_red)*(L*a+2z)/4, z in Z^175.    (2)

The sidecar is therefore lossless for the entire order-two discriminant
sector, including all radical fibers, and supplies a definite integer
quadratic minimization problem for each coset. No minimization oracle is
asserted. Theory305's q depends only on u; the norm does not. For example
u=0,r=0 has representative norm0, while the first radical basis vector has
representative norm32. Both are quadratic-isotropic. The second coset is
nonzero and every one of its representatives has positive norm, since the
primitive Gram is negative definite. Thus even the coset minimum cannot be
recovered from the quadratic quotient alone.

For each native symmetry let S_red=U^-1 S U. The induced123-dimensional
binary action in the K basis has block form

    A = [ A_quotient   0 ]
        [      C      A_radical ].                       (3)

The radical is preserved; its111 by111 action is invertible. Importantly,
the lower-left block C is nonzero for **each** adjacent transposition, so
the chosen complement is not an invariant norm-free replacement for the
full space. All123 coordinates and the mixing blocks are retained.

Let A_tilde be the integer0/1 lift of (3). The receipt also gives an actual
175 by123 integer correction D satisfying

    S_red*L = L*A_tilde + 2D.                             (4)

This is checked as an exact integer identity, and both sides have the same
Gram H. For an actual binary word a, put beta=A_tilde*a mod2 and
k=(A_tilde*a-beta)/2. Then the correct representative action is

    S_red*(L*a/2) = L*beta/2 + D*a + L*k.                 (5)

The carry L*k is essential when several bits are nonzero; binary reduction
alone need not preserve displayed representative norms. Including the
integral z in (2) transports it by the native isometry as well, so entire
coset minima, not just q, are invariant under this certified S4 action.

## 4. Exact authority, validation, and successor

The producer reconstructs the native action from actual curve addresses,
checks the full Gram and degree vector, descends through the full integral
basis, verifies Coxeter relations and faithfulness, and freezes every finite
action, radical mixing block and lattice correction. Tests separately check
the factor/cofactor identity, bad branch action, integral isometries, the
lossless norm sidecar, binary carries, and malformed inputs.

The audited Python environment handles elementary exact checks. Importing
Sage directly there failed because Singular was absent from its PATH; the
existing Sage host wrapper supplies the intended exact Sage environment.
The tests run with that wrapper, absolute PYTHONPATH, and an explicit unittest
argv reset because Sage's `-c` argument otherwise leaks into unittest.
These are tool-launch failures, not mathematical counterexamples.

There is now a proved native norm-preserving group and a lossless norm-aware
fold. This is qualitatively stronger than another bounded count of isotropic
classes. It still does **not** classify all S4 orbits, compute every coset
minimum, prove8-saturation, enlarge the actual curve lattice, or identify
M with NS. The next frontier is a structured, certified coset-minimum attack
with the full111-dimensional fibers, using this group to transport verified
short-vector witnesses. Expanding symmetry requires a fresh lattice-
preservation argument; an abstract finite-form symmetry is not enough.

The enclosing campaign owns benchmark/corpus/trajectory receipts, source
intake, atlas and grammar edits, and commits. This lane changes none of them.
