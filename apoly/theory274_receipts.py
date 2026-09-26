"""Freeze main review, exact-check source correction, and selective Lean receipt."""
import json
import re
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(path):
    return {'path': path, 'sha256': file_sha(ROOT / path)}

def build():
    source = 'env-lean/EnvLean/Theory274Core.lean'
    assert not re.search(r'\bsorry\b', (ROOT/source).read_text())
    command = ['./lean-env.sh','lake','env','lean','EnvLean/Theory274Core.lean']
    p = subprocess.run(command, cwd=ROOT, text=True, capture_output=True)
    assert p.returncode == 0, p.stdout + p.stderr
    names = ['commuting_transport_preserves_minus','injective_transport_nonzero',
             'factor_through_killed_map','two_rate_partial_fraction','proportional_coordinates']
    for name in names:
        assert "'Theory274."+name+"' depends on axioms: [propext, Classical.choice, Quot.sound]" in p.stdout
    install('theory274-formal.json', json_data({
        'schema':'Theory274Formal-v1','source':pin(source),'explanation':pin('theory274-formal.md'),
        'command':command,'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,
        'environment':[pin(x) for x in ['SETUP.md','lean-env.sh','env-lean/lean-toolchain',
                            'env-lean/lakefile.toml','env-lean/lake-manifest.json']],
        'general_variable_theorems':len(names),'theorems':['Theory274.'+n for n in names],
        'axioms':['propext','Classical.choice','Quot.sound'],'contains_sorry':False,
        'development':'one failed rewrite corrected; successful development compiles precede this captured receipt',
        'full_project_build_claimed':False,'deep_geometric_or_analytic_theorems_formalized':False,
        'automatic_promotions':0}))

    old = json.loads((ROOT/'theory274-math-checks.json').read_text())
    from theory274_math import exact_checks
    current = exact_checks()
    assert current == {k:v for k,v in old.items() if k!='pins'}
    install('theory274-math-checks-corrected.json', json_data({
        'schema':'Theory274MathCheckCorrection-v1','prior_receipt':pin('theory274-math-checks.json'),
        'corrected_sources':[pin(x) for x in ['theory274-mellin.md','theory274-hodge.md','apoly/theory274_math.py']],
        'explanation':'Mellin reduced versus unreduced homology wording corrected after independent review. Exact arithmetic unchanged; repeat finite checks agrees.',
        'checks':current,'analytic_proof_by_computation':False,'automatic_promotions':0}))

    mirror_paths = ['../poly-assist/wave-36.md','../poly-assist/wave-36-track6-assembly.md',
      '../poly-assist/wave-36-corpsA-authoring.md','../poly-assist/wave-36-corpsB-authoring.md',
      '../poly-assist/derived/arxiv/packets/wave36-track6-packets.jsonl']
    for path in mirror_paths:
        assert (ROOT/path).is_file(), path
    install('theory274-wave36-adjudication.json', json_data({
        'schema':'Theory274Wave36Adjudication-v1','authority':'main receiver-local review',
        'argument':pin('theory274-wave36-adjudication.md'),'mirror_inputs':[pin(p) for p in mirror_paths],
        'counts':{'raw_rows':522,'within_arm_unique':472,'content_judged':160,'deep_packets':12},
        'rejected_claims':['matched overlay causal gain','backlog-new equals mathematically new',
          '5882 absent from atlas','bounded misses certify negative ledgers','guard-only Hodge-condensed adapter'],
        'matched_test':pin('theory274-search-attempt-001.json'),
        'frozen_portfolio':pin('theory274-search-portfolio.json'),
        'adjudications':[
          {'card':'T274-S-HODGE','state':'partial-new-scoped-construction','proof':pin('theory274-hodge.md'),
           'remaining':'evaluated scalar pairing and same-cycle covariance'},
          {'card':'T274-S-SOLID','state':'proved-native-criterion-and-separator','proof':pin('theory274-solid.md'),
           'remaining':'specified smaller generating family; global perfectoid receiver'},
          {'card':'T274-S-MELLIN','state':'proved-adjacent-new-receiver','proof':pin('theory274-mellin.md'),
           'remaining':'not original triple-Gamma deformation; no group/subfactor map'},
          {'card':'T274-S-PROJECTIVE','state':'proved-scoped-reconstruction','proof':pin('theory274-corpus.md'),
           'remaining':'general objects need enhanced diagonal data'}],
        'first_origin':'source/manual-authored, not search-first; blind map question independently matches one family',
        'new_nonoverlay_ingredient_IDs':0,'same_query_pairs':6,
        'mirror_mutated':False,'negative_ledgers_closed':0,'native_bindings_added':0,'automatic_promotions':0}))
    print('Main formal, corrected finite and Wave36 receipts frozen', flush=True)

if __name__ == '__main__':
    build()
