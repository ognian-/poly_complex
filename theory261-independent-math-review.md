# Theory261 — independent CM, character and general Roos review

This fresh review inspected only the named mathematical notes and CM/lattice
receivers. It did not inspect the new search implementation, tests or design.
All conclusions remain advisory to main integration; automatic promotions
are zero. The review separates proofs from bounded computational checks.

## CM elliptic powers: the all-n proof is valid

For the chosen oriented lattice, the graph of multiplication by i has normal
forms a_k+b_j and b_k-a_j. Their product is
H_j+H_k+a_j a_k+b_j b_k. The diagonal similarly has class
H_j+H_k-a_j b_k+b_j a_k. Thus the stated C and D recipes have the stated
signs and are actual integral algebraic divisor combinations. The affine
automorphism (-x,i y) extends to the projective elliptic curve and fixes its
origin, so its graph is not merely a cohomological label.

Independently expanding z_j bar(z_k) gives D_jk-i C_jk, and reversing j,k
gives -D_jk-i C_jk. Each H_j is a nonzero scalar multiple of
z_j bar(z_j). These classes therefore span H^(1,1) after scalar extension.
Every balanced exterior monomial with p holomorphic and p antiholomorphic
factors is a signed product of p mixed terms. No restriction on overlaps
between the two index sets is needed: a holomorphic and antiholomorphic
factor from the same elliptic factor are independent one-forms.

For clarity on rational descent, let V_Q be the rational span of the actual
divisor products and W_Q the rational Hodge subspace. Then V_Q is contained
in W_Q, while dim(V_Q)=binomial(n,p)^2 from its complex span. As W_Q is a
Q-subspace of the finite-dimensional rational cohomology, complexification
is injective; its image lies in H^(p,p), of that same dimension. Hence
V_Q=W_Q. This is valid for every n and p, independent of the bounded code.
It does not claim individual complex z-monomials are rational, nor integral
saturation, Chow injectivity or effective representatives.

The code's operator is the degree-zero DERIVATION J(a)=b, J(b)=-a,
not simply the exterior action of the finite order-four automorphism.
Its eigenvalue on H^(r,s) is i(s-r), so its kernel in degree 2p is exactly
H^(p,p). This distinction is essential: on E^4 a (4,0) form is fixed by
the finite order-four action but has nonzero J eigenvalue. Replacing the
derivation by finite automorphism invariance would be a false Hodge test.

Fresh bounded evaluation of all allowed n,p produced dimensions
1,1; 1,4,1; 1,9,9,1; and 1,16,36,16,1 for n=1,2,3,4 respectively.
The general proof does not derive its quantifier from these examples.

## Character stabilizers: integral support is the right datum

After splitting the two norm-one tori, the actual primitive diagonal has
the two nonzero components z_1 bar(z_2) and z_2 bar(z_1), with characters
(1,-1) and (-1,1). Their equations cut out t_1=t_2. Scaling the whole
nonzero cycle class by two scales both components and changes neither
support nor stabilizer. Replacing the characters by their doubles instead
cuts out (t_1/t_2)^2=1 and leaves a mu_2 quotient. The two operations are
not identified by the native construction.

For a saturated K in M and supported-character lattice L contained in K,
the common stabilizer is ann(L), the connected target is ann(K), and the
character group of their quotient is K/L. Smith torsion and free rank
therefore have exactly the stated diagonalizable-group interpretation in
characteristic zero. In the receiver, K and the restriction are in named
ambient coordinates; raw weights are first converted by B. Primitivity plus
the correct rank and annihilation indeed proves that the supplied K is the
full integral kernel. A finite-index lattice of cycle classes is not thereby
an obstruction to rational algebraicity.

This review checked the arithmetic/type argument. It did not independently
read Li's source or certify all source-side Frobenius/Tannakian hypotheses;
those remain separate source-scoped responsibilities.

## General Roos correction: the minus sign is necessary

Use cochain degrees and R(C)^q=C^q plus C^(q-1). With Delta=1-F,
D=[[d,0],[Delta,-d]], normalized stage maps satisfy
pi=1, 1-ip=ds+sd, ps=si=s^2=0. Direct matrix multiplication gives

    I=[[i,0],[-sFi,i]], P=[[p,0],[pFs,p]], PI=1.

