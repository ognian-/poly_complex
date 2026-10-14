"""Serialize root's explicit current-field decisions after independent review."""
from pathlib import Path
import argparse, json

R = Path(__file__).resolve().parents[3]
D = R / 'campaign-code/theory402'
H = D / 'root'

TITLES = {
1:'Exact next Work2 secondary branch and first active wall',
2:'Mixed-character cubical diagonal and odd-power homotopies',
3:'Geometric Laurent equivalence from completed complex to original open',
4:'Original arithmetic factor words, full coherence and cyclic transgressions',
5:'Degree-thirteen signed integral resolution and saturated kernels',
6:'Initialized twelve-component history tubes and prescribed-force obstruction',
7:'Global fixed-puncture nonlinear isotopy and full metric transport',
8:'Certified original law budget and retained source-machine lowering',
9:'Full quotient derivatives and local coupled NPT exclusion',
10:'Normalized state channel, PB core guards and Clifford central term',
11:'Forward-density event and original CIR initialization boundary',
12:'Actual strip-force seam and complete crossing projection',
13:'Gamma-power Fox-H jumps and exact perpetuity Mellin strip',
14:'Two-leg interval Stein propagation with per-leg error budget',
15:'Level-nine supersingular torsion and flat conductor modules',
16:'Completed geometric comparison with chosen cubical cup homotopies',
17:'Actual CM15 total surfaces and twelve vanishing exceptional cups',
18:'Harmonic CM19 isolated fibre and complete incompatible CM types',
19:'No algebraic planes on the literal cubic across all Grassmann cells',
20:'Hamiltonian suspension and Maslov-four geometric correspondence',
21:'Flat conductor family, collision cotangent and nearby sign',
22:'Derived supersingular transition and nonreduced collision boundary',
23:'Ordered K3 sections and primitive integral anti-lattice',
24:'Integral K3 anti-divisors and actual cone obstruction profiles',
25:'Depth-five building coefficient transport and stabilizer obstruction',
26:'Specialized singular Witt transition and explicit nilpotent inverse',
27:'Continuous specialized history inverse and original solid comparison gap',
28:'Prescribed curl and offdiagonal state-channel Schwarz defect',
29:'Pointed Poincare descent and primitive E8 anti-lattice',
30:'Pointwise forward event and retained graph posterior',
31:'Chosen all-precision Cech Frobenius and polarized cup gauge',
32:'Actual extension cones with preserved higher Chern data and nonzero Ext2',
33:'Cone and symplectic carriers versus original Atiyah response directions',
34:'Stronger original Gamma reset floor and complete modified entropy decay',
35:'Weighted production tails and bounded positive-density divergence',
36:'Original routing carrier and non-gradient prescribed force',
37:'Marked completed-to-open homotopy equivalence and analytic transport gap',
38:'Completed wedge geometry and retained clique operation addresses',
39:'Original-open residue shear and order-three splitting obstruction',
40:'Exact signed binary tapes and original unary instruction boundary',
41:'Exact Gamma-power moment boundaries and constrained-branch reopening',
42:'Actual degree-twenty-seven Artin-Schreier kernel modules',
43:'Polarized crystalline gauge and separate integral norm constraints',
44:'Shared arithmetic tape evaluation and original EML admission gap',
45:'Certified coupled nine-parameter nonstationarity box',
46:'Laurent and linking-sphere comparison with finite native operations pending',
47:'Corrected Cartier matrix and mandatory inseparability for the J7 receiver',
48:'Actual Witt two-form lifts and remaining torsion relations',
49:'Executed forward CDF and signed binary logarithm/root tapes',
50:'Integral hyperelliptic norm annihilator and CM11 Z5 equality',
51:'Chosen crystalline gauge with original coefficient/state square pending',
52:'Full ruled third jets and contragredient metric degeneration',
53:'Historical P1 ruling obstruction in the completed aspherical two-skeleton',
54:'Secondary winner through the switch with original primary ties retained',
55:'Full Work2 marked Gram and Cayley-Menger data along the new branch',
56:'Positive conditional-fibre posterior for unchanged Work2 dynamics',
57:'Direct CM11 norm equality over F243 with two-primary residual',
58:'Nonmultiplicative UCP return and exact conditional variance',
59:'Heisenberg Pauli square and charge-dependent spin trace',
60:'Original punctured-open retraction and integral staircase diagonal',
61:'Closed dynamic cable boundary with all marked currents and initial memory',
62:'Noncommutative state and RN cutoff obstruction with infinite routes open',
63:'Source finite-machine comparison and corrected pointwise event predicates',
64:'Positive spectral-subspace isometry into the full star with kernel obstruction',
65:'Fair extraction and retained diffuse event tails',
66:'Signed M6 to declared M81 state channel and depolarizing recovery',
67:'Finite state variance and building coefficient monodromy',
68:'Separated CM15, CM19 and CM11 cycle-producer tests',
69:'Actual Hermitian inseparability guard and missing mixed Hom selection',
70:'Approximate normalized-state reverse and original PB core obligation',
71:'Sharp RN cutoff commutator and original boundary centralizer',
72:'Positive lumpable Work2 generators realized by a nonlocal face metric',
73:'Full arithmetic coherence with explicit nonconstant basepoint tracks',
74:'Strict positive AF order bridge, scalar reset and action defect',
75:'Positive posterior memory, linear state lower bound and invisible cable histories',
}

