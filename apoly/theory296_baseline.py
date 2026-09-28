"""Pin only inherited inputs and protocol for the new campaign."""
import subprocess,json
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','theory296-plan.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
      'search-current.json','search-manual.md','theory295.md','theory295-validation.json',
      'theory295-successor-seed.md','theory295-main-integration.md','theory295-main-integration-addendum.md',
      'theory295-publication-erratum.md','halo-deltas/theory295/manifest.json',
      'benchmark-clients/manifest-v31.json','external/etp/theory290/manifest.json']
    paths+=list(config['data'].values())
    paths+=['theory295-'+s+'.md' for s in ['correspondence','hodge','periods','solid','work2','coherence','circulation','mellin','ac','search']]
    result={'schema':'Theory296Baseline-v1','commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'first_work':39716,'authorized_campaigns':1,'inherited_hard_obligations':15,
      'current_data':config['data'],'automatic_promotions':0,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths]}
    install('theory296-baseline.json',json_data(result));print(result['commit'],len(paths))

if __name__=='__main__':build()
