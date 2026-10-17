"""Root-owned exact closure decision, executed after actual public validation."""
from pathlib import Path
import json
from hashlib import sha256

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = D.parent / 'publication-engineering'

def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = R / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def load(path):
    return json.loads(Path(path).read_text())

def main():
    a = load(P / 'closure-admission-template-v2.json')
    contract = load(D / 'prospective-contract-v1.json')
    report = load(P / 'root-inputs-v4/normalization-report.json')
    completed = report['outputs']['completed-scoped-operands']
    headers = {k: contract[k] for k in ['paper_to_execution_allocation',
        'campaign_success_criteria', 'campaign_hostile_controls', 'campaign_nonclaims']}
    headers['goal_continuation'] = dict(campaign=429, campaign_index=2,
        completed_campaigns=[428], goal_campaigns=list(range(428, 434)),
        goal_complete=False, remaining_after_campaign=[430, 431, 432, 433,
        'Independent aggregate428–433 review', 'Complete unopened434 successor',
        'Final clean HEAD=upstream=live remote'])
    headers['campaign_success_criteria'] = [
        'Advance every inherited receiver question with current producer/guard mathematics, preserving complete binding/source/discovery/discussion coverage.',
        'Execute the octic equations/marking and original quaternionic-carrier questions together with the complete successor frontier.',
        'Fresh blind and conditioned four-client halo, exact-source/adapter/surprise roles, and verifier-constrained trajectories.',
        'At least25percent of actual substantive effort for paper-to-execution, with authority-separated checked constructors.',
        'Adjudicated searchable publication, exact public checks, complete430 handoff, coherent commits and regular pushes.']
    headers['campaign_hostile_controls'] += [
        'Germwise12 mistakenly read as uniform per-fibre dimension, or completed422 moving equations reopened as missing.',
        'Quaternionic carrier claimed compatible with original orientation, markings, metric or elliptic CM type without explicit comparison.',
        'Local first-order conductor integration claimed global or all-order semiregularity.',
        'Source consumer joins counted as independent executions or learning examples.']
    a.update(root_adjudicated=True, adjudicated_by='root', actual_effort_reconciled=True,
        continuity_assembly=pin(P/'assembled-v4/assembly-report.json'),
        selected_records=pin(P/'root-inputs-v4/selected-records-input.json'),
        publication=pin('theory428-scoped-math-publication-v1.json'),
        public_execution_review=pin(D/'public-execution-complete-v1.json'),
        effort=pin(D/'effort-final-v1.json'),
        new_configuration=pin('theory428-search-current-v1.json'),
        new_manual=pin('theory428-search-manual-v1.md'),
        root_publication_admission=pin(D/'publication-admission-v1.json'),
        root_continuity_admission=pin(D/'continuity-admission-v2.json'),
        current_completed_scoped_operands=completed,
        change_reason='Reviewed428 geometric maps, integral norm lattice, germwise algebraic classes and complete cross-line constructions change watched producers; all63 original compound parents remain pending.',
        prospective_search=[pin(D/'prospective-contract-v1.json'),
            pin(D/'search/polarization-receiver-query-v1.json'),
            pin(D/'search/integral-cover-corpus-query-v1.json')],
        source_mechanisms=[pin('theory428-source-context-manifest-v1.json'),
            pin(P/'source-inputs-v3/source-application-updates.json')],
        successor_headers=headers,
        successor_primary_frontier=(D/'successor-narrative-input-v1.md').read_text())
    dest = D/'closure-admission-v1.json'
    assert not dest.exists(), 'Immutable admission already exists'
    dest.write_text(json.dumps(a, indent=2)+'\n')
    print(json.dumps(pin(dest), indent=2))

if __name__ == '__main__':
    main()
