"""Serialize the root's completed 4,117-line source reading, not extract it."""
import json
from pathlib import Path

root = Path('literature/september-2026')
assignment = json.loads((root/'assignments/batch-0203.json').read_text())
source = next(s for s in assignment['sources'] if s['paper_id'] == '2609.23261v1')
main, appendix = source['source_files']
reader = 'root-sep26-batch0203-pinching'

def anchor(ref, start, end, purpose='proof'):
    return {k: ref[k] for k in ('path', 'sha256')} | {
        'start_line': start, 'end_line': end, 'purpose': purpose}

limitations = [
    'All 3,740 main and 377 included appendix lines actually read in bounded chunks, including preamble, proof dependencies, counterexample and bibliography. Both sources have zero decoding replacements; no essential source member is unread.',
    'Structural source reading is not independent verification of the PDE, RCD, curvature-varifold, regularity or flat-manifold classification theorems. No TeX, numerical PDE solver or external proof was executed.',
    'The main theorem is three-dimensional, complete, connected and noncompact with nonempty smooth convex boundary, Ricci and second-fundamental-form pinching, and two-sided volume growth r^(1+alpha) for 1<alpha<=2. It does not settle the original compact-or-flat question without the growth hypothesis.',
    'The inward normal convention gives II>=0; the physical exterior normal has the opposite sign. Boundary transport must preserve this orientation and the mixed Dirichlet/Neumann traces.',
    'Han RCD, Rajala/Hajlasz-Koskela Poincare, Kinnunen-Shanmugalingam Harnack, Schulz-Violo flux regularity, BPP critical-cutoff and curvature/varifold convergence, Lieberman collar estimates and BPO flat classification are imported dependencies, not independently reconstructed here.',
    'Appendix capacity uses compact sets with nonempty interior and an a.e. obstacle. It does not define the required capacity of arbitrary lower-dimensional cells. Uniform decay is proved for all distant points, not just a selected end.',
    'The epsilon reflection before flatness gives a Lipschitz doubled metric, not a smooth double. The physical Neumann condition and orthogonal initial Dirichlet edge enter the weak reflection and uniform collar regularity.',
    'Integrated curvature L2 bounds yield per-level liminf subsequences, not automatically a common pointwise bound. The source separately retains boundary flux, proves total-density no loss, derives L1 convergence, and only then selects a common a.e. subsequence.',
    'The Gauss-Bonnet limit is a functional in 4pi Z; no Euler characteristic or topology of every weak level is identified. Disconnected levels and components without boundary remain allowed.',
    'Uniform II pinching absorbs the geodesic-curvature boundary term. Convexity or even strict convexity alone is insufficient, as the conformal cone counterexample shows.',
    'The p-dependent estimates and limiting choice p down to 1 are not Ricci-flow convergence or an all-dimensional RDIC metric theorem.',
    'Positive first-integral constants, finite continuous w, connected exterior and initial Hopf positivity are required to close the regular set. The final smooth doubling is used only after flatness and II=0.',
    'The author statement about AI assistance is provenance, not authority. No Hodge, discrete-Lie, native atlas filler, constructor binding or automatic promotion follows from this receipt.'
]

