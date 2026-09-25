"""Append-only final evidence manifest; no self-referential artifact hashes."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory263_validate import evidence_snapshot

def build():
    validation=json.loads((ROOT/'theory263-validation.json').read_text())
    assert validation['passed'] and validation['automatic_promotions']==0
    for name in ('publication','formal'):
        pinned=validation[name]
        assert file_sha(ROOT/pinned['path'])==pinned['sha256'], 'validated artifact changed: '+name
    assert evidence_snapshot()==validation['tested_snapshot'], 'tested campaign snapshot changed before closure'
    patterns=['theory263*','apoly/theory263*.py','tests/test_theory263*.py',
      'adjudication/theory263/**/*','atlas-deltas/theory263/**/*','halo-deltas/theory263/**/*']
    paths={p.relative_to(ROOT).as_posix() for pattern in patterns for p in ROOT.glob(pattern) if p.is_file()}
    paths|={f'work-{n}.md' for n in range(38531,38579)}
    paths|={'env-lean/EnvLean/Resolvent263.lean','global-relation-complex-roadmap.md'}
    paths.discard('theory263-closure.json')
    pins={p:file_sha(ROOT/p) for p in sorted(paths)}
    manifest='evidence/Theory263-campaign-manifest-v1.json'
    install(manifest,json_data({'schema':'Theory263EvidenceManifest-v1',
      'baseline':'c8c47569e3a0f4c495f30f99e07b3e9d25bd68f9','first_work':38531,'last_work':38578,
      'pins':pins,'automatic_promotions':0,'scope':'new campaign evidence; nested source pins retain original authority'}))
    coverage=json.loads((ROOT/'adjudication/theory263/coverage-v1.json').read_text())
    pub=json.loads((ROOT/'theory263-publication.json').read_text())
    closure={'schema':'Theory263Closure-v1','completed':True,
      'head_before_closure_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'manifest':{'path':manifest,'sha256':file_sha(ROOT/manifest)},
      'validation':{'path':'theory263-validation.json','sha256':file_sha(ROOT/'theory263-validation.json')},
      'source_role_reviewed':coverage['combined_reviewed'],'historical_population':coverage['historical_population'],
      'work_count':48,'grammar_added':pub['grammar_added'],'coordinates_added':pub['coordinates_added'],
      'lanes':{'blind_benchmarks':'four clients15gates, fresh before corpus; hard discharges0',
        'conditioned_corpus':'six selected primary sources,all24wave cards scoped,mirror read-only',
        'orthogonal_discovery':'metric quotient,leaf-tree and retrieval-prompted Fisher bridge',
        'bulk_review':'sixth disjoint tranche with explicit exceptions and coordinate repairs',
        'policy':'14post-freeze instances; trajectories exported,training not ready',
        'formal':'six reusable ring kernels only'},
      'unchanged_clients':['categorical-kahler hard gates','discrete-lie hard gates'],
      'all_fifteen_hard_gates_open':True,'automatic_promotions':0,
      'successor':'resolved plane-cover/join transport; supplied geometric and solid receivers; residual-aware constrained search and leaf-Fisher metric folds'}
    install('theory263-closure.json',json_data(closure))
    print({'files_pinned':len(pins),'works':48,'source_role_reviewed':coverage['combined_reviewed']})

if __name__=='__main__':build()