ANALYTIC_NEXT = {
8:'Lower one retained signed-binary integer pair into the actual unary source-machine input, with explicit carry/address storage; then compose the corrected <= and > observers and the chosen per-leg law budget without changing physical initialization or clock.',
9:'Write the full spatial nonconstant angular generator on its actual common domain, differentiate its fixed-reference quotient including the denominator, and test a continuation outside the certified nonstationary box.',
10:'Supply the original normal state/expectation and common-core maps, then test the exact Phi/Theta depolarizing defect and the Heisenberg central term on their actual images.',
11:'Pull the corrected polynomial event back through an actual initialized zero-parameter CIR receiver, including its boundary at zero, retained source addresses and the physical observation clock.',
12:'Specify admissible original vector force, quotient seams and pressure/boundary data, then test the full vector/connection equation; the scalar crossing projection alone is insufficient.',
13:'Derive the whole-perpetuity Mellin functional relation for a supplied Gamma-power branch and compare it with the jump Fox-H Mellin transform inside the proved strip; preserve the divergent endpoint moments.',
14:'If a sum-of-leg tolerance is required, allocate it explicitly across the legs and compile the corresponding exact arithmetic stopping schedule; compare the initialized physical readout with its interval and failure budgets.',
26:'Construct the actual original coefficient transitions or a declared changed derived receiver avoiding the impossible first inverse-Frobenius root, and compute its kernel/cokernel before importing the constant-e inverse.',
27:'Build one actual continuous derived coefficient-comparison cone retaining the negative cotangent classes, and test its tensor/limit transition under the stated topology.',
30:'Compose the exact <= and > source-machine event tables with the actual source-to-native initialization map, retaining posterior history and keeping graph conditioning separate from the physical recorder.',
34:'Compare the actual original Gamma reset expectation with the fixed-B/E81 expectation through a supplied normal state map; separately test whether a stronger complete entropy constant survives that map.',
35:'Use the actual increasing unbounded rate sequence in the sparse bounded-density hostile, then establish positive-time weighted-tail control or an explicit weighted-production domain rather than assuming finite entropy supplies it.',
41:'Supply the concrete constrained score/RKHS or Fisher objective for one finite-first-moment Gamma-power branch and calculate its collision derivatives uniformly on the declared branch.',
45:'Continue the actual coupled state beyond the certified nonstationary cube while retaining a positive spectral floor; compare every candidate with the full nonconstant spatial receiver.',
49:'Lower a performed signed-binary logarithm/root tape into the original seven-rule instruction grammar, including binary-to-unary formation, shared registers, exact stopping and physical clock.',
52:'Construct the actual marked-period/cable/object map on the ruled overlaps, retaining the full third jet and connection; test a different global metric at the omitted divisor rather than extending the degenerate chosen metric by assertion.',
59:'Compute the actual geometric spin-connection correction and closed domain on the Heisenberg receiver, then compare its chargewise heat return with the prescribed vector force and separate clocks.',
62:'Test a supplied infinite-factor or nonhomomorphic normal state correspondence on actual matrix units and domains; finite divisibility and the RN cutoff result do not decide those routes.',
64:'Extend the explicit positive-spectral-subspace isometry to a declared invariant domain or quotient retaining its kernel, and test positivity/state transport separately from the signed Hilbert-space map.',
65:'Compile the corrected pointwise event and weighted fair extractor with all rejected pairs retained, and compare the actual initialized source, full-tail decoder and physical timing.',
70:'Supply the positive h, eigenvalue, invariant state and closed domain of an actual source h-transform, then test its expectation square against the exact normalized-adjoint defect.',
}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--analytic-review',required=True)
    ap.add_argument('--integral-review',required=True)
    ap.add_argument('--root-adjudicated',action='store_true')
    a=ap.parse_args();assert a.root_adjudicated
    for p in (a.analytic_review,a.integral_review):assert (R/p).is_file()
    analytic_rows=json.loads((D/'review-analytic-root/per-record-adjudications-v1.json').read_bytes())['records']
    analytic_qualifications={r['ordinal']:r['qualification_fields'] for r in analytic_rows}
    candidates={}
    for path in ['analytic/per-test-results-v1.json','geometry/per-test-results-v1.json','integral-history/proposed-records-v1.json','root/cantor-candidate-results-v1.json']:
        for r in json.loads((D/path).read_bytes())['records']:
            candidates[r['ordinal']]=r.get('statement',r.get('new_result',r.get('changed_receiver_local_result')))
    records=[]
    for n in range(1,76):
        r=dict(ordinal=n,title=TITLES[n],replace={},guards=[],additional_evidence=[])
        r['guards'] += analytic_qualifications.get(n, [])
        if n in analytic_qualifications:
            r['additional_evidence'].append('campaign-code/theory402/review-analytic-root/per-record-adjudications-v1.json')
        if n in ANALYTIC_NEXT:r['replace']['next_exact_test']=ANALYTIC_NEXT[n]
        if n in (8,11,14,30,49,63,65):
            r['guards'].append('The original prefix observer is correct only away from null endpoints. The current exact event uses F(t1)<=4/9 and t3>4/9; the corrected source-machine tables include equality and retain absorbing nonhalting reject states. Probability20/81 and tail independence are statements under the actual diffuse source law. Binary-to-unary arithmetic lowering and the physical recorder remain separate.')
            r['additional_evidence'] += ['campaign-code/theory402/review-analytic-root/pointwise-event-correction-output-v1.json']
        if n==8:
            r['replace']['statement']='For the original law, the per-leg maximum-error and aggregate-failure budget chooses161terms per independent leg,95ternarydigits and128plannedrootbits. Two deterministic outward-interval tapes execute the analytic evaluation. The corrected pointwise product-density event uses polynomial <= and > comparisons; changed arithmetic primitives run in the declared signed-binary machine.'
        if n==11:
            r['replace']['statement']='Forward observation avoids inverse-quintic evaluation. Corrected polynomial <= and > predicates give the original event exactly, while retained prefixes and tails yield its20/81 probability and independent tails under the actual diffuse product law. Changed bit-level primitives retain stopping and denominator guards.'
        if n==14:
            r['replace']['statement']='Two deterministic161-term disjoint tapes propagate through damped Stein factors at c=1/3,3/2 with outward interval denominators and coupling-to-expectation error. The supplied tolerance is per leg; the failure budget is aggregated.'
        if n==35:
            r['replace']['statement']=candidates[n]+' A new bounded faithful density has finite entropy but infinite energy and Jeffreys production for the supplied unbounded hierarchical rates; a positive reset floor does not remove that divergence.'
        if n in (15,21,22):
            r['replace']['statement']=candidates[n]+' On the actual degree-two nonfree boundary, the special derived cotangent retains one class each in degrees-1 and0, and the reduced nearby representation is the sign.'
        if n==39:
            r['replace']['statement']=candidates[n]+' The compact/residue exact sequence has a cyclic-shear equivariant splitting obstruction of exact order3; an explicit denominator3 change splits it over Z[1/3].'
            r['replace']['next_exact_test']='Carry the exact order3 retained-complement obstruction into the marked Work2/cable or filtered/nearby comparison; test an explicit integral equivariant enlargement and distinguish it from the denominator3 split.'
        if n==60:
            r['replace']['statement']=candidates[n]+' Explicit characteristic maps and80whiskered linking spheres now compose the completed K→Y homotopy equivalence with the marked Y→U equivalence on the original open.'
        if n==63:
            r['replace']['statement']=candidates[n]+' Append-only corrected finite-machine tables now realize the exact first <= and third > event predicates, including equality controls; prefix representatives remain only almost surely equivalent.'
        if n==74:
            r['replace']['statement']=candidates[n]+' On the actual scalar boundary algebra, rho_delta also commutes with the closed hierarchical generator and contracts entropy by1-delta; its identity component makes it noncompact and its RN action defect persists.'
        if n in (8,13,14,41):
            r['guards'].append('The displayed epsilon guarantee is per leg (equivalently a maximum-of-leg bound); the failure budget is aggregated. A sum-of-leg error requires a separate allocation. The two deterministic interval tapes are not empirical expectations or admission of the planned native128-bit operations.')
        if n in (10,28,58,62,66,67,70):
            r['guards'].append('The noncommutative target is the declared normalized-trace M81, not an identified original PF/H/E81 core. Phi is UCP and state preserving; Psi is a UCP left inverse that loses state, whereas the normalized adjoint Theta is state preserving with a1/27 depolarizing defect. These maps remain distinct from a5-torsion Picard or characteristic-zero cycle map.')
        if n in (4,73):
            r['guards'].append('The coherence homotopies carry the explicitly retained nonconstant basepoint tracks c(g,h). They are not homotopies fixing the basepoint; pair/triple coherence does not supply the normalized coefficient-one Q8 periodic-to-bar-to-cellular/Smith transgression.')
        if n in (3,16,37,38,46,60):
            r['guards'].append('For the saved Laurent homotopy h the exact convention is iQ+dh+hd=1. Negating h gives iQ-1=dh+hd. The geometric equivalence and marked map survive; the old displayed sign must not be used with the unnegated stored matrix.')
            r['additional_evidence'].append('campaign-code/theory402/review-integral/mathematical-review-v1.md')
        if n in (3,38,46):
            r['replace']['statement']=candidates[n]+' The actual universal-cover spherical generator i3d4 maps to the Koszul d4; together with eighty sphere summands it gives the Laurent pi3 module R^81.'
            r['guards'].append('R is the full integral Laurent group ring of Z4. Its81 spherical generators are not the84 downstairs marked periods. Addressed Moore loops, finite native operations and the original Postnikov/coefficient comparisons remain required.')
            if n==38:
                r['replace']['next_exact_test']='Address the explicit Laurent spherical generator i3d4 and the eighty sphere generators as actual Moore-loop/clique words; compare their prescribed diagonal and Postnikov operations, retaining R^81 rather than replacing it by the84 downstairs periods.'
        if n==48:
            r['guards'].append('Six displayed Witt lifts are killed by3; the remaining three are killed by9 with stated3multiples. Their exact order9 and nonzero/independent V-images are not established. Ordinary cotangent Frobenius is not a Nygaard-divided or derived de Rham-Witt transition.')
            r['additional_evidence'].append('campaign-code/theory402/review-integral/mathematical-review-v1.md')
        if n==39:
            r['additional_evidence'] += ['campaign-code/theory402/review-integral/order3-splitting-check-v1.json','campaign-code/theory402/review-integral/mathematical-review-v1.md']
        if n in (7,39):
            r['guards'].append('The nonlinear isotopy fixes the punctures and respects periodic seam identifications; it does not fix every coordinate seam hyperplane pointwise. Its constructed force is separate from the prescribed original force.')
        if n in (19,):
            r['guards'].append('The complete cover is assembled from three full graph charts and seventeen additional row-echelon cells. Earlier wording two plus eighteen is superseded. Proper specialization uses the actual literal cubic and all twenty cells; nonplane surfaces remain open.')
            r['additional_evidence'].append('campaign-code/theory402/review-geometry/plane-chart-count-qualification-v1.json')
        if n in (43,47,69):
            r['guards'].append('For the ordered basis(dx/y,x dx/y,x^2 dx/y), the Cartier matrix is [[0,0,2],[0,0,0],[0,1,0]], inverse-Frobenius semilinear; the dual Hasse-Witt matrix is its transpose. Rank2, nilpotence3 and the inseparability conclusion survive the old label correction.')
            r['additional_evidence'].append('campaign-code/theory402/review-geometry/cartier-basis-qualification-v1.json')
        if n in (15,21,22):
            r['guards'].append('The new conductor boundary a^2=lambda is a local degree-two finite flat model: special derived cotangent has H^-1 and H^0 of dimension1, and the reduced nearby representation is the sign. The source separating-node product hypothesis does not apply to this actual nonseparating collision. Global compactified-Jacobian/theta/stability and original95 maps remain required.')
            r['additional_evidence'].append('campaign-code/theory402/review-geometry/surprise-conductor-discovery-v1.json')
        if n in (10,34,35,62,64,67,70,71,74):
            r['guards'].append('On the actual commutative boundary probability algebra, rho_delta commutes with every cylinder expectation and the closed scalar hierarchical generator, contracts relative entropy by1-delta, and has RN defect delta[E0,U_g]. Its identity component makes it noncompact. This does not construct a map into the separate simple AF algebra or the original noncommutative core. A positive density floor does not imply finite weighted production: the sparse unbounded-rate hostile remains divergent after resetting.')
            r['additional_evidence'] += ['campaign-code/theory402/review-analytic-root/late-af-scalar-output-v1.json','campaign-code/theory402/review-analytic-root/independent-review-proof-v1.md']
        if n in (23,24,29):
            r['guards'].append('The primitive integral anti-lattice uses the inherited proved rho18 and the actual pointed Poincare descent. Ordered Pham periods, invariant rank10 marking, actual two-primary glue vectors and common compositum minimal field remain separate; no unrelated Picard19 or Kuga-Satake target is identified.')
        if n in (50,57,68):
            r['guards'].append('The actual CM11 norm difference is annihilated by4; hence its Z5 equality is a completed input. Integral or Z2 vanishing and arbitrary CH1 generation/kernel are not inferred.')
        if n==60:
            r['replace']['remaining_operand']='The actual marked completed K→Y→U comparison is now supplied. Compute finite175cell singular addresses and the prescribed native/singular diagonal K/L defects with mixed-triple coherence, then supply the original metric/state/domain/clock maps.'
            r['replace']['next_exact_test']='Compose the completed Laurent characteristic maps and80whiskered linking spheres with the original-open retraction and signed staircase; serialize all175finite addresses and compare the independently prescribed diagonal K/L, retaining every84independent mark and mixed source character.'
            r['additional_evidence'] += ['campaign-code/theory402/integral-history/marked-open-comparison-v1.json','campaign-code/theory402/integral-history/derivations-v1.md']
        if n==66:
            r['replace']['actual_receiver']='Declared normalized-trace matrix algebras M6 and M81 with the actual signed six-dimensional action; the original PF/H/E81 core and Work2 clock are separate comparison targets.'
        records.append(r)
    out=dict(schema='Theory402RootCurrentFieldQualifications-v1',root_adjudicated=True,
             adjudicated_by='root',automatic_promotions=0,records=records,
             original_candidates_unchanged=True,full_parent_closures=0)
    p=H/'current-field-qualifications-v1.json';assert not p.exists()
    p.write_text(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n')

if __name__=='__main__':main()
