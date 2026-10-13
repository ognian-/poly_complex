# Theory395 geometry: actual cycles, local coefficients and simultaneous guards

This packet is advisory. It starts from pushed `85c642d686c19d411b3c3d464a3ed0ca7cc70ce0`, after the frozen blind packet. The current twenty tests and all 590 owned binding predicates remain visible. These are written mathematical arguments with exact finite checks, not Lean proofs or native atlas promotions. Search is advisory and the original benchmark receivers stay distinct.

## 50, 57 and 68: new actual prime11 and prime13 Chow targets

On the actual C_r: y²=x^r−1 over F9, for r=11 or13, choose i²=−1 and P=(0,i). At P the function y−i vanishes to order r; its only pole is the order-r pole at infinity. Thus div(y−i)=r(P−infinity). The class u=[P−infinity] is nonzero in the Jacobian: a principal divisor of degree-one difference would give a degree-one map of the positive-genus curve to P1. Since r is prime, u has exact order r. The actual Mumford representations and their r-multiples are checked independently in Sage.

Push the displayed principal divisor along the origin-normalized Abel embedding C→J. This proves r([u]−[0])=0 in integral CH0(J), a stronger statement than point torsion alone. Pontryagin multiplication by the actual Abel curve gives the actual class Delta_u=T_u C−C in CH1(J), killed by r. Its nonvanishing is checked by a separate cycle detector. For the principal theta divisor, the Abel–Jacobi calculation is

Alb(Theta·Delta_u)=(g−1)u.

Indeed translating the intersection contributes g u, and restriction of the theta-translation difference to C contributes −u. The retained principal polarization fixes this sign; reversing the Abel convention reverses both identifications and preserves nonvanishing. The multipliers are4 and5 for g=5 and6, respectively, hence are units modulo11 and13. Delta_u therefore has exact order11 or13 in integral CH1. Translation preserves every divisor intersection number, so the two cycles have equal complete25 or18 functional vectors. Pushing the C13 difference into J13×J11 gives a difference of exact order13 with all43 functionals equal, since projection back to J13 recovers it.

These classes are outside the old2/67-primary subgroups. They are F9-defined. The separate principal divisor div(x)=P+Pbar−2 infinity proves [u]+[−u]−2[0]=0 in CH0, so Frobenius3 acts on Delta_u by −1 and its F9/F3 trace is zero. No new F3 cycle results from that trace. These torsion classes vanish in rational Chow and in rational cohomology. They do not give a characteristic-zero H1 map, a CM15 surface map or the missing switch. Classification of all translates by u would require additional same-prime Pontryagin relations and is not claimed.

## 69: all F3 elliptic retracts of the current type are obstructed

The actual J7[2] is the even branch-divisor module. Eliminate the root1 generator using the unique relation among the seven finite branch points. The remaining six roots form a six-cycle under Frobenius3, since3 has order6 modulo7. In that basis delta7=[(1,0)−infinity] is the all-ones vector. The exact module is

F2[T]/((T+1)²) plus F2[T]/(q²), q=T²+T+1.

The q² factor is indecomposable; q has rank2 on it. The all-ones vector is the nonzero invariant in the two-dimensional (T+1)² factor.

Suppose actual F3 maps f:E→J7 and psi:J7→E had odd degree for psi f and killed delta7. Their mod2 maps would split E[2] off J7[2]. Rational Frobenius restricts E to the three elliptic isogeny factors T²+3, T²−3T+3 and T²+3T+3. The latter two have mod2 module F2[T]/q, which cannot split off F2[T]/q². For the trace-zero factor, any two-dimensional direct summand is the entire (T+1)²-primary part; its projection cannot kill its nonzero delta7. This proves no such F3 elliptic retract exists.

This is stronger than the old nonunit-resultant observation: it uses the actual integral torsion representation and excludes the whole elliptic retraction method over F3. It does not exclude other integral Chow constructions, prove failure of descent of every F9 cycle, provide isogeny equations, or compute full NS40. The existing F9 degree-one pair remains valid.

## 15 and31: integral cubic relations and an actual characteristic3 differential marking

For the actual J11³ over F243, take q1=id, q2=zeta and q3=2id+zeta². The theorem of the cube, pulled back along (q1,q2,q3), gives the integral rigidified Picard identity

sum over S⊆{1,2,3} of (−1)^(3−|S|) m_S^*D =0,

where m_S is the sum of the designated component homomorphisms. This applies to every actual line bundle D, including all25 marked divisor classes. The exact bilinear matrix cancellation is checked for mixed maps; the theorem supplies the actual line-bundle relation and its rigidification. No division by2,3 or11 is used. This is a third-order compiler relation beyond the prior two-variable plus/minus relation. Original higher-product identification remains required.

