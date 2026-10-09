"""Cheap typed contracts from actual written/reviewed families, not theorem checks.

These checks retain explicit receiver guards before exposure. The mathematical
facts are pinned proof premises; passing a guard never certifies that premise.
Both policies spend the same four guard calls per family. No learned model runs.
"""
from fractions import Fraction
from common_v1 import ROOT, digest, pin, write_new

P='campaign-code/theory367/'
REVIEW=P+'review/math-higher-clock/advisory-packet-v2.json'

def contract(row):
    if row.get('automatic_promotions')!=0 or type(row.get('automatic_promotions')) is not int:
        return False,'automatic-promotion-boundary'
    if row.get('mode')!='written-recipe' or row.get('native_input_inferred') is not False:
        return False,'source-clarification-is-not-native-execution'
    for key,wanted in row['requirements'].items():
        actual=row['binding'].get(key)
        if actual!=wanted or type(actual)!=type(wanted):return False,'hard-guard:'+key
    return True,'declared-typed-binding-only'

def controls():
    # Each mutation is a documented hostile change in a bound receiver guard.
    # Correct routes retain a named debt, so these are useful partials rather
    # than broad completion labels. No source keyword is a guard certificate.
    return [
      ('higher-five',dict(receiver='named-Akl-integral-singular',positive_exponents=True,paired_phase_apices=True),
       'paired_phase_apices',False,'Wrong phase apex leaves32 full-map residuals; direct cone leaves144.',
       'Construct E4 with dE=dD and F#E=0, then cone(D-E).','OriginalWork2C4Comparison',P+'higher-history/advisory-proof-v1.md'),
      ('higher-seven',dict(receiver='named-ambient-singular',coefficient='Z',shuffle_signed=True),
       'shuffle_signed',False,'Incorrect shuffle signs are rejected in the actual full seven-map expansion.',
       'Use named G5/K/H full product maps and signed shuffle.','DifferentAmbientAndNativeComparison',P+'higher-history/advisory-proof-v1.md'),
      ('higher-history',dict(receiver='fixed16cell8control-base49',rational_full_tails=True,initial_input_supplied=True),
       'rational_full_tails',False,'Nonconstant periodic tails and finite-budget stops remain unknown outside the explicit domain.',
       'Reverse finite workhistory and independently replay absolute seams.','ArbitraryMachineAndPrescribedPDE',P+'higher-history/advisory-proof-v1.md'),
      ('higher-global84',dict(receiver='original324-486-85',claim='exact-upper-witness',exact_closed_dual=False),
       'claim','exact-global-optimum','Three dense upper witnesses retain nonzero gaps7/114,18/247,3/152; numerical MILP optimality cannot close them.',
       'Keep exact upper g/h/J witness and propose a new integral closed-dual mechanism.','ExactGlobalLowerCertificate',P+'higher-history/advisory-proof-v1.md'),
      ('clock-signed-cut',dict(receiver='original-GammaGEM-law',u_positive=True,rates='signed',x_positive=True),
       'rates','positive','The all-u cut is signed outside the positive-mixture subcase.',
       'Use signed cut/Fubini with elementary tail bounds; keep alternate positive subcase.','RightHigherMellinStripsAndPrecision',P+'clock-object/positive-cut-evaluator-proof-v1.md'),
      ('clock-Mellin',dict(receiver='first-left-meromorphic-continuation',claim='continued-value',literal_moment=False),
       'claim','literal-moment','Continued values outside the literal strip are not moments; excluded poles keep guards.',
       'Apply explicit holomorphic subtraction/remainder on the first left strip.','PoleCancellationAndHigherStrips',P+'clock-object/positive-cut-evaluator-proof-v1.md'),
      ('clock-normal-order',dict(receiver='original-crossed-algebra-E',ancilla='normal-product',claim='finite-order-bound',full_M_faithful=False),
       'full_M_faithful',True,'The anchored state is nonfaithful on full M; product normal ancilla does not supply entangled/nonnormal extension.',
       'Retain all81 E coefficients and conditional Jacobian likelihood in the order estimate.','EntangledNonnormalHeatNativeComparison',P+'clock-object/Fermat-quantile-phase-state-proof-v1.md'),
      ('clock-cosine',dict(receiver='actual-fullmetric-cosine',claim='nonlumpability-separator',force_work_retained=True),
       'claim','scalar-generator-closure','Equal cosine observations can have different generator values on the actual inverse tensor.',
       'Use exact point separator and retain force-work energy term.','ScalarIntertwinerAndPrescribedPDE',P+'clock-object/fullmetric-spectrum-force-controls-proof-v1.md'),
      ('root-moment',dict(receiver='ordinary-integral-S1xS2',claim='graded-module-retraction',ring_retraction=False),
       'ring_retraction',True,'The complete91parameter module fibre does not remove the original cup-product defect.',
       'Retain actual g/p span and all module complements as choice coordinates.','FloerBraneNovikovAndNativeCategory',P+'orthogonal/moment-poly-full-proof-v1.md'),
      ('root-sign',dict(receiver='unit-sign-local-system-over-Z',transport='minus-one',original_wrap2=False),
       'transport','nonunit-two','Integral unit sign and integral nonunit wrap2 are distinct; their equality modulo3 is a changed-coefficient branch.',
       'Use actual integral tree elimination and derived coefficient change with retained Tor.','OriginalNonunitReceiverAndBuilding',P+'orthogonal/sign-field-derived-comparison-proof-v1.md'),
      ('root-Nygaard',dict(receiver='actual-projective-Raynaud',F='Witt-sigma',crystalline_F='p^i-sigma'),
       'F','p^i-sigma','Replacing RaynaudF by crystallineF changes finite-cut exponents and violates the retained twist.',
       'Use actual free cones p^(s(r-i)) with marked reduction chain maps.','NonprojectiveTorsionAndNativePrism',P+'orthogonal/projective-higher-Nygaard-proof-v1.md'),
      ('root-Milnor',dict(receiver='actual-field-KM-truncated-degree3',source='actual-native95-integral-cohomology',extra_symbols='80-distinct-primes',ambient_Frobenius_natural=False),
       'receiver','untruncated-degree4-KM','The original missing degree4 requires the target quotient; ambient Bdual symbols do not inherit coordinate Frobenius multiplication automatically.',
       'Keep all95 classes,80distinct marked primes and84degree3 residue flags.','UntruncatedRingGeometryNativeSolverNaturality',P+'orthogonal/native-Milnor-full-integral-adapter-proof-v1.md')
    ]

