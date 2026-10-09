"""Reviewed exact local revision name; all inherited configuration guards retained."""
from pathlib import Path
import theory358_search as parent
import theory323_cache as managed_cache
cli=parent.cli
original_load_config=cli.load_config

def load_config(path):
    config=cli.read_json(path)
    if type(config)is not dict or config.get('backend')!='theory360_live_search_current_v2':return original_load_config(path)
    if not {'backend','data'}<=config.keys():raise ValueError('configuration requires backend and data')
    if not (cli.ROOT/'apoly/theory360_live_search_current_v2.py').is_file():raise ValueError('missing exact local revision backend')
    data=config['data']
    if type(data)is not dict or set(data)!=cli.DATA_KEYS:raise ValueError('data requires atlas/grammar/coordinates/registry only')
    for value in data.values():cli.repository_path(value)
    return config,{'path':str(Path(path).resolve()),'sha256':cli.sha(path)}

def dispatch(args,config):
    if args.command=='mechanisms':return parent.dispatch(args,config)
    if config['backend']=='theory360_live_search_current_v2':
        managed_cache.DEFAULT_CACHE_ROOT=Path('/tmp/poly-complex-theory360/atlas-v1')
        annotated=dict(config,backend='theory345_live_search_current')
        return parent.parent.parent.parent.attach_declaration_cautions(parent.parent.parent.original_dispatch(args,config),args,annotated)
    return parent.dispatch(args,config)
cli.load_config=load_config;cli.dispatch=dispatch
main=cli.main
if __name__=='__main__':raise SystemExit(main())
