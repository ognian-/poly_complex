"""Lossless bounded storage/re-entry for actual signed Hom columns.

The new storage interface does not weaken the existing literal ingress cap.
It streams all columns, faces, signs and gauge data and checks equations from
the retained columns rather than replacing the hierarchy by a digest.
"""
from copy import deepcopy
from hashlib import sha256
import gzip
import json
from functools import lru_cache
import theory344_overlap as n
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory316_services import literal

SCHEMA='Theory345HierarchyReentryInput-v1'
INPUT_SORT=SCHEMA
OUTPUT_SORT='NativeLosslessSignedHierarchyReentry'
MODES=('lossless-hierarchy',)
MANIFEST='hierarchy-captures/theory345/manifest.json'
RAW_CHUNK_LIMIT=700000
TOTAL_LIMIT=64000000
MANIFEST_LIMIT=256000
PACKED_CHUNK_LIMIT=1000000
CHUNK_COUNT_LIMIT=128
ROW_COUNT_LIMIT=100000

def bounded_read(path,limit):
    with path.open('rb') as handle:
        raw=handle.read(limit+1)
    if len(raw)>limit:raise ValueError('bounded storage file size')
    return raw

def capture_manifest(expected):
    raw=bounded_read(ROOT/MANIFEST,MANIFEST_LIMIT)
    if sha256(raw).hexdigest()!=expected:raise ValueError('declared bounded capture pin')
    manifest=json.loads(raw)
    literal(manifest)
    if type(manifest) is not dict or manifest.get('schema')!='Theory345CompleteHierarchyCapture-v1' or type(manifest.get('automatic_promotions')) is not int or manifest['automatic_promotions']!=0:
        raise ValueError('storage manifest guards')
    n.strict_int(manifest.get('raw_bytes'),1,TOTAL_LIMIT)
    n.strict_int(manifest.get('row_count'),1,ROW_COUNT_LIMIT)
    chunks=manifest.get('chunks')
    if type(chunks) is not list or not 1<=len(chunks)<=CHUNK_COUNT_LIMIT:
        raise ValueError('bounded chunk inventory')
    raw_total=row_total=0
    for j,c in enumerate(chunks):
        if type(c) is not dict or set(c)!={'path','sha256','raw_sha256','raw_bytes','offset','count'}:
            raise ValueError('literal chunk descriptor')
        n.strict_int(c['offset'],0,ROW_COUNT_LIMIT)
        n.strict_int(c['count'],1,ROW_COUNT_LIMIT)
        n.strict_int(c['raw_bytes'],1,RAW_CHUNK_LIMIT)
        if c['path']!=f'hierarchy-captures/theory345/columns-{j:03d}.jsonl.gz' or c['offset']!=row_total:
            raise ValueError('contiguous addressed chunks required')
        for key in ('sha256','raw_sha256'):
            if type(c[key]) is not str or len(c[key])!=64 or any(x not in '0123456789abcdef' for x in c[key]):
                raise ValueError('literal byte digest')
        raw_total+=c['raw_bytes'];row_total+=c['count']
        if raw_total>TOTAL_LIMIT or row_total>ROW_COUNT_LIMIT:raise ValueError('aggregate storage preflight cap')
    if raw_total!=manifest['raw_bytes'] or row_total!=manifest['row_count']:
        raise ValueError('declared storage totals')
    return manifest

def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':')).encode()

def encode_record(chart,key):
    points,(degree,index)=key
    cell=tuple(n.cell_record(chart.dimensions[points[0]],degree,index)['vertices'])
    H=chart.H(points,cell);C=chart.residual(points,cell)
    IB=n.input_boundary(lambda f:chart.H(points,f),cell)
    minimum,gauge=chart.minimum_component(points,cell)
    return dict(points=list(points),degree=degree,index=index,
        cell=n.cell_record(chart.dimensions[points[0]],degree,index),
        H=n.encode_tensor(H),residual=n.encode_tensor(C),input_boundary=n.encode_tensor(IB),
        input_boundary_sign=(-1)**(len(points)-1),minimum=n.encode_tensor(minimum),gauge=gauge)

