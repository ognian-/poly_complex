"""Draft maintained CLI: preserve344 cautions without publishing current routing."""
import json
from theory257_adjudication import ROOT, file_sha
import theory324_search as cli

PATH = 'theory344-inherited-declaration-correction.json'
SHA = 'c6f7dced44a181a4081998870c37a70570a8bd63170b7e455606b4c58e8b36fd'
CURRENT_BACKENDS = ('theory344_live_search_current', 'theory345_live_search_current')
original_dispatch = getattr(cli.dispatch, '_theory345_parent_dispatch', cli.dispatch)


def attach_declaration_cautions(result, args, config):
    if config['backend'] not in CURRENT_BACKENDS:
        return result
    if file_sha(ROOT/PATH) != SHA:
        raise ValueError('changed inherited current declaration correction')
    correction = json.loads((ROOT/PATH).read_text())
    result['current_declaration_cautions'] = [correction]
    if args.command == 'grammar':
        for row in result['matches']:
            if row['declaration']['id'] in correction['affected_declarations']:
                row['active_current_authority_annotation'] = correction
    if args.command == 'coordinates':
        for row in result['matches']:
            if row['declaration']['id'] == correction['coordinate_clarification']['id']:
                row['active_coordinate_scope_clarification'] = correction['coordinate_clarification']
    return result


def dispatch(args, config):
    return attach_declaration_cautions(original_dispatch(args, config), args, config)


dispatch._theory345_parent_dispatch = original_dispatch
cli.dispatch = dispatch
main = cli.main
if __name__ == '__main__': raise SystemExit(main())