def evaluate():
    rows=[]
    for family,requirements,field,bad,witness,action,debt,proof in controls():
        correct=dict(mode='written-recipe',requirements=requirements,binding=dict(requirements),automatic_promotions=0,native_input_inferred=False)
        hostile={**correct,'binding':{**requirements,field:bad}}
        source_cast={**correct,'mode':'native-constructor','native_input_inferred':True}
        promotion={**correct,'automatic_promotions':1}
        # Frozen order is identical for both policies. Filtering affects exposure,
        # not guard-call budget or source evidence. Four calls in each treatment.
        candidates=[hostile,correct,source_cast,promotion]
        decisions=[contract(c)for c in candidates]
        survivors=[i for i,(allowed,_)in enumerate(decisions)if allowed]
        if survivors!=[1]:raise ValueError('guard control regression '+family)
        rows.append(dict(mathematical_family=family,full_proof=pin(proof),review=pin(REVIEW) if family.startswith(('higher-','clock-')) else None,
            useful_partial_action=action,residual_ast=dict(kind=debt,closure='pending',required_producer='actual map/certificate on unchanged originally declared receiver'),
            actual_hostile_witness=witness,proposals=candidates,decision_trace=[dict(proposal=i,allowed=ok,reason=why)for i,(ok,why)in enumerate(decisions)],
            sourceclarification_native_execution_boundary_retained=True,guard_retention=True,
            equal_checker_budget=dict(score_order=4,guard_before_display=4),
            score_order_display_indices=[0,1,2,3],guarded_display_indices=survivors,
            first_useful_guard_call=2,first_useful_native_execution=None,
            authority='exact supplied-field contract check only; mathematical guards are explicit pinned proof premises'))
    return dict(schema='Theory367DeterministicGuardPortfolioEvaluation-v1',automatic_promotions=0,status='PASS',
        plan=pin(P+'recurrent/evaluation-plan-v1.json'),records=rows,
        metrics=dict(families=len(rows),hostile_guard_controls=len(rows),hard_mismatches_rejected=len(rows),
            unsafe_source_to_native_casts_rejected=len(rows),automatic_promotions_rejected=len(rows),
            useful_partials_retained=len(rows),named_residuals_retained=len(rows),
            checker_calls_score_order=4*len(rows),checker_calls_guarded=4*len(rows),
            native_constructor_calls=0,model_calls=0),
        finding='Exact guard filtering removes wrong coefficient/receiver/grading/phase/operator/authority actions from display while retaining useful named-residual recipes. With identical order and equal four guard calls per family, this test shows no checker-call or theorem-discovery speedup.',
        sample_size=dict(raw_controls=4*len(rows),mathematical_families=len(rows),independent_training_families=0),
        readiness='No learned policy, calibrated scores or temporal/whole-lineage gains: supervised/return/RL gates remain closed.',
        nonclaims=['A true supplied field is not a proof certificate.', 'Passing this contract never executes an analytic, geometric, Milnor or native theorem.', 'No partial closes its broad parent.'])

if __name__=='__main__':
    result=evaluate();write_new(ROOT/(P+'recurrent/deterministic-guard-evaluation-v1.json'),result)
    print(result['metrics'])
