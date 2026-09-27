# Theory291 — native alternating-embedding receivers separate every ideal layer

Advisory receiver-local written proof at baseline
`ea4475e799e78a4e906df8e032092e1474295438`.
The pre-probe design is `theory291-solid-work2-design.md`.
Root alone adjudicates; `automatic_promotions=0`. No new literature theorem
or mirror content is used. Everything below is ordinary algebra, not a
solid/completed-category realization or a computation with truncated series.

## 1. The actual receiver and the field-automorphism lemma

Retain exactly Theory285–290's actual fields F=L intersection T, H=L+T,
the algebra A=E1 with normal form L tensor_F T, augmentation chi, ideal I,
and the specified F-linear Psi satisfying

    Psi(x) ell=Psi(x ell), Psi(u)Psi(x)=Psi(ux), Psi|L=id
    (ell in L, u in T, x in H).

All inherited native-duality, strict-cochain, counit, compactness, common
Laurent-bound and integral-conjugate-branch guards remain prerequisites.
We do not substitute arbitrary field tables for these data.

Fix ANY s in L minus F and h in T minus F and put c=[Psi(h),s].
This includes the specified Theory286 infinite-series s,h. Let Omega be
an algebraic closure of the ACTUAL H, retaining its embedded H and F.
In characteristic zero, for a subfield K of an algebraically closed field
Omega and x in Omega minus K, an automorphism fixing K moves x. Here is
the needed existence argument, including its non-effective nature. If x
is algebraic over K, its separable minimal polynomial has another root;
extend the corresponding K-embedding of K(x), first over a transcendence
basis of Omega/K and then to the algebraic closure. If x is transcendental,
include x in a transcendence basis, send x to x+1 and fix its other members,
then extend to the algebraic closure. These extensions are automorphisms:
an embedding of an algebraic closure extending a base automorphism has
image the whole algebraic closure. No continuity is imposed or claimed.

Since s notin T and h notin L, choose

    beta in Aut(Omega/T), beta(s)!=s,
    alpha in Aut(Omega/L), alpha(h)!=h.                 (1)

Both fix F. For old s one may specifically take beta(s)=g, its inherited
quadratic conjugate, but that choice is not needed for the theorem.
The proof uses actual field automorphisms, not numerical substitutes.

## 2. Explicit finite matrices over an honest source extension

For n>=1 take indices 0,...,2n and the field embeddings

    sigma_(2j)=(beta alpha)^j,
    sigma_(2j+1)=(beta alpha)^j beta,                    (2)

restricted to H. Composition means the rightmost automorphism acts first.
Consequently sigma_(2j)|T=sigma_(2j+1)|T and
sigma_(2j-1)|L=sigma_(2j)|L. They all fix F.
Write x_i=sigma_i(x), and define S(x) in Mat_(2n+1)(Omega) by

    S(x)_(i,i)=x_i,
    S(x)_(i,j)=x_j-x_(j-1) if i<j and j is even,
    S(x)_(i,j)=0 otherwise.                             (3)

This is an explicit F-linear map. It sends 1 to the identity and sends
ell in L to the diagonal matrix D(ell)=diag(ell_i). For u in T, if P
is the upper triangular matrix with every on/above-diagonal entry 1,

    S(u)=P diag(u_i) P^-1.                              (4)

Indeed P^-1 has diagonal 1, superdiagonal -1 and all other entries zero;
its conjugate has (i,j) entry u_j-u_(j-1). Odd columns vanish because the
corresponding embeddings agree on T. Thus S|T is a unital field embedding.

The essential ACTUAL one-sided laws hold:

    S(x)D(ell)=S(x ell),    S(u)S(x)=S(ux).              (5)

For the first equality, each even pair agrees on L, so
`(x_j-x_(j-1))*ell_j=(x ell)_j-(x ell)_(j-1)`.
For the second, an off-diagonal even-column entry equals

    (u_i + sum_(i<k<j, k even)(u_k-u_(k-1)))
          *(x_j-x_(j-1)) +(u_j-u_(j-1))*x_j.

The coefficient in parentheses telescopes to u_(j-1), because every odd
increment vanishes on T. The result is u_j*x_j-u_(j-1)*x_(j-1), exactly
the desired entry. Odd-column entries are zero; the diagonals multiply.

Define the native representation on the actual normal tensor form by

    rho_n(ell Psi(u))=D(ell)S(u).                       (6)

It is F-balanced because all embeddings fix F. To check its multiplication
without inventing a split, take the ACTUAL um=b+a with b in L,a in T.
Then (5) gives S(u)D(m)=S(um)=D(b)+S(a). Hence multiplying (6) gives
exactly `D(ell b)S(v)+D(ell)S(av)`, the image of the retained native
normal product. This proves (6) is a unital F-algebra homomorphism from
ACTUAL A; further rho_n(Psi(x))=S(x), by actual H=L+T.
This is the receiver-local bridge missing from a mere finite matrix toy.

Omega has infinite Q-dimension; source L is represented diagonally through
its actual conjugate embeddings, NOT as a single central scalar. Thus the
finite-Q separator is respected. Finite dimension over Omega and F-linearity
are asserted; central L-linearity and continuity of these matrices are not.

## 3. Every named commutator power survives its native ideal layer

For a native ideal generator kappa(ell,u)=ell Psi(u)-Psi(ell u), (3) gives

    rho_n(kappa(ell,u))_(i,j)
        =(ell_i-ell_j)*(u_j-u_(j-1))
        if i<j and j even, and zero otherwise.          (7)

