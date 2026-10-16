#!/usr/bin/env python3
"""Plan first; --apply installs immutable artifacts. Activation is explicit."""
import argparse
import json
import runpy
from pathlib import Path
import publication_io_v1 as io
from preflight_v3 import validate, check_refs
from campaign_context_v2 import load_capture
from optional_search_admission_v1 import validate_optional_search, validate_installed_optional_search

HERE=Path(__file__).resolve().parent
SCRIPTS={'publish':'publish_scoped_math_v4.py','assemble':'assemble_records_v5.py',
         'continuity':'finalize_continuity_v3.py'}


def activate_aliases(aliases, apply=False):
    """Precheck every expected alias; interrupted activation is repeatable."""
    for alias,current,parent in aliases:
        io.require(io.raw_bytes(alias) in (io.raw_bytes(parent),io.raw_bytes(current)),
                   'Alias changed by another owner: '+alias)
    if apply:
        for alias,current,parent in aliases:
            io.atomic_write(alias,io.raw_bytes(current))


def activation(apply):
    validate('activate')
    required=['theory422-work-evidence-manifest-v1.json','theory422-source-context-manifest-v1.json',
              'halo-deltas/theory422/manifest.json','campaign-code/theory422/trajectory/publication-manifest-v1.json',
              'campaign-code/theory422/root/continuity-conservation-v1.json',
              'planning/after-theory422/scope-v1.json','campaign-code/theory422/executed-scope-v1.json']
    for path in required:
        io.require(io.exists(path),'Activation missing complete artifact: '+path)
        # The complete scopes are checked by continuity, including exact old
        # question preservation; traversing nested history again adds no claim.
        if not path.endswith('scope-v1.json'):
            check_refs(io.read(path))
    conservation=io.read(required[4])
    io.require(conservation['status']=='PASS','Continuity conservation did not pass')
    successor=io.read(required[5])
    io.require(not successor['goal_complete'] and not successor['goal_scope_achieved'] and successor['enclosing_goal_still_active'] is True, 'Publication activation cannot complete the active campaign goal')
    ledger=io.raw_bytes(io.LEDGER)
    io.require(len(ledger.splitlines())==conservation['closing_events'], 'Ledger does not match finalized event count')
    io.require(successor['opening_prefix']==dict(bytes=len(ledger),sha256=io.sha256(ledger).hexdigest()), 'Finalized ledger prefix differs')
    capture=load_capture()
    # V18: check the same explicit admission before either alias can move.
    optional_search=validate_optional_search(io.read('campaign-code/theory422/root/publication-contract-v1.json'),io.read,io.pin)
    validate_installed_optional_search(io.read('theory422-search-current-v1.json'),optional_search)
    from native_admission_v5 import validate_native, installed_configuration_counts
    contract=io.read('campaign-code/theory422/root/publication-contract-v1.json')
    installed_configuration_counts(io.read('theory422-search-current-v1.json'),contract,validate_native(contract),capture,io.read,io.pin)
    aliases=[('search-current.json','theory422-search-current-v1.json',capture['current_search']['path']),
             ('search-manual.md','theory422-search-manual-v1.md',capture['current_manual']['path'])]
    # Both destinations prechecked; each rename atomic. An interruption between
    # aliases is repaired by rerunning activate, never by rerunning continuity.
    activate_aliases(aliases,apply)
    return dict(status='ACTIVATED' if apply else 'ACTIVATION-DRY-RUN-PASS',aliases=[a for a,_,_ in aliases],goal_complete=False,automatic_promotions=0)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=[*SCRIPTS,'all','activate'])
    parser.add_argument('--apply',action='store_true',help='Root-authorized installation after a successful full in-memory plan')
    args=parser.parse_args()
    io.require(__debug__,'Use ordinary Python; -O is unsupported')
    io.ACTIVE=True
    with io.publication_lock():
        if args.stage=='activate':
            result=activation(args.apply)
        else:
            stages=list(SCRIPTS) if args.stage=='all' else [args.stage]
            for stage in stages:
                runpy.run_path(str(HERE/SCRIPTS[stage]),run_name='__publication_stage__')
            result=io.plan_summary()
            if args.apply:
                io.commit_plan()
            result.update(status='INSTALLED-ALIASES-NOT-ACTIVATED' if args.apply else 'DRY-RUN-PASS',stages=stages)
        print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
