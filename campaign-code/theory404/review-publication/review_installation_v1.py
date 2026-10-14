#!/usr/bin/env python3
"""Bounded hostile checks of immutable installation and activation boundaries."""
from pathlib import Path
from hashlib import sha256
import json, sys, tempfile

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory404/'
sys.path.insert(0,str(ROOT/D/'publication-prep'))
import publication_io_v1 as io
from run_publication_v1 import activate_aliases

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    oldroot,oldactive,oldplan,oldledger=io.ROOT,io.ACTIVE,io.PLAN,io.LEDGER_CHANGE
    cases=[]
    def rejects(name,fn):
        try:fn()
        except ValueError as error:cases.append(dict(case=name,rejected=True,reason=str(error)))
        else:raise AssertionError('Hostile accepted: '+name)
    try:
        with tempfile.TemporaryDirectory(prefix='installation-review-',dir=ROOT/D/'review-publication') as directory:
            io.ROOT=Path(directory);io.ACTIVE=False;io.PLAN={};io.LEDGER_CHANGE=None
            rejects('direct-import-cannot-freeze',lambda:io.freeze('a.json',{'x':1}))
            io.ACTIVE=True
            io.freeze('a.json',{'x':1})
            assert not (io.ROOT/'a.json').exists()
            cases.append(dict(case='default-plan-does-not-install',passed=True))
            io.commit_plan();before=(io.ROOT/'a.json').read_bytes()
            rejects('immutable-freeze-cannot-rewrite',lambda:io.freeze('a.json',{'x':2}))
            assert (io.ROOT/'a.json').read_bytes()==before
            io.PLAN={}
            ledger=io.ROOT/io.LEDGER;ledger.parent.mkdir(parents=True)
            old=b'{"sequence":1,"automatic_promotions":0}\n';ledger.write_bytes(old)
            def event(**changes):
                value=dict(sequence=2,automatic_promotions=0,full_parent_closed=False);value.update(changes)
                return old+(json.dumps(value)+'\n').encode()
            rejects('ledger-prefix-rewrite',lambda:io.stage_ledger(old,b'{}\n'+event()[len(old):]))
            rejects('ledger-sequence-gap',lambda:io.stage_ledger(old,event(sequence=3)))
            rejects('ledger-automatic-promotion',lambda:io.stage_ledger(old,event(automatic_promotions=1)))
            rejects('ledger-broad-parent-closure',lambda:io.stage_ledger(old,event(full_parent_closed=True)))
            rejects('ledger-boolean-zero',lambda:io.stage_ledger(old,event(automatic_promotions=False)))
            assert ledger.read_bytes()==old
            io.stage_ledger(old,event());assert ledger.read_bytes()==old
            cases.append(dict(case='valid-ledger-append-only-staged-before-apply',passed=True))
            io.commit_plan();assert ledger.read_bytes()==event()
            cases.append(dict(case='valid-ledger-append-preserves-exact-prefix',passed=True))
            io.LEDGER_CHANGE=None;io.PLAN={}
            aliases=[('alias1','current1','parent1'),('alias2','current2','parent2')]
            for alias,current,parent in aliases:
                (io.ROOT/parent).write_bytes(b'old');(io.ROOT/current).write_bytes(b'new');(io.ROOT/alias).write_bytes(b'old')
            activate_aliases(aliases,False)
            assert all((io.ROOT/a).read_bytes()==b'old' for a,c,p in aliases)
            cases.append(dict(case='activation-default-read-only',passed=True))
            (io.ROOT/'alias2').write_bytes(b'concurrent-owner')
            rejects('second-alias-conflict-prevents-first-write',lambda:activate_aliases(aliases,True))
            assert (io.ROOT/'alias1').read_bytes()==b'old'
            (io.ROOT/'alias2').write_bytes(b'old');(io.ROOT/'alias1').write_bytes(b'new')
            activate_aliases(aliases,True)
            assert all((io.ROOT/a).read_bytes()==b'new' for a,c,p in aliases)
            cases.append(dict(case='interrupted-alias-pair-completes-idempotently',passed=True))
            activate_aliases(aliases,True)
            cases.append(dict(case='completed-alias-pair-is-idempotent',passed=True))
    finally:
        io.ROOT,io.ACTIVE,io.PLAN,io.LEDGER_CHANGE=oldroot,oldactive,oldplan,oldledger
    result=dict(schema='Theory404IndependentInstallationBoundaryReview-v1',status='PASS-ADVISORY',
      automatic_promotions=0,cases=cases,
      implementations=[pin(D+'publication-prep/publication_io_v1.py'),pin(D+'publication-prep/run_publication_v1.py')],
      scope='Bounded temporary-filesystem hostile checks; actual root publication and actual clean-remote closure still require their own receipts.')
    target=ROOT/D/'review-publication/installation-review-v1.json'
    payload=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode()
    if target.exists():assert target.read_bytes()==payload,'Refuse changed immutable review'
    else:target.write_bytes(payload)
    print(json.dumps(dict(status=result['status'],cases=len(cases))))

if __name__=='__main__':main()
