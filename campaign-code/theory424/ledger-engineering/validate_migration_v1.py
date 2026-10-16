#!/usr/bin/env python3
"""Read-only actual-ledger migration audit; writes only this packet's receipt.

Historical prefix inventory covers tracked/untracked ordinary JSON documents
selected by literal ledger path or opening_prefix. Binary/compressed payloads are
not scanned; those remain ordinary canonical evidence pins, unchanged by rollover.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import subprocess

from segmented_ledger_v1 import prepare_rollover, LEGACY, decode, encode, need
from research_commitments_segmented_v1 import load_canonical

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent


def dictionaries(value):
    stack=[value]
    while stack:
        current=stack.pop()
        if isinstance(current,dict):
            yield current
            stack.extend(v for v in current.values() if isinstance(v,(dict,list)))
        elif isinstance(current,list):
            stack.extend(v for v in current if isinstance(v,(dict,list)))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',default=str(HERE/'actual-migration-validation-v1.json'))
    args=parser.parse_args()
    target=Path(args.output).resolve()
    need(target.is_relative_to(HERE),'Receipt output must stay in engineering packet')
    plan=prepare_rollover(ROOT)
    snapshot=plan.snapshot
    canonical,_,_=load_canonical()
    # Independent legacy parser versus streamed literal rows; no combined file.
    old_events=canonical.read_events(ROOT/LEGACY)
    streamed=list(snapshot.iter_events())
    need(old_events==streamed,'Decoded events differ')
    old_projection=canonical.project(old_events)
    new_projection=canonical.project(streamed)
    need(old_projection==new_projection,'Projected commitments differ')
    pending=sorted(k for k,v in old_projection.items() if v['status']!='closed')
    closed=sorted(k for k,v in old_projection.items() if v['status']=='closed')
    result=subprocess.run(['rg','-l','--glob','*.json','--glob','!campaign-code/theory424/ledger-engineering/**',
                           'commitments-v1\\.jsonl|"opening_prefix"','.'],cwd=ROOT,capture_output=True,text=True,check=True)
    requests={}
    inventory=[]
    scopes=[]
    document_pins=[]
    for name in sorted(result.stdout.splitlines()):
        path=Path(name)
        raw_document=(ROOT/path).read_bytes()
        document_pins.append(dict(path=str(path),bytes=len(raw_document),sha256=sha256(raw_document).hexdigest()))
        document=json.loads(raw_document)
        for row in dictionaries(document):
            if row.get('path')==LEGACY and type(row.get('bytes')) is int and isinstance(row.get('sha256'),str):
                key=(row['bytes'],row['sha256'])
                requests.setdefault(key,set()).add(str(path))
            if row.get('schema')=='ResearchCommitmentScope-v1' and isinstance(row.get('opening_prefix'),dict):
                prefix=row['opening_prefix']
                if set(prefix)=={'bytes','sha256'}:
                    key=(prefix['bytes'],prefix['sha256'])
                    requests.setdefault(key,set()).add(str(path))
                    scopes.append((str(path),row['opening_event_count'],key))
    need(requests,'No historical prefixes found')
    observations=dict(documents=document_pins,
        physical_prefix_declarations=[dict(bytes=n,sha256=d,documents=sorted(s)) for (n,d),s in sorted(requests.items())],
        scope_occurrences=scopes,automatic_promotions=0)
    (HERE/'historical-prefix-observations-v1.json').write_bytes(encode(observations))
    actual={}
    wanted={n for n,d in requests}
    need(all(0<n<=snapshot.manifest['logical']['bytes'] for n in wanted),'Prefix exceeds frozen legacy')
    digest=sha256();offset=0;events=0
    boundaries=set()
    for raw in snapshot.iter_records():
        start=0
        for end in sorted(n-offset for n in wanted if offset<n<=offset+len(raw)):
            digest.update(raw[start:end]);start=end
            actual[offset+end]=(digest.hexdigest(),events+(end==len(raw)))
        digest.update(raw[start:]);offset+=len(raw);events+=1
        boundaries.add(offset)
    need(set(actual)==wanted,'Historical reference outside stream')
    unresolved=[]
    for (size,digest),sources in sorted(requests.items()):
        resolves=actual[size][0]==digest
        inventory.append(dict(bytes=size,sha256=digest,complete_events=actual[size][1],
                              event_boundary=size in boundaries,documents=sorted(sources),
                              resolves_before=resolves,resolves_after=resolves))
        if not resolves:unresolved.append(inventory[-1])
    for name,count,(size,digest) in scopes:
        need(size in boundaries and actual[size][1]==count and actual[size][0]==digest,
             'Historical scope opening event count/digest differs: '+name)
    pointer=decode((ROOT/'research-frontier-current.json').read_bytes())
    scope_path=pointer['commitment_scope']['path']
    current_scope=decode((ROOT/scope_path).read_bytes())
    canonical.validate_scope(old_events,current_scope,(ROOT/LEGACY).read_bytes())
    canonical.validate_scope(streamed,current_scope)
    snapshot.verify_prefix(current_scope['opening_prefix'],current_scope['opening_event_count'])
    snapshot.finish()
    projection_raw=encode(old_projection)
    report=dict(schema='Theory424SegmentedLedgerMigrationValidation-v1',status='PASS',
        baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        legacy=snapshot.manifest['segments'][0],staged_manifest=plan.manifest_ref,
        exact_logical_bytes=True,exact_events_equal=True,all_projected_commitments_equal=True,
        projection_sha256=sha256(projection_raw).hexdigest(),commitments=len(old_projection),
        pending=pending,closed=closed,scope_checked=scope_path,
        historical_prefix_unique_count=len(inventory),historical_scope_occurrences=len(scopes),
        historical_prefixes=inventory,
        preexisting_nonresolving_physical_declarations=unresolved,
        all_prefix_resolution_outcomes_preserved=True,
        inventory_documents=document_pins,
        inventory_boundary='Every discovered ordinary .json physical ledger prefix and ResearchCommitmentScope-v1 opening prefix; compressed/binary documents excluded',
        full_evidence_checks_replayed=False,reason='Canonical evidence functions unchanged; bounded canonical closure root-branch parity covered separately',
        installed=False,source_research_novelty_credit=0,automatic_promotions=0)
    target.write_bytes(json.dumps(report,sort_keys=True,indent=2).encode()+b'\n')
    (HERE/'migration-manifest-proposal-v1.json').write_bytes(plan.outputs[plan.manifest_ref['path']])
    print(json.dumps({k:v for k,v in report.items() if k not in ('historical_prefixes','pending','closed','inventory_documents','preexisting_nonresolving_physical_declarations')}))


if __name__=='__main__':main()
