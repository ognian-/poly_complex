"""Exact policy-only readmission contract; candidate review never admits a route."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'apoly/theory261_search.py').is_file())
BASE = 'campaign-code/theory438/policy-migration/'
WRAPPER = BASE + 'policy_bound_search_438_v3.py'
VALIDATOR = BASE + 'migration_contract_v3.py'
POLICY = {'path': 'AGENTS.md', 'bytes': 9947, 'sha256': '228ba4ebf950e0313b9245cb9fb5c71e8fde14e175a757328d71891cc1f8dda2'}
OLD = {
    415: ('a5230a354fb5954cd7e793ab407ce8e47a7d83edd725fc4968b7707a9973adc6', 7583),
    416: ('aff70026a3590f38cc582efd41a9bafab4f7d94ee9f0d3043c208618b36a7dad', 10601),
    417: ('ad4089163133d04ba0bbaecf956c1fb95a6b6cfffa2dfdd7d0c0fafeb899c6f5', 13275),
}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def pin(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def checked(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Exact file pin required')
    path = Path(ref['path'])
    need(not path.is_absolute() and '..' not in path.parts, 'Contained relative file pin required')
    need(pin(path) == ref, 'Changed migration dependency ' + str(path))
    return (ROOT / path).read_bytes()


def historical(number):
    digest, size = OLD[number]
    ref = dict(path=f'campaign-code/theory{number}/root/native-composition-admission-v1.json', bytes=size, sha256=digest)
    return ref, json.loads(checked(ref))


def expected_dependencies(old):
    return [POLICY if x['path'] == 'AGENTS.md' else x for x in old['dependencies']] + [pin(WRAPPER), pin(VALIDATOR)]


def validate(doc, number, *, candidate=False):
    """Permit one policy pin replacement and additive reviewed migration evidence."""
    old_ref, old = historical(number)
    need(pin('AGENTS.md') == POLICY, 'Current live policy changed; new migration review required')
    need(type(doc) is dict, 'Migration admission must be an object')
    mutable = {'status', 'root_adjudicated', 'adjudicated_by', 'authority', 'dependencies', 'evidence', 'policy_migration'}
    need(set(doc) == set(old) | {'policy_migration'}, 'Unexpected migration admission fields')
    for key in set(old) - mutable:
        need(doc[key] == old[key], 'Changed inherited contract field ' + key)
    need(type(doc['automatic_promotions']) is int and doc['automatic_promotions'] == 0, 'Exact zero automatic promotions required')
    need(doc['status'] == ('CANDIDATE-NATIVE-COMPOSITION' if candidate else 'ADMITTED-NATIVE-COMPOSITION'), 'Wrong migration authority status')
    need(doc['root_adjudicated'] is (not candidate), 'Root admission boundary violated')
    need(doc['adjudicated_by'] == ('pending-root-review' if candidate else 'root'), 'Wrong migration adjudicator')
    need(doc['dependencies'] == expected_dependencies(old), 'Migration changes more than current policy and additive wrapper pins')
    evidence = doc['evidence']
    need(type(evidence) is list and evidence[:len(old['evidence'])] == old['evidence'], 'Historical evidence prefix changed')
    migration = doc['policy_migration']
    need(type(migration) is dict and set(migration) == {'schema', 'historical_admission', 'current_policy', 'wrapper', 'validator', 'independent_review', 'root_admission', 'mathematical_contracts_unchanged', 'automatic_promotions'}, 'Exact migration envelope required')
    need(migration['schema'] == 'Theory438NativePolicyMigration-v1' and migration['historical_admission'] == old_ref
         and migration['current_policy'] == POLICY and migration['wrapper'] == pin(WRAPPER)
         and migration['validator'] == pin(VALIDATOR) and migration['mathematical_contracts_unchanged'] is True
         and type(migration['automatic_promotions']) is int and migration['automatic_promotions'] == 0, 'Wrong migration policy binding')
    if candidate:
        need(migration['root_admission'] is None and migration['independent_review'] is None, 'Private candidate cannot imply root or independent approval')
    else:
        for key in ['independent_review', 'root_admission']:
            ref = migration[key]
            need(ref in evidence, 'Migration requires explicit ' + key)
            review = json.loads(checked(ref))
            need(type(review.get('automatic_promotions')) is int and review['automatic_promotions'] == 0 and review.get('current_policy') == POLICY
                 and review.get('wrapper') == pin(WRAPPER) and review.get('validator') == pin(VALIDATOR), 'Review does not bind this implementation and current policy')
            if key == 'independent_review':
                need(review.get('schema') == 'Theory438NativePolicyIndependentReview-v1' and review.get('status') == 'PASS-ADVISORY'
                     and review.get('root_adjudicated') is False, 'Independent review required')
            else:
                need(review.get('schema') == 'Theory438NativePolicyMigrationRootAdmission-v1' and review.get('status') == 'ADMITTED-POLICY-MIGRATION'
                     and review.get('root_adjudicated') is True, 'Explicit root migration admission required')
    for ref in doc['dependencies'] + evidence:
        checked(ref)
    return doc
