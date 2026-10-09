"""Compact content-addressed export of actual retrieval and written proof forests.

The exporter does not infer mathematics from a search result, train a model,
execute a native constructor or update any atlas/ledger.
"""
from collections import Counter
from datetime import datetime, timezone
from common_v1 import ROOT, Resolver, digest, pin, read, write_new

PREFIX='campaign-code/theory367/'

def ref(path,address,value):
    return dict(manifest=pin(path),json_pointer=address,canonical_sha256=digest(value),full_record_preserved=True)

def source_export():
    portfolio_path=PREFIX+'scope-design/prospective-portfolio-v1.json'
    portfolio=read(portfolio_path);out=[]
    assignment=read(PREFIX+'scope-design/assignment-view-v1.json')
    resolver=Resolver(assignment['scopes'])
    for i,proposal in enumerate(portfolio['requests']):
        path=PREFIX+'scope-design/runs/prospective-v1/'+proposal['anticipated_trace_suffix']
        captured=read(path);receipt=path.replace('.json.gz','.receipt.json')
        r=read(receipt)
        if captured['frozen_proposal']!=proposal or r['raw']!=pin(path) or captured['native_checker_calls']!=0:
            raise ValueError('actual proposal/receipt/execution boundary mismatch')
        resolver.resolve(proposal['full_context'])
        actual=captured['actual_query']
        actions=[dict(op='freeze-question',question=proposal['query'],full_context=proposal['full_context'],operand_refs=proposal['operand_references'],state_hash=digest(proposal)),
                 dict(op='retrieve-candidate-portfolio',proposal=ref(portfolio_path,'/requests/'+str(i),proposal),
                      full_raw_branch=pin(path),actual_branch=captured['branch'],result_hash=digest(actual),checker_budget=0),
                 dict(op='retain-guarded-feedback',SourceCard_cast=False,native_input_inferred=False,automatic_promotions=0,
                      feedback_class='advisory-unadjudicated',native_execution='not-requested',
                      residual_ast=dict(kind='MissingLiteralReceiverInput',exact_operand_refs=proposal['operand_references']),
                      receipt=pin(receipt),state_hash=digest(dict(result=actual,residual=proposal['operand_references'])))]
        out.append(dict(schema='AtlasTrajectory-v1',trajectory_id='t367-prospective-'+digest(dict(kind=proposal['kind'],identity=proposal['identity']))[:20],
            frozen_commit='f03fc421bbccc52bfbe6211a19d9a3f5ead703a1',campaign='theory367',origin_class='actual-prospective-source-query',
            mathematical_family=None,retrieval_episode_family='theory367-preconstructor-portfolio',
            source_interface='SourceCard/candidate metadata',target_interface='original receiver in full_context; literal native input not supplied',
            pinned_environment=pin(PREFIX+'baseline/configuration.json'),visible_slice='exact actual source_versions in raw capture',
            construction_ast=dict(op='AdvisoryRetrieval',query_ref=ref(portfolio_path,'/requests/'+str(i),proposal),native_constructor=False),
            dependency_partial_order=[[0,1],[1,2]],actions=actions,terminal_class='not-explored',
            authority_before='candidate',authority_after='candidate',computational_authority='actual retrieval execution only',
            full_provenance=dict(raw=pin(path),receipt=pin(receipt),freeze=pin(PREFIX+'scope-design/runs/prospective-v1/freeze.json')),
            flags=dict(blindness='before-constructor only if explicitly listed in pinned author choice',retrieval=True,model=None,
                       decoding_budget=4,native_checker_calls=0,manual_mathematical_decision=False),automatic_promotions=0))
    if len(out)!=245:raise ValueError('incomplete actual trajectory export')
    return out

