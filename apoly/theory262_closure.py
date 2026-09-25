"""Pin all campaign artifacts only after successful scoped validation."""
import json
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    validation=json.loads((ROOT/'theory262-validation.json').read_text())
    assert validation['passed']
    paths=['global-relation-complex-roadmap.md','env-lean/EnvLean/FilteredSPC262.lean']
    paths += [str(p.relative_to(ROOT)) for pattern in ('theory262*','apoly/theory262*.py','tests/test_theory262*.py') for p in ROOT.glob(pattern) if p.is_file()]
    for directory in ('adjudication/theory262','atlas-deltas/theory262','halo-deltas/theory262','evidence/theory262'):
        paths += [str(p.relative_to(ROOT)) for p in (ROOT/directory).rglob('*') if p.is_file()]
    paths += [f'work-{n}.md' for n in range(38491,38531)]
    paths=sorted(set(paths))
    d={'schema':'Theory262CampaignEvidence-v1','baseline':'a2a15ffcd221b500a7f80146a6ccfe6a7800609e',
      'work_range':[38491,38530],'work_count':40,'artifacts':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'current_publication':'theory262-publication-v2.json','superseded_publication_retained':True,
      'authority':'separate main mathematical, computational, source-scoped, kernel-checked and heuristic artifacts',
      'recurrent_lanes':{'blind_benchmarks':'one fresh worker; four clients,15 hard gates unchanged',
        'corpus':'six pinned read-only primary sources after blind freeze; historical recovery',
        'orthogonal_review':'two reused implementation workers with reciprocal skeptical review',
        'trajectory_policy':'14 grouped trajectories and readiness evaluation; training not justified'},
      'automatic_promotions':0,'historical_limit':'old pre-repair filtered code bytes unavailable; v1 receipt retained and explicitly superseded'}
    d['digest']=digest_value(d);install('evidence/Theory262-campaign-v1.json',json_data(d))
    print({'pinned_artifacts':len(paths),'work_count':40})

if __name__=='__main__':build()
