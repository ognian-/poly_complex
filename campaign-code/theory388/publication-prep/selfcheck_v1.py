"""Bounded hostile checks of file/ledger transitions in a temporary repository."""
import ast
from pathlib import Path
import tempfile
import json
import publication_io_v1 as io
from run_publication_v2 import activate_aliases


def rejected(action):
    try:
        action()
    except ValueError:
        return True
    raise AssertionError('Expected rejection')


def run():
    actual_root=io.ROOT
    checks={}
    for path in Path(__file__).resolve().parent.glob('*.py'):
        ast.parse(path.read_text())
    checks['all_python_sources_parse']=True
    with tempfile.TemporaryDirectory(prefix='theory388-publication-selfcheck-') as directory:
        io.ROOT=Path(directory)
        (io.ROOT/'.git').mkdir()
        (io.ROOT/'discovery-frontier').mkdir()
        io.ACTIVE=True
        opening=io.canon(dict(sequence=1,event='register',automatic_promotions=0))
        closing=opening+io.canon(dict(sequence=2,event='attempt',full_parent_closed=False,automatic_promotions=0))
        ledger=io.ROOT/io.LEDGER
        ledger.write_bytes(opening)
        with io.publication_lock():
            ref=io.freeze('evidence.json',dict(answer='guarded',automatic_promotions=0))
            io.freeze('planning/scope-v1.json',dict(questions=[dict(question='Full literal question',history=['unchanged'])]))
            io.stage_ledger(opening,closing)
            checks['dry_run_writes_no_artifacts_or_ledger']=not (io.ROOT/'evidence.json').exists() and ledger.read_bytes()==opening
            checks['staged_pins_exact']=ref==io.pin('evidence.json')
            checks['scope_compact']=b'\n ' not in io.raw_bytes('planning/scope-v1.json')
            checks['immutable_conflict_rejected']=rejected(lambda:io.freeze('evidence.json',dict(answer='different')))
            checks['second_append_stage_rejected']=rejected(lambda:io.stage_ledger(opening,closing))
            ledger.write_bytes(opening+b'{}\n')
            checks['concurrent_ledger_change_rejects_before_artifacts']=rejected(io.commit_plan) and not (io.ROOT/'evidence.json').exists()
            ledger.write_bytes(opening)
            io.commit_plan()
            checks['exact_opening_prefix_preserved']=ledger.read_bytes()==closing and ledger.read_bytes().startswith(opening)
            checks['immutable_artifacts_installed']=json.loads((io.ROOT/'evidence.json').read_bytes())['answer']=='guarded'
            checks['successful_append_cannot_reapply']=rejected(io.commit_plan) and ledger.read_bytes()==closing
            checks['historical_prefix_pin_survives_append']=io.pin(io.LEDGER,len(opening))['sha256']==io.sha256(opening).hexdigest()
            checks['path_escape_rejected']=rejected(lambda:io.freeze('../outside.json',{}))
            checks['assistant_mirror_read_allowed']=io.path_for('../poly-assist/paper.pdf')==io.ROOT.parent/'poly-assist/paper.pdf'
            checks['openai_math_read_allowed']=io.path_for('../openai/math/lean/docs/376.md')==io.ROOT.parent/'openai/math/lean/docs/376.md'
            checks['assistant_mirror_write_rejected']=rejected(lambda:io.path_for('../poly-assist/paper.pdf',write=True))
            checks['openai_math_write_rejected']=rejected(lambda:io.path_for('../openai/math/lean/docs/376.md',write=True))
            checks['lookalike_mirror_prefix_rejected']=rejected(lambda:io.path_for('../poly-assist-extra/paper.pdf'))
            checks['other_openai_path_rejected']=rejected(lambda:io.path_for('../openai/other/file.json'))
            escape=io.ROOT/'external-alias'
            escape.symlink_to(io.ROOT.parent/'openai/math')
            checks['external_symlink_write_rejected']=rejected(lambda:io.path_for('external-alias/new.json',write=True))
            io.PLAN={}
            io.LEDGER_CHANGE=None
            small_cap=io.CAP
            io.CAP=10
            checks['decimal_size_guard_rejected']=rejected(lambda:io.freeze('large.json',b'0123456789',raw=True))
            io.CAP=small_cap
            io.freeze('first.json',{})
            io.freeze('conflict.json',{})
            (io.ROOT/'conflict.json').write_text('conflict')
            checks['all_destinations_prechecked_before_first_write']=rejected(io.commit_plan) and not (io.ROOT/'first.json').exists()
            io.PLAN={}
            aliases=[('alias-a','new-a','old-a'),('alias-b','new-b','old-b')]
            for alias,current,parent in aliases:
                (io.ROOT/parent).write_bytes(b'old')
                (io.ROOT/current).write_bytes(b'new')
                (io.ROOT/alias).write_bytes(b'old')
            activate_aliases(aliases)
            checks['activation_dry_run_preserves_aliases']=all((io.ROOT/a).read_bytes()==b'old' for a,_,_ in aliases)
            (io.ROOT/'alias-b').write_bytes(b'foreign')
            checks['all_aliases_prechecked_before_first_replacement']=rejected(lambda:activate_aliases(aliases,True)) and (io.ROOT/'alias-a').read_bytes()==b'old'
            (io.ROOT/'alias-a').write_bytes(b'new')
            (io.ROOT/'alias-b').write_bytes(b'old')
            activate_aliases(aliases,True)
            activate_aliases(aliases,True)
            checks['interrupted_and_repeated_activation_safe']=all((io.ROOT/a).read_bytes()==b'new' for a,_,_ in aliases)
            for name,event in [('nonconsecutive',dict(sequence=3,automatic_promotions=0)),
                               ('automatic_promotion',dict(sequence=2,automatic_promotions=1)),
                               ('whole_parent_closure',dict(sequence=2,automatic_promotions=0,full_parent_closed=True))]:
                ledger.write_bytes(opening)
                checks[name+'_ledger_event_rejected']=rejected(lambda:io.stage_ledger(opening,opening+io.canon(event)))
    io.ROOT=actual_root
    io.PLAN={}
    io.LEDGER_CHANGE=None
    assert all(checks.values()),checks
    return dict(status='PASS',checks=checks,
                scope='Serialization and hostile file/ledger transitions only; live388 root inputs and mathematics not yet reviewed.',
                authoritative_writes=0,automatic_promotions=0)


if __name__=='__main__':
    print(json.dumps(run(),indent=2))