def prepare_capture():
    chart=n.IndexedHierarchy();cell=n.witness_cell(chart)
    for count in range(1,len(chart.stages)+1):
        for face in n.closure(cell):chart.H(tuple(range(count+1)),face)
    rows={}
    while len(rows)!=len(chart.checked_addresses):
        for key in sorted(chart.checked_addresses-set(rows)):
            rows[key]=encode_record(chart,key)
    chunks=[];raws=[];size=0;start=0
    def flush():
        nonlocal raws,size,start
        if not raws:return
        raw=b''.join(raws);path=f'hierarchy-captures/theory345/columns-{len(chunks):03d}.jsonl.gz'
        packed=gzip.compress(raw,compresslevel=9,mtime=0);install(path,packed)
        chunks.append(dict(path=path,sha256=sha256(packed).hexdigest(),raw_sha256=sha256(raw).hexdigest(),
            raw_bytes=len(raw),offset=start,count=len(raws)))
        start+=len(raws);raws=[];size=0
    for key in sorted(rows):
        raw=canonical(rows[key])+b'\n'
        if len(raw)>RAW_CHUNK_LIMIT:raise ValueError('one addressed column exceeds bounded storage')
        if size+len(raw)>RAW_CHUNK_LIMIT:flush()
        raws.append(raw);size+=len(raw)
    flush()
    manifest=dict(schema='Theory345CompleteHierarchyCapture-v1',axes=list(chart.axes),
        stages=[list(s) for s in chart.stages],recipe=chart.recipe(),
        witness=list(cell),row_count=len(rows),chunks=chunks,
        gauge='sheet-local least-source-anchor tensor cone;all columns retained',
        raw_bytes=sum(c['raw_bytes'] for c in chunks),automatic_promotions=0)
    if manifest['raw_bytes']>TOTAL_LIMIT:raise ValueError('storage aggregate cap')
    install(MANIFEST,json_data(manifest))
    return manifest

def decode_tensor(value):
    if type(value) is not list:raise ValueError('literal tensor list')
    result={};previous=None
    for row in value:
        if type(row) is not list or len(row)!=3:raise ValueError('tensor entry')
        a,b,c=row
        if type(a) is not list or type(b) is not list or not a or not b or any(type(v) is not int for v in a+b) or type(c) is not int or c==0:
            raise ValueError('integer ordered tensor coefficient required')
        key=(tuple(a),tuple(b))
        if tuple(sorted(set(a)))!=tuple(a) or tuple(sorted(set(b)))!=tuple(b) or previous is not None and key<=previous:
            raise ValueError('canonical tensor order required')
        result[key]=c;previous=key
    return result

def read_capture(path,expected):
    if path!=MANIFEST:raise ValueError('declared bounded capture path')
    manifest=capture_manifest(expected)
    rows=[];total=0
    for j,c in enumerate(manifest['chunks']):
        if c['path']!=f'hierarchy-captures/theory345/columns-{j:03d}.jsonl.gz' or c['offset']!=len(rows) or c['raw_bytes']>RAW_CHUNK_LIMIT:
            raise ValueError('contiguous addressed chunks required')
        packed=bounded_read(ROOT/c['path'],PACKED_CHUNK_LIMIT)
        if sha256(packed).hexdigest()!=c['sha256']:raise ValueError('changed storage chunk')
        # max_length prevents a compressed hostile from allocating unbounded output.
        import zlib
        dec=zlib.decompressobj(16+zlib.MAX_WBITS);raw=dec.decompress(packed,RAW_CHUNK_LIMIT+1)
        if len(raw)>RAW_CHUNK_LIMIT or not dec.eof or dec.unused_data or dec.unconsumed_tail or sha256(raw).hexdigest()!=c['raw_sha256'] or len(raw)!=c['raw_bytes']:
            raise ValueError('bounded full chunk reconstruction')
        total+=len(raw)
        if total>TOTAL_LIMIT:raise ValueError('actual aggregate storage cap')
        decoded=[json.loads(x) for x in raw.splitlines()]
        if len(decoded)!=c['count']:raise ValueError('chunk count')
        for r in decoded:literal(r)
        if len(rows)+len(decoded)>ROW_COUNT_LIMIT:raise ValueError('actual row inventory cap')
        rows.extend(decoded)
    if len(rows)!=manifest['row_count'] or total!=manifest['raw_bytes']:raise ValueError('complete capture required')
    return manifest,rows

