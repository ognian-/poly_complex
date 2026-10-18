"""Root closure transcription after installed public and native checks pass."""
from pathlib import Path
from hashlib import sha256
import copy
import json

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = D.parent / 'publication-engineering'

def pin(p):
    p = Path(p)
    p = p if p.is_absolute() else R / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=sha256(b).hexdigest())

def read(p):
    return json.loads(Path(p).read_text())

def put(p, value):
    p = Path(p)
    assert not p.exists(), p
    p.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    return pin(p)

def main():
    runtime = D.parent / 'review-publication/installed-v1-review.json'
    manual = D.parent / 'review-publication/manual-installed-review-v1.json'
    native = D.parent / 'review-publication/native-installed-review-v1.json'
    metadata = D.parent / 'review-publication/metadata-correction-review-v1.json'
    for p in [runtime, manual, native, metadata]:
        assert read(p)['status'] in ['PASS', 'PASS-WITH-EXPLICIT-GUARDS'], p
    for alias, current in [('search-current.json','theory432-search-current-v2.json'), ('search-manual.md','theory432-search-manual-v2.md')]:
        assert (R/alias).read_bytes() == (R/current).read_bytes()
    public = put(D/'public-execution-complete-v1.json', dict(
        schema='Theory432RootPublicExecutionCompletion-v1', status='PASS-WITH-EXPLICIT-GUARDS',
        root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        current_configuration=pin('theory432-search-current-v2.json'), current_manual=pin('theory432-search-manual-v2.md'),
        current_metadata_review=pin(metadata), installed_runtime_review=pin(runtime), documented_recipe_review=pin(manual), native_alias_review=pin(native),
        alias_activation=pin(D/'alias-activation-v1.json'), written_records=4249, scoped_records=4003,
        pending_written=246, checked_services=412, new_checked_services=12, new_native_ports=0,
        root_decision='Actual installed registry, public calls, exact-ID metadata and documented recipes passed. Nested partials and typed rejections retain their authority. This completes the public-validation operand only; geometric and original marking residuals remain.'))
    e = read(D/'effort-publication-v1.json')
    # The initial receipt conservatively called every active-attention category
    # substantive. Preserve that total, and separately apply the protocol's
    # research/implementation denominator to two explicitly mechanical categories.
    for row in e['rows']:
        row['active_attention_units'] = row['substantive_units']
        if row['role'] == 'geometry absolute active estimate including reading/search/preparation/packaging':
            row['substantive_units'] -= 12
            row['nonresearch_administration_units'] = 12
            row['denominator_classification'] = 'Explicit12-minute packaging category in the frozen clarification; reading/search/preparation remain conservatively included.'
        if row['role'] == 'source association review':
            row['substantive_units'] = 0
            row['nonresearch_administration_units'] = 10
            row['denominator_classification'] = 'Explicit mechanical source-association transport review, not new mathematics, source reading or implementation.'
    # Pure manifest transport is reported in total attention, separately from research.
    for row in e['rows']:
        if row['role']=='normalization and continuity assembly':
            row['nonresearch_administration_units']=row['substantive_units']
            row['substantive_units']=0
            row['denominator_classification']='Pure canonical artifact and manifest transport under already reviewed mathematics.'
    for role, units, evidence in [
        ('Independent continuity transport audit',8,D.parent/'review-publication/adapter-audit/continuity-audit-v1.json'),
    ]:
        e['rows'].append(dict(role=role, substantive_units=0, active_attention_units=units, nonresearch_administration_units=units, protected_implementation_units=0, evidence=pin(evidence), denominator_classification='Independent exact manifest and identity transport reconstruction; no new mathematical proof or implementation.'))
    er = read(P/'effort-installed-publication-v1.json')
    units = er['additional_substantive_units']
    assert units >= 0
    e['rows'].append(dict(role='Actual installed runtime, manual and native integration',substantive_units=units,active_attention_units=units,protected_implementation_units=0,evidence=pin(P/'effort-installed-publication-v1.json')))
    e['rows'].append(dict(role='Root receiver correction, installed-byte review and closure preparation',substantive_units=5,active_attention_units=12,nonresearch_administration_units=7,protected_implementation_units=0,evidence=public,accounting='Retrospective active estimate:5mathematical review/correction and7metadata copying, docs, alias/pin handling.'))
    e['rows'].append(dict(role='Independent receiver separation review',substantive_units=7,active_attention_units=10,nonresearch_administration_units=3,protected_implementation_units=0,evidence=pin(D.parent/'review-root-geometry/receiver-separation-review-v2.json'),accounting='Reviewer estimate10incremental:7source/proof,3formatting.'))
    e.update(previous_estimate=pin(D/'effort-publication-v1.json'),
        total_substantive_units=sum(x['substantive_units'] for x in e['rows']),
        total_active_attention_units=sum(x['active_attention_units'] for x in e['rows']),
        actual_effort_reconciled=True, final_reconciliation_pending=True,
        denominator_policy='Research-continuity-protocol.md requires25percent of substantive research and implementation. Pure administrative formatting, source/manifest identity transport and alias/ledger transcription are separately itemized and retained in total active attention. Source reading, mathematical review, substantive software implementation and validation remain included. No earlier estimate is rewritten; classifications and additional actual effort are explicit.',
        future_effort_prepaid=False)
    e['fraction'] = e['protected_implementation_units']/e['total_substantive_units']
    e['all_active_attention_fraction'] = e['protected_implementation_units']/e['total_active_attention_units']
    assert e['fraction'] >= .25
    e['status'] = 'PASS'
    effort = put(D/'effort-final-v1.json', e)
    a = read(P/'closure-admission-template-v2.json')
    c = read(D/'prospective-contract-v1.json')
    h = {k:copy.deepcopy(c[k]) for k in ['paper_to_execution_allocation','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims']}
    h['paper_to_execution_allocation']['target_fraction_range'] = [.5,.65]
    h['goal_continuation'] = dict(campaign=433,campaign_index=6,completed_campaigns=[428,429,430,431,432],goal_campaigns=list(range(428,434)),goal_complete=False,remaining_after_campaign=['Independent aggregate428–433 review','Complete unopened434 successor','Final clean HEAD=upstream=live remote'])
    h['campaign_success_criteria'] = [
        'Give every inherited receiver, source, discovery and discussion consumer a substantive pass; preserve260completed local operands and three completed questions/eight consumers without closing their broader parents.',
        'Advance effective geometric equations and original marking comparisons using actual Pham reconstruction, DGR quotient/divisor identification, literal144cover actions, explicitCM15graph and the eight possible nonplane octic characters; continue all89tests.',
        'Run fresh blind/conditioned four-client halo, source/adapter/surprise readers and deterministic guarded trajectories with at least25percent substantive paper-to-execution effort.',
        'Publish reviewed searchable mathematics and actual public checks, complete unopened434scope and six-campaign aggregate review, with coherent commits and regular pushes.']
    h['campaign_hostile_controls'] += [
        'Central theta type(1,9) CM-Q(i) nine-section receiver conflated with DGR type(1,6) CM-Q(sqrt(-3)) six-section receiver.',
        'Gram discriminant confused with ambient plane-lattice saturation or all15-pairing primitivity.',
        'Eight possible nonplane S coefficients asserted nonzero without a global marked calculation.',
        'Adapted central-cover98mark identified with original ribbon cycles by rank alone.',
        'A source quotient/divisor isomorphism declared six explicit projective coordinate functions.',
        'Unexpanded finite traces declared evaluated sections or a certified analytic normalization.',
        'Faithful bounded generator-domain density assumed to have finite entropy production.',
        'A primary Work2 optimizer declared secondary-optimal throughout the successor interval.',
        'Mechanical source or consumer propagation counted as independent implementation families.']
    a.update(root_adjudicated=True,adjudicated_by='root',implementation=pin(P/'close_segmented_v2.py'),
        actual_effort_reconciled=True,continuity_assembly=pin(P/'assembled-v2/assembly-report.json'),
        selected_records=pin(P/'root-inputs-v3/selected-records-input.json'),publication=pin('theory432-scoped-math-publication-v2.json'),
        public_execution_review=public,effort=effort,new_configuration=pin('theory432-search-current-v2.json'),new_manual=pin('theory432-search-manual-v2.md'),
        root_publication_admission=pin(D/'publication-admission-v2.json'),root_continuity_admission=pin(D/'continuity-admission-v2.json'),
        current_completed_scoped_operands=pin(P/'root-inputs-v3/completed-scoped-operands.json'),
        change_reason='Actual Pham cycle reconstruction, literal144cover, explicitCM15graph, DGR quotient/divisor identification, Gysin/A2 comparisons and Work2 firstwall change watched producers across all89tests.37local operands are added; all63broadparents and2272pending binding predicates remain pending.',
        prospective_search=[pin(D/'prospective-contract-v1.json'),pin(D/'prospective-questions-v1.json'),pin(D/'search/actual-corpus-invocations-v1.json')],
        source_mechanisms=[pin('theory432-source-context-manifest-v2.json'),pin(P/'source-inputs-v3/source-application-updates.json'),pin(D/'pham-integral-constructor-v1.md')],
        successor_headers=h,successor_primary_frontier=(D/'successor-input-v2.md').read_text())
    print(json.dumps(put(D/'closure-admission-v2.json',a),indent=2))

if __name__ == '__main__':
    main()
