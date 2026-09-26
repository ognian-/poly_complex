# Theory277 — weighted root incidence has an exact Mellin collision law

Draft for independent review; main admission pending. Work with positive
integers a,b,c, put S=a+b+c and M=max(a,b,c). Use positive normalized Haar
trace on the actual two-term integral Z[Z²] complex with boundary

    d=(1-u)^a(1-v)^b(1-uv)^c,       Δ=d* d.

This is not the cellular chain complex of a torus. Integer chain degrees
remain1,0 and module trace ranks remain1,1. Fourier transform gives the
nonnegative symbol λ=|1-u|^(2a)|1-v|^(2b)|1-uv|^(2c). Its zero set is
the union of three circles and has Haar measure zero. Thus both reduced
L²-Betti numbers vanish, while the image is not closed. Define

    h(t)=∫exp(-tλ),       Z(s)=∫λ^(-s).

## 1. Integer moments, and a non-formal route to the full law

For every integer m≥0 direct Laurent expansion gives

    ∫λ^m = Σ_j (-1)^j binom(2am,am+j)
                           binom(2bm,bm+j)binom(2cm,cm+j)
           = (2am)!(2bm)!(2cm)!(Sm)! /
             [(am)!(bm)!(cm)!((a+b)m)!((b+c)m)!((a+c)m)!].       (1)

