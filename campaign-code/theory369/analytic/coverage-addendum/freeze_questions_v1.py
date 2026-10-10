import hashlib
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_search import ReviewedFrontier


def pin(name):
    p = ROOT / name
    data = p.read_bytes()
    return {'path': name, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


coverage_path = 'campaign-code/theory369/analytic/complete-operative-coverage-advisory-v2.json'
coverage = json.loads((ROOT / coverage_path).read_text())
config_path = 'theory369-search-current-v2.json'
configuration = json.loads((ROOT / config_path).read_text())
source_paths = [
    'campaign-code/theory369/integral-history/advisory-proof-v2.md',
    'campaign-code/theory369/review/integral/filtered-Lie-reconstruction-v1.md',
    'campaign-code/theory369/review/integral/semialgebraic-term-equality-probe-v1.md',
    'campaign-code/theory369/review/integral/semialgebraic-and-source-guard-receipt-v1.json',
    'campaign-code/theory369/geometry/theta-actual-full-jet-adapter-v1.md',
    'campaign-code/theory369/geometry/theta-actual-full-jet-receipt-v1.json',
    'campaign-code/theory369/review/geometry/independent-controls-v2.json',
    'campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json',
    'campaign-code/theory369/review/analytic/skeptical-reconstruction-v1.md',
    'campaign-code/theory369/root/mathematical-adjudication-v1.md',
    'campaign-code/theory369/root/scoped-math-admission-v1.json',
]
owner = ReviewedFrontier(configuration)
queries = []
try:
    for index, facet in enumerate(coverage['distinct_facet_probes']):
        variant = facet['full_inherited_facet_variant']
        remaining = variant.get('current_remaining_operand', '')
        if isinstance(remaining, str) and remaining.startswith('{'):
            try:
                decoded = json.loads(remaining)
                remaining = decoded.get('exact_primary_remaining_operand', remaining)
            except json.JSONDecodeError:
                pass
        question = variant.get('explicit_prospective_request') or variant.get('question') or str(remaining)
        literal_query = (facet['facet_id'] + ' ' + str(question) + ' ' + str(remaining))[:3900]
        result = owner.query(literal_query, limit=4)
        assert result['Source_instances'] == result['native_checker_calls'] == 0
        queries.append({'index': index, 'facet_id': facet['facet_id'], 'full_original_variant': variant,
                        'literal_current_question': question,
                        'literal_current_remaining_operand': remaining,
                        'fresh_reviewed_proposal': result,
                        'automatic_promotions': 0})
    owner.verify()
finally:
    owner.close()
assert len(queries) == len({q['facet_id'] for q in queries}) == 105
record = {'schema': 'Theory369AnalyticIndividualQuestionProposalFreeze-v1',
          'source_and_current_reviewed_search_before_individual_constructor_choice': True,
          'queries': queries, 'query_count': 105,
          'pins': [pin(coverage_path), pin(config_path), pin('apoly/reviewed_frontier_search.py')]
                  + [pin(x) for x in source_paths],
          'Source_instances': 0, 'native_checker_calls': 0, 'atlas_mutations': 0,
          'automatic_promotions': 0,
          'interpretation': 'Fresh reviewed-only proposals over the root-admitted written records. The Source backend remains368. Literal proposal matches do not establish semantic applicability, native realization or first-origin novelty. The frozen earlier packet is unchanged.'}
(OUT / 'questions-proposals-frozen-v1.json').write_text(json.dumps(record, indent=2, ensure_ascii=False) + '\n')
print(json.dumps({'questions':105, 'pins':len(record['pins']), 'Source_instances':0, 'native_checker_calls':0}))
