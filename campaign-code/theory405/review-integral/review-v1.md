# Independent review of the Theory405 integral and history lane

This packet reviews the 34 proposed records. It is advisory: the root remains the promotion boundary. Producer files remain unchanged. Repeated ordinal consumers are one mathematical family, not independent experiments. The review found two necessary qualifications and repaired the executable initialization issue in an append-only revision.

## Required corrections

### Source-machine initialization and execution boundary

The sealed v1 transducer starts with a left sentinel at position −1. The actual OAI `FiniteMachine.initialConfiguration` puts input at nonnegative positions and leaves every negative position blank. Consequently the old trace was a finite-tape transducer trace but did not literally start from that source configuration.

The review-owned `binary_filter_machine_v2.py` starts at head 0 with every negative cell blank. Its first transition preserves the first input symbol and moves left. Its second transition checks the blank, writes the sentinel, and returns right in the first scan state. All subsequent transitions reproduce v1. Positive, changed, and eight-step runs take 218, 290, and 1046 transitions, exactly two more than the sealed traces. A different one-block/maximal-admitted-count input passes in 370 transitions. Seven hostile cases and two public CLI tests pass. A preinstalled negative sentinel is explicitly rejected by the startup guard.

The alphabet is explicitly encoded in base four from the finite tuple of track symbols. Control states are encoded as two startup states followed by stagewise mixed-radix bounded-carry states, one rewind state per stage, and a halt state. Thus this is an intensional finite transition function with a literal finite input word, not an assumption of a preinitialized negative tape. No Lean kernel check or original seven-rule recorder admission is claimed.

The tape computes integer filter counts, next counts, coarse next counts and initial mass. Reference validation and conversion of those counts to reduced rational posterior/history/next-law strings happen on the host. Calling the latter rational arithmetic an executed tape subprogram would overstate the result. The public input retains counts bounded by 10^6 and histories of length at most eight. The fixed-matrix carry argument concerns bit-length scans; it is not unrestricted public execution or a general arithmetic complexity theorem.

### Q8 variance and cohomological indexing

The literal nine-dimensional operand is **H_2(N,Z)=ker(R)**. It is constructed from relation-disk chains, hence is homology with a covariant action. The direct bar computation establishes **H^1(Q8,H_2(N,Z))=0**. The producer's unsuperscripted `H2` and `Hn` must not identify that lattice with the full H^2(N,Z), or identify H^2(BQ8,Z) with H_2(BQ8,Z).

There is a valid explicit adapter to the positive-degree cohomological LHS terms. The original relation matrix has H_1(N,Z)=C5⊕C5⊕C15. Equivariant universal coefficients give

    0 → Ext^1_Z(H_1(N,Z),Z) → H^2(N,Z) → Hom_Z(H_2(N,Z),Z) → 0.

The torsion kernel has exponent 15. Multiplication by |Q8|=8 is invertible on it, with inverse 2 modulo 15, so the averaging homotopy kills its positive Q8 cohomology. For p>0 the long exact sequence identifies H^p(Q8,H^2(N,Z)) with the cohomology of the dual lattice. If P is the saved unimodular permutation basis for H_2, then P^{-t} is a unimodular dual basis; direct computation checks that every contragredient action is the same permutation action in this basis. The two permutation blocks and one trivial block are therefore self-dual integrally.

Shapiro then gives, for the cohomological LHS coefficient operand and p>0,

    p=1: 0; p=2: (Z/2)^4; p=3: 0; p=4: Z/2⊕Z/2⊕Z/8,

with positive-degree four-periodicity. For the trivial quaternion block, the S^3/Q8 Gysin sequence has the degree-eight covering map in top degree; it yields H^2(BQ8,Z)=C2^2, H^3(BQ8,Z)=0, H^4(BQ8,Z)=C8. These are cohomology groups. The p=0 coefficient term retains odd torsion, and original LHS differentials, generators and filtration comparisons remain uncomputed.

## Independent changed-proof reconstruction

### Work2 and the integral orbit filler

The reviewer reconstructed the actual 85-by-324 marked operator from its original operands, then checked all saved affine equalities, all box inequalities and both endpoint KKT systems exactly. The new active constraints are 111+ and 166+. The complete integer box cover has 81 sectors; each norm-one dual gives the asserted primary lower bound throughout H3 to H4. All 80 secondary support gaps were reconstructed from the older exact minimizers and multipliers. Their quadratic differences are concave and positive at both endpoints, establishing the interval claim without rerunning the search or LP solver.

The cubical boundary was independently assembled from cell addresses and orientations. It takes the 486-coordinate filler to the saved nonzero 324-coordinate coboundary, whose 85 periods vanish. Clearing the actual branch-difference denominator gives precisely that vector. The weight-preserving translation group and free orbit both have 27 elements; all translated filling identities and all 729 group compositions pass. This is an equivariant section on one free orbit. No invariant filler for a nontrivial stabilizer, global linear section, small coefficient bound, full 84-parameter fan, physical clock or geometric class map follows.

### Uniform integral signed first syzygies

Write A_d:F_d→S_d for the five literal left relations in the skew polynomial ring S over Z, and K_d=ker A_d. Every degree at least four monomial has a square factor, so the three square relations supply a unit integral preimage of every monomial in that degree.

