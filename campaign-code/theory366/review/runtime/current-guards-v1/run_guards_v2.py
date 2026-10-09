"""One actual current Source seal, inherited native guards, and fail-stop control."""
from copy import deepcopy
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys
from time import perf_counter

ROOT=Path(__file__).resolve().parents[5]
HERE=Path(__file__).resolve().parent
OUT=HERE/'resume-v2'
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT/'apoly'))
checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(dict(name=name,passed=True))
def reject(name,fn):
    try:fn()
    except (ValueError,TypeError)as exc:checks.append(dict(name=name,passed=True,error_type=type(exc).__name__,error=str(exc)))
    else:raise AssertionError('hostile accepted: '+name)
def pin(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def write(path,value):
    with path.open('x')as h:json.dump(value,h,sort_keys=True,indent=2);h.write('\n')


def main():
    OUT.mkdir(exist_ok=True)
    import theory366_live_search_current as backend
    import theory365_services as services
    from theory365_interfaces import RULES,SPECS,engine
    config=json.loads((ROOT/'theory366-search-current-v1.json').read_text())
    check('actual current routing',json.loads((ROOT/'search-current.json').read_text())==config)
    manifest=json.loads((ROOT/'theory366-search-revision-dependencies.json').read_text())
    frozen='campaign-code/theory366/runtime-prep/backend-draft-v5.py'
    source=(ROOT/'apoly/theory366_live_search_current.py').read_text()
    expected=(ROOT/frozen).read_text().replace("EXTENSION_SHA='PENDING'","EXTENSION_SHA='"+backend.EXTENSION_SHA+"'",1)
    check('actual installed backend has only sole reviewed activation',source==expected)
    check('actual declared activation SHA',pin('theory366-search-revision-dependencies.json')['sha256']==backend.EXTENSION_SHA)
    check('strict zero new native declarations',type(manifest['new_native_rules'])is int and manifest['new_native_rules']==0
          and manifest['new_native_interfaces']==0 and manifest['native_rules']==423 and manifest['native_interfaces']==435)
    write(OUT/'freeze.json',dict(schema='Theory366ActualCurrentGuardFreeze-v1',backend=pin('apoly/theory366_live_search_current.py'),
        dependencies=pin('theory366-search-revision-dependencies.json'),configuration=pin('theory366-search-current-v1.json'),
        mechanism_inventory=pin('theory366-mechanism-contracts-v1.json'),actual_Source_planned=1,
        global_file_mutations_planned=0,isolated_process_memory_hostiles=True,automatic_promotions=0))
    print('Opening one actual current Source for independent guards',flush=True)
    started=perf_counter()
    live=backend.AtlasObjectBoundSearch(given=[],use_catalogue=False,config=config['data'])
    try:
        print('Actual current Source sealed in',round(perf_counter()-started,2),'seconds',flush=True)
        check('actual registry423/435',len(live.native._rules)==423 and len(live.native._interfaces)==435)
        for rule in RULES:
            check('same inherited native callable '+rule.name,live.native._rules[rule.name].fn is rule.fn)
        check('all current data identities sealed',live._sealed_config==config['data']==backend.CURRENT)
        check('current mechanism path captured',backend.MECHANISM_PATH in live._sealed_activation)
        check('actual initial full expected SHA checks',live._snapshot.statistics['initial_sha_reads']==len(live._snapshot.expected)
              and live._snapshot.statistics['initial_sha_reads']>0)
        for path in ('theory366-source-context-manifest-v2.json','theory366-external-sourcecards-v2.json',
                     'theory366-mechanism-contracts-v1.json','theory366-current-metadata-qualification-v1.json'):
            check('current expected pin '+path,live._pins[path]==pin(path)['sha256'])
        inventory=json.loads((ROOT/'theory366-mechanism-contracts-v1.json').read_text())
        backend._validate_mechanism_inventory(inventory)
        value=deepcopy(inventory);value['automatic_promotions']=False
        reject('actual installed inventory boolean0 rejected',lambda:backend._validate_mechanism_inventory(value))
        value=deepcopy(inventory);value['contracts'][0]['automatic_promotions']=False
        reject('actual installed card boolean0 rejected',lambda:backend._validate_mechanism_inventory(value))
        value=deepcopy(inventory);value['contracts'].append(deepcopy(value['contracts'][0]))
        reject('actual installed duplicate mechanism ID rejected',lambda:backend._validate_mechanism_inventory(value))
        value=deepcopy(inventory);value['contracts'][0]['semantic_executable']=True
        reject('actual installed executable mechanism rejected',lambda:backend._validate_mechanism_inventory(value))
        q='CM7 nodal middle comparison'
        first=live.source.query(q,limit=4)
        with (OUT/'first-source.json.gz').open('xb')as h:h.write(gzip.compress((json.dumps(first,sort_keys=True,indent=2)+'\n').encode(),mtime=0))
        branch=first['reviewed_receiver_mechanisms']
        check('actual new branch visible and advisory',branch['indexed_records']==27 and bool(branch['portfolio'])
              and branch['native_checker_calls']==0 and branch['recipes_execute_during_retrieval']is False)
        selected=branch['portfolio'][0];identity=selected['id']
        original=deepcopy(selected)
        selected['guards'].append('caller-forged-guard')
        selected['root_written_proof']['sha256']='caller-forged-digest'
        second=live.source.query(q,limit=4)
        with (OUT/'second-source.json.gz').open('xb')as h:h.write(gzip.compress((json.dumps(second,sort_keys=True,indent=2)+'\n').encode(),mtime=0))
        actual=next(c for c in second['reviewed_receiver_mechanisms']['portfolio']if c['id']==identity)
        check('actual Source caller cannot change later nested guards/proofs',actual==original)
        check('actual current Source/root records',second['current_root_adjudication']=='theory366-commitment-adjudication-v1.json'
              and second['current_source_context_manifest']=='theory366-source-context-manifest-v2.json')
        check('actual13 advisory external cards and retained corpus',second['reviewed_external_source_candidates']['indexed_records']==13
              and second['literature_candidates']['native_checker_calls']==0)
        reject('actual Source boolean cap rejected',lambda:live.source.query(q,limit=True))
        reject('actual Source zero cap rejected',lambda:live.source.query(q,limit=0))
        for family,label in (('marked_sampling','sampling'),('graph_metric','metric'),('variational_arguments','variational')):
            row=json.loads((ROOT/('campaign-code/theory365/runtime-prep/examples/t365-'+label+'-inputs.json')).read_text())[0]
            envelope=deepcopy(row['value']);envelope['packet']['source_card_cast']=True
            fn=getattr(services,family)
            reject('actual inherited '+family+' SourceCard cast rejected',lambda fn=fn,e=envelope:fn(e))
            envelope=deepcopy(row['value']);envelope['packet']['alpha'if family=='marked_sampling'else'epsilon_cubed']=True
            reject('actual inherited '+family+' bool operand rejected',lambda fn=fn,e=envelope:fn(e))
            envelope=deepcopy(row['value']);envelope['expected_goal']['invented']=1
            reject('actual inherited '+family+' independent wrong goal rejected',lambda fn=fn,e=envelope:fn(e))
        fake=dict(id='fake366Source',type='SourceCard',value=dict(id='fake366',input_sort='SourceCard',semantic_executable=False))
        reject('actual native registry refuses SourceCard as raw input',lambda:engine([fake]))
        live.verify();statistics=deepcopy(live._snapshot.statistics)
        check('actual snapshot metadata checks ran',statistics['metadata_batches']>0)
        # This memory mutation is local to this process. After poisoning, restore
        # the config only to verify sticky failure; never reseal or resume it.
        old=deepcopy(live.config);live.config['atlas']='invented-current-atlas'
        reject('actual current config drift fails closed',live.verify)
        check('actual drift poisons live instance',live._failed is True)
        live.config=old
        reject('restoring memory does not autoheal failed Source',live.verify)
        check('no automatic reseal',live._failed is True)
        receipt=dict(schema='Theory366IndependentActualCurrentGuards-v2',status='PASS',checks=checks,
            actual_Source_backend_instances=1,actual_Source_query_calls=2,inherited_native_rules=423,inherited_native_interfaces=435,
            new_native_rules=0,new_native_interfaces=0,snapshot_statistics=statistics,
            global_file_mutations=0,isolated_process_memory_hostiles=True,instance_closed_after_sticky_fail_stop=True,
            exact_native_positives_tested_in='campaign-code/theory366/review/runtime/current-cli-v1/resume-v2/receipt.json',
            source_receipts=[pin(str(p.relative_to(ROOT)))for p in (OUT/'first-source.json.gz',OUT/'second-source.json.gz')],
            automatic_promotions=0,bytecode_writes=False,
            limits=['Actual current integration/authority guards only; no deeper analytic or geometric claim is proved.',
                    'The only live-instance mutation was isolated process config memory at the end; no pinned file, global source, or root Source changed.'])
        write(OUT/'receipt.json',receipt)
        print('PASS actual current guards',len(checks),flush=True)
    finally:live.close()


if __name__=='__main__':main()
