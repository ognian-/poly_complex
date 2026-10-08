"""Maintained CLI; explicit native literals and reviewed typed proposal states."""
from pathlib import Path
import theory357_search as parent
import theory323_cache as managed_cache

cli=parent.cli


def dispatch(args,config):
    if args.command=='mechanisms':
        from theory358_mechanisms import ReviewedMechanismService
        return ReviewedMechanismService().run(cli.read_json(args.state),round_id=args.round_id,
            allow_missing=args.abductive,limit=args.limit,index_limit=args.index_limit)
    if config['backend']=='theory358_live_search_current':
        managed_cache.DEFAULT_CACHE_ROOT=Path('/tmp/poly-complex-theory358/atlas-v2')
        annotated=dict(config,backend='theory345_live_search_current')
        return parent.parent.parent.attach_declaration_cautions(parent.parent.original_dispatch(args,config),args,annotated)
    return parent.dispatch(args,config)


cli.dispatch=dispatch
main=cli.main
if __name__=='__main__':raise SystemExit(main())