For C11/F3, the actual five holomorphic forms omega_j=x^(j−1)dx/y have Cartier matrix H_ij=[x^(3i−j)](x^11−1). It sends omega3→−omega1→−omega4→−omega5→0 and kills omega2. Its successive ranks are3,2,1,0; the a-number is2 and the p-rank is0. This is an actual characteristic3 differential marking, not an arbitrary compatible matrix. Cartier is inverse-Frobenius semilinear after field extension. The full integral crystalline F,V lattice, complementary de Rham forms, cup marking and original Betti comparison remain missing.

## 17: the surviving depth-two character is now an actual local character

Use the actual integral rank32 Lie lattice L and the independently checked nonzero coinvariant functional lambda:L/5L→F5. Choose a displayed basis vector X with lambda(X)=1. In the complete5-adic SU(H), exp(25X) exists and has reduction I+25X modulo125. Exact checks verify the defining H-unitarity and determinant equations modulo125.

On K2=exp(25L), define chi(exp(25Y))=zeta5^(lambda(Y) mod5). BCH commutators have valuation at least4, so dividing the logarithm by25 makes the coordinate additive modulo5. This is an actual nontrivial character of K2, with explicitly listed values on five powers of exp(25X), trivial on K3. The inherited actual34 conjugation matrices preserve it because lambda annihilates their Ad−I images. This realizes the previously merely allowed residual coordinate.

It is not claimed to extend to full K0, or to be the ratio of the original honest Weil splittings. The exact source distinguishes an honest finite-adelic unitary action from a bare metaplectic lift and retains the latter's scalar. The current original chart still lacks the explicit identification with this honest action; the Betti/Hecke/filter input and four rational surface H1 maps remain unsupplied. Those maps are separate from this local character.

## 18: actual isolated harmonic fibres and their two CM factors

Consider every normalized curve C_ab: y^19=x^b(x²−1)^a, with a,b and −2a−b nonzero modulo19. There are306 ordered pairs. This is an isolated harmonic four-branch configuration, different from the generic family monodromy question already settled. The actual involution tau(x,y)=(−x,(−1)^b y) has quotient coordinates u=x²,z=y/x^b and equation z^19=u^(−9b)(u−1)^a. The quotient has genus9; the original curve has genus18 and its Prym also has dimension9.

The degree19 deck action gives each rational factor a faithful Q(zeta19) action of the full required dimension, hence two actual CM factors. The three quotient exponents are (10b,a,−10b−a) modulo19. For a branch tuple e, the dimension of character k is −1+sum_i{−k e_i/19}. Subtracting the quotient dimensions from those of the four-branch curve gives the Prym type. Exact integer enumeration checks all306 pairs and all18 Galois relabelings. Neither factor ever has the prescribed primitive type {1,2,4,5,7,8,9,13,16}.

Thus the harmonic isolated donor class gives actual new CM factors but no deck-equivariant weight-one map with the required type, including conjugate deck labeling. This does not exclude other isolated algebraic fibres or non-equivariant donor mechanisms. The previous nonsemiample Hodge bundle is an input and is not re-counted as a new result. The original same-surface mixed class and noncomponentwise H1/cup map remain required.

## 23 and29: a primitive lattice made from actual literal K3 curves

Work on the literal smooth double sextic v²=x(x−1)(x−2)(x−3)(x−4)−u6, with sigma:u→zeta3 u. For a=0,...,4 there are actual smooth rational curves C_a^±: x=a,v=±i u³. Their self-intersections are−2. Two distinct curves with the same sign meet transversely at the corresponding infinity point, giving intersection1. Opposite signs for the same a have local equations v=±i u³ and meet to order3; opposite signs with different a are disjoint. These assertions are local intersection computations on the smooth surface, not inferred from a desired Gram matrix.

The five sums C_a^++C_a^- are all the pullback H of a line in P2. The six actual classes H,C_0^+,...,C_4^+ have Gram matrix H²=2, H.C_a^+=1 and C_a^+.C_b^+=1−3delta_ab. Its determinant is−81 and Smith invariants are1,1,3,3,3,3. The inverse Gram matrix gives the complete dual coordinates in these actual classes.

The fixed locus is the smooth genus2 curve u=0 and exactly the two infinity points (x',w,v')=(0,0,±i). The holomorphic2-form is multiplied by zeta3. Topological Lefschetz gives invariant rank6. Artebani–Sarti's Theorem1.4 and Corollary2.7 give primitive3-elementary invariants with m=8 and a=m−2g=4. Therefore the full invariant lattice has discriminant81. The displayed six classes have the same rank and discriminant, so their index in that primitive lattice is1. This is an actual integral geometric marking of the invariant lattice, including its3-primary discriminant coordinates.

