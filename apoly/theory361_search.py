"""Exact local CLI revision; retain inherited configuration and command guards."""
from pathlib import Path
import theory360_search_v2 as parent
from theory361_source import CACHE_ROOT

cli=parent.cli
original_load_config=cli.load_config


def load_config(path):
    config=cli.read_json(path)
    if type(config) is not dict or config.get('backend') != 'theory361_live_search_current':
        return original_load_config(path)
    if not {'backend', 'data'} <= config.keys():
        raise ValueError('configuration requires backend and data')
    if not (cli.ROOT/'apoly/theory361_live_search_current.py').is_file():
        raise ValueError('missing exact local Theory361 backend')
    data=config['data']
    if type(data) is not dict or set(data) != cli.DATA_KEYS:
        raise ValueError('data requires atlas/grammar/coordinates/registry only')
    for value in data.values(): cli.repository_path(value)
    return config, {'path': str(Path(path).resolve()), 'sha256': cli.sha(path)}


def chart(args, config):
    from theory323_source_index import ManagedChartDriver
    query=cli.validate_chart(cli.read_json(args.request))
    overlay=cli.read_json(args.overlay) if args.overlay else []
    adapters=cli.read_json(args.adapters) if args.adapters else {}
    if type(overlay) is not list or len(overlay) > 128:
        raise ValueError('overlay must be a list of at most128 proposal records')
    cli.validate_adapters(adapters)
    driver=ManagedChartDriver(cli.ROOT, config['data']['atlas'], overlay,
        adapters.get('adapters', ()), adapters.get('commuting_squares', ()),
        adapters.get('commuting_cubes', ()), cache_dir=CACHE_ROOT)
    try: return driver.run(query)
    finally: driver.close()


def dispatch(args, config):
    if args.command == 'mechanisms': return parent.dispatch(args, config)
    if config['backend'] == 'theory361_live_search_current':
        annotated=dict(config, backend='theory345_live_search_current')
        ancestor=parent.parent
        if args.command == 'chart':
            return ancestor.parent.parent.parent.attach_declaration_cautions(
                chart(args, config), args, annotated)
        return ancestor.parent.parent.parent.attach_declaration_cautions(
            ancestor.parent.parent.original_dispatch(args, config), args, annotated)
    return parent.dispatch(args, config)


cli.load_config=load_config
cli.dispatch=dispatch
main=cli.main
if __name__ == '__main__': raise SystemExit(main())
