"""Current CLI keeps native guards and inherited declaration cautions."""
import theory345_search as parent
from pathlib import Path
import theory323_cache as managed_cache
cli = parent.cli
original_dispatch = parent.original_dispatch


def dispatch(args, config):
    annotation_config = dict(config)
    if config['backend'] == 'theory349_live_search_current':
        # This CLI process uses a dedicated owned derived cache in its writable
        # temporary directory. The historical cache and its safety rules remain.
        managed_cache.DEFAULT_CACHE_ROOT = Path('/tmp/poly-complex-theory349/atlas-v2')
        annotation_config['backend'] = 'theory345_live_search_current'
    return parent.attach_declaration_cautions(original_dispatch(args, config), args, annotation_config)


cli.dispatch = dispatch
main = cli.main
if __name__ == '__main__': raise SystemExit(main())
