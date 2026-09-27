# Theory290 — the actual second conormal presentation and unavoidable action corrections

Advisory receiver-local written mathematics at baseline
`f54ddfebdbcc52645b670939c9494a1799220f86`. Main alone adjudicates;
`automatic_promotions=0`. Every ring, tensor, quotient and module in this
packet is ordinary algebraic. No solid/completed-category resolution is
asserted. The read-only source challenge is `theory290-corpus.md`; neither
source computes the native second conormal.

## 1. Retained native data and explicit product coordinates

Retain exactly the actual A=E1, augmentation chi:A→H, I=ker chi,
F=L∩T, H=L+T, the actual embeddings and the F-linear section Psi from
Theory285–289. The inherited normal form is A=L⊗_F T. Write

    V=(L/F)⊗_F(T/F),
    kappa(bar x⊗bar u)=x Psi(u)-Psi(xu),
    kappa:V ≅ I.                                           (1)

For x,y∈L and u,v∈T, choose ACTUAL splits

    ux=b+a, uy=d+e, ay=r+w, dv=p+q, yv=f+g,
    b,d,r,p,f∈L, a,e,w,q,g∈T.

The inherited multiplication, reconstructed directly by expanding both
kappas and using the one-sided Psi laws, gives

    Psi(u) kappa(y,v)=kappa(d,v),
    kappa(x,u) kappa(y,v)
       = x kappa(d,v)-b kappa(y,v)-kappa(r,v).

Consequently the actual product in V coordinates is the bilinear map R
with rank-one values

    R(x,u;y,v)=bar(xd-by-r)⊗bar v
                 -bar x⊗bar q+bar b⊗bar g.                 (2)

Here R is extended F-bilinearly to V×V. Its well-definedness and
independence of all splitting choices follow from the actual isomorphism
kappa and kappa(R(s,t))=kappa(s)kappa(t), not from treating arbitrary
finite tables as the native fields. Formula (2) is the concrete product
rule; no numerical algorithm for splitting arbitrary native series is
assumed.

## 2. The exact native second conormal and cube-zero quotient

Define the explicitly generated F-subspaces

    W2 = span_F{R(s,t):s,t∈V},
    W3 = span_F{R(R(s,t),v):s,t,v∈V}.                       (3)

All spans use finite sums. It suffices to range s,t,v over rank-one
tensors. Indeed a rank-one triple generator in W3 is concretely

    R(xd-by-r,v;z,w) - R(x,q;z,w) + R(b,g;z,w),             (4)

where the splits in (2) are used first and then each R on the right is
evaluated by its own genuine native splits. These are explicit nested
field-product relations, not a central tensor product or an unspecified
relation ideal. Associativity proves equally
W3=span R(s,R(t,v)); both descriptions are retained.

**Native presentation theorem.** There are canonical identifications

    kappa(W2)=I²,  kappa(W3)=I³,
    I²/I³ ≅ W2/W3,   I/I³ ≅ V/W3.                         (5)

Proof: any element of I is a finite sum of kappas. Expanding each product
of two or three such sums with (2) gives the respective inclusion into
the displayed span; each span generator maps to precisely such a product.
Injectivity of kappa gives the quotient identifications. In particular,
W3⊂W2 and all left/right native actions preserve W3.

For clarity, (5) also gives an explicit genuine second-order native
algebra receiver, even without an effective basis for W2/W3. Write
h=l+t, k=m+u with l,m∈L and t,u∈T, and set

    f0(h,k)=bar l⊗bar u ∈ V.

The value is independent of changing either split by an F-scalar. Let
L_h and R_h on V denote actual multiplication by Psi(h) in the
coordinates (1). They are explicitly determined on field generators:

    L_ell(x,u)=bar(ell x)⊗bar u - bar ell⊗bar a,  xu=b+a,
    L_Psi(v)(x,u)=bar d⊗bar u,                    vx=d+e,
    R_ell(x,u)=bar x⊗bar g,                       u ell=f+g,
    R_Psi(v)(x,u)=bar x⊗overline(uv)-bar b⊗bar v, xu=b+a.

These are maps of F-vector spaces; L_h need NOT be a representation
of H on V/W3. The precise product on H⊕(V/W3) is

    (h,[s])(k,[t]) =
       (hk, [f0(h,k)+L_h(t)+R_k(s)+R(s,t)]).                (6)

