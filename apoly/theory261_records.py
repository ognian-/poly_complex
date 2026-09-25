"""Publish fine-grained campaign records after their named arguments exist."""
import argparse
from theory257_adjudication import ROOT,file_sha,install

ROWS={
38459:('Fifth disjoint bulk allocation','theory261-bulk-review.md','Fresh 27,987 source occurrences; inherited exact predicates, not copied individual verdicts.'),
38460:('Actual native source operands','theory261-bulk-audit-contract.md','Full selected payloads and strict factory loop operands; no historical theorem replay.'),
38461:('Individual source exceptions','theory261-bulk-tail.md','Direct source arguments resolve the separately recorded tail; arity debt is not an executable binding.'),
38462:('Residual polarity and missing comparisons','theory261-bulk-residual-tail.md','The nearby-cycle and tree-count/bijection scope stops remain mathematically open.'),
38463:('Coordinate semantics and corrections','theory261-bulk-coordinates.md','Individual source interpretation exposes exact/numerical authority and cube rank confusion.'),
38464:('Main source-role admission','theory261-main-bulk-review.md','Append-only operational memory; no theorem proof or generic port binding inferred from coverage.'),
38465:('Integral character stabilizer theorem','theory261-character-stabilizers.md','The quotient character lattice K/L retains finite torsion as well as rational rank.'),
38466:('Actual CM elliptic cycles','theory261-cm-cycle-theorem.md','Origin, diagonal and CM graph divisors give native rational cycle generators.'),
38467:('All-power rational cycle generation','theory261-cm-cycle-theorem.md','An all-n proof by mixed exterior monomials, independently of bounded enumeration; classical special case.'),
38468:('Bounded algebraic cycle synthesis','apoly/theory261_cm_cycles.py','Exact cycle recipes through four factors; wrong Hodge type and foreign carrier rejected.'),
38469:('Raw versus even character lattice','theory261-character-stabilizers.md','A residual mu_2 disappears only with the correct ambient lattice, not by rank comparison.'),
38470:('Selective formal annihilator kernel','env-lean/EnvLean/Theory261CharacterKernel.lean','Lean verifies generated-subgroup annihilation, not the geometric or analytic theorems.'),
38471:('Same-object semiregularity reopening','theory261-hodge-reopening.md','Off-diagonal Ext2 gives split trace kernel at least84; no extrapolation to nonsplit E11.'),
38472:('Recovered higher-Chow source target','theory261-corpus-review.md','Mixed-Tate Strong Property reaches a weight-graded BM target, not full Deligne cohomology.'),
38473:('Variable-unit relative octic boundary','theory261-hodge-reopening.md','The actual relative cycle times t has four labelled nonzero smooth-fibre boundary components.'),
38474:('Natural marking and source incompatibility','theory261-hodge-reopening.md','Hyperelliptic infinity marking has zero normal function; explicit nonhyperelliptic producer cannot be substituted.'),
38475:('Homotopy-corrected Roos maps','theory261-homotopy-roos.md','Correction, composition and second coherence remain distinct; finite-prefix checks are not infinite certificates.'),
38476:('All-degree Roos transfer','theory261-general-roos-transfer.md','The -sFs lower-left homotopy removes the graph-degree restriction under supplied normalized stage contractions.'),
38477:('Object-addressed construction goals','theory261-search-design.md','Bind exact input occurrences and expressions; matching output sorts is insufficient.'),
38478:('Conservative question translation','theory261-search-design.md','Registered names and reviewed templates only; ambiguous names and missing inputs stay visible.'),
38479:('New native receiver composition','apoly/theory261_extensions.py','CM cycle to character packet to stabilizer, and native unit/Roos clients.'),
38480:('Independent heldout questions','theory261-search-findings.md','Post-freeze instance authoring; known receiver families are not unseen-lineage evidence.'),
38481:('Receiver-local search adjudication','theory261-search-findings.md','Compare exact requested objects at equal primitive-checker caps, retaining failures and partials.'),
38482:('Trajectory-policy readiness','theory261-policy.md','Canonical object-bound action paths exported; no confidence-to-proof conversion or premature training.'),
38483:('Independent mathematical reconstruction','theory261-independent-math-review.md','CM signs, rational descent, nonzero-sFs three-term control, and corrected cache ownership.'),
38484:('Live whole-atlas and constructor boundary','theory261-search-findings.md','Source retrieval and named native catalogue are separate channels; no generic record-to-port binding.'),
38485:('Conditioned four-client halo','theory261-conditioned-halo.md','Hodge and coherent-tower prerequisites advance; all fifteen hard benchmark gates remain open.'),
38486:('Append-only grammar and atlas','apoly/theory261_publication.py','New guarded constructions, proof paths and missing-input residuals preserve the parent atlas.'),
38487:('Typed mathematical coordinates','theory261-coordinate-corrections.md','CM dimensions, character residuals, trace-kernel bound and labelled boundary retain distinct carriers.'),
38488:('Proportional validation and authority','theory261-validation-plan.md','Exact tests, independent controls, selective Lean and append-only publication validation.'),
38489:('Discovery synthesis and remaining debt','theory261.md','Actual constructions and obstructions separated from source-scoped global Hodge claims.'),
38490:('Strongest successor and campaign closure','theory261.md','Native same-object Atiyah/semistable-boundary/completed comparison frontiers; no taxonomy freeze.')}

def build(lo,hi):
    for number,(title,path,claim) in ROWS.items():
        if not lo<=number<=hi:continue
        if not (ROOT/path).exists():raise ValueError('argument not ready: '+path)
        text=f'''# Work {number} — {title}

Theory261, baseline `0892c7c5d55f4c2e04677e3a7822fe7ebecee14d`.

{claim}

Argument: [{path}]({path}). Its exact authority, hypotheses, controls and
remaining obligations are retained, not strengthened by this work address.
The campaign manifest pins the final evidence. `automatic_promotions=0`.
'''
        install(f'work-{number}.md',text.encode())

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('lo',type=int);p.add_argument('hi',type=int)
    a=p.parse_args();build(a.lo,a.hi)