row = {
    'schema': 'SeptemberSourceRead-v1', 'paper_id': source['paper_id'],
    'reader_id': reader, 'assignment_id': 'batch-0203',
    'reading_depth': 'structural-read',
    'source_anchors': [anchor(main, 1, 3740, 'structural-traversal'),
                       anchor(appendix, 1, 377, 'structural-traversal')],
    'section_map': [
        {'section': 'Main 1–334: statement and proof plan', 'summary': 'Ricci/II pinching, growth alpha>1, halfspace rigidity; strict initial Willmore loss versus equality route. Growth-free conjecture remains open.'},
        {'section': 'Main 335–920: potential, regularization, flux', 'summary': 'Mixed p-capacity, all-end decay and lower comparison, logarithmic potential, epsilon D/N exhaustion, RCD gradient estimate, capacity scaling and bounded G.'},
        {'section': 'Main 921–1234: F derivative, endpoints and G<=F', 'summary': 'Positive interior/boundary dissipations, critical cutoff, log edge cutoff, W1,1 monotonicity, exponential-weighted ODE and boundedness at infinity.'},
        {'section': 'Main 1235–2390: weak Gauss-Bonnet', 'summary': 'Uniform positive Psi, curvature-varifold limits, strict boundary perimeter, retained boundary density, mass squeeze, L1 density convergence, component convergence and quantized functional.'},
        {'section': 'Main 2391–2708: free-boundary Willmore and ODE', 'summary': 'Two quantization cases, II pinching absorbs geodesic curvature, strict F deficit crosses a threshold and yields exponential decay.'},
        {'section': 'Main 2709–3070: small hemispheres', 'summary': 'Fermi free-boundary spheres have 8pi-4pi H_boundary r+O(r²); after II=0, geodesic hemispheres obey <=8pi and scalar-curvature quadratic expansion.'},
        {'section': 'Main 3071–3415: volume contradiction and equality', 'summary': 'Holder/coarea lower volume versus uniform sublevel upper volume gives alpha<=4/(5-p); equality kills dissipation and a positive first integral rules out critical points; flat smooth double classifies the halfspace.'},
        {'section': 'Main 3416–3740: appendices A,C and bibliography', 'summary': 'Uniform inverse-flux and edge estimates, included appendix B, strictly convex Ricci-pinched nonflat conformal cone lacking uniform II pinching, references.'},
        {'section': 'Included appendix 1–377: mixed nonparabolicity', 'summary': 'RCD/Poincare/Harnack inputs, relaxed interior-obstacle capacity, translated-ball telescoping, monotone exhaustion, strip-energy identity, uniform decay, limit uniqueness and capacity equality.'}
    ],
    'main_results': [
        {'statement': 'thm:main claims the Euclidean halfspace under the simultaneous pinching and superquadratic two-sided growth hypotheses.', 'hypotheses': ['Complete connected noncompact dimension three, nonempty smooth convex boundary.', 'Ric>=rho Rg and II>=lambda H_boundary g with positive constants.', 'Vol B_r comparable to r^(1+alpha), 1<alpha<=2.'], 'anchor': anchor(main, 210, 247, 'statement')},
        {'statement': 'The mixed p-potential is positive, has uniform all-end decay, and its level capacities scale by e^t.', 'hypotheses': ['1<p<2; smooth bounded interior obstacle with orthogonal D/N edge.', 'Connected exterior, RCD doubling/Poincare/Harnack and volume exponent greater than p.'], 'anchor': anchor(appendix, 111, 288, 'statement')},
        {'statement': 'The weak level Gauss-Bonnet functional remains in 4pi Z after a no-loss curvature and boundary passage.', 'hypotheses': ['Mixed regularization and critical cutoffs.', 'Curvature-varifold and strict boundary-perimeter convergence; all positive densities retained.'], 'anchor': anchor(main, 2301, 2390, 'statement')},
        {'statement': 'Strict deficit F<2pi implies alpha<=4/(5-p); varying p forces II=0 and then the equality rigidity route.', 'hypotheses': ['All preceding pinching and potential hypotheses.', 'Both level-volume lower and all-end sublevel-volume upper estimates.'], 'anchor': anchor(main, 3071, 3240, 'statement')},
        {'statement': 'The conformal cone has positive Ricci pinching, cubic growth and strict convexity but is nonflat and loses uniform II pinching.', 'hypotheses': ['M={x>=sqrt(1+y²+z²)}, g=exp(-1/(4r^4)) delta, r>=1.'], 'anchor': anchor(main, 3671, 3710, 'statement')}
    ],
    'proof_map': [
        {'mechanism': 'Uniform exterior capacity compiler', 'steps': ['Translate lower growth to every distant ball using doubling.', 'Telescope ball averages; beta>p makes the geometric sum finite.', 'Use strip energy E(v<a)=a C and Harnack to compare with ball capacity.', 'Pass monotone D/N exhaustion with local compactness and preserve traces.'], 'anchor': anchor(appendix, 111, 342)},
        {'mechanism': 'No-loss regularization before common subsequence', 'steps': ['Keep physical boundary density B_epsilon and positive curvature components.', 'Combine A_epsilon+R_epsilon+B_epsilon<=L_epsilon with the limiting equality and lower semicontinuity.', 'Obtain convergence of total density, then L1_loc convergence and a common a.e. subsequence.', 'Recover normal, tangential and trace-free components, H² and full curvature; pass strict boundary perimeter.'], 'anchor': anchor(main, 1961, 2390)},
        {'mechanism': 'Quantized deficit to growth contradiction', 'steps': ['Separate Gauss-Bonnet values <=0 from >=4pi.', 'Absorb boundary curvature by II(nu,nu)>=2rho k_g.', 'A positive deficit forces F through the ODE threshold and yields exponential decay.', 'Holder and coarea give lower volume; uniform all-end decay gives upper volume.', 'Compare exponents and simplify to alpha<=4/(5-p).'], 'anchor': anchor(main, 2391, 2708)},
        {'mechanism': 'Equality closes the regular set before flat doubling', 'steps': ['Constancy of F makes every nonnegative dissipation vanish on regular patches.', 'Derive gradient of |grad w| exp(w/(3-p)) equal to zero.', 'A positive constant and continuity make a regular component both open and closed.', 'Ricci pinching and dimension three give flatness; shrink the initial hemisphere family.', 'Only now double smoothly across II=0, preserve seam-base distances and double volume, and import complete-flat classification.'], 'anchor': anchor(main, 3241, 3415)},
        {'mechanism': 'Strict convexity separator', 'steps': ['Compute radial/tangential Ricci eigenvalues in the conformal metric.', 'Compute two positive boundary principal curvatures.', 'Their ratio tends to zero, preventing a uniform II/H pinching constant.'], 'anchor': anchor(main, 3671, 3710)}
    ],
    'unread_parts': [], 'limitations': limitations,
    'mechanism_ids': [f'sep26:2609.23261:v1:m{i}' for i in range(1, 5)],
    'disposition': 'source-structurally-read; selected mechanisms are advisory',
    'reopening_condition': 'Supply a concrete mixed-boundary, measured-incidence or rigidity receiver and independently reconstruct its analytic prerequisites before transfer.'
}