def verify_rows(manifest,rows):
    chart=n.IndexedHierarchy(manifest['axes'],manifest['stages'])
    if not n.exact_literal(chart.recipe(),manifest['recipe']):raise ValueError('actual native hierarchy recipe')
    cache={};indexed=[]
    for row in rows:
        points=tuple(row['points']);chart.points_guard(points)
        degree,index=row['degree'],row['index']
        n.strict_int(degree,0,len(chart.axes));n.strict_int(index,0,n.cell_counts(chart.dimensions[points[0]])[degree]-1)
        key=(points,(degree,index));indexed.append(key)
        cell=tuple(n.cell_record(chart.dimensions[points[0]],degree,index)['vertices'])
        if not n.exact_literal(row['cell'],n.cell_record(chart.dimensions[points[0]],degree,index)):
            raise ValueError('full ordered cell and signed input faces required')
        cache[points,cell]=decode_tensor(row['H'])
    if indexed!=sorted(set(indexed)):raise ValueError('unique canonical address order required')
    def stored(points,cell):
        try:return cache[points,cell]
        except KeyError:raise ValueError('missing recursive/input-face occurrence') from None
    chart.H=stored
    checked=0
    for row in rows:
        points=tuple(row['points']);cell=tuple(row['cell']['vertices']);H=stored(points,cell);d=len(points)-1
        C=chart.residual(points,cell);IB=n.input_boundary(lambda f:stored(points,f),cell)
        minimum,gauge=chart.minimum_component(points,cell)
        if row['input_boundary_sign']!=(-1)**d or type(row['input_boundary_sign']) is not int or decode_tensor(row['residual'])!=C or decode_tensor(row['input_boundary'])!=IB or decode_tensor(row['minimum'])!=minimum or not n.exact_literal(row['gauge'],gauge):
            raise ValueError('residual, input faces, Koszul sign or gauge changed')
        chart.carrier_check(H,points,cell)
        if n.hom_column(lambda f:stored(points,f),d,cell)!=C:raise ValueError('signed higher Hom equation')
        # Reconstruct the prescribed sheet-local contraction, not an arbitrary solution.
        if d==1:
            expected=n.add(*[(n.aw.map_first(n.aw.order_homotopy(sigma,chart.images(points[0],points[-1])),chart.images(points[0],points[-1])),sign)
                for sigma,sign,_ in chart.lifts(points[0],points[-1],cell)])
        elif d>len(cell)-1:expected={}
        else:
            inner=n.add((C,1),(IB,(-1)**d));terms=[]
            for sigma,_,_ in chart.lifts(points[0],points[-1],cell):
                sheet={pair:v for pair,v in inner.items() if set(pair[1])<=set(sigma)}
                anchor=next(v for v in sigma if chart.images(points[0],points[-1])[v]==cell[0])
                terms.append((n.aw.tensor_cone(sheet,cell[0],anchor),1))
            expected=n.add(*terms)
        if H!=expected:raise ValueError('prescribed full contraction gauge lost')
        checked+=1
    witness=tuple(manifest['witness'])
    if witness!=n.witness_cell(chart):raise ValueError('native witness changed')
    for stage in range(1,len(chart.stages)+1):
        for face in n.closure(witness):stored(tuple(range(stage+1)),face)
    return dict(columns=checked,all_signed_Hom_equations_checked=True,all_input_faces_preserved=True,
        contraction_gauges_preserved=True,raw_bytes=manifest['raw_bytes'],chunk_count=len(manifest['chunks']),
        inline_ingress_limit_unchanged=True,global_Hom_exhaustion=False,automatic_promotions=0)

def fixture(mode=MODES[0]):
    if mode not in MODES:raise ValueError('named reentry mode')
    return dict(schema=SCHEMA,mode=mode,manifest=MANIFEST,sha256=sha256(bounded_read(ROOT/MANIFEST,MANIFEST_LIMIT)).hexdigest(),
        coefficient='Z',storage='bounded-streaming-complete-signed-columns-not-digest-only',automatic_promotions=0)

def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal re-entry packet')
    if not n.exact_literal(packet,fixture(packet.get('mode'))):raise ValueError('reentry envelope guard')
    manifest,rows=read_capture(packet['manifest'],packet['sha256']);result=verify_rows(manifest,rows)
    result.update(output_sort=OUTPUT_SORT,mode=packet['mode'],standing_hard_gate_discharged=False)
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),automatic_promotions=0)

certificate=lambda:receive_packet(fixture())['analysis']['result']

if __name__=='__main__':print(json.dumps(prepare_capture(),sort_keys=True))
