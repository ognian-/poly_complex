"""Current continuation CLI; dispatch uses actual configured backend/data."""
from pathlib import Path
import theory362_search as parent

cli = parent.cli
original_load_config = cli.load_config


def load_config(path):
    config = cli.read_json(path)
    if type(config) is not dict or config.get('backend') != 'theory363_live_search_current_v2':
        return original_load_config(path)
    if not {'backend', 'data'} <= config.keys():
        raise ValueError('configuration requires backend and data')
    if not (cli.ROOT / 'apoly/theory363_live_search_current_v2.py').is_file():
        raise ValueError('missing exact local Theory363 backend')
    data = config['data']
    if type(data) is not dict or set(data) != cli.DATA_KEYS:
        raise ValueError('data requires atlas/grammar/coordinates/registry only')
    for value in data.values():
        cli.repository_path(value)
    return config, {'path': str(Path(path).resolve()), 'sha256': cli.sha(path)}


def dispatch(args, config):
    if args.command == 'mechanisms':
        return parent.dispatch(args, config)
    if config['backend'] == 'theory363_live_search_current_v2':
        from theory345_search import attach_declaration_cautions, original_dispatch
        annotated = dict(config, backend='theory345_live_search_current')
        if args.command == 'chart':
            return attach_declaration_cautions(parent.chart(args, config), args, annotated)
        # The alias is used only for inherited caution annotations.  Loading,
        # querying, grammar and native dispatch receive the real config.
        return attach_declaration_cautions(original_dispatch(args, config), args, annotated)
    return parent.dispatch(args, config)


cli.load_config = load_config
cli.dispatch = dispatch
main = cli.main
if __name__ == '__main__':
    raise SystemExit(main())
