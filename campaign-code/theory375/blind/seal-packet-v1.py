#!/usr/bin/env python3
"""Seal advisory-only receiver-local readings of eight actual blind queries."""
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent


def utc():
    return datetime.now(timezone.utc).isoformat()


def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())


def load(path):
    return json.loads((ROOT/path).read_text())


def write(name,value):
    path=OUT/name
    if path.exists():
        raise RuntimeError('Do not overwrite sealed evidence: '+str(path))
    path.write_text(json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False)+'\n')


def main():
    first=load('campaign-code/theory375/blind/execution-manifest-v1.json')
    supplement=load('campaign-code/theory375/blind/supplemental-execution-manifest-v1.json')
    questions=load('campaign-code/theory375/blind/question-manifest-v1.json')
    for ref in questions['pins']:
        assert pin(ref['path'])==ref,ref['path']
    clients=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
    reasons={
        '371-geometry-CM15-complete-saturated-exceptional-cycle-family':
            'A pending producer question explicitly lacks actual CH2 cycles/common-surface rational H1 maps and nonzero ordered periods. Exceptional Hodge directions are not cycles; no CycleClassMap, full AlgebraicCycleFamily or same-object filtered comparison is supplied.',
        '369-geometry-integral-Gamma2-full-fibre':
            'The punctured square-line carrier and its Nielsen lifts have integral/coefficient information, with smooth gauge distinguished from an algebraic unit. This is neither the named smooth projective target nor a Chow-to-Hodge/filtered-period square; coefficient extension that kills torsion must not be silently read as rational/integral cycle production.',
        '369-geometry-pure-primitive-CM11-four-kernel-cycle':
            'The scoped actual pushed CH2 cycle and 190/10000 paired supports are mathematical data on a declared CM11 target. Remaining full Hodge-group/divisor-generation, physical marking and target correspondence prevent the full benchmark class-space span and same-object filtered comparison from following. Scoped cycle existence is preserved.',
        '370-frontier-certified-Gamma-normalization-DAG':
            'A pending numerical-enclosure schedule supplies neither an algebraic cycle nor a condensed/solid comparison; its own guard denies promotion from enclosure to algebraic relation. No target coefficient ring, tower or comparison map is constructed.',
        't371-analytic-finite-band-moment-completion-choice-hostile':
            'The same finite moments/reset and distinct degree7 central actions demonstrate completion-choice sensitivity on the specified seven-mode carrier. This does not produce the full off-diagonal matrix, native conjecture arrow, same-object comparison or nonlinear natural correspondence; finite moment equality cannot fill them.',
        't371-nonlinear-volume-flow-native-chain-forcing-observer':
            'This is a pending native chain/force/observer binding. Whole-box nonlinear volume flow does not supply missing recorder-to-chain-to-force maps or the named categorical response carrier; support/rest/viscosity/solution-class guards remain.',
        '369-geometry-moment-spin-Maslov4-source-adapter':
            'Actual positive compact spin Hamiltonian carrier and Maslov data retain source Floer, brane, product-spin and signed-form assumptions. The named categorical response object, products/continuation, spin coherence and native functor remain missing; a source-scoped moment-graph carrier is not any of the four hard receiver outputs.',
        '371-geometry-full-cubic-jet-native-object-adapter':
            'A pending full-third-jet native binding retains metric/prior/section data and coefficient guards. Native coordinate/transition maps, actual embedding tensors and categorical response comparison remain operands; a finite jet alone supplies no nonlinear natural identity.',
        't373-native81-average-least3-no-integral-equivariant-split':
            'The exact rational homology projector and integral (Z/3)^4 quotient defect obstruct an integral equivariant section only on the declared 81-translation/84-marked receiver. They supply no lattice-building chain map, measurable boundary or panel/opposition gluing; cohomology reverses variance and neither arbitrary integral splitting nor rational MHS splitting is ruled out.',
        '369-frontier-signed-rank7-CP-correspondence':
            'The requested CP bimodule/channel and unit/state/expectation/core squares are explicitly pending on a changed finite algebra. A signed finite lattice identification does not provide positivity or the named equivariant global building/boundary receiver.',
        't369-nonextendable-SL3-subgroup-sign-and-induced-rank7':
            'The nonextendable subgroup sign and 1008 Schreier cocycles preserve induced coefficients and central apartment information. The record explicitly still requires an actual equivariant flag/building chain comparison; a rank7 arithmetic module is not a global building morphism, measurable boundary map or rigidity realization.',
        't370-exact-source-action-integral-hostiles':
            'The finite individual source-action controls preserve domains, coefficients and orientation. Their guards explicitly deny general source-to-native bridges; no new action-compatible chain map or all-overlap building gluing is furnished by the written receipt.',
        't369-horizontal-divisor-versus-vertical-specialization-qualification':
            'The finite perfect A-complex has distinct horizontal, generic-vertical and specialized lengths. Its guard explicitly excludes geometric Nygaard/Frobenius, infinite tower, pro-zero and solid tensor-limit maps; finite perfection does not supply the named completed comparison or effective descent.',
        't371-finite-DVR-to-actual-prismatic-tower':
            'This is a pending actual coefficient-system/filtration/support/perfection/strictness/transition producer. Until those native objects exist, there is no perfectoid tower, finite-free condensed comparison, solid base change or tensor-limit exchange map to check.',
        't369-nonsplit-finite-filtered-minor-specialization':
            'A finite minor/specialization and nonstrict x-adic differential provide a scoped hostile control. Source kernel differs from target incoming-image cokernel; no geometric Nygaard or tensor-limit commutation follows and actual filtered DG transitions remain required.',
    }
    hypotheses={
        'classical-hodge':'Scoped CM cycle producers may become useful benchmark inputs if an explicit comparison names the same smooth projective target, preserves Q coefficients/codimension and supplies the full target class-space coverage.',
        'categorical-kahler':'An actual categorical response object and its geometric/native arrows, with full rather than finite-jet matrix data, may convert the guarded moment/Floer or jet carrier into a target-specific comparison.',
        'discrete-lie':'The induced rank7 subgroup-sign coefficients may be inputs to a genuine action-compatible chain comparison once named incidence/action data and panel/opposition coherence are constructed.',
        'condensed-perfectoid':'An actual finite filtered prismatic receiver with literal coefficient transitions and uniform completeness/descent hypotheses may turn finite arithmetic controls into a typed perfectoid/solid comparison problem.',
    }
    falsifiers={
        'classical-hodge':'A receiver-local executable Q-cycle-class comparison square, cycle family spanning the entire named rational Hodge target, and filtration-preserving same-object comparison would falsify the corresponding missing-output conclusion. A single scoped CH2 cycle does not do so.',
        'categorical-kahler':'A native conjecture-carrier full off-diagonal response with the stated identity, geometric arrow, all-object-data comparison and natural nonlinear correspondence would falsify the respective missing-output conclusion.',
        'discrete-lie':'A named action-compatible incidence/augmentation chain map, measurable equivariant boundary map, native overlap/opposition gluing and a rigidity realization retaining lattice/local-field hypotheses would falsify the respective missing-output conclusion.',
        'condensed-perfectoid':'A source-hypothesis finite-free condensed isomorphism, topology-preserving solid base change, completeness-guarded completed tensor/limit equivalence and effective perfectoid descent would falsify the respective missing-output conclusion.',
    }
    packets=[]
    for client in clients:
        specpath='benchmark-clients/'+client+'-v31.json'
        spec=load(specpath)
        broad=load('campaign-code/theory375/blind/'+client+'-stdout-v1.json')['result']['reviewed_frontier']
        exact=load('campaign-code/theory375/blind/'+client+'-hard-types-stdout-v1.json')['result']['reviewed_frontier']
        checks=[]
        for match in broad['matches']:
            r=match['record']
            assert r['native_ports']==0 and r['semantic_executable'] is False
            assert r['receiver_scope_binding'] is False and r['automatic_promotions']==0
            checks.append(dict(record_id=match['id'],score=match['score'],shared_terms=match['shared_terms'],
                               authority_preserved=r['authority_class'],record_kind=r['record_kind'],
                               original_record_guards=r['guards'],remaining_operand=r['remaining_operand'],
                               proposed_guard_rejection=reasons[match['id']],
                               rejection_authority='Fresh manual advisory receiver-type reading; no native checker executed.'))
        assert exact['eligible_records']==0
        packets.append(dict(schema='SentinelDelta',client_id=client,client_spec_pin=pin(specpath),
                            declared_client_digest=spec['digest'],spec_version=31,
                            required_source_operand_types=spec['initial_interfaces'],
                            target_interface=spec['target_interface'],required_guards=spec['type_guards'],
                            hostile_controls_to_retain=spec['hostile_controls'],
                            native_literal_operands_supplied=[],native_execution_status='NOT-RUN-NO-CONCRETE-RECEIVER-INPUT',
                            reason_affected_or_unaffected='Blind baseline only; no campaign delta visible, so no conditioned affected-path claim.',
                            broad_written_sentinel={'library_records':broad['library_records'],'eligible_records':broad['eligible_records'],'displayed_count':len(broad['matches']),'response':pin('campaign-code/theory375/blind/'+client+'-stdout-v1.json')},
                            hard_type_spelling_sentinel={'library_records':exact['library_records'],'eligible_records':0,'response':pin('campaign-code/theory375/blind/'+client+'-hard-types-stdout-v1.json'),'bound':'Literal hard-output spellings in the frozen 383-record written library; no claim that all mathematically equivalent receivers or standalone constructors are absent.'},
                            candidate_packet_readings=checks,hypothesis=hypotheses[client],falsifier=falsifiers[client],
                            residual_before=spec['normalized_residuals'],residual_after=spec['normalized_residuals'],
                            hard_gate_receipts=[dict(obligation_id=o['id'],expected_type=o['expected_type'],status='OPEN',discharge_test=o['discharge_test'],discharge_certificates=[]) for o in spec['hard_obligations']],
                            bounded_conclusion='No hard discharge established by these two pinned written queries and manually read four-record portfolio. Existing scoped results preserve their authority; broader residuals unchanged.',
                            reopening_condition=spec['reopening_policy']+'; supply the actual receiver operands and guard-complete certificates rather than a spelling/token overlap.',
                            Source_boots=0,native_checker_calls=0,native_actions=0,automatic_promotions=0))
    all_runs=first['runs']+supplement['runs']
    assert len(all_runs)==8 and all(r['returncode']==0 for r in all_runs)
    assert all(r['Source_instances']==0 and r['native_checker_calls']==0 for r in all_runs)
    assert sum(len(p['hard_gate_receipts']) for p in packets)==15
    now=utc()
    advisory=dict(schema='Theory375BlindAdvisory-v1',campaign='Theory375',role='fresh-blind-four-client-benchmark-sentinel',
                  authority='ADVISORY-ONLY; root integrator alone adjudicates atlas/grammar admission.',
                  repository_commit=questions['repository_commit'],prepared_utc=now,
                  blind_boundary={'campaign_scope_read':False,'campaign_delta_read':False,'other_campaign_packets_read':False,'roadmap_read':False,'corpus_exposure':False,'constructor_work':False},
                  question_manifest=pin('campaign-code/theory375/blind/question-manifest-v1.json'),
                  supplemental_question_manifest=pin('campaign-code/theory375/blind/supplemental-question-manifest-v1.json'),
                  execution_manifests=[pin('campaign-code/theory375/blind/execution-manifest-v1.json'),pin('campaign-code/theory375/blind/supplemental-execution-manifest-v1.json')],
                  client_manifest=pin('benchmark-clients/manifest-v31.json'),current_client_manifest=pin('benchmark-clients/manifest.json'),
                  query_chronology=all_runs,pins=questions['pins'],clients=packets,
                  accounting={'actual_reviewed_queries':8,'reviewed_owner_instances':8,'Source_boots':0,'native_checker_calls':0,'native_actions':0,'constructors_executed':0,'hard_gate_count':15,'open_hard_gate_count':15,'hard_discharges':0,'automatic_promotions':0,'atlas_mutations':0,'grammar_mutations':0},
                  cross_client_residual='Written scoped results and pending producers are discoverable; no client supplied its native benchmark receiver objects. Native realization, same-object/coefficient/variance guards and full quantifier/effective descent obligations cannot be inferred from token ranking.',
                  deep_attack_trigger='No hard-output producer match was established in the displayed written portfolios; do not start a deep attack on token scores alone. Root may reevaluate a concrete typed frontier delta.',
                  nonclaims=['Eight queries are a bounded written sentinel, not a native path search or exact native guard checker.',
                             'Empty hard-type spelling results are not global impossibility or ontology closure.',
                             'No novel mathematical theorem, general Hodge/Kahler/rigidity/perfectoid bridge or formal verification is claimed.',
                             'The four displayed records per broad query are a portfolio; complete eligible ordering is retained in each raw response.'],
                  lane_status={'four_clients':'completed-cheap-blind-written-sentinels','Source/native':'intentional-no-op: no actual receiver inputs supplied','literature':'not exposed before seal','conditioned':'root successor lane'})
    write('advisory-v1.json',advisory)
    artifact_paths=sorted(str(p.relative_to(ROOT)) for p in OUT.iterdir() if p.is_file() and p.name!='seal-v1.json')
    seal=dict(schema='Theory375BlindSeal-v1',sealed_utc=utc(),campaign='Theory375',status='SEALED-BLIND-ADVISORY',
              repository_commit=questions['repository_commit'],advisory=pin('campaign-code/theory375/blind/advisory-v1.json'),
              artifact_pins=[pin(p) for p in artifact_paths],blind_boundary=advisory['blind_boundary'],
              actual_reviewed_queries=8,all15_hard_gates_open=True,Source_boots=0,native_checker_calls=0,
              native_actions=0,automatic_promotions=0,root_adjudication_required=True,
              evidence_pin_verification='Every initial baseline/protocol/config/manual/client/operator/library pin unchanged at sealing; raw command responses retained.',
              append_only='This seal permits later conditioned work to begin; never rewrite the blind v1 artifacts.')
    write('seal-v1.json',seal)
    print(json.dumps({'advisory':seal['advisory'],'seal':pin('campaign-code/theory375/blind/seal-v1.json'),'artifact_count':len(artifact_paths),'accounting':advisory['accounting']},indent=2))


if __name__=='__main__':
    main()