Its unit is (1,0), its augmentation is the first projection, and
(h,[s])↦Psi(h)+kappa(s) mod I³ is a bijective unital algebra map to
ACTUAL A/I³. Thus associativity and all quotient guards hold natively.
Its augmentation ideal cubes to zero. Its second layer may still be zero:
(5)–(6) do not prove W2≠W3, nor that the old c² survives I³.

The inherited J=I/I²≅U_T⊗_H U_L has its genuine unequal outer H actions.
Multiplication yields the canonical surjection

    mu2:J⊗_H J → W2/W3,   [s]⊗[t] ↦ [R(s,t)].            (7)

Changing a representative by W2 changes R by W3. Middle H-balancing
follows by inserting ANY lift Psi(h) between the two actual ideal
elements and using associativity; two lift choices differ by I, hence
only change a triple product. Its exact kernel consists of finite sums
sum [s_i]⊗[t_i] for which sum R(s_i,t_i) belongs to the explicit W3 span
(3)–(4). This is a coefficient-aware relation presentation, not an
effective membership oracle or a dimension calculation.

## 3. All degree-two associativity equations

Let H be any unital F-algebra, J,N unital H-bimodules, and
f:H×H→J a normalized F-bilinear Hochschild 2-cocycle. Consider the
F-vector space B=H⊕J⊕N with product

    (a,m,n)(b,p,q) =
      (ab, ap+mb+f(a,b),
       aq+nb+mu(m,p)+lambda(a,p)+rho(m,b)+g(a,b)).           (8)

The proposed ideal is J⊕N, N times that ideal is zero on either side,
and all maps are F-bilinear. Require mu:J⊗_H J→N H-bilinear, together
with lambda(1,m)=rho(m,1)=0 and g(1,a)=g(a,1)=0. Then (8) is unital
associative if and only if the following four identities hold, in
addition to the already specified bimodule and first-cocycle laws:

    a lambda(b,m)-lambda(ab,m)+lambda(a,bm)
         = mu(f(a,b),m),                                  (HHJ)
    rho(ma,b)-rho(m,ab)+rho(m,a)b
         = mu(m,f(a,b)),                                  (JHH)
    rho(am,b)+lambda(a,m)b
         = a rho(m,b)+lambda(a,mb),                       (HJH)
    delta g(a,b,c)
         = rho(f(a,b),c)-lambda(a,f(b,c)),                 (HHH)

where delta g=a g(b,c)-g(ab,c)+g(a,bc)-g(a,b)c. Proof: expand
each of the 27 H/J/N triple shapes. HHH gives the last equation and
the degree-one cocycle law; exactly two H entries and one J give the
first three. One H and two J give left/right/middle H-linearity of mu.
One N and two H give its bimodule laws. Every other triple vanishes or
is a retained base/bimodule law. Trilinearity makes these conditions
sufficient for arbitrary elements, not just basis vectors. If mu is
surjective then I_B²=N, I_B³=0 and I_B/I_B²=J exactly.

Every actual quotient (6) has such a description after choosing an
F-linear section sigma:J→I/I³. Take N=I²/I³, mu from multiplication,
lambda(a,m)=Psi(a)sigma(m)-sigma(am),
rho(m,a)=sigma(m)Psi(a)-sigma(ma), and
g(a,b)=Psi(a)Psi(b)-Psi(ab)-sigma(f(a,b)). These differences lie in N.
They satisfy all four identities by actual associativity. This is an
honest infinite-field existence/presentation statement, not a finite-Q
coefficient adapter or effective choice of sigma.

## 4. A sharp native obstruction: the actions must deform too

Suppose f(a,b) generates J as an H-bimodule and mu is surjective onto N.
If lambda=0, (HHJ) forces mu(f(a,b),m)=0 for every a,b,m. H-bilinearity
and middle balancing then force mu=0 on ALL J⊗_H J, so N=0.
Likewise rho=0 and (JHH) force N=0. The value of g cannot affect these
mixed-shape equations.

For the ACTUAL native f=beta(a,b)=d_T a⊗d_L b, the generation hypothesis
is exactly the full conormal theorem of Theory289. Therefore:

    Any genuine nonzero second native I-adic layer requires BOTH
    nontrivial left and right action-correction data in (8).           (9)