For d≥6, split a vector z∈K_d by its first variable as z=Σ_u u w_u. Then Σ_u u A_{d−1}(w_u)=0. For each total monomial, choose one occurring variable p. Eliminate every other component u using the relation

    u(p f)+p(u f)=0,

where f is an integral preimage under A_{d−2} of the remaining degree-(d−2) monomial. The sign is forced by up=−pu. Subtract the corresponding pair from w_u and w_p. This changes no total vector and kills the noncanonical image component. The remaining canonical image component vanishes because the total image is zero. Every w_u now lies in K_{d−1}. This proves K_d=xK_{d−1}+yK_{d−1}+zK_{d−1} over Z for every d≥6, without dividing by source field coefficients.

The reviewer independently rebuilt the literal signed relation matrices and unit-pivot kernel bases. All 447 degree-16 kernel columns lift through the saved 600-by-1167 first map. Its columns agree with the independently rebuilt degree-15 lifts. The first uniform degree d=6 was separately checked to have saturated image. An initial general-purpose large saturation call was interrupted; the successful check uses explicit unit pivots and the supplied integral right inverse. This is an all-degree first-generation theorem, not a full higher/minimal resolution or a geometric cell/cup adapter. Source field division remains inadmissible without this receiver-local unit argument.

### Ordinary W4

There is a short independent proof of the nine-form assertion using the already established W3 subgroup. Hesselholt's polynomial basic summands give upper orders 27,9,9,3,3,3,3,3,3 for the shifted W4 forms. The identities FdV=d and FdV^s=dV^{s−1} send them to the nine independent actual W3 generators with precisely those orders. Thus the upper bounds are attained, no extra relation can appear, and F is an isomorphism between these two finite subgroups. This avoids assuming singular V-injectivity or a new unrestricted quotient theorem. The matrices V=3I and the sparse restriction map satisfy the finite-group order guards and FV=VF=3.

For the unshifted d[e], V^3F^3[e]=27[e] and e^27=0 give 27d[e]=0; restriction to W3 proves order exactly 27. For the e^7 hostile quotient, V^3F^2[e]=9V[e] and e^9=0 kill 9dV[e], so order 27 cannot survive there. All statements remain ordinary finite Witt statements; the derived cotangent relation and Nygaard/solid comparisons remain open.

### Actual attachment coalgebra and chain projection

All 43 stored cell diagonals independently satisfy the chain, counit and strict coassociativity identities. Their underlying split is the actual completed torus attachment block, with integral Q and I; it is not the prescribed singular diagonal on all original Heisenberg attachments or a pointwise map on the full inverse-wedge carrier. Primitive sphere extension is valid in the retained wedge model with its tethers and character guards.

For each of the four DPP averages, the saved H satisfies H d0=I−J. Direct multiplication independently verifies the new E1 projection, the cochain-map identities and the explicit homotopy to the identity. Hence the six cup classes are preserved in rational cohomology. Nonunit denominators and nonzero original-metric skew defects are retained. The replacement positive metric is a different metric, and no pointwise cup multiplicativity is inferred.

### Elliptic comparison, octic excess and other adapters

The actual elliptic period formulas were reevaluated with 512-bit complex balls. Both cup determinants contain 2πi and exclude zero. Independently computed Sage/PARI period lattices identify the chosen Eplus basis by the determinant-one matrix [[1,−1],[−1,2]], and Eomega by the identity, with agreement beyond 285 bits. The independent lattice check is numerical reconstruction; the ball determinant is a certified special-function calculation. Neither computes the original Pham-to-elliptic integer marking.

The actual degree-64 resolution coordinates give generic exceptional orders 1,1,4 for the two quadrics and selected quartic on the unit-complement branch. The inverse ideal therefore contains a three-dimensional exceptional divisor, not a proper two-dimensional cycle. This validates the negative construction result; all-chart graph saturation, refined excess and 24 marked class columns remain future work.

The exact prescribed-force equations were independently differentiated, including convection and pressure. The twelve horizontal endpoint requirements have three different nonzero admissible fluxes. Full y endpoints and a common physical initialization remain unsolved. The weighted shear calculation retains the density pullback and first-order term on a coordinate strip.

The exact historical elliptic slant recovers all 714 old five-chain terms from the 29988-term seven-chain. It is a singular chain/fibre-integration statement. The chamber matrices generate all of M4, giving the stated M12-to-M162 unital divisibility obstruction after coefficient tensoring. Connected symmetric Work2 jumps have commutant I81⊗M2, while the larger block algebra remains invariant rather than fixed. The actual finite crystal projector passes CRT idempotence with denominator 9; its integral-lattice interpretation remains guarded. The residue nilpotent satisfies N²=0, so torsion-free cancellation proves the all-nonzero-iterate nonsplitting implication. Cable domain failure is for the constant-edge lift with dynamic vertex masses and its actual nonzero flux; the closed resolvent remains a legitimate input route.

## Review boundary

All 34 records may be considered with the per-ordinal qualifications, the explicit Q8 dual/UCT adapter, and the corrected machine v2 revision. No whole parent closes; no native grammar admission, formal geometric proof, original recorder realization, or LHS differential is promoted by this review. Root marking results are only typed external operands here and receive no duplicated independent-reconstruction credit.
