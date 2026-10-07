"""Current CLI preserves declaration authority annotations and native guards."""
import theory345_search as parent
cli = parent.cli
original_dispatch = parent.original_dispatch


def dispatch(args, config):
    annotation_config = dict(config)
    if config['backend'] == 'theory348_live_search_current':
        annotation_config['backend'] = 'theory345_live_search_current'
    return parent.attach_declaration_cautions(original_dispatch(args, config), args, annotation_config)


cli.dispatch = dispatch
main = cli.main
if __name__ == '__main__': raise SystemExit(main())
