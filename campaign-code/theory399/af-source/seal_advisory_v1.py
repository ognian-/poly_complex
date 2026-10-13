"""Seal this lane's bounded advisory; never edits authoritative records."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]


def pin(path):
    b=(ROOT/path).read_bytes()
    return dict(path=str(path),bytes=len(b),sha256=sha256(b).hexdigest())


def local(name):return pin('campaign-code/theory399/af-source/'+name)


def main():
    current=json.loads((HERE/'current-execution-v1.json').read_text())
    for p in current['scripts']+current['outputs']+[current['source_freeze'],current['proposal']]:
        assert pin(p['path'])==p
    sources=json.loads((HERE/'source-windows-v1.json').read_text())
    for row in sources['rows']:assert pin(row['source']['path'])==row['source']
    base='campaign-code/theory399/af-source/'
    fixtures=[]
    for script,request,interpreter in [
        ('boundary_service_v1.py','boundary-positive-v1.json',['python']),
        ('block_spectral_service_v1.py','block-positive-v1.json',[
         '/home/ogi-agent/.local/bin/glibc-local-run','/home/ogi-agent/.local/sage-10.9/bin/python'])]:
        cmd=interpreter+[str(HERE/script),'--input',str(HERE/'service-inputs'/request)]
        result=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,check=True)
        out=json.loads(result.stdout)
        output=request.replace('positive','cli-output')
        (HERE/output).write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
        fixtures.append(dict(command=cmd,input=local('service-inputs/'+request),output=local(output),exit_code=result.returncode))
    cli=dict(schema='Theory399AFSourceCLI-v1',status='pass',cases=fixtures,automatic_promotions=0)
    (HERE/'cli-execution-v1.json').write_text(json.dumps(cli,indent=2,sort_keys=True)+'\n')
    candidate_rows=[
      dict(id='t399-boundary-AF-amenable-normalized-state',test_ordinals=[74],
           statement='C(partial F2) tensor actual PF A is a unital nonsimple AF algebra with explicit amenable diagonal action and equivariant constant inclusion; uniform boundary Markov measure gives faithful normalized quasi-invariant state, no invariant state or equivariant unital positive retraction.',
           proof_sections='1,2,4',authority_class='advisory-receiver-local-written-proof-with-independent-reconstruction',
           computational=local('boundary-probe-v1.json'),
           guards=['Changed central boundary carrier; nonsimple and action not free.','Density r_g is pushforward at target; expectation after beta_g uses r_(g^-1).','Equivariant algebra inclusion does not imply equivariant state-based GNS inclusion.','Product block generator retains original strict block-domain cost and acquires infinite Hilbert heat multiplicity.','Source generic simple-AF crossed-product construction and original physical-core adapters remain pending.']),
      dict(id='t399-boundary-stationary-CP-memory-persistence',test_ordinals=[74],
           statement='The four-generator average T on the changed boundary receiver is psi-preserving UCP and an L2 contraction commuting with fiber block/modular operators; it is not L2-selfadjoint and T^k(1_[a]-1/4) remains nonzero for every finite k, with explicit cylinder difference4^(-k).',
           proof_sections='3,4',authority_class='advisory-receiver-local-written-proof-with-independent-reconstruction',
           computational=local('boundary-probe-v1.json'),
           guards=['Stationarity is not invariance under individual group elements.','The GNS contraction is sum M_(r_s^-1/2)U_s/4, not sum U_s/4.','Non-erasure concerns this T and does not exclude finite Markov order or asymptotic forgetting.','OAI conditional fair-sign blocker noise and native coins are not constructed.']),
      dict(id='t399-actual-block-exact-heat-envelope-and-tail',test_ordinals=[71],
           statement='For actual congruence blocks C=94275900/529, lim_(j)(a/mu_j)^2 H(a/mu_j)=C a^2 exp(-a), liminf t^2H=0, limsup t^2H=4C/e^2, and cluster set[0,4C/e^2]; explicit heat and convergent zeta tails permit rigorous finite evaluation on changed whole-block groupings and rational scales.',
           proof_sections='5,6,7',authority_class='advisory-receiver-local-written-proof-with-independent-reconstruction',
           computational=local('block-spectrum-probe-v1.json'),
           guards=['Fiber positive Hilbert trace, kernel104436 subtracted; not normalized PF or boundary-amplified trace.','Not an all-t upper bound and not a monotone approach of finite peaks.','Zeta tail only Re(s)>2; callable real-domain guard[9/4,8].','No meromorphic continuation for the grouped spectrum.','Whole-grouping h scales C to C/q^2 only for declared positive spectral scale q.'])]
    for row in candidate_rows:row.update(automatic_promotions=0,root_adjudication_required=True,root_adopted=False,
        native_composition=False,full_parent_closed=False,original_completion_tests_pending=True,
        written_proof=local('constructions-and-bounds-v1.md'),independent_review=local('independent-review-v1.md'))
    source_notes={
      'cantor-af-2610.01460':('Constructed exact source boundary prefix witness on changed actual-A tensor receiver; supplies unitality and constant inclusion with explicit nonsimplicity.', 'Source free H-minimal Cantor system and simple crossed-product realization remain absent.',True),
      'chambers-2010-relative-gauge':('Extended inherited relative gauge expectation fiberwise and proved it commutes with boundary integration/block expectations; inspected source106-versus118-dimensional hostile graph example.', 'Whole graph C-star identification and index remain pending.',False),
      'oai290-modular-spectral-localization':('Constructed product standard form and exact domain/intertwining square; source localization passes fiberwise while product centralizer explicitly prevents scalar ergodic mean.', 'No scalar-centralizer or whole modular cellular comparison is imported.',False),
      'oai-conditional-coordinate-memory-2026-09-26':('Constructed changed stationary CP generator-average and executed exact all-depth-prefix counterexamples to finite-step erasure, independently of the existing off-diagonal-noise lane.', 'No actual native fair blocker coins, prescribed coordinate sweep, or original forced/physical clock map is produced.',True),
      'gardella-tracial-amenability-2024':('Applied central positive-type witness criterion with explicit boundary square-root probabilities, direct no-invariant-state/no-retraction proof and normalized stationary state.', 'PF state is nontracial; no purely infinite simple crossed-product consequence or tracial classification transfer.',True)}
    source_rows=[]
    for row in sources['rows']:
        application,residual,executed=source_notes[row['id']]
        source_rows.append(dict(id=row['id'],source=row['source'],fresh_windows=local('source-windows-v1.json'),
            changed_application=application,residual=residual,execution_with_new_receiver=executed,
            evidence=[local('constructions-and-bounds-v1.md'),local('boundary-probe-v1.json'),local('block-spectrum-probe-v1.json')],
            source_question_closed=False,automatic_promotions=0,native_composition=False,
            common_family='actual-PF-block-AF-with-changed-boundary-stationarity',independent_training_family=False))
    successors=[
       dict(id='boundary-simple-source-adapter',question='Construct a source-eligible simple AF action with an explicit comparison to the actual PF algebra, or delimit the loss of simplicity/state data under a supplied locally finite minimal extension.',watch='Actual free H-minimal commuting system and its state/trace comparison.',guards=['Do not require an invariant state for a nonamenable amenable action.','Boundary tensor alone is nonsimple.']),
       dict(id='boundary-finite-heat-equivariant-core',question='Supply an equivariant boundary-fiber operator or changed trace with controlled finite heat while retaining the explicit normalized state, original AF fiber and noncommuting RN/GNS inclusion guards.',watch='Actual boundary energy or trace producer; unchanged I tensor S has infinite heat multiplicity.',guards=['Original physical/core and force maps stay required.']),
       dict(id='boundary-stationary-noise-common-domain',question='Compare the explicit stationary CP contraction with the original off-diagonal PF noise and actual native blocker coins on a supplied common original-H observation/core square.',watch='Prescribed conditional fair-sign law and physical/native primitives.',guards=['Stationary T is nonselfadjoint and never erases the chosen cylinder signal in finite steps.']),
       dict(id='actual-block-zeta-continuation-and-native-core',question='Determine a legitimate analytic continuation or boundary behavior of the actual irregular block zeta, and construct the original geometric/native common-core adapter using the certified real half-plane service.',watch='Actual nongeometric Dirichlet-series theorem or original core/metric/state observer.',guards=['Fine-operator geometric pole lattice does not transfer.','Original/block domains remain strictly different.']),
       dict(id='source-whole-graph-and-modular-comparison',question='Construct the original whole graph C-star and full modular cellular comparisons, retaining fixed-algebra/index, centralizer, coefficient and domain predicates.',watch='Actual graph realization, index data and compatible cellular source maps.',guards=['Fiberwise compact-gauge and localization mechanisms are partial applications only.'])]
    services=[dict(id='boundary-AF-cylinder-check',script=local('boundary_service_v1.py'),
        fixture=fixtures[0],mode='separately-callable-checked',native=False,
        accepts='Reduced word length1..5, prefix_length plus word length<=8, cylinder length1..6, refinement<=10, exact density convention.',
        rejects='Wrong receiver, inverse convention, unreduced words, booleans, extra keys or exhausted resource depth.'),
      dict(id='actual-block-heat-zeta-check',script=local('block_spectral_service_v1.py'),
        fixture=fixtures[1],mode='separately-callable-checked',native=False,
        accepts='Pinned actual congruence spectrum, whole-block group size1..4, rational scale[1/100,100], heat time[10^-300,100] or real zeta[9/4,8],24..80bits,1..96terms.',
        rejects='PF or boundary trace substitution, unknown keys, pole/divergent or out-of-budget domain, nonpositive scale, malformed integer/string input, insufficient term budget.')]
    effort=dict(schema='EstimatedSubstantiveEffort-v1',units_are_task_based_estimates=True,
        source_reads=5,receiver_local_derivation=10,new_implementation=7,current_exact_validation=5,
        independent_mathematical_review=4,total_substantive=31,paper_to_execution_protected=12,
        protected_fraction='12/31',packaging_excluded=1,
        protected_basis='Boundary-prefix/density service and changed stationary-memory execution; actual-spectrum tail evaluator and changed valid operand tests. Source reading, packaging and co-consumer duplicates excluded from protected credit.',
        family_count=1,no_native_execution_credit=True)
    packet=dict(schema='Theory399AFSourceAdvisory-v1',scope='ROOT-owned tests71,74 and five named supplements only',
        automatic_promotions=0,root_adoption_required=True,root_adopted=False,
        written_proof=local('constructions-and-bounds-v1.md'),independent_review=local('independent-review-v1.md'),
        question_proposal=local('question-proposal-v1.json'),source_windows=local('source-windows-v1.json'),
        current_execution=local('current-execution-v1.json'),cli_execution=local('cli-execution-v1.json'),
        candidates=candidate_rows,source_results=source_rows,checked_services=services,
        successor_questions=successors,effort=effort,
        authority_changes_performed=False,commits_performed=False,
        status='sealed-advisory-awaiting-root-adjudication',full_parent_closed=False)
    (HERE/'advisory-v1.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
    # Do not pin caches or seal itself. Every substantive lane artifact is pinned.
    artifacts=[pin(str(p.relative_to(ROOT)))for p in sorted(HERE.rglob('*'))
               if p.is_file() and '__pycache__' not in p.parts and p.name!='seal-v1.json']
    seal=dict(schema='Theory399AFSourceSeal-v1',status='sealed-advisory',automatic_promotions=0,
        root_adoption_required=True,artifacts=artifacts,
        artifact_count=len(artifacts),all_current_input_and_source_pins_verified=True,
        invocation=current['invocation'],current_counts=current['counts'],
        no_authority_edits=True,no_commits=True,source_mirror_read_only=True)
    (HERE/'seal-v1.json').write_text(json.dumps(seal,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=seal['status'],artifacts=len(artifacts),candidates=len(candidate_rows),sources=len(source_rows),services=len(services)),sort_keys=True))


if __name__=='__main__':main()