cards = []
def card(i, claim, anchors, inputs, operation, outputs, guards, preserved, forgotten, residual, instance, test, hypotheses):
    cards.append({'schema': 'SeptemberMechanismCandidate-v1',
        'mechanism_id': f'sep26:2609.23261:v1:m{i}', 'paper_id': source['paper_id'],
        'reader_id': reader, 'authority': 'advisory-source-scoped', 'proof_status': 'source-asserted',
        'automatic_promotions': 0, 'composable': False, 'source_claim': claim,
        'anchors': anchors, 'inputs': inputs, 'operation': operation, 'outputs': outputs,
        'guards': guards, 'preserved': preserved, 'forgotten': forgotten, 'residual': residual,
        'positive_instance': instance, 'cheap_test': test, 'atlas_hypotheses': hypotheses,
        'reading_limitations': limitations, 'reopening_condition': row['reopening_condition']})

def proposal(lineage, use, missing, test):
    return {'lineage': lineage, 'possible_use': use, 'missing_input': missing,
            'test': test, 'status': 'proposal'}

card(1, 'A translated-ball capacity lower bound plus mixed strip energy produces decay along every distant sequence, not only a selected end.',
     [anchor(appendix, 111, 179), anchor(appendix, 221, 288)],
     ['Doubling/Poincare/Harnack relative balls and lower volume growth beta>p.', 'Interior obstacle, natural Neumann physical boundary and nested Dirichlet exhaustion.'],
     'Telescope averages on dyadic distant balls to bound capacity below; test the potential with min(v,a)-av to obtain strip energy aC, then combine Harnack with min(v/a,1) capacity comparison and pass the exhaustion.',
     ['Uniform all-end potential decay and positive mixed capacity.'],
     ['1<p<2 and beta>p.', 'Full relative test space and preserved D/N traces.', 'Positive interior obstacle; no a.e. lower-dimensional capacity shortcut.', 'Imported RCD and PDE prerequisites.'],
     ['Physical boundary condition, all distant points, obstacle normalization and capacity energy.'], [],
     'No mixed-boundary atlas receiver or proof of its compactness/traces is supplied.',
     'Appendix B mixed p-capacity in the Ricci-pinched manifold.',
     'Proposed: check the exponent beta-p and dyadic summability; reject beta<=p and a selected-end-only estimate.',
     [proposal('Work2/psRDIC/circulation', 'Separate formal exhaustion from a native all-end analytic realization.', 'A relative Sobolev/PDE receiver with the stated doubling, test-space and trace inputs.', 'Verify whether a candidate upper-volume bound covers every sublevel point.')])

card(2, 'Retained physical-boundary flux and a total-density squeeze give no-loss curvature convergence before weak Gauss-Bonnet quantization.',
     [anchor(main, 1961, 2300), anchor(main, 2301, 2390)],
     ['A_epsilon+R_epsilon+B_epsilon<=L_epsilon and limiting equality.', 'Per-level lower semicontinuity of nonnegative components, convergence of R,B,L and strict boundary perimeter.'],
     'Squeeze total positive mass, derive L1_loc convergence from lower semicontinuity, select a common a.e. subsequence, recover each curvature component using positive Psi and theta-energy control, then pass the 4pi Z functional.',
     ['No-loss positive densities and a quantized weak Gauss-Bonnet functional.'],
     ['Integrated L2 alone does not yield common pointwise subsequence control.', 'Boundary density must remain until its convergence is proved.', 'Fixed p>1 gives a positive Psi floor.', 'Quantization is not a declaration of the limiting level Euler characteristic.'],
     ['Boundary flux, curvature multiplicities, nonnegative components and subsequence order.'],
     ['Topology of weak level sets is not reconstructed by the scalar functional.'],
     'Target compactness, boundary traces and equality identity must be separately constructed.',
     'Regularized free-boundary level sets of w_epsilon.',
     'Proposed: scalar mass squeeze with and without converging B; test Psi positivity exactly and reject the boundary-erasure inference.',
     [proposal('fold/spectral/Work2', 'Retain a boundary residual through analytic compression rather than discard it in a scalar limit.', 'Native weak boundary/curvature receiver and convergence contracts.', 'Compare complete versus boundary-erased mass balance.')])