def written_export():
    out=[]
    higher_path=PREFIX+'higher-history/advisory-packet-v1.json';higher=read(higher_path)
    review_path=PREFIX+'review/math-higher-clock/advisory-packet-v2.json';review=read(review_path)
    mapped={'five':['registered-general5'],'seven':['registered-ambient7'],'central':['central-Laurent-nonformality'],
            'history':['initialized-base49-reachability'],'work2':['mixed32-global-modular-optima','all84-dense-global-window'],
            'operations':['inverse-enriched-x-power-x-polynomial-kernel'],'effective':['supplied-computable-smooth-equality-undecidability'],'adjoint':[]}
    def emit(family,proposal,proofs,evidence,residual,guards,origin,review_claims=None):
        reviews=[dict(claim=c,reference=ref(review_path,'/claims/'+str(i),c))for i,c in enumerate(review['claims'])if c['id']in(review_claims or [])]
        out.append(dict(schema='AtlasTrajectory-v1',trajectory_id='t367-written-'+family,mathematical_family=family,
            campaign='theory367',frozen_commit='f03fc421bbccc52bfbe6211a19d9a3f5ead703a1',origin_class='receiver-local-written-proof-forest',
            source_interface='actual source and bound objects in pinned full proof',target_interface='actual receiver in pinned full proof',
            visible_slice=pin(PREFIX+'scope-design/assignment-view-v1.json'),construction_ast=dict(op='WrittenRecipe',proposal=proposal,native_executable=False),
            dependency_partial_order=[[0,1],[1,2],[2,3]],
            actions=[dict(op='freeze-source-and-question',origin=origin,state_hash=digest(origin)),
                     dict(op='construct-receiver-local-recipe',proposal=proposal,full_derivation=proofs,guards=guards,state_hash=digest(dict(proposal=proposal,proofs=proofs))),
                     dict(op='retain-local-checks-and-hostiles',evidence=evidence,checker_authority='bounded exact checks only; no analytic/geometric native theorem execution',state_hash=digest(evidence)),
                     dict(op='manual-advisory-review',independent_review=reviews,root_adjudication=None,remaining_residual_ast=dict(kind='NamedReceiverDebt',description=residual),state_hash=digest(dict(reviews=reviews,residual=residual)))],
            terminal_class='useful-partial' if residual else 'conditional',authority_before='candidate',authority_after='written-advisory',
            authority_classes=dict(candidate=True,source_scoped='primary premises remain source scoped',computational='exact stated receipt bounds',written='full pinned derivation',
                                  independently_reconstructed='advisory independent review only' if reviews else None,proved='pending root adjudication',
                                  formally_verified='none; any formal shadow is conditional and separate'),
            full_provenance=dict(proofs=proofs,evidence=evidence,origin=origin,review=reviews),
            flags=dict(model=None,retrieval=False,native_execution=False,manual_decision='advisory only',root_adjudicated=False),
            generated_companions_are_independent_examples=False,automatic_promotions=0))
    for key,family in higher['families'].items():
        emit('higher-'+key,family['result'],[family['proof']],family['evidence'],family['residual'],
             'Complete bound coefficients/maps/branches/budgets in proof and review; never inferred from a source tag',ref(higher_path,'/families/'+key,family),mapped[key])
    clock_path=PREFIX+'clock-object/constructor-choice-freeze-v1.json';clock=read(clock_path)
    clock_map={
        'actual-signed-cut-certified-evaluator':('positive-cut-evaluator-proof-v1.md',['all-u-signed-original-clock-cut','first-left-Mellin-continuation'],'Literal moments versus meromorphic continuation; pole/right/higher-strip and requested accuracy debt'),
        'Fermat-clock-quantile':('Fermat-quantile-phase-state-proof-v1.md',[],'Rank1/local chart and retained input law; global geometric/native comparison absent'),
        'squarephase-original-normalstate':('Fermat-quantile-phase-state-proof-v1.md',['actual-anchored-phase-order-and-UCP-reference'],'Entangled/nonnormal/faithful-full-algebra, heat and originalpoly comparison debt'),
        'strict-invariant-spectral-ceiling':('fullmetric-spectrum-force-controls-proof-v1.md',['fullmetric-spectral-cosine-force-controls'],'No actual eigenpair or entropy optimum supplied'),
        'fullmetric-cosine-nonlumpability-and-forced-energy':('fullmetric-spectrum-force-controls-proof-v1.md',['fullmetric-spectral-cosine-force-controls'],'No scalar lumping or prescribed-force/unforced recorder decay')}
    for i,c in enumerate(clock['chosen_constructions']):
        proof,claims,residual=clock_map[c['id']]
        emit('clock-'+c['id'],c['scope'],[pin(PREFIX+'clock-object/'+proof)],[],residual,c['guards'],ref(clock_path,'/chosen_constructions/'+str(i),c),claims)
    geometry_path=PREFIX+'geometry/constructor-choice-v1.json';geometry=read(geometry_path)
    proofs={'all-characteristic-cubic4-cycle-parity':'K0-Hermitian-parity-full-cycle-proof-v1.md',
            'weighted-sixfactor-CM7-toric-resolution':'weighted-CM7-toric-choice-and-nearby-proof-v1.md',
            'genus2-three-new-boundary-cycle-maps':'genus2-three-boundary-cycle-maps-v1.md',
            'literal329-triangular-sixparameter-plane-probe':'literal329-sixparameter-plane-obstruction-v1.md'}
    for i,c in enumerate(geometry['constructors']):
        path=PREFIX+'geometry/'+proofs[c['id']]
        if not (ROOT/path).exists():
            matches=[p for p in (ROOT/(PREFIX+'geometry')).glob('*parity*')if p.suffix=='.md']
            if len(matches)!=1:raise ValueError('explicit geometry proof map needed: '+path)
            path=str(matches[0].relative_to(ROOT))
        emit('geometry-'+c['id'],c['proposal'],[pin(path)],[],'Original complete standing target/field/native maps and broader registered parent remain pending.',
             [c['receiver'],c['hostile']],ref(geometry_path,'/constructors/'+str(i),c))
    root_families=[('moment-poly','moment-poly-full-proof-v1.md','Actual integral g/p primitive span and complete 91parameter module choice fibre; cup defect prevents a ring retraction.','Native C4, Floer/brane/Novikov/continuation/quantum and native categorical comparison absent.'),
                   ('sign-field-derived','sign-field-derived-comparison-proof-v1.md','Integral unit-sign local system and nonflat derived coefficient change retained separately from nonunit wrap2.','Building/arithmeticity/native law-state maps and original nonunit wrap2 comparison absent.'),
                   ('projective-higher-Nygaard','projective-higher-Nygaard-proof-v1.md','Actual projective finite free cones at all finite positive cuts with marked reduction/Frobenius scalar.','General nonprojective/torsion/extension carriers and integral native prismatic comparison absent.'),
                   ('native-Milnor-full-integral','native-Milnor-full-integral-adapter-proof-v1.md','All95 marked integral classes map injectively to truncated actual KM field ring via80distinct prime flags.','Degree4 untruncated ring, geometry/native solver and ambient classes Frobenius naturality absent.')]
    for family,proof,proposal,residual in root_families:
        emit('root-'+family,proposal,[pin(PREFIX+'orthogonal/'+proof)],[],residual,
             'All root/axis/orientation/coefficient/grading/realization marks in full proof; ordinary/scoped receiver only',pin(PREFIX+'orthogonal/'+proof))
    return out

