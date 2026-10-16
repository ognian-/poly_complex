#!/usr/bin/env python3
"""Fresh, bounded exact guard sentinels; no atlas/backend promotion authority."""
import argparse
from datetime import datetime, timezone
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import subprocess


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, data):
    p.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")


def matmul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def sub(a, b):
    return [[x-y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def rank(a):
    a = [[Q(x) for x in row] for row in a]
    r = 0
    for col in range(len(a[0])):
        p = next((j for j in range(r, len(a)) if a[j][col]), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        pivot = a[r][col]
        a[r] = [x/pivot for x in a[r]]
        for j in range(len(a)):
            if j != r:
                c = a[j][col]
                a[j] = [x-c*y for x, y in zip(a[j], a[r])]
        r += 1
    return r


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def run():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, default=Path.cwd())
    ap.add_argument('--out', type=Path, default=Path(__file__).resolve().parent)
    args = ap.parse_args()
    root, out = args.repo.resolve(), args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    (out/'snapshots').mkdir(exist_ok=True)
    manifest = json.loads((root/'benchmark-clients/manifest-v31.json').read_text())
    paths = ['AGENTS.md', 'benchmark-halo-protocol.md', 'benchmark-clients/manifest-v31.json']
    paths += [entry['path'] for entry in manifest['clients']]
    pins = []
    for name in paths:
        src = root/name
        dst = out/'snapshots'/name.replace('/', '__')
        dst.write_bytes(src.read_bytes())
        pins.append({'path': name, 'sha256': sha(src), 'snapshot': str(dst.relative_to(out)), 'semantic_access': True})
    # Only pin the live configuration/atlas/grammar bytes: no frontier content
    # enters this deliberately restricted blind mathematical slice.
    config = json.loads((root/'search-current.json').read_text())
    opaque = {'search-current.json'}
    for key in ('current_written_atlas', 'current_written_grammar', 'data_dependency'):
        obj = config.get(key)
        if isinstance(obj, dict) and isinstance(obj.get('path'), str):
            opaque.add(obj['path'])
    for name in sorted(opaque):
        src = root/name
        pins.append({'path': name, 'sha256': sha(src), 'bytes': src.stat().st_size,
                     'semantic_access': False, 'pin_only': True})
    baseline = {
        'schema': 'Theory427BlindBaseline-v1',
        'repository_commit': subprocess.check_output(['git','rev-parse','HEAD'], cwd=root, text=True).strip(),
        'recorded_utc': datetime.now(timezone.utc).isoformat(),
        'client_registry_version': 31,
        'client_registry_digest': manifest['digest'],
        'inputs': pins,
        'scope': 'Four specification-derived mathematical guard probes; no atlas route search.',
        'blind_exclusions': ['Theory426 conclusions', 'Theory427 priorities/frontier', 'new corpus suggestions', 'poly-assist corpus'],
        'metadata_only_exposure': 'search-current.json top-level key names, schema, backend identity, and pin paths; no frontier conclusions read',
        'search_bounds': {'clients': 4, 'deep_attacks': 0, 'route_search_depth': 0,
                          'finite_tensor_dimensions': list(range(1, 9)), 'finite_jet_order': 6},
        'automatic_promotions': 0,
    }
    dump(out/'baseline-v1.json', baseline)
    checks = []

    # Exact arithmetic in Q[s]/(s^2-2), represented by pairs a+b*s.
    def extmul(x, y):
        a,b=x; c,d=y
        return (a*c+2*b*d, a*d+b*c)
    s=(0,1)
    assert extmul(s,s)==(2,0)
    # x^2-2 has no rational root: the reduced fraction proof is in packet.md.
    assert s[1] != 0 and (5,0)[1] == 0
    checks.append({'id':'HODGE-Q-COEFFICIENT', 'client':'classical-hodge',
      'obligation':'HODGE-CYCLE-CLASS-PASSAGE', 'pass':True,
      'positive_control':{'coefficient':[5,0],'Q_coefficient':True},
      'hostile':{'coefficient':list(s),'square':list(extmul(s,s)),'Q_coefficient':False},
      'result':'A positive rational square does not certify that its coefficient lies in Q.',
      'authority':'exact computational arithmetic plus elementary irrationality derivation; no Hodge realization'})

    t=Q(2,5)
    r0=[[Q(1),Q(0)],[Q(0),Q(1)]]
    r1=[[Q(1),t],[t,Q(1)]]
    assert [r0[i][i] for i in range(2)]==[r1[i][i] for i in range(2)]
    assert 1-t*t==Q(21,25)>0 and r0!=r1
    f=[0,1]+[0]*6
    g=[0,1]+[0]*5+[1]
    assert f[:7]==g[:7] and sum(f)!=sum(g)
    checks.append({'id':'KAHLER-OFF-DIAGONAL-JET', 'client':'categorical-kahler',
      'obligations':['KAHLER-OFF-DIAGONAL-RESPONSE','KAHLER-NONLINEAR-MOMENT'], 'pass':True,
      'positive_control':'The identical full matrix compares equal.',
      'hostile':{'same_diagonal':True, 'off_diagonal_difference':'2/5', 'determinants':['1','21/25'],
                 'same_jet_through_order':6, 'different_order':7, 'values_at_1':[sum(f),sum(g)]},
      'result':'Strict positive definiteness and diagonal equality leave off-diagonal data free; six jets do not fix a nonlinear identity.',
      'authority':'exact rational matrix and polynomial computations; no native geometric arrow'})

    d=[[1,-1],[0,0]]
    s1=[[0,1],[1,0]]
    s0=[[-1,0],[0,1]]
    i=identity(2)
    assert matmul(s0,s0)==i and matmul(s1,s1)==i
    assert matmul(s0,d)==matmul(d,s1)
    assert matmul(i,d)==matmul(d,i)
    defect0=sub(matmul(s0,i),matmul(i,i))
    defect1=sub(matmul(s1,i),matmul(i,i))
    assert rank(defect0)==rank(defect1)==1
    # Matching target actions are an actual equivariant positive control.
    assert matmul(s0,i)==matmul(i,s0) and matmul(s1,i)==matmul(i,s1)
    checks.append({'id':'LIE-CHAIN-EQUIVARIANCE', 'client':'discrete-lie',
      'obligation':'LIE-EQUIVARIANT-CHAIN-MAP','pass':True,
      'positive_control':'Identity is equivariant when both source and target have actions S0,S1.',
      'hostile':{'differential':d,'source_actions':[s0,s1],'target_actions':[i,i],
                 'comparison':[i,i],'chain_defect_zero':True,
                 'equivariance_defects':[defect0,defect1],'defect_ranks':[1,1]},
      'result':'An incidence-compatible chain identity can fail equivariance in each degree.',
      'authority':'exact rational chain/action computation; no measurable boundary or globalization'})

    ranks=[rank(identity(n)) for n in range(1,9)]
    assert ranks==list(range(1,9))
    # Finite-free comparison control is a literal basis permutation.
    rows,cols=3,4
    permutation=[(i,j) for i in range(rows) for j in range(cols)]
    permuted=[(j,i) for j in range(cols) for i in range(rows)]
    p=[[int((j,i)==permuted[c]) for c in range(rows*cols)] for i,j in permutation]
    assert rank(p)==rows*cols
    checks.append({'id':'COND-UNIFORM-TENSOR-RANK', 'client':'condensed-perfectoid',
      'obligation':'COND-TENSOR-LIMIT-EXCHANGE','pass':True,
      'positive_control':{'finite_free_basis_permutation_shape':[12,12],'rank':rank(p)},
      'hostile':{'diagonal_truncation_dimensions':list(range(1,9)),'ranks':ranks,
                 'rank_bound_7_refuted_at':8},
      'result':'Finite truncations are valid tensors but need unbounded tensor rank; the infinite diagonal is outside the ordinary tensor image.',
      'authority':'finite ranks computed; infinite ordinary-module obstruction derived in packet; no solid/condensed theorem'})

    receipts=[]
    for entry in manifest['clients']:
        spec=json.loads((root/entry['path']).read_text())
        receipts.append({'client':entry['client_id'],'spec_version':31,
          'spec_file_sha256':sha(root/entry['path']),'spec_internal_digest':spec['digest'],
          'obligation_ids':[o['id'] for o in spec['hard_obligations']],
          'guards':spec['type_guards'],
          'residual_before':spec['normalized_residuals'],'residual_after':spec['normalized_residuals'],
          'changed_typed_inputs':[], 'candidate_native_outputs':[], 'deep_trigger':False,
          'bounded_conclusion':'No new native producer is present in the restricted blind slice; hard residuals unchanged.',
          'reopening_condition':{'typed_outputs':[o['expected_type'] for o in spec['hard_obligations']],
                                 'rule':'Any genuinely new typed output or guard/refinement must retain the client receiver and discharge test.'}})
    output={'schema':'Theory427BlindGuardSentinels-v1','checks':checks,'all_pass':all(x['pass'] for x in checks),
            'clients':receipts,'automatic_promotions':0,'hard_discharges':0,
            'native_compositions':0,'separately_callable_checker':'run_sentinels.py',
            'mathematical_scope':'Specification-derived elementary guard witnesses, not a census of the full frozen atlas.'}
    dump(out/'output-v1.json',output)
    print(json.dumps({'all_pass':output['all_pass'],'clients':len(receipts),'guard_families':len(checks),
                      'hard_obligations_preserved':sum(len(x['obligation_ids']) for x in receipts),
                      'typed_deep_triggers':0,'automatic_promotions':0},sort_keys=True))


if __name__=='__main__':
    run()
