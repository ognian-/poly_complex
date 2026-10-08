"""Maintained CLI with explicit native inputs and reviewed question pinning."""
from pathlib import Path
import theory358_search as parent
import theory323_cache as managed_cache
cli=parent.cli
def dispatch(args,config):
    if args.command=='mechanisms':return parent.dispatch(args,config)
    if config['backend']=='theory359_live_search_current':
        managed_cache.DEFAULT_CACHE_ROOT=Path('/tmp/poly-complex-theory359/atlas-v2')
        annotated=dict(config,backend='theory345_live_search_current')
        return parent.parent.parent.parent.attach_declaration_cautions(parent.parent.parent.original_dispatch(args,config),args,annotated)
    return parent.dispatch(args,config)
cli.dispatch=dispatch
main=cli.main
if __name__=='__main__':raise SystemExit(main())