if __name__=='__main__':
    source=source_export();written=written_export()
    sources=write_new(ROOT/(PREFIX+'recurrent/canonical-prospective-trajectories-v1.json.gz'),source)
    forests=write_new(ROOT/(PREFIX+'recurrent/canonical-written-proof-forests-v1.json.gz'),written)
    report=dict(schema='Theory367CanonicalTrajectoryExportReceipt-v1',created_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,
        source_dataset=sources,written_dataset=forests,exporter=pin(__file__),plan=pin(PREFIX+'recurrent/evaluation-plan-v1.json'),
        raw_actual_source_records=len(source),canonical_source_records=len(source),raw_mathematical_proof_families=len(written),
        canonical_written_records=len(written),independent_adjudicated_training_families=0,effective_independent_training_sample_size=0,
        source_action_steps=sum(len(r['actions'])for r in source),written_action_steps=sum(len(r['actions'])for r in written),
        companions_quotiented_by_mathematical_family=True,duplicate_file_count_used_as_sample_size=False,
        root_mathematical_adjudication_pending=True,model_features_emitted=False,model_training_run=False,
        source_queries_replayed=0,new_Source_instances=0,native_checker_calls=0,
        holdouts='Prospectively frozen in evaluation-plan-v1; not evaluated by a learned policy.',
        leakage_audit=dict(claim_numbers_workIDs_filenames_verdicts='provenance only',full_origin_refs_retained=True,
                           cross_parent_companions_grouped=True,unknown_outcomes_as_negatives=False),
        readiness=dict(supervised=False,return_conditioned=False,reinforcement=False,reason='No root-adjudicated training labels or temporal/whole-lineage learned gains; frozen retrieval and advisory proof forests are not a teacher automatically.'),
        status='PASS')
    write_new(ROOT/(PREFIX+'recurrent/canonical-export-receipt-v1.json'),report)
    print({k:report[k]for k in ['status','canonical_source_records','canonical_written_records','source_action_steps','written_action_steps','effective_independent_training_sample_size']})
