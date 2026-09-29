# Theory316 — independent Hodge and endpoint-transfer proof review

Fresh bounded skeptical review of the two main proof documents and their
native executable interfaces. This reviewer did not author or modify either
lane. Automatic promotions remain zero; main integration owns admission.
Exact final source pins accompany this report. No broad test suite or old
surface computation was rerun.

## Verdict

No substantive mathematical error or unguarded promotion was found in the
reviewed scope. In particular the Hodge proof establishes cycle-**class**
descent inside the supplied Galois extension, not Chow-generator descent or
descent on the old native quotient. The endpoint construction proves native
filtered formality; its geometric projective-bundle comparison is separately
real and unfiltered. The nonzero transferred cubic is not treated as an
intrinsic nonformality obstruction. No correction to the two proofs was
requested by this bounded pass.

## 1. Supplied maps and the actual cycle-class character

I read the necessary Theory313 correspondence sections1–2 as an input, not
as a request to reconstruct the whole historical surface geometry. They
supply an actual cycle Theta_N, the two specified Hodge tensor terms and
Gram4096I. In the new proof all fixed maps and projectors are defined over
K because zeta8 and h=zeta8-zeta8³ are supplied; the pointed elliptic
projector has a K-rational point. A Gram matrix alone is not used to infer
this field of definition.

The normalization formula is birational, not a hidden degree-two map.
Writing x0=D/ell² and y0=Y/ell³ yields y0²=x0³-x0 and
`q=y0/(sqrt2 x0), R=(x0²+1)/(2x0)`. Its inverse is
`x0=R+q², y0=sqrt2 q(R+q²)`. I independently checked these identities and
`R²-q⁴=1` symbolically. The differential is
`dq/R=ell D'/(hY) dx=(lambda ell/h) dx/y`, so the degree of the supplied
quotient map is unchanged. Its poles extend on the smooth projective curves.

Replacing ell by i^a ell gives exactly `(q,R)->(i^-a q,i^-2a R)`.
Thus the holomorphic factor transforms by i^a and the antiholomorphic
factor by i^-a. With the inherited two Hodge tensor terms this produces
the asserted action G^(-a-b), with G=[[0,-1],[1,0]], rather than an action
chosen merely to preserve the Gram. The finite flat product pullback has
degree d_s d_t and scales the Gram by exactly that degree. The old
degree64 native resolution is explicitly absent from this changed receiver.

## 2. Trace sufficiency and intersection-degree necessity

The averaging identity is valid on rational Chow groups because the
base-changed finite Galois extension splits into its automorphism graphs.
Consequently pushforward divided by[L:E] supplies an E-cycle with the
desired class whenever the product-root character is trivial on Gal(L/E).
This only needs equality of cohomology classes of the conjugates, not
equality of the original Chow generators.

The stronger obstruction to every alternative E-representative is also
sound. If D is E-defined, applying sigma to the algebraic intersection
cycle preserves its degree and keeps D fixed. For v=(a,b) in the marked
span and Gram mI this says `v^t mI A_sigma=v^t mI`. Since each A_sigma is
orthogonal, v is fixed by A_sigma. This avoids assigning a nonexistent
canonical Betti action to arbitrary field automorphisms.

Independent matrix calculations give
`det(G-I)=2, det(G²-I)=4, det(G³-I)=2`; hence no nonidentity power fixes a
nonzero rational vector. The full character sum is zero. Its kernel is
exactly the stabilizer of beta=ell_s ell_t, so the fixed-field theorem gives
the minimal intermediate field K(beta), independently of which nonzero
rational combination is selected. The zero vector is correctly exempted.

I also checked the arithmetic arguments for the displayed sign and
order-four pilots. In a quadratic real field, the negative norms used in
the proof remain negative after multiplication by the relevant square-class
representatives; hence the claimed square exclusions follow. Because mu4
is in K, adjoining a fourth root has a Galois group contained in mu4; a
degree-two subgroup would fix ell² and contradict nonsquareness. These are
actual field arguments, not a numerical polynomial-degree heuristic.

Retained limitations: F is minimal among intermediate fields of the supplied
L/K; rational cycle coefficients do not mean definition over Q; homologically
zero trace need not vanish in Chow; and the degree16 native curve channels
and their additional normalization fields are not transported by this proof.

## 3. Endpoint contraction and the active differential

The CDGA A and endpoint B are legitimate: dy=x preserves x³=0, and the
graded Leibniz rule annihilates y². The path condition is closed under both
product and differential. Odd zero-forms must vanish at both endpoints;
the primitive in H has exactly that property. The sign(-1)^|a| in H makes
the coefficient-differential terms cancel, leaving id-ip. Thus the argument
is not merely a zero-differential interval contraction with unused labels.

I independently assembled the twelve-column cone differential: it has rank3
and square zero. The displayed cycle representatives have degrees0,2,2,4,4,6.
The product calculations agree with r²=R,s²=S,rs=0,rR=z,sS=-z. A direct
path check verifies the signed relation
`D(-xy t(1-t))=Cc²-X Cc` for `Cc=x(1-t)+y dt`.

Only three selected odd cubic/naturality probes were run, including phi=t³
and phi=3t/2-t²/2 beyond the receipt's three displayed choices. They retain
`b3(yu,e0,u)=yu/6`, zero coderivation defect and the stated pullback relation
for the inclusion. These are local sign checks, not an all-arity proof.
All-arity authority remains the written contraction and signed tree argument;
the executable's bounded arity is not promoted to universal evidence.

## 4. Filtered formality and the separate geometric arrow

The regular sequence proof is correct: X³ is regular in Q[X,Cc], and
Cc²-XCc is monic as a polynomial in Cc over Q[X]/X³. Its two-generator
Koszul CDGA has precisely the claimed six-dimensional cohomology R0.
The map K→P checks both generator differentials and sends its cohomology
basis to the native six classes by X=r+s,Cc=r. I also checked the alternate
generators v=-b and w=a-3Xv: dv=rs and dw=r³+s³. Weight homogeneity then
upgrades the quasi-isomorphisms to the separate W/F associated gradeds;
it is not a claim of a geometric mixed-Hodge comparison.

The projective-bundle normalization was checked against the primary
[quotient-line convention and pushforward formula](https://stacks.math.columbia.edu/tag/02TV)
and [Chern relation](https://stacks.math.columbia.edu/tag/0FI4).
For O⊕O(1), these give c²-xc=0 and integral x²c=1. Thus r=c,s=x-c have
cubic integrals1,-1. No guessed connected-sum orientation is needed.

The real de Rham arrow also has actual data. With theta=eta²-omega eta
closed and exact, compact Riemannian Hodge decomposition gives
`theta=d d*G(theta)`: its harmonic projection is zero and dG(theta)=0.
This is precisely the exact-form step in DGMS(5.13), p266, checked in the
[author-hosted primary paper](https://www.math.stonybrook.edu/~dennis/publications/PDF/DS-pub-0024.pdf).
The arrow X,Cc,a,b→omega,eta,0,d*G(theta) is therefore a CDGA map. Since
x,c generate the projective-bundle cohomology, it is a real quasi-isomorphism.
The proof correctly does not claim this Green-operator map preserves W/F,
rational structure, endpoint comparison maps or geometric DB data.

## Bounds and handoff

Read-only mathematical review, selected exact algebraic checks, and direct
primary-source normalization checks ran. No broad-suite rerun, atlas write,
proof promotion or source-mirror change occurred. The nine final file pins
identify precisely what was reviewed; later edits require a typed follow-up,
not retrospective widening of this receipt. Main adjudication remains open.
