"""Integrate returned blind evidence; do not modify mathematical authorities."""
import json
from pathlib import Path
from run_blind_v1 import ROOT, OUT, BASELINE, CONFIG, CLIENTS, now, pin, write

ASSESSMENTS={
 'classical-hodge': dict(
    useful_candidate='The selected octic rational graph inverse and two signed V1 equation classes are existing operands for a same-object comparison. Historical conditional declaration P40351 expects SplitOcticCyclePacket, SelectedHodgeClass and RationalCycleBasis, retaining same-object-square-open.',
    guards=['Specified smooth octic parameter cover and rank24 selected sector','Rational coefficients; retain degree64 and degree16 normalization',
            'Signed cycles need not be effective; selected cohomological identity is not an unrestricted Chow identity'],
    residual='Ordered2x2 comparison against A+C-D,B+C+D, original integral/Pham normalization, denominators and bad-fiber transport remain.',
    falsifier='An exact same-object cycle-class square with the original marking and coefficient guards, followed by explicit native admission.',
    reopening_condition='New normalized period/intersection coordinates or an exact original marked comparison input.'),
 'categorical-kahler': dict(
    useful_candidate='The four actual order13 same-W ramification germs can be tested as local inputs to a global overlap comparison.',
    guards=['Same nonzero object F=i_*nu_*O_N on fixed X=S times A','Retain local Atiyah sign convention, branches and nonfree stalks',
            'Finite formal order is not global Cech coherence or full semiregularity'],
    residual='Global algebraic overlaps, six old nonfree stalks, t0/infinity, slope collisions, eight double points, Cech Hom/d2 and native geometric receiver remain.',
    falsifier='Actual global Cech data with the fixed object, full overlap/triple identities and the required nonlinear geometric arrow.',
    reopening_condition='A producer of global overlap/cochain data on the same object, with reduced versus full semiregularity explicitly distinguished.'),
 'discrete-lie': dict(
    useful_candidate='Original Q8 face and degree2 cocycle operands can be compared through an explicitly marked cellular/bar map.',
    guards=['Original integral rank8 geometric module remains distinct from rank120 Shapiro-induced module',
            'Actual coefficient action, augmentation and original cellular marks','One cyclic completion is not a full source-group action or global building morphism'],
    residual='Original cellular/bar comparison, cup/higher transgressions, full group action and original ordered rank3 building coefficients remain.',
    falsifier='An action-compatible map on original marked chains with all registered actions, followed by the client measurable/globalization guards.',
    reopening_condition='Original marked cellular comparison or a full source-word action containing genuine shear cross-Gram blocks.'),
 'condensed-perfectoid': dict(
    useful_candidate='Historical declaration P44469 names a TensorLimitExchange proposal from FixedBESolidReceiver, CompactDualPresentation and IndependentDerivedAB6. The singular length3 Witt kernel supplies a finite coefficient guard but supplies none of those three receiver-bound inputs.',
    guards=['Singular W3(F3[t,e]/e10) to W3(F3[t,d]/d27) receiver','Frobenius-twisted coefficient action x0,x0^3,x0^9',
            'Ordinary degree-zero Witt operations are distinct from positive-degree de Rham-Witt and solid completed tensor products'],
    residual='Positive-degree F,V,R,d closure, PD/Nygaard comparison, actual solid topology and tensor/limit exchange remain.',
    falsifier='A comparison in the named solid category with explicit completeness and uniform continuity, or all three actual P44469 inputs followed by local proof and native admission.',
    reopening_condition='A genuine positive-degree de Rham-Witt/PD/solid comparison producer with retained singular versus smooth markings, or an independently established derivedAB6 producer on the fixed solid receiver.')
}

def read_result(name):
    return json.loads((OUT/'runs'/(name+'.stdout.json')).read_text())['result']['result']

