"""Independent read-only audit of the sealed geometry advisory and its pins."""
from pathlib import Path
import hashlib, json, gzip

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
G=ROOT/'campaign-code/theory431/geometry'
seen={}; errors=[]; counts={'pin_occurrences':0,'json_documents':0}

def check(node, context):
    if isinstance(node,dict):
        if isinstance(node.get('path'),str) and 'sha256' in node:
            counts['pin_occurrences']+=1
            p=Path(node['path']); p=p if p.is_absolute() else ROOT/p
            try:
                key=str(p.resolve())
                if key not in seen:
                    raw=p.read_bytes();seen[key]={'path':key,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
                actual=seen[key]['sha256'];size=seen[key]['bytes']
                if actual!=node['sha256'] or ('bytes' in node and size!=node['bytes']):
                    errors.append({'context':context,'pin':node,'actual_sha256':actual,'actual_bytes':size})
            except Exception as e: errors.append({'context':context,'pin':node,'error':str(e)})
        for k,v in node.items():check(v,context+'/'+k)
    elif isinstance(node,list):
        for i,v in enumerate(node):check(v,context+'/'+str(i))

packet=G/'advisory-packet-v1.json'
assert hashlib.sha256(packet.read_bytes()).hexdigest()=='c870c41e13d8fa741489bd56df1dce986541284be8bf870daeb321075ac18085'
files=list(G.glob('*.json'))+list(G.glob('*.json.gz'))
for p in files:
    raw=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()
    node=json.loads(raw);counts['json_documents']+=1;check(node,p.name)
manifest=json.loads((G/'sealed-manifest-v1.json').read_text())
assert all(x['bytes']<100*1024*1024 for x in manifest['files'])
record=json.loads((G/'proposed-records-v1.json').read_text())['records']
assert all(not r['full_parent_closed'] and not r['original_full_predicate_closed'] and not r['root_adjudicated'] and r['automatic_promotions']==0 and not r['native_composable'] for r in record)
sources=json.loads((G/'source-execution-manifest-v1.json').read_text())['rows']
assert sum(r['actual_execution'] for r in sources)==8
assert sum(r['independent_execution_credit'] for r in record)==12
services=json.loads((G/'service-proposals-v1.json').read_text())['services']
assert len(services)==1
out={'schema':'Theory431IndependentGeometryIntegrity-v1','status':'PASS' if not errors else 'FAIL','counts':counts,'unique_pinned_files':len(seen),'sealed_files':len(manifest['files']),'records':len(record),'independent_families':12,'typed_service_contracts':1,'sources_executed_rows':8,'source_executed_unique_bodies':len({r['source']['sha256'] for r in sources if r['actual_execution']}),'errors':errors,'pins':list(seen.values()),'qualification':'Fixed one-shot probe scripts are not additional typed public services. This audit checks files/pins and stated authority boundaries; it does not verify all consumer mappings semantically.','automatic_promotions':0}
(D/'integrity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='pins'},indent=2))
assert not errors