Primary source: [Artebani–Sarti, Non-symplectic automorphisms of order3 on K3 surfaces](https://sarti.pages.math.cnrs.fr/home/auto3_25gen.pdf), Theorem1.4 and Corollary2.7. Its literal hypotheses are checked above; the local PDF digest is pinned.

This does not identify the rank16 orthogonal-complement generators, an ordered KS normalization or the original abstract quotient generators. The ten displayed curves contain at most two pairwise disjoint members; the entire rank6 invariant lattice cannot contain a rank16 Kummer configuration. Thus any non-induced Kummer construction must supply genuinely new non-invariant cycles. Non-induced automorphisms and unmarked maps remain open; the prior affine-induced fixed-rank10 obstruction is retained as an input.

## 24 and32: all graph kernels fail the simultaneous source predicates

The old low-Ext graph example was a useful partial. The new argument excludes a whole proposed repair class on any smooth projective complex K3, including the original one if identified.

No morphism from an abelian variety A can dominate a K3 S. Otherwise f^*omega_S is a nonzero translation-invariant2-form. Its rank is2 everywhere, forcing df to have rank2 everywhere. The connected fibre tangents are one constant linear subspace; compact fibres are translates of a fixed subtorus. The quotient abelian surface would cover S by a finite etale map. This contradicts simple connectivity of a K3. Hence the image of any nonconstant such morphism is a curve.

A graph kernel O_Graph(f) therefore has only one K3 divisor coefficient and zero transcendental tau. To span18 independent K3 coefficients with a direct sum of graph kernels needs at least18 summands. For each summand, H²(O_B) injects into its Ext²: the scalar cohomology action has a retraction under Rp_B*, because Rp_B*O_Graph(f)=O_B. On B=E0^512 this contributes binomial(512,2)=130816. Direct sums keep each diagonal Ext block, so Ext² is at least2354688, above523779. Thus no direct sum of graph kernels can satisfy full18/nonzero-tau/low-Ext simultaneously. Ordered corrected-HKR contractions with the missing transcendental coefficient remain zero; multiplication by the Todd class does not create it.

General perfect kernels, nontrivial extensions and other actual source objects are not excluded. The source cap-trace theorem is used with its actual object and degree hypotheses, not as a production theorem.

## 33: the full fixed-extension quadratic block

For the literal extension receiver, H1(L) has dimension10 and the retained theta space dimension2. For any choice of basis xi_i and theta_j, the upper-right Cech entry sum t_ij xi_i theta_j defines an actual20-parameter extension family with the fixed graded line bundles. Matrix E12 squares to zero, and the linear Cech identity is preserved, so all400 ordered quadratic products in this block vanish. This includes all ten extension directions, independently of the choice of the three remaining normal lifts.

This is only the extension-direction block. The three numerical rational normal lifts have still not been chosen, and the complete mixed Atiyah/Hochschild matrix involving deformations of S, B or the graded pieces is not computed. The original full-p/nonzero-tau source object remains separate. This larger zero block must not be serialized as a complete unobstructedness theorem.

## 19: a closed producer class for cubic329 remains inside V

Let R be the sub-lambda-ring of K0(X) generated by O_X(1) and the actual scroll sheaf i_*O_S. The truncated Chern character has ch0 scalar, ch1 a multiple of h, and ch2 in span_Q{h²,[S]}. This property is preserved under sums, products and duals; Adams operations multiply ch_j by k^j, and the universal exterior-power identities preserve the same property over Q. Therefore every codimension2 Thom–Porteous class constructed from actual bundles in R lies in V. This includes recursively composed variants of the current tangent/scroll constructions, not just another isolated failed surface.

The actual source ordered amplification requires a nonzero initial complementary class. Rational cycle-span descent cannot enlarge the proven rational span. A bundle outside this K0 producer class or an unrelated cycle is still needed. This is not a theorem that every algebraic cycle lies in V, and no benchmark closes.

## 21: conductor gluing kills the normalization torsion

Stabilize the fixed banana curve by contracting its rational bridge, giving the irreducible nodal genus2 curve E/(p~q). Its compactified Jacobian has normalization P(O⊕M) over Pic^d(E), where M is the actual order2 line from m=p−q. The conductor identifies s_infinity(b) with s_0(b+m). The fibre rational function z gives s_infinity(b)−s_0(b)=div(z). After pushing this equivalence to the compactified Jacobian, [s_0(b+m)]−[s_0(b)]=0.

Under the projective-bundle identification of CH0, the previous class xi²=xi c1(M) represents exactly the degree-zero class m. The displayed conductor relation therefore kills its push. It was nonzero of order2 on the normalization; it becomes zero after the actual fixed-curve gluing. Both endpoints are essential. This does not perform the universal marked/unmarked stack push or erase its stabilizers, conductor normals and rational-tail cross term.

## 22: an effective semistable log-CY repair on the changed residue open

For the five punctures0,t,2,3,infinity, replace the old equal weights by1/2,1/2,1/3,1/3,1/3. They sum to2. On blowing up the total-space collision D0∩Dt, the crepant exceptional coefficient is1/2+1/2−1=0, so it is effective. The central main P1 carries the last three boundaries plus the conductor, degree1+1=2. The exceptional P1 carries the two half-weight boundaries plus the conductor, again degree2. Taking the product with the two toric P1 factors gives an actual effective semistable log-CY compactification of this changed open.

The sharp compatibility is w0+wt=1: total-space crepant effectivity requires at least1, while the merged boundary's log canonicity requires at most1. This repairs the previous negative exceptional coefficient without changing the open. It does not identify the original84/95 marked source, its filtered residue/MHS comparison, or the separate elliptic-base Rees family. It also does not assert the blowup boundary is ample on every fibre; the source support lemma's ample hypotheses cannot be silently transferred to the crepant model.

## 20: the exact missing disk-frame producer

The rigidified conic model admits every positive real scalar automorphism lambda I of omega⊕omega. It commutes with the exchange real structure and preserves the base, plumbing, degrees and the existence of the model Serre-trace identification, but multiplies the chosen comparison determinant by lambda². Controls lambda1 and2 have determinants1 and4. Thus the actual Blaschke-normal-to-model bundle map, in the retained boundary/Fourier normalization, is a required input; equal bundle degrees and the model residue calculation do not determine its scalar.

This is a precise producer ambiguity, not a computed original scalar. All six same-energy contributions, coherent perturbations and the source closed/connected/spin/fixed-locus guards remain pending.

## 47: an optimal index2 correspondence within the norm class

A seeded240-candidate search constructs actual integral F2 correspondences N=M+SMA between the retained Hermitian surface Picard lattice and the actual E² NS lattice. Each integer M is realized over F4 by divisor products using the unimodular source dual basis, and corestriction gives N over F2. The new displayed rank6 matrix has Smith image invariants1,1,1,1,1,2, improving the prior index8. Its kernel is a different primitive sign line.

There is also an exact optimality proof for this producer class. Direct lattice computation gives target Tate H0=(Z/2)². Every norm map induces zero on Tate H0. If such a rank6 map were surjective, its rank1 kernel would be the sign representation by the actual rational eigenspace dimensions. The Tate exact sequence would inject (Z/2)² into H1(sign lattice)=Z/2, impossible. The exhibited index2 map attains this lower bound. This says nothing about all F2 cycles outside the norm class, the intended original receiver, H1 maps (this divisor correspondence acts by zero there), or the separate characteristic3 bridge.

## 43 and51: prime5 retains one choice and rejects the other

The actual order5 connecting subgroup has the exact presentation Z --5→ Z. Tensoring with Z5 retains its Z/5 cokernel; tensoring with Q kills it. On the actual swapped H1 lattice, (I+swap)/2 is integral over Z5 and fixes the diagonal order5 subgroup; the explicit modulo25 matrix is checked. However the root rank14 NS projector has proven necessary denominator10, so its prescribed action cannot be integral over Z5. The displayed Chow denominator330 remains a separate sufficient denominator, not a minimum.

Thus a prime5 coefficient adapter can retain the connecting class and the H1 half-swap but cannot simultaneously realize that particular NS retraction. The characteristic3 Cartier component kills the order5 class and is only complementary information. An actual original coefficient-chain/state comparison, or a changed NS action, remains necessary. No H1 or NS projector is substituted for the other.

## 22, source2 and Cantor–Haar: derived descent sees the integral gluing

The actual quadratic normalized Rees family has the inherited rank4 H1 descent involution swapping its two rank2 blocks. As an integral C2 module this is Z[C2]^2. The sum/detail matrix [[I,I],[I,−I]] has determinant4 and cokernel(Z/2)^2. It diagonalizes the involution over Q, but its eigenlattice is a proper integral sublattice.

The positive-degree group-cochain complex alternates S−I and1+S. Exact lattice checks give ker(S−I)=im(1+S) and ker(1+S)=im(S−I), so all positive group cohomology of this actual H1 module vanishes. On the false replacement Z_triv² plus Z_sign², the same computation gives(Z/2)^2 in every positive degree, alternating between the sign and trivial summands. The apparent torsion would therefore be an artifact of dropping the integral gluing.

This is a precise geometric derived-descent instance of the Cantor–Haar average/detail determinant obstruction. It does not compute the entire nearby-cycle object: H0, H2, branch supports and the supported multiplicities2,1,1 remain additional inputs. The original84/95 same-open and filtered comparison remains separate. The successor should preserve this integral extension while building the full nearby-cycle complex, and test any scale decomposition against the same lattice guard.
