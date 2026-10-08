"""Maintained current search with federated advisory source retrieval."""
from pathlib import Path
import argparse
import theory356_search as parent
import theory323_cache as managed_cache

cli = parent.cli
original_parser = cli.parser


def parser():
    result = original_parser()
    commands = next(action for action in result._actions
                    if isinstance(action, argparse._SubParsersAction))
    mechanisms = commands.add_parser('mechanisms', help='reviewed proposals on an explicitly supplied typed state')
    mechanisms.add_argument('--state', required=True)
    mechanisms.add_argument('--round-id', required=True)
    mechanisms.add_argument('--abductive', action='store_true')
    mechanisms.add_argument('--limit', type=int, default=8)
    mechanisms.add_argument('--index-limit', type=int, default=64)
    return result


def dispatch(args, config):
    if args.command == 'mechanisms':
        from theory357_mechanisms import ReviewedMechanismService
        return ReviewedMechanismService().run(cli.read_json(args.state), round_id=args.round_id,
                                             allow_missing=args.abductive, limit=args.limit,
                                             index_limit=args.index_limit)
    if config['backend'] == 'theory357_live_search_current':
        managed_cache.DEFAULT_CACHE_ROOT = Path('/tmp/poly-complex-theory357/atlas-v2')
        annotated = dict(config, backend='theory345_live_search_current')
        return parent.parent.attach_declaration_cautions(parent.original_dispatch(args, config), args, annotated)
    return parent.dispatch(args, config)


cli.dispatch = dispatch
cli.parser = parser
main = cli.main
if __name__ == '__main__':
    raise SystemExit(main())
