"""Pinned full ETP outcome service; source facts are not native receiver casts.

Fetch is an explicit acquisition command. Queries use only committed local data.
The two complete matrices remain separate from the mathematical atlas.
"""
from collections import Counter, deque
from functools import lru_cache
from hashlib import sha256
from itertools import product
from pathlib import Path
import argparse
import gzip
import json
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT/'external/etp/theory290'
N = 4694
REV = '1aec8a7acf223b7c56e4830977b6e90d4ef1924b'
RAW = 'https://raw.githubusercontent.com/teorth/equational_theories/'+REV+'/'
SITE = 'https://teorth.github.io/equational_theories/'

def digest(data):
    return sha256(data).hexdigest()

def write_once(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError('frozen artifact differs: '+str(path))
    path.write_bytes(data)

def js(data):
    return (json.dumps(data, indent=2, sort_keys=True)+'\n').encode()

def acquire():
    """Preserve received bytes, hashes and source trust; never alter mirror."""
    pins = []
    names = {'equations.txt': RAW+'data/equations.txt', 'LICENSE': RAW+'LICENSE'}
    for scope in ('general', 'finite'):
        names[scope+'_outcomes.json.gz'] = SITE+'raw_data/'+scope+'_outcomes.json.gz'
        names[scope+'_graph.json.gz'] = SITE+'implications/'+('graph.json' if scope == 'general' else 'finite_graph.json')
    for name, url in names.items():
        target = DATA/name
        if target.exists():
            raw = target.read_bytes()
        else:
            raw = urllib.request.urlopen(url, timeout=60).read()
            if name.endswith('_graph.json.gz'):
                raw = gzip.compress(raw, mtime=0)
            write_once(target, raw)
        pins.append({'path': str(target.relative_to(ROOT)), 'url': url,
                     'sha256': digest(raw), 'bytes': len(raw),
                     'encoding': 'deterministic gzip of fetched JSON' if '_graph.' in name else 'received bytes'})
        print(name, len(raw), flush=True)
    tables = {}
    declared = [f'Equation{i}' for i in range(1, N+1)]
    codes = set()
    for scope in ('general', 'finite'):
        payload = json.loads(gzip.decompress((DATA/(scope+'_outcomes.json.gz')).read_bytes()))
        assert payload['equations'] == declared
        rows = payload['outcomes']
        assert len(rows) == N and all(len(row) == N for row in rows)
        counts = Counter(x for row in rows for x in row)
        codes.update(counts)
        tables[scope] = (rows, dict(counts))
    codebook = sorted(codes)
    assert len(codebook) < 256
    indexes = {}
    for scope, (rows, counts) in tables.items():
        lookup = {s: i for i, s in enumerate(codebook)}
        raw = bytes(lookup[x] for row in rows for x in row)
        path = DATA/(scope+'_index.bin.gz')
        packed = gzip.compress(raw, mtime=0)
        write_once(path, packed)
        indexes[scope] = {'path': str(path.relative_to(ROOT)), 'sha256': digest(packed),
                          'uncompressed_sha256': digest(raw), 'entries': len(raw), 'counts': counts}
    general, finite = tables['general'][0], tables['finite'][0]
    differences = []
    for i in range(N):
        assert general[i][i].endswith('_true') and finite[i][i].endswith('_true')
        for j in range(N):
            g, f = general[i][j], finite[i][j]
            assert not (g.endswith('_true') and f.endswith('_false'))
            if g.endswith('_false') and f.endswith('_true'):
                differences.append([i+1,j+1])
    manifest = {'schema': 'Theory290FullETP-v1', 'law_count': N,
        'directed_nonreflexive_pairs': N*(N-1), 'matrix_entries_per_scope': N*N,
        'equation_source_commit': REV, 'deployed_graph_commit': None,
        'deployment_guard': 'Matrices and entry exports pinned by content; no claim deployment equals equation-source commit.',
        'sources': pins, 'codebook': codebook, 'indexes': indexes,
        'general_finite_separators': differences,
        'authority': 'official source status; no full local Lean replay',
        'automatic_promotions': 0}
    write_once(DATA/'manifest.json', js(manifest))
    return manifest

@lru_cache(None)
def manifest():
    return json.loads((DATA/'manifest.json').read_text())

@lru_cache(None)
def matrix(scope):
    if scope not in ('general', 'finite'):
        raise ValueError('scope must be general or finite')
    row = manifest()['indexes'][scope]
    packed = (ROOT/row['path']).read_bytes()
    if digest(packed) != row['sha256']:
        raise ValueError('ETP index hash mismatch')
    raw = gzip.decompress(packed)
    if len(raw) != N*N or digest(raw) != row['uncompressed_sha256']:
        raise ValueError('ETP dense index mismatch')
    return raw

def law_id(n):
    if type(n) is not int or not 1 <= n <= N:
        raise ValueError('literal law id 1..4694 required')
    return n

def status(a, b, scope='general'):
    a,b = law_id(a),law_id(b)
    return manifest()['codebook'][matrix(scope)[(a-1)*N+b-1]]

@lru_cache(None)
def laws():
    pin = next(p for p in manifest()['sources'] if p['path'].endswith('/equations.txt'))
    raw = (ROOT/pin['path']).read_bytes()
    if digest(raw) != pin['sha256']:
        raise ValueError('equation source changed')
    return raw.decode().splitlines()[:N]

@lru_cache(None)
def entries(scope):
    matrix(scope)
    name = scope+'_graph.json.gz'
    pin = next(p for p in manifest()['sources'] if p['path'].endswith('/'+name))
    raw = (ROOT/pin['path']).read_bytes()
    if digest(raw) != pin['sha256']:
        raise ValueError('entry source changed')
    graph = json.loads(gzip.decompress(raw))
    result=[]
    for path, rows in graph['full_entries'].items():
        for row in rows:
            fields = row.split('|')
            if len(fields) != 5 or fields[0] not in ('i','f'):
                continue  # conjectured i?/f? records never become certificates
            kind,line,name,left,right = fields
            p = path[path.rfind('/equational_theories/')+1:]
            result.append({'kind':kind,'line':int(line),'declaration':name,
                'source_path':p,'raw':row,
                'positive':[int(left)] if kind=='i' else json.loads(left),
                'negative_or_conclusion':[int(right)] if kind=='i' else json.loads(right)})
    return result

def query(a, b, scope='general'):
    value=status(a,b,scope)
    direct=[]
    for entry in entries(scope):
        if a in entry['positive'] and b in entry['negative_or_conclusion']:
            if (entry['kind']=='i') == value.endswith('_true'):
                direct.append(entry)
    return {'schema':'Theory290ETPQuery-v1', 'premise':a, 'conclusion':b,
        'premise_law':laws()[a-1], 'conclusion_law':laws()[b-1],
        'model_class':scope, 'source_status':value,
        'truth':True if value.endswith('_true') else False if value.endswith('_false') else None,
        'direct_source_entries':direct,
        'evidence_mode':'direct source declarations' if direct else 'pinned source closure outcome; derivation not expanded',
        'source_manifest_sha256':digest((DATA/'manifest.json').read_bytes()),
        'local_lean_replayed':False,'receiver_interpretation':None,'native_binding':False,
        'automatic_promotions':0}

def service(value):
    if not isinstance(value,dict) or set(value)!={'premise','conclusion','model_class'}:
        raise ValueError('exact ETP query fields required')
    return query(value['premise'],value['conclusion'],value['model_class'])

def parse_term(text):
    tokens = re.findall(r'[a-z]+|◇|[()]',text)
    if ''.join(tokens) != re.sub(r'\s','',text):
        raise ValueError('unsupported term syntax')
    def term(i):
        out,i=atom(i)
        while i<len(tokens) and tokens[i]=='◇':
            rhs,i=atom(i+1);out=(out,rhs)
        return out,i
    def atom(i):
        if i>=len(tokens):raise ValueError('incomplete term')
        if tokens[i]=='(':
            out,j=term(i+1)
            if j>=len(tokens) or tokens[j]!=')':raise ValueError('unclosed term')
            return out,j+1
        if tokens[i].isalpha():return tokens[i],i+1
        raise ValueError('expected variable')
    out,end=term(0)
    if end!=len(tokens):raise ValueError('trailing term')
    return out

def countermodel(table, a, b):
    law_id(a);law_id(b)
    if not isinstance(table,list) or not 1<=len(table)<=4:
        raise ValueError('finite table size 1..4')
    n=len(table)
    if any(not isinstance(row,list) or len(row)!=n or any(type(v)is not int or not 0<=v<n for v in row) for row in table):
        raise ValueError('literal closed magma table required')
    def holds(k):
        l,r=map(parse_term,laws()[k-1].split('='))
        variables=sorted(set(re.findall(r'[a-z]+',laws()[k-1])))
        def val(t,env):return env[t] if isinstance(t,str) else table[val(t[0],env)][val(t[1],env)]
        for values in product(range(n),repeat=len(variables)):
            env=dict(zip(variables,values));left,right=val(l,env),val(r,env)
            if left!=right:return False,{'assignment':env,'lhs':left,'rhs':right}
        return True,None
    premise,pbad=holds(a);conclusion,bad=holds(b)
    return {'premise_holds':premise,'conclusion_holds':conclusion,
        'valid_countermodel':premise and not conclusion,'counterexample':bad,
        'premise_failure':pbad,'table':table,'coefficient_structure':'magma only'}

def verify():
    m=manifest();checks=[]
    for scope in ('general','finite'):
        raw=matrix(scope);counts=Counter(m['codebook'][x] for x in raw)
        assert dict(counts)==m['indexes'][scope]['counts']
        assert len(laws())==N
        for a,b,truth in [(4,3,True),(3,4512,False),(4512,43,False),(43,4512,False),(2,4512,True)]:
            q=query(a,b,scope);assert q['truth']==truth;checks.append(q)
    witness=countermodel([[0,2,1],[2,1,0],[1,0,2]],3,4512)
    assert witness['valid_countermodel']
    separators=m['general_finite_separators']
    example=[query(*separators[0],scope) for scope in ('general','finite')] if separators else []
    out={'schema':'Theory290ETPChecks-v1','manifest_sha256':digest((DATA/'manifest.json').read_bytes()),
         'counts':{s:m['indexes'][s]['counts'] for s in ('general','finite')},
         'queries':checks,'local_countermodel':witness,'finite_general_example':example,
         'source_entries':{s:len(entries(s)) for s in ('general','finite')},
         'general_finite_difference_count':len(separators),'full_local_lean_replay':False,
         'automatic_promotions':0}
    (ROOT/'theory290-etp.json').write_bytes(js(out));return out

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--acquire',action='store_true')
    parser.add_argument('--verify',action='store_true');parser.add_argument('--query',nargs=3)
    args=parser.parse_args()
    if args.acquire:acquire()
    if args.verify:print(json.dumps({k:v for k,v in verify().items() if k not in ('queries',)},indent=2))
    if args.query:print(json.dumps(query(int(args.query[0]),int(args.query[1]),args.query[2]),indent=2))
