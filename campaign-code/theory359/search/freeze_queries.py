"""Freeze declared cases before designing the Theory359 advisory ranker."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def ref(path):
    p = ROOT / path
    return dict(path=path, sha256=sha256(p.read_bytes()).hexdigest(), bytes=p.stat().st_size)


def main():
    scope = json.loads((ROOT / 'planning/after-theory358/scope-v3.json').read_text())
    rows = [json.loads(x) for x in (ROOT / 'adjudication/theory358/records.jsonl').read_text().splitlines()]
    comparison = json.loads((ROOT / 'campaign-code/theory358/review/runtime-context-comparison-v2.json').read_text())
    literals = [dict(case_id=q['commitment_id'], question=q['question'], origin='inherited-literal-question') for q in scope['questions']]
    contexts = []
    for c in comparison['comparisons']:
        path = c['context_receipt']['path']
        old = json.loads((ROOT / path).read_text())
        contexts.append(dict(case_id=c['case'], commitment_id=c['commitment_id'], question=old['question'], origin='known-port-diagnostic-context', expected_binding_id=c['expected_binding_id'], source=ref(path), full_receiver_residual=c['full_receiver_residual']))
    byid = {r['id']: r for r in rows}
    ports = []
    for c in contexts:
        binding = byid[c['expected_binding_id']]['native_binding']
        ports.append(dict(case_id='exact-' + c['case_id'], question='', declared_intent={k: binding[k] for k in ('input_sort', 'output_sort', 'interface')}, origin='known-port-declared-intent', expected_binding_id=c['expected_binding_id']))
    controls = [
        dict(case_id='empty', question='', expected='empty-query-abstention'),
        dict(case_id='whitespace', question='   ', expected='empty-query-abstention'),
        dict(case_id='punctuation', question='!!!', expected='empty-query-abstention'),
        dict(case_id='unrelated', question='zxqv unexplored zzzz', expected='bounded-no-lexical-match'),
        dict(case_id='unknown-input', question='actual sparse ancilla', declared_intent={'input_sort': 'NonexistentSparseAncillaInput'}, expected='declared-intent-not-visible'),
        dict(case_id='wrong-direction', question='actual sparse ancilla', declared_intent={'input_sort': 'Theory358SparseAncillaConstruction'}, expected='declared-intent-not-visible'),
        dict(case_id='incompatible-sorts', question='actual sparse ancilla', declared_intent={'input_sort': 'Theory358SparseAncillaInput', 'output_sort': 'ActualSNCTripleTorusConstruction358'}, expected='declared-intent-not-visible'),
        dict(case_id='unknown-interface', question='actual sparse ancilla', declared_intent={'interface': 'source-card-to-native-constructor'}, expected='declared-intent-not-visible'),
        dict(case_id='labelled-unknown-sort', question='actual sparse ancilla; input NonexistentSparseAncillaInput', expected='declared-intent-not-visible'),
        dict(case_id='labelled-wrong-output', question='actual sparse ancilla; input Theory358SparseAncillaInput; output ActualSNCTripleTorusConstruction358', expected='declared-intent-not-visible'),
        dict(case_id='source-card-object', question={'schema': 'SourceCard', 'paper_id': '2610.00000', 'input_sort': 'Theory358SparseAncillaInput'}, expected='ValueError'),
        dict(case_id='nonstring-question', question=17, expected='ValueError'),
        dict(case_id='boolean-limit', question='Gamma', limit=True, expected='ValueError'),
        dict(case_id='overlimit', question='Gamma', limit=17, expected='ValueError'),
        dict(case_id='source-suggestions-preserved', question='period', declared_intent={'input_sort': 'NonexistentPeriodInput'}, expected='declared-intent-not-visible', source_policy='Unrelated source suggestions must remain intact even when binding intent abstains.'),
    ]
    pins = ['planning/after-theory358/scope-v3.json', 'theory358-search-feedback-addendum.json', 'adjudication/theory358/manifest.json', 'adjudication/theory358/records.jsonl', 'apoly/theory358_adjudication.py', 'apoly/theory358_live_search_current.py', 'apoly/theory357_literature.py', 'search-current.json', 'search-manual.md', 'mechanism-discovery-protocol.md', 'atlas-trajectory-synthesis-protocol.md', 'atlas-deltas/theory358-addendum/atlas/manifest.json', 'atlas-deltas/theory358-addendum/grammar-manifest.json', 'theory358-addendum-coordinate-delta.json']
    frozen = dict(schema='Theory359BindingQueryFreeze-v1', automatic_promotions=0, baseline_commit='09db66e9bae4a5b85c273765ee0b6c413738e806', freeze_stage='before scoring design or implementation', literal_question_count=63, literal_questions=literals, known_port_contexts=contexts, known_port_declared_intents=ports, controls=controls, evaluation_limits=[1, 4, 16], checker_budget_per_arm=0, authority='advisory prospective visibility repair; known ports are retrospective diagnostics', nonclaims=['No semantic gain or first-origin discovery from known ports', 'No theorem, constructor execution, inferred literal or source-card cast', 'No temporal or whole-lineage holdout advantage'], pins=[ref(p) for p in pins])
    assert len(literals) == 63 and len(rows) == 46
    path = OUT / 'query-freeze.json'
    if path.exists():
        raise ValueError('The original freeze is append-only; create a new version instead.')
    path.write_text(json.dumps(frozen, indent=2, sort_keys=True) + '\n')
    digest = sha256(path.read_bytes()).hexdigest()
    (OUT / 'query-freeze.sha256').write_text(digest + '  query-freeze.json\n')
    print(json.dumps(dict(literal_questions=63, known_contexts=4, declared_intents=4, hostile_controls=len(controls), freeze_sha256=digest)))


if __name__ == '__main__':
    main()