card(3, 'A strict free-boundary Willmore deficit is incompatible with the prescribed growth once the two-sided pinching absorbs boundary curvature.',
     [anchor(main, 2391, 2708), anchor(main, 3071, 3240)],
     ['F,G, capacity e^t, weak Gauss-Bonnet quantization and positive interior/boundary dissipation.', 'Uniform II/Ricci pinching and all-end sublevel radius estimate.'],
     'Absorb k_g by II(nu,nu), use the strict-deficit ODE threshold to decay F and G, obtain Holder/coarea lower-volume exponent, compare with the uniform sublevel upper exponent and reduce to alpha<=4/(5-p).',
     ['Strict-deficit obstruction and boundary-rigidity route as p tends to 1.'],
     ['Dimension three, 1<p<2, 1<alpha<=2.', 'Constants may depend on p.', 'Strict convexity alone lacks the absorption coefficient.', 'All-end upper estimate and both volume bounds required.'],
     ['Boundary orientation, pinching constants, growth exponents and p-dependence.'], [],
     'This is not a Ricci-flow convergence theorem, arbitrary spectral-gap rigidity theorem or all-dimensional RDIC extension.',
     'Theorem main, with a small Fermi hemisphere at a positive-boundary-mean-curvature point.',
     'Proposed: reconstruct the exponent polynomial exactly and test the conformal-cone counterexample when II pinching is erased.',
     [proposal('RDIC/metrics/spectral', 'Use incompatibility of independent decay and growth observers as a guarded rigidity test.', 'A native functional derivative, coarea law and all-end growth receiver.', 'Check every boundary term and compare the two derived exponents before asserting rigidity.')])

card(4, 'A positive first integral closes the regular component and enables a flat-boundary smooth double only after equality rigidity.',
     [anchor(main, 3241, 3415)],
     ['Constant F, vanishing positive dissipations and initial Hopf-positive collar.', 'Finite continuous w, connected exterior, smooth regular patches and Ricci pinching.'],
     'Derive grad(|grad w|exp(w/(3-p)))=0; its positive constant prevents a regular component from meeting a finite critical point. Connectedness globalizes regularity, then Ricci pinching yields flatness. After shrinking initial balls, II=0 and flatness authorize a smooth double with seam-base distance preservation and doubled volume.',
     ['No critical points, flatness, and a source-scoped halfspace classification.'],
     ['Positive constant and connected exterior cannot be removed.', 'No smooth double before flatness; earlier Neumann reflection is only weak/Lipschitz.', 'Dimension-three curvature consequence and imported flat classification.', 'Nonorientable twofold-cover step is separately guarded.'],
     ['Initial-collar provenance, regular-component connectivity, boundary type and doubled measure.'],
     ['Bare quotient forgets the reflection/seam and multiplicity-two measure data.'],
     'No general native-filler or complex-of-groups extension follows from equality of a scalar observer alone.',
     'Equality case after all small II=0 geodesic hemispheres have F=2pi.',
     'Proposed: test positive versus zero first-integral constants and preserve seam reflection and volume factor two in a finite coordinate model.',
     [proposal('fold/Work2/discrete-Lie', 'Make the rigidity-to-smooth-fold order explicit and preserve quotient measure residuals.', 'A native geometric action/doubling receiver, not only a scalar invariant.', 'Reject a fold formed before the gluing metric is smooth or without multiplicity data.')])

reading_path = root/'readings/batch-0203-root-pinching-v1.jsonl'
mechanism_path = root/'mechanisms/batch-0203-root-pinching-v1.jsonl'
for path, rows in ((reading_path, [row]), (mechanism_path, cards)):
    if path.exists():
        raise SystemExit(f'Refuse to overwrite {path}')
    path.write_text(''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':'))+'\n' for r in rows))
print(json.dumps({'readings': str(reading_path), 'mechanisms': str(mechanism_path),
                  'reading_count': 1, 'mechanism_count': len(cards)}))