The last equality is the classical terminating Dixon summation, not a new
summation theorem. Source: [DLMF16.4.4–5](https://dlmf.nist.gov/16.4#E5).
For verification, choose A=min(am,bm,cm), and denote the other two by B,C.
Shift j=-A+k; the finite sum is (-1)^A binom(2B,B-A)binom(2C,C-A)
times the terminating well-poised3F2 with upper parameters
(-2A,-A-B,-A-C), lower(1+B-A,1+C-A). Apply the even terminating formula
by its removable parameter limit; its denominators in the finite sum are
positive integers. Cancel factorials to obtain(1). m=0 is separately1.

It would be invalid simply to interpolate this identity at complex m.
Instead the following explicit positive probability construction proves the
full transform. Define the two multisets of rational numbers

    U=⊔_(n in [2a,2b,2c,S]) {1/n,...,n/n},
    V=⊔_(n in [a,b,c,a+b,b+c,a+c]) {1/n,...,n/n}.

Both contain3S entries, with multiplicities. Sorted increasingly, U_i≤V_i.
Here is an elementary proof, rather than a positivity guess. For0≤x<1,
the difference of their counting functions is

    floor(2ax)+floor(2bx)+floor(2cx)+floor(Sx)
    -floor(ax)-floor(bx)-floor(cx)
    -floor((a+b)x)-floor((b+c)x)-floor((a+c)x).

Writing the three fractional parts as r,s,t reduces this to

    n + floor(r+s+t) - #{pair sums ≥1},
    n=#{r,s,t ≥1/2}.                                      (2)

If n=0, every pair sum is<1; if n=3, all three are≥1 and the
expression is floor(r+s+t). If n=1, only pairs containing the large
entry can reach1; when both do, total sum>1. If n=2, one pair
necessarily reaches1; when all three do, total sum≥1. These cases prove
nonnegativity, including equality thresholds. Counts at x=1 agree. This
proves the sorted matching.

Let B_i be independent Beta(U_i,V_i-U_i) variables when U_i<V_i, and
the constant1 when equality holds. Put

    κ= (2a)^(2a)(2b)^(2b)(2c)^(2c) S^S /
       [a^a b^b c^c (a+b)^(a+b)(b+c)^(b+c)(a+c)^(a+c)],
    Y=κ ∏_i B_i.

Gauss multiplication and the elementary beta moment formula show that
E(Y^m) is the right side of(1). Both λ and Y have compact positive
support, so equality of all integer moments implies equality of their
probability measures (polynomial density on a common compact interval).
This proves a law identity, not an operator factorization or a chain map.
In particular, κ is the essential maximum of λ: each nonconstant beta
factor has support[0,1], and their finite product reaches arbitrarily near1.

## 2. Exact gamma packet and the wall law

Set D=max(S,2M) and α=1/D. The smallest numerator shape isα; every
denominator shape is strictly larger. The beta law proves exactly

    Z(s)= Γ(1-2as)Γ(1-2bs)Γ(1-2cs)Γ(1-Ss) /
          [Γ(1-as)Γ(1-bs)Γ(1-cs)
           Γ(1-(a+b)s)Γ(1-(b+c)s)Γ(1-(a+c)s)],              (3)

for Re(s)<α. The absolute integrability threshold is sharp. The heat
Mellin transform is Γ(s)Z(s), on0<Re(s)<α. In the fixed z^(-s)
Fox-H convention it has p=4,q=7,m=1,n=4, all four numerator upper
parameters(0,2a),(0,2b),(0,2c),(0,S), one numerator lower(0,1), and
six denominator lower(0,a),(0,b),(0,c),(0,a+b),(0,b+c),(0,a+c).
Positive heat time uses the real logarithm; contour and pole separation
remain part of this packet.

Let ν be the multiplicity of D in the list(2a,2b,2c,S). Thenν=1
unless 2M=S, whenν=2. There is no denominator cancellation atα.
Writing

    B=D^(-ν) ∏_(n<D, n in numerator list) Γ(1-n/D)
              / ∏_(r in denominator list) Γ(1-r/D),

the leading heat term is

    h(t) ~ Γ(α) B t^(-α) (log t)^(ν-1)/(ν-1)!.           (4)

This gives three regions: balanced2M<S, exponent1/S and no leading log;
dominant2M>S, exponent1/(2M) and no leading log; critical2M=S,
exponent1/S and one leading logarithm. The critical equality has a unique
largest weight since all three weights are positive.

For completeness, Mellin inversion and contour shift are legitimate here:
the numerator and denominator slope sums both equal3S. Uniform Stirling
estimates away from poles give Z(σ+iy)=O(|y|^(-1)) for fixedσ; Γ(s)
adds exponential vertical decay. Choose a shifted line just right ofα
and before the next pole. Horizontal segments tend to zero. The resulting
residue supplies(4), with an O(t^(-α-ε)) remainder after all lower
log powers at the same pole have been included. Forν=2 the omitted
constant multiple of t^(-α) must not be called that smaller remainder.

When a=b+c, reflection identities simplify B to1/(8π²a²). Thus
(2,1,1) has h(t)~Γ(1/4)/(32π²) t^(-1/4)log t. By contrast
(1,1,2) has the same law by permutation, while(1,1,3) has a simple
leading pole at1/6. Equal-weight(1,1,1) recovers Theory276's exponent1/3.
The spectral distribution has the corresponding leading coefficient
B/α and log powerν-1; the convention2lim log(N(λ))/log λ gives
Novikov–Shubin value2α. No fractional point-set cell is introduced.

## 3. Independent geometric check of the threshold and resonance

Near the triple collision the symbol is an analytic positive unit times
x^(2a)y^(2b)(x+y)^(2c). Blow up the origin, for example x=ry,y=y:
the measure is |y|drdy and the monomial part becomes
|y|^(2S)|r|^(2a)|r+1|^(2c). Integrability therefore requires Ss<1
at the exceptional divisor, as well as2as,2bs,2cs<1 at strict
transforms of the three lines. The second chart covers the missing line.
Away from the origin only one line vanishes, giving the same line bounds.
This independently obtains α=min(1/S,1/(2M)). When S=2M, the
exceptional divisor and the dominant strict transform meet with the same
threshold; their two independent local Mellin denominators give a double
pole and a logarithm. Positivity prevents cancellation. This local argument
checks the geometric mechanism; the exact coefficient comes from(3).

## 4. Finite covers and intentionally lossy invariants

On(Z/N)², positive weights do not change the zero set. For N≥2:

    rank Δ_N=(N-1)(N-2),       nullity=3N-2,
    pdet Δ_N=N^[2S(N-2)]  (N≥3),        pdet Δ_2=1.       (5)

For a fixed nonzero u, admissible v exclude1,u^-1, so each nonzero u
value occurs N-2 times. The same is true for v and uv. The identity
∏_(ζ^N=1,ζ≠1)|1-ζ|²=N² proves(5), retaining multiplicity in a,b,c.
An exact integer Gram characteristic polynomial independently checks
small covers. The ordinary determinant is always zero. Dividing log pdet
by N² tends to0; the normalized finite nullity also tends to0.

At infinite volume, ∫log λ is the sum of the three circle log integrals,
each zero. Thus the Fuglede–Kadison determinant is1 for every weight
triple, although the spectral law, exponent and pole order vary. This uses
linearity of the logarithm, not independence of the three characters.

The equal-total examples(2,2,2),(3,2,1),(4,1,1) all have S=6, identical
chain degrees, trace ranks, reduced Betti, determinant and every finite
rank/pdet in(5). Their leading responses are respectively
(α,log power)=(1/6,0),(1/6,1),(1/8,0). This is an exact fold separator:
total factor multiplicity and cover determinants do not retain incidence-
resolved spectral response. It is not a nonabelian, building, subfactor,
ambient Chow or global benchmark theorem.