The inclusion and projection chain-map identities use dF=Fd and the
displayed contraction identities; they do not require sF=Fs. With
K0=diag(s,-s), the lower-left entry of DK0+K0D is sF-Fs. Subtracting the
lower-left entry sFip-ipFs of 1-IP gives

    sF(1-ip)-(1-ip)Fs = sFs d-dsFs.

A lower-left entry B in K contributes -dB+Bd. Consequently B=-sFs
cancels the defect; B=+sFs doubles it. The remaining blocks already agree.
The identities KI=PK=K^2=0 then use only ps=si=s^2=0. All maps have the
correct total degree, including degree -2 for B. This proves the general
graded algebraic statement, not just the two-term graph case.

### Independent three-term example

At each stage take C^0=<a>, C^1=<b,c,h>, C^2=<e>, with
da=b, dc=e and all other differentials zero. Let H^1=<h>, with evident
inclusion/projection, s(b)=a, s(e)=c and other s-values zero. This is an
actual normalized contraction. Choose a bonding map

    F0=[1], F1=[[1,1,2],[0,1,0],[0,3,1]], F2=[1].

It is a cochain map. Here sFs(e)=a, sFi(h)=2a and pFs(e)=3h: all three
lower-left corrections are genuinely tested. In a two-stage tower, source
stage 1 maps to target stage 0. For x=c at source stage 1, the diagonal-only
homotopy identity has extra lower component +a at target stage 0. For x=e
it has extra lower component -b. The corrected identity has zero defect.
The wrong positive sign yields twice both defects.

The pure-standard-library test file constructs all matrices independently,
without importing a campaign receiver. Five tests check the stage
contractions, chain maps, all normalized SDR identities, two nonzero defect
coordinates, the wrong-sign control, and an sFs=0 control. Two additional
bonds with different integral coefficients prevent reliance on one
endomorphism. Finite towers continue by zero; these checks do not promote
a finite prefix into all-stage infinite data.

The all-stage theorem is justified by the direct componentwise proof: the
two Roos columns involve finitely many adjacent-stage compositions in each
component. Ordinary inverse limits and native completed/solid categories
remain separate. The existing implemented graph receiver is still two-term;
the new test is not a general graded production binding.

## Implementation finding and resolution

The initial cm-cycle-synthesis output shared its nested divisor-product
lists and divisor_recipes dictionary with the cached build result. Mutating
a returned recipe then corrupted the next synthesis's geometric description
while reconstruction_exact remained true. This was reproduced in a fresh
process and reported to the integrator; it did not invalidate the theorem.

The integrator changed synthesis to detach the returned data and appended
the implementation freeze correction before heldout authoring. This review
repeated the mutation experiment after the fix: a second n=1,p=1 synthesis
again returned the original H1 product and origin-divisor recipe. The
cache-isolation check now passes. No code outside this review's owned test
file was edited by this reviewer.

## Verdict and bounds

No mathematical error was found in the three reviewed theorem statements.
The corrected synthesis ownership bug was the substantive implementation
finding. The new three-term control independently verifies that removing
the graph-degree restriction genuinely requires the stated -sFs term.
All conclusions retain rational/integral, actual-cycle/weight-support,
finite-check/all-stage, and algebraic/native-completed boundaries.

## Reviewed byte pins

These identify the reviewed versions, not a request to freeze later ontology.

| Artifact | SHA-256 |
| --- | --- |
| theory261-cm-cycle-theorem.md | 6ee747b298f973990e921215d86965db73fcab3e0bc6a57fcafe7ed36eabc5c7 |
| apoly/theory261_cm_cycles.py, after cache correction | 911362d2a08a9ca6c9cfd3409c05d5b4378a4d7c09a391a36698f4ed717e2206 |
| theory261-character-stabilizers.md | 140547e83ba4097afb6c8a500bdbb0dd9934b8e8439c0269c072f35355fe9ed5 |
| apoly/theory261_lattices.py | 15ba452a2da46eb89876dc16dc6834b470b62b6ec9e3a20917b96d3a7a41663a |
| theory261-general-roos-transfer.md | 769472e37033ffdada350f9712deba147e903ae9b46de78706a190625a89b62c |
| tests/test_theory261_general_roos.py | 65fee2ae1c329288cd4c7e46f427f9104ad580b0e8cabe93508f78bf15bf3cc1 |
