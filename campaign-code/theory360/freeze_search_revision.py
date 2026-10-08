"""Root-reviewed immutable current-context boundary; activation stays pending."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
paths=['theory360-runtime-dependencies.json','apoly/theory360_search_v2.py','theory360-current-context-publication.json','theory360-search-current-v2.json','theory360-search-manual-v2.md','campaign-code/theory360/publish_current_context.py','campaign-code/theory360/prepare_current_context_docs.py','campaign-code/theory360/freeze_search_revision.py']+[str(p.relative_to(R))for p in (R/'atlas-deltas/theory360-current').rglob('*')if p.is_file()]
backend=pin('apoly/theory360_live_search_current_v2.py');assert "EXTENSION_SHA='PENDING'"in(R/backend['path']).read_text()
x=dict(schema='Theory360CurrentContextRevisionDependencies-v1',pins=[pin(p)for p in sorted(paths)],parent_manifest=pin('theory360-runtime-dependencies.json'),reviewed_unactivated_backend=backend,root_publication=pin('theory360-current-context-publication.json'),authority='zero mathematicalrows;currentpointer/default refinement only; sixactualnativeports unchanged',activation_rule='OnlysoleEXTENSION_SHA literal afterindependentfinalintegrity review; mathematicalservice needs independentdraftreview first',automatic_promotions=0)
p=R/'theory360-search-revision-dependencies.json';assert not p.exists();p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');print('FROZEN currentcontextrevision',len(paths),'pins;',pin(str(p.relative_to(R)))['sha256'])
