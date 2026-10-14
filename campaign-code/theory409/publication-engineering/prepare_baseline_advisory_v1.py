# Exact predecessor implementation: {'path': 'campaign-code/theory408/publication-engineering/prepare_baseline_advisory_v1.py', 'bytes': 5852, 'sha256': '7a0826f608b835ca9d2055aba3d77420df9a65c84b52063976c3cad8c99595ab'}
"""Print an exact408 baseline proposal; never write root artifacts or pointers.

Root supplies its actual goal receipt, clean observation and frozen predecessor
pointer. Existing observations are checked rather than fabricated after agents
start working. Redirect output only to a reviewed new engineering revision.
"""
from pathlib import Path
from hashlib import sha256
import argparse, json, re, subprocess

ROOT = Path(__file__).resolve().parents[3]
CAMPAIGN = 409
D = 'campaign-code/theory409/'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def literal(path):
    need(type(path) is str and path and not Path(path).is_absolute()
         and '..' not in Path(path).parts and str(Path(path)) == path,
         'A literal repository-relative path is required')
    target = ROOT/path
    need(target.resolve() == target and not target.is_symlink(), 'Symlinked input')
    return target


def pin(path):
    raw = literal(path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads(literal(path).read_bytes())


def checked(ref):
    need(type(ref) is dict and {'path', 'bytes', 'sha256'} <= ref.keys(), 'Exact input pin required')
    need(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')},
         'Changed input: '+ref['path'])
    return read(ref['path'])


def proposal(commit, goal_path, observation_path, pointer_path, scope_path):
    need(re.fullmatch(r'[0-9a-f]{40}', commit) is not None, 'Exact repository commit required')
    observation = read(observation_path)
    need(observation['repository_commit'] == commit, 'Root observation commit differs')
    need(observation['clean_at_initial_turn_inspection'] is True, 'Initial clean observation absent')
    need(observation['upstream_head'] == observation['live_remote_head'] == commit,
         'Root observation does not establish pushed baseline')
    goal = read(goal_path)
    need(goal['goal']['status'] == 'active', 'Root goal receipt must have been active')
    pointer = read(pointer_path)
    need(pointer['active_campaign'] == 'Theory408' and pointer['active_campaign_status'] == 'actual-clean-closed',
         'Expected exact closed407 predecessor pointer')
    frontier = checked(pointer['frontier_manifest'])
    need(frontier['successor'] == pin(scope_path), 'Complete successor pin differs')
    from verify_predecessor_v1 import verify
    predecessor_check = verify()
    need(pointer['operational_search'] == predecessor_check['configuration'] and pointer['current_manual'] == predecessor_check['manual'], 'Must capture actual final407 v2 configuration/manual')
    cfg = checked(pointer['operational_search'])
    atlas = cfg['current_written_atlas']
    grammar = cfg['current_written_grammar']
    # Config fields are repository paths in this schema, not reference objects.
    atlas_ref = pin(atlas) if isinstance(atlas, str) else atlas
    grammar_ref = pin(grammar) if isinstance(grammar, str) else grammar
    checked(atlas_ref)
    checked(grammar_ref)
    checked(pointer['current_receiver_coverage']) if not pointer['current_receiver_coverage']['path'].endswith('.gz') else need(
        pin(pointer['current_receiver_coverage']['path']) == pointer['current_receiver_coverage'], 'Changed coverage pin')
    need(pin(pointer['current_manual']['path']) == pointer['current_manual'], 'Changed manual pin')
    ledger_path = 'discovery-frontier/commitments-v1.jsonl'
    ledger = subprocess.check_output(['git', 'show', commit+':'+ledger_path], cwd=ROOT)
    live_ledger = literal(ledger_path).read_bytes()
    need(live_ledger.startswith(ledger), 'Pinned baseline ledger is not the live immutable prefix')
    ledger_ref = dict(path=ledger_path, bytes=len(ledger), sha256=sha256(ledger).hexdigest(),
                      events=len(ledger.splitlines()))
    old_prefix = frontier['event_prefix']
    need(sha256(ledger[:old_prefix['bytes']]).hexdigest() == old_prefix['sha256'], 'Changed published ledger prefix')
    baseline = dict(schema='Theory409CampaignBaseline-v1', automatic_promotions=0,
                    repository_commit=commit, goal=pin(goal_path),
                    baseline_observation=pin(observation_path),
                    predecessor_scope=pin(scope_path), ledger_prefix=ledger_ref,
                    current_search=pointer['operational_search'], current_manual=pointer['current_manual'],
                    current_atlas=atlas_ref, current_grammar=grammar_ref,
                    operative_coverage=pointer['current_receiver_coverage'],
                    pending_discussion_supplements=pointer['pending_discussion_supplements'],
                    opening_status='Predecessor closed baseline pinned; root opens complete408 scope only after frozen fresh blind pass and continuity adoption.')
    return dict(status='ADVISORY-ONLY', root_adjudicated=False, automatic_promotions=0,
                intended_root_destination='theory409-baseline.json',
                exact_predecessor_pointer=pin(pointer_path), predecessor_qualification_check=predecessor_check, baseline=baseline,
                root_adoption_required=True, filesystem_writes=0,
                mathematical_execution_credit=0, source_execution_credit=0)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repository-commit', required=True)
    parser.add_argument('--goal', required=True)
    parser.add_argument('--observation', required=True)
    parser.add_argument('--pointer', required=True)
    parser.add_argument('--scope', default='planning/after-theory408/scope-v1.json')
    args = parser.parse_args()
    print(json.dumps(proposal(args.repository_commit, args.goal, args.observation, args.pointer, args.scope),
                     sort_keys=True, indent=2))
