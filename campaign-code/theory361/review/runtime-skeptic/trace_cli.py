"""Run the unchanged actual CLI and receipt successful canonical file reads."""
import builtins
import io
import _io
import json
import os
from pathlib import Path
import runpy
import sys
from hashlib import sha256
from urllib.parse import urlsplit,unquote

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
receipt=Path(sys.argv[1]).resolve()
if not receipt.is_relative_to(OWN):raise ValueError('trace receipt must stay in own review directory')
argv=sys.argv[2:]
entrypoint='apoly/theory361_search.py'
if argv and argv[0].startswith('--entrypoint='):
    entrypoint=argv.pop(0).split('=',1)[1]
if entrypoint not in {'apoly/theory361_search.py','apoly/theory360_search_v2.py'}:
    raise ValueError('only documented current/historical entrypoints are traced')
reads=set()
bytecode=set()
normalized_cache={}
sqlite_connections=set()

def normalize(value):
    if not isinstance(value,(str,bytes,os.PathLike)):return None
    try:
        raw=os.fsdecode(value)
        key=raw if os.path.isabs(raw) else (os.getcwd(),raw)
        if key in normalized_cache:return normalized_cache[key]
        path=Path(raw).resolve()
    except (OSError,TypeError,ValueError):return None
    if path.is_relative_to(OWN):name=None
    elif not (path.is_relative_to(ROOT) or path.is_relative_to(ROOT.parent/'poly-assist')):name=None
    else:name=os.path.relpath(path,ROOT)
    normalized_cache[key]=name
    return name

def audit_sqlite(event,arguments):
    if event=='sqlite3.connect' and arguments:
        target=str(arguments[0])
        if target.startswith('file:'):target=unquote(urlsplit(target).path)
        name=normalize(target)
        if name is not None:sqlite_connections.add(name)

sys.addaudithook(audit_sqlite)

def wrapped(original):
    def open_read(file,*args,**kwargs):
        result=original(file,*args,**kwargs)
        mode=kwargs.get('mode',args[0] if args and isinstance(args[0],str) else 'r')
        if not any(flag in mode for flag in ('w','a','x','+')):
            name=normalize(file)
            if name is not None:
                if name.endswith('.pyc') and '__pycache__' in Path(name).parts:bytecode.add(name)
                else:reads.add(name)
        return result
    return open_read

old_builtin,old_io,old_code,old_io_code=builtins.open,io.open,_io.open_code,io.open_code
builtins.open=wrapped(old_builtin);io.open=wrapped(old_io);_io.open_code=wrapped(old_code);io.open_code=wrapped(old_io_code)
sys.argv=[entrypoint,*argv]
try:
    runpy.run_path(str(ROOT/entrypoint),run_name='__main__')
finally:
    builtins.open,io.open,_io.open_code,io.open_code=old_builtin,old_io,old_code,old_io_code
    receipt.write_text(json.dumps({'schema':'Theory361CanonicalReadTrace-v1','automatic_promotions':0,
        'authority':'successful local canonical file opens during unchanged CLI execution; imports and IO observed, no receiver or verifier replacement',
        'entrypoint':entrypoint,'argv':argv,'paths':sorted(reads),
        'canonical_sqlite_connection_events':sorted(sqlite_connections),
        'derived_bytecode_cache_reads':[{'path':n,'sha256':sha256((ROOT/n).read_bytes()).hexdigest(),
            'canonical_python_source':str(Path(n).parent.parent/(Path(n).name.split('.')[0]+'.py'))} for n in sorted(bytecode)],
        'bounds':['Derived /tmp cache and external Sage/runtime library IO are outside this canonical-data trace.','Existing derived Python bytecode reads are recorded separately with their canonical source path.','SQLite connection audit events are reported separately; successful CLI query metadata establishes that the read-only connection completed.','Explicit generated hostile operator input files in the own advisory directory are excluded.']},indent=2,sort_keys=True)+'\n')