In particular, taking N=J⊗_H J with its tensor product, keeping the old
actions and merely adjoining a second cocycle g cannot produce a
genuine order-two receiver. This is stronger than testing only HHH and
does not assume central actions or a central epsilon. It is a proved
obstruction to that construction class, NOT a proof that native I²=I³.
The actual quotient (6) is not contradicted: its action corrections
are allowed and required if its second layer is nonzero.

## 5. Adjudication of the finite-Q separator and a genuine alternative

The actual unital field L=Frac(Z_2[[t]][1/t]) contains Q2. Any nonzero
ring homomorphism A→B into a finite-dimensional Q-algebra is impossible.
For a unital map, restriction to Q2 is injective because its kernel is
an ideal of a field; the restriction fixes Q and is Q-linear. But Q2
has infinite Q-dimension. One elementary justification is the injection
of all binary sequences into Z2 by their 2-adic expansions, making Q2
uncountable, whereas a finite-dimensional Q-vector space is countable.
For a nonunital nonzero map, e=f(1)≠0 and its image lies in the
finite-dimensional corner eBe, where the map is unital. The restriction
again fixes rational multiples of e. No continuity or central-Q2
hypothesis is needed. This reconstructs and recommends admission of
the advisory `theory289-finite-Q-separator.md` theorem.

Increasing a finite dimension cap, allowing a kernel on A, or replacing
Q by a finite-degree extension does not escape the proof. Changed
coefficients of infinite Q-dimension remove only this obstruction and
must not be advertised as constructing a representation automatically.

There IS a genuine source-native coefficient-aware alternative: let
D=A/I³ be (6). The embedded L survives in D since its intersection
with I is zero. D is a right L-vector space, and its left regular
action defines

    A → End_L(D_L),   a ↦ (d ↦ a d).                       (10)

Left and right multiplication commute, so these operators are actually
right L-linear; the kernel is I³ by evaluation at 1. This is an explicit
ordinary native representation with source coefficients, with no finite
L-dimension claim. The analogous A/I² representation detects every
nonzero native conormal class, including old c. Formula (10) detects a
second-layer element precisely when its class in W2/W3 is nonzero;
it supplies no missing proof of that nonvanishing. As Q-vector spaces
both receivers are infinite-dimensional, consistently with the separator.

## 6. Finite selected-law constructions and independent obstruction

The checker in `apoly/theory290_search.py` verifies all the equations
by full rational multiplication, with separate coefficient and source
guards. The following are explicitly NOT maps from actual A.

1. B=Q[t]/(t^6), I=(t²), H=span(1,t), J=span(t²,t³),
   N=span(t⁴,t⁵). Here f(t,t)=t²; lambda(t,t³)=t⁴ and
   rho(t³,t)=t⁴; mu is the literal product into N. Deleting lambda
   and rho leaves (t*t)*t²=t⁴ but t*(t*t²)=0 in the proposed table.
   No g can fix that mixed associator. Restoring the supplied corrections
   gives the exact full polynomial quotient, independently table-checked.
2. B=UT3(Q), H the diagonal algebra Q³, J=span(e12,e23),
   N=span(e13), mu(e12,e23)=e13. The H actions are noncentral.
   Here f=lambda=rho=g=0 is valid because f does NOT generate J.
   This hostile prevents deleting the generation hypothesis in (9).
3. Let H=Q[x,y]/(x,y)², J=N=H as regular bimodules, mu the H product,
   and f(x,y)=x, with all other normalized radical-pair values zero.
   This f is a cocycle: all products of radical entries vanish, and
   normalized triples involving the unit cancel. Put lambda=rho=f.
   All mixed equations hold, but HHH would force g(y,y)'s scalar
   coordinate to be 1 from (x,y,y), and 0 from (y,y,x). Thus no second
   correction exists. The exact solver returns yA=0, yb=1 as an
   independently checked dual inconsistency witness. This finite
   associative-deformation obstruction is not the native Jacobi theorem.

## 7. Authority and remaining debt

The actual quotient presentation (2)–(7), all-shapes criterion, mixed-action
obstruction and coefficient separator have written proofs. The source-native
regular representation (10) is constructed, not guessed from finite tests.
The finite companion certifies only its supplied rational tables. No
formal Lean proof, native infinite-field numerical evaluation, solid
comparison or benchmark hard-gate discharge is claimed.

The strongest remaining native task is to decide W2/W3 on a specified
actual tensor, e.g. whether c²∉I³, and extract its unavoidable action
corrections in a tractable native quotient. The presentation and exact
mixed-shape obstruction sharpen that task; they do not settle it.
