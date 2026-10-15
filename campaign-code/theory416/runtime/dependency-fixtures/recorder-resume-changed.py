"""Strict checkpoint binding and measured continuation costs.

The sealed producer's mathematics is reused. Each invocation gets a fresh
module; transition instrumentation measures both replays and speculative
budget checks, without patching any shared process module or source file.
"""
from common_v1 import ROOT, need, module, read

PRODUCER = 'campaign-code/theory416/analytic/recorder_resume_v1.py'

def checkpoint_shape(c):
    if c is None:
        return
    need(type(c) is dict and set(c) == {'source_steps', 'recorder_steps', 'state', 'head', 'work', 'history'}, 'exact checkpoint fields')
    need(type(c['source_steps']) is int and 0 <= c['source_steps'] <= 10000, 'genuine bounded checkpoint source_steps')
    need(type(c['recorder_steps']) is int and 0 <= c['recorder_steps'] <= 2000000000, 'genuine bounded checkpoint recorder_steps')
    need(type(c['head']) is int and abs(c['head']) <= 10000, 'genuine bounded checkpoint head')
    need(type(c['state']) is str and len(c['state']) <= 40, 'checkpoint state text')
    need(type(c['work']) is list and len(c['work']) <= 20032, 'bounded work cells')
    last = -10001
    for row in c['work']:
        need(type(row) is list and len(row) == 2 and type(row[0]) is int and last < row[0] <= 20032 and type(row[1]) is str and 1 <= len(row[1]) <= 4, 'canonical strictly ordered work cells')
        last = row[0]
    need(type(c['history']) is list and len(c['history']) == c['source_steps'], 'complete bounded checkpoint history')
    for row in c['history']:
        need(type(row) is list and len(row) == 2 and all(type(v) is str and 1 <= len(v) <= 40 for v in row), 'typed checkpoint instruction history')

def execute(request):
    need(type(request) is dict and set(request) == {'schema', 'left', 'right', 'additional_recorder_budget', 'checkpoint'}, 'exact recorder request fields')
    checkpoint_shape(request['checkpoint'])
    manifest = read('campaign-code/theory416/runtime/recorder-resume-dependencies-v1.json')
    source = module(next(r for r in manifest['dependencies'] if r['path'] == PRODUCER), 'theory416_measured_resume')
    original = source.source.transition
    count = 0
    def measured(*args):
        nonlocal count
        count += 1
        return original(*args)
    source.source.transition = measured
    out = source.execute(request)
    n0 = 0 if request['checkpoint'] is None else request['checkpoint']['source_steps']
    n1 = out['checkpoint']['source_steps']
    newly_executed = n1 - n0
    probes = count - n0 - n1
    need(probes in (newly_executed, newly_executed + 1), 'actual transition accounting identity')
    need(out['additional_recorder_steps'] == sum(out['rule_counts']), 'seven-rule count sum')
    need(out['checkpoint']['history'][:n0] == ([] if request['checkpoint'] is None else request['checkpoint']['history']), 'history prefix preserved')
    need(out['validation_source_steps'] == n0, 'initial validation count')
    out.update(schema='Theory416AccountedRecorderResumeOutput-v1',
               initial_validation_source_steps=n0,
               final_validation_source_steps=n1,
               total_validation_source_steps=n0 + n1,
               new_source_instructions=newly_executed,
               source_transition_probes=probes,
               speculative_budget_probe_count=probes - newly_executed,
               total_source_transition_calls=count,
               checkpoint_history_prefix_preserved=True,
               cost_identity='transition_calls = initial_replay + final_replay + executed_source_instructions + speculative_budget_probe',
               cost_units='Source-transition calls, seven-rule transitions and engine callbacks are distinct; input parsing and pin hashing not charged as source steps.')
    return out

# adversarial changed verified source