The adjacent entry i=j-1 also vanishes, since that pair agrees on L.
Therefore EVERY image of I is strictly upper triangular with even target
column and every nonzero step advances at least two indices. Any product
of n+1 such matrices is zero. This proves rho_n(I^(n+1))=0 on the whole
ideal, not merely on the specified commutator.

For c, the two-step entries are

    rho_n(c)_(2j,2j+2)
      =(s_(2j+2)-s_(2j))*(h_(2j+2)-h_(2j+1)).           (8)

They are all nonzero: the first factor is
`sigma_(2j)(beta(s)-s)` since alpha fixes s, and the second is
`sigma_(2j+1)(alpha(h)-h)`. These are images of the two nonzero
differences in (1). The only n-step path from 0 to 2n in the allowed ideal
support uses 0,2,4,...,2n. Consequently

    rho_n(c^n)_(0,2n)
      = product_(j=0..n-1)
        sigma_(2j)(beta(s)-s)*sigma_(2j+1)(alpha(h)-h)
      !=0.                                             (9)

We have proved the actual native theorem

    c^n in I^n minus I^(n+1), for EVERY n>=1.            (10)

In particular old c squared is NOT in I cubed, W2/W3 is nonzero, and all
two-sided I-adic inclusions are strict. This strengthens, without replaying
or changing, the earlier regularity/nonzero-power and first-conormal proofs.
For n=2 the tensor representative from Theory286 can be retained exactly:
if ns=b+a in its native fields, then

    s^2 tensor n - b tensor h - s tensor a in W2

is not in W3 (with the bars modulo F understood). No numerical oracle for
the unknown split ns=b+a was necessary. The equality with c squared is
the inherited exact kappa-coordinate computation, and (9) detects its class.

This does NOT prove the representations separate every element of A, that
intersection I^n is zero, that gr_I A is a tensor algebra, or that mu_n is
injective. No native ideal-power membership algorithm is claimed.

## 4. An explicit source-coefficient order-two receiver and its corrections

Set n=2 and retain h_i=sigma_i(h) for a GENERAL input h in H. In Mat5(Omega)
put p=E02, q=E14+E24, r=E04, and define

    B={S(h)+a*p+b*q+d*r : h in H, a,b,d in Omega}.        (11)

This is an F-subalgebra, as the following complete multiplication data show.
Its augmentation to H reads the unique diagonal h; its ideal K is the
Omega-span of p,q,r, with p*q=r and every other pair product zero.
Thus K^2=Omega*r, K^3=0. The native map (6) lands in B: in (7) entries
(1,4) and (2,4) agree since sigma1|L=sigma2|L, and its only other possible
entries are (0,2),(0,4). Its first/second ideal layers need not equal the
whole corresponding layers of B; the nonzero detection (9) does not need
that unproved surjectivity.

Identify J_B=Omega*p direct_sum Omega*q and N_B=Omega*r. Its H actions are

    h*(a,b)=(h0*a,h2*b), (a,b)*h=(a*h2,b*h4),
    h*d=h0*d, d*h=d*h4.

The precise Theory290 filtered multiplication data, relative to S, are

    f(h,k)=((h0-h1)*(k2-k1), (h2-h3)*(k4-k3)),
    mu((a,b),(a',b'))=a*b',
    lambda(h,(a,b))=(h2-h1)*b,
    rho((a,b),h)=a*(h4-h3),
    g(h,k)=(h0-h1+h2-h3)*(k4-k3).                        (12)

For example `S(h)q=h2*q+(h2-h1)*r` and
`pS(h)=h2*p+(h4-h3)*r` give the previously missing mixed corrections.
Both are genuinely nonzero for our chosen native h in T, because the two
differences are images of alpha(h)-h. The defect S(h)S(k)-S(hk) has the
two f coordinates and the displayed g coordinate. All four associativity
identities HHJ,JHH,HJH,HHH now follow from actual matrix associativity;
the exact companion independently expands each polynomial to zero.
Deleting either mixed correction gives a nonzero mixed associator. Adding
or changing g alone cannot repair that defect.

The native c maps to a*p+b*q+d*r with

    a=(s2-s0)*(h2-h1), b=(s4-s2)*(h4-h3),
    d=(s4-s0)*(h4-h3).

Both a,b are nonzero, so its actual square maps to a*b*r!=0. Thus (12)
supplies source-coefficient action corrections in a receiver that really
sees native I squared/I cubed; it is not merely selected-law finite Q data.

## 5. Evidence, authority and reopening conditions

`apoly/theory291_solid.py` checks the universal matrices at orders1–4,
all one-sided identities, longest support paths, exact top power products,
the concrete p/q/r multiplication and all four correction identities.
`tests/test_theory291_solid.py` adds coefficient/native-split guards and
invalid-order controls. `theory291-solid.json` freezes its exact receipt.
The full all-order theorem is the written argument, not extrapolation from
four finite tests. No rational assignment to the symbols represents actual
L,T,H. Construction of the field automorphisms uses choice and is not an
effective Laurent-series operation or a claim of a bounded continuous map.

No new source theorem was ingested. The root-owned blind/corpus/policy lanes
and skeptical review remain the admission boundary. Remaining native debt:
the full higher conormal relations, dimensions, ideal-adic separatedness,
higher Tor/Ext and any solid/completed realization. Reopen the result if
the inherited actual normal product, sum/intersection of fields, characteristic
zero, or permitted ordinary (not continuous) coefficient receiver changes.