def main():
    ledger=json.loads((OUT/'prospective-ledger-v1.json').read_text())
    seal=json.loads((OUT/'prospective-seal-v1.json').read_text())
    assert seal['ledger']==pin(OUT/'prospective-ledger-v1.json')
    index=json.loads((OUT/'execution-index-v1.json').read_text())
    assert index['all_passed']
    interrupted={x['name']:x for x in index.get('stopped_or_unexecuted',[])}
    for p in ledger['pins']:
        assert pin(p['path'])==p, p['path']
    standing=[]
    for client,(sort,expected_record) in CLIENTS.items():
        spec=json.loads((ROOT/'benchmark-clients'/(client+'-v31.json')).read_text())
        retrieval=read_result(client+'-reviewed')['reviewed_frontier']
        grammar=read_result(client+'-grammar')
        interface_name=client+'-interfaces'
        if interface_name in interrupted:
            interface_probe=dict(status=interrupted[interface_name]['status'],result=None,
                interruption_or_unexecuted=interrupted[interface_name],
                scheduling_amendment=index['scheduling_amendment'],negative_evidence=False,
                bounds=ledger['bounds'],empty_inputs_are_not_an_impossibility_test=True)
        else:
            interfaces=read_result(interface_name)
            interface_probe=dict(status='completed',result=interfaces,
                receipt=pin(OUT/'runs'/(interface_name+'.stdout.json')),
                bounds=ledger['bounds'],empty_inputs_are_not_an_impossibility_test=True)
        assert retrieval['matches'][0]['id']==expected_record
        record=retrieval['matches'][0]['record']
        row=dict(client_id=client,blind_ledger='campaign-code/theory420/blind-halo/prospective-ledger-v1.json',
            baseline_spec=pin('benchmark-clients/'+client+'-v31.json'),baseline_semantic_digest=spec['digest'],
            exact_output_sort=sort,reviewed_retrieval=dict(record_id=expected_record,record=record,
               query_pin=pin(OUT/'runs'/(client+'-reviewed.stdout.json'))),
            grammar_probe=dict(matched_before_cap=grammar['matched_before_cap'],matches=grammar['matches'],
               declaration_is_current_execution=False,receipt=pin(OUT/'runs'/(client+'-grammar.stdout.json'))),
            native_interface_probe=interface_probe,
            advisory=ASSESSMENTS[client],unchanged_obligations=[o['id'] for o in spec['hard_obligations']],
            residual_before=spec['normalized_residuals'],residual_after=spec['normalized_residuals'],
            authority='advisory sentinel; existing reviewed record retains its own scoped authority; no new benchmark theorem',
            recommendation='Retain all broad obligations open. Preserve existing local operands and reopen only on the named typed trigger.',
            no_op_receipt=dict(client_spec_bytes_unchanged=True,baseline_pin_rechecked=True,
               authoritative_atlas_edits=0,grammar_edits=0,hard_discharges=0),automatic_promotions=0)
        write(client+'-sentinel-v1.json',row)
        standing.append(dict(client_id=client,blind_ledger=row['blind_ledger'],
           sentinel=pin(OUT/(client+'-sentinel-v1.json')),baseline_spec=row['baseline_spec'],
           hard_obligations=len(spec['hard_obligations']),hard_discharges=0,
           grammar_matches=grammar['matched_before_cap'],
           authority=row['authority'],**ASSESSMENTS[client]))
    exact=read_result('orthogonal-exact-record')['reviewed_frontier']
    exploratory=read_result('orthogonal-reopening-query')['reviewed_frontier']
    assert exact['matches'][0]['id']=='t419-analytic-12'
    orthogonal=dict(role='orthogonal historical-reopening skeptic',exact_record='t419-analytic-12',
        retrieved_record=exact['matches'][0]['record'],lexical_returned_ids=[x['id'] for x in exploratory['matches']],
        evidence=pin(OUT/'orthogonal-exact-guard-v1.json'),
        useful_candidate='Use the scalar endpoint separator to test proposed transport of augmented-norm bounds back to original L2.',
        guards=['Scalar domain C([0,1]) is dense in L2','Changing the norm changes the receiver','The exact cable action requires its own original-domain calculation'],
        falsifier='A uniform original L2 bound, or a proved domain restriction excluding endpoint spikes.',
        residual='Actual original-domain cable extension/graph-metric comparison is not supplied by a changed completion.',
        conclusion='Reopening guard independently reconstructed; no promotion or new actual-cable obstruction claimed.',
        lexical_absence_is_not_negative_evidence=True,automatic_promotions=0)
    write('orthogonal-advisory-v1.json',orthogonal)
    write('effort-v1.json',dict(schema='Theory420BlindEffort-v1',
        source_reads=0,source_execution_substantive_credit=0,paper_to_execution_credit=0,
        native_mathematical_checker_calls=0,guard_rational_cases=32,independent_mathematical_families=1,
        administrative_search_runtime_seconds=round(sum(x['elapsed_seconds'] for x in index['receipts']),3),
        substantive_contribution='Independent scalar endpoint nonclosability derivation and receiver-local comparison of returned typed records; no new broad result.',
        effort_accounting_boundary='Reading, pins, view preparation, searches and packet serialization earn no implementation credit. The32 rational cases are one proof family, not32 independent experiments.'))
    write('advisory-v1.json',dict(schema='Theory420SealedBlindAdvisory-v1',campaign='Theory420',
        baseline_commit=BASELINE,sealed_utc=now(),automatic_promotions=0,corpus_reads=0,
        source_phase_may_begin=True,blind_ledger='campaign-code/theory420/blind-halo/prospective-ledger-v1.json',
        prospective_seal=pin(OUT/'prospective-seal-v1.json'),configuration=pin(CONFIG),
        exact_pins=ledger['pins'],standing_clients=standing,orthogonal=pin(OUT/'orthogonal-advisory-v1.json'),
        execution_index=pin(OUT/'execution-index-v1.json'),effort=pin(OUT/'effort-v1.json'),
        scheduling_amendment=index.get('scheduling_amendment'),
        native_probe_statuses={c:('completed' if c+'-interfaces' not in interrupted else interrupted[c+'-interfaces']['status']) for c in CLIENTS},
        blind_boundary=ledger['blind_boundary'],source_scope='No corpus contents read; source_phase_may_begin applies only after this complete sealed packet.',
        total_hard_obligations=15,hard_discharges=0,root_adjudication_required=True,
        authority_separation=['proposal','source-scoped','computationally checked','independently reconstructed','proved','formally verified'],
        non_claims=ledger['non_claims']))
    files=sorted(x for x in OUT.rglob('*') if x.is_file() and '__pycache__' not in x.parts)
    write('seal-v1.json',dict(schema='Theory420BlindSeal-v1',sealed_utc=now(),baseline_commit=BASELINE,
        advisory=pin(OUT/'advisory-v1.json'),files=[pin(x) for x in files],
        automatic_promotions=0,corpus_reads=0,source_phase_may_begin=True))
    print(json.dumps(dict(advisory=pin(OUT/'advisory-v1.json'),seal=pin(OUT/'seal-v1.json'),source_phase_may_begin=True)))

if __name__=='__main__':
    main()
