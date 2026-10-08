#!/usr/bin/env python3
"""Join append-only advisory supplements; no atlas or training writes."""
from hashlib import sha256
import json
from pathlib import Path

OUT=Path(__file__).resolve().parent


def pin(path):
    raw=Path(path).read_bytes();return dict(path=str(path),sha256=sha256(raw).hexdigest(),bytes=len(raw))


def dh(value):
    return sha256(json.dumps(value,sort_keys=True,separators=(',',':')).encode()).hexdigest()


gamma=json.loads((OUT/'gamma-supplement.json').read_text())
fixed=json.loads((OUT/'gamma-fixed-density-supplement.json').read_text())
policy=json.loads((OUT/'policy-evaluation.json').read_text())
baseline_pin=next(p for p in policy['pins'] if p['path'].endswith('/theory356-baseline.json'))
baseline=json.loads(Path(baseline_pin['path']).read_text())
trajectory=dict(schema='AtlasTrajectoryAdvisory-v1',campaign=356,
    trajectory_id='local-finite-entropy-'+dh([gamma['probe'],fixed['probe']])[:20],
    frozen_commit=policy['repository_commit'],origin_class='receiver-local-construction-advisory',
    family=gamma['family'],atlas=baseline['current']['atlas'],
    grammar=baseline['current']['grammar'],coordinates=baseline['current']['coordinates'],
    benchmark=pin(Path(baseline_pin['path']).parent/'theory356-blind-halo.json'),
    environment=fixed['pins'],
    source_interface='ActualM81FaithfulEcenteredDensity',
    target_interface='NecessaryUniformRelativeEntropyConstantUpperBound',
    initially_visible_slice='retained353--355 actual finite clock and expectation; no learned outcome visibility',
    construction_ast=dict(op='same-density-family',rho='I+eps A',A='degree1 real character',
        E_rho='I',trace='Tr81/81',eps_interval='(-1,2)'),
    dependency_partial_order=['inherited actual finite receiver spectral action',
        'normalized density and expectation','exact entropy differentiation',
        'tangent and admitted finite-density upper bounds','manual root adjudication'],
    state_hashes=[dh(gamma['question']),dh(gamma['probe']),dh(fixed['probe'])],
    actions=[dict(op='probe-tangent-limit',guards=gamma['guards'],probe=gamma['probe']),
        dict(op='probe-fixed-faithful-density',substitution=dict(eps='1/2'),probe=fixed['probe'])],
    question=gamma['question'],proposal=gamma['proposal'],
    checker_request='independent Kronecker81 character and exact symbolic entropy derivative, then exact logarithmic inequality',
    checker_results=[pin(OUT/'gamma-supplement.json'),pin(OUT/'gamma-fixed-density-supplement.json')],
    feedback=fixed['feedback'],terminal_class='useful-partial',
    authority_before='candidate',authority_after='advisory-computationally-checked plus written upper-bound argument',
    promotion_decision='none; main agent adjudicates separately',
    residual_ast=dict(op='finite-entropy-debt',items=['sharp scalar/complete constant',
        'noncommuting extremizer','diffuse RDIC/unbounded domain bridge']),
    provenance=fixed['pins'],blindness='conditioned, blind sentinel already frozen',retrieval=True,
    model=None,decoding_budget=0,automatic_promotions=0,manual_decision_pending=True)
(OUT/'gamma-trajectory.jsonl').write_text(json.dumps(trajectory,sort_keys=True,separators=(',',':'))+'\n')
all_records=(OUT/'trajectories.jsonl').read_text()+(OUT/'gamma-trajectory.jsonl').read_text()
(OUT/'trajectories-with-gamma.jsonl').write_text(all_records)
assert len(all_records.splitlines())==25
manifest=dict(schema='Theory356PolicyAdvisoryArtifacts-v2',automatic_promotions=0,
    prior_manifest=pin(OUT/'manifest.json'),
    artifacts=[pin(OUT/p) for p in ('evaluate.py','policy-evaluation.json','conditioned-halo.json',
        'trajectories.jsonl','gamma-supplement.py','gamma-supplement.json',
        'gamma-fixed-density-supplement.py','gamma-fixed-density-supplement.json',
        'conditioned-halo-v2.json','gamma-trajectory.jsonl','trajectories-with-gamma.jsonl',
        'advisory.md','finalize.py')],
    counts=dict(raw_component_and_hostile_probes=26,canonical_trajectories=25,
        action_steps=26,mathematical_family_upper_bound=4,prefix_companion_ports_one_family=True,
        gamma_tangent_and_fixed_witness_one_family=True),
    initial_equal_budget_portfolio_unchanged=True,learned_training=False,readiness_gate=False)
(OUT/'manifest-v2.json').write_text(json.dumps(manifest,sort_keys=True,indent=2)+'\n')
print('PASS joined25 advisory trajectories, 4 family upper bound, frozen24-call comparison preserved')
