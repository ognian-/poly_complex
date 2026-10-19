"""Read-only source inventory for pre-campaign Wave46 reconnaissance."""
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
MIRROR = ROOT.parent / 'poly-assist'

# Evidence versions are immutable. Fail before touching either frozen input.
assert not (OUT/'inventory-v1.jsonl').exists(), 'Inventory v1 already frozen; write a new version.'

def pin(p):
    p = Path(p)
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

def braced(s, pos):
    depth = 0
    start = None
    for i in range(pos, len(s)):
        if s[i] == '{' and (i == 0 or s[i-1] != '\\'):
            if depth == 0:
                start = i + 1
            depth += 1
        elif s[i] == '}' and (i == 0 or s[i-1] != '\\'):
            depth -= 1
            if depth == 0 and start is not None:
                return s[start:i]
    return ''

def clean(s):
    return re.sub(r'\s+', ' ', s).strip()

def metadata(text):
    text = re.sub(r'(?m)(?<!\\)%.*$', '', text)
    titles = []
    for m in re.finditer(r'\\(?:title|TITLE)\*?\s*(?:\[[^\]]*\]\s*)?\{', text):
        title = braced(text, m.end()-1)
        if title and '#1' not in title:
            titles.append(clean(title))
    abstract = ''
    m = re.search(r'\\begin\s*\{abstract\}(.*?)\\end\s*\{abstract\}', text, re.S)
    if m:
        abstract = clean(m.group(1))
    else:
        m = re.search(r'\\abstract\s*\{', text)
        if m:
            abstract = clean(braced(text, m.end()-1))
    return titles, abstract

groups = {
 'geometry': r'hodge|algebraic cycle|chow|abelian variet|prym|theta|period|k3|k[aä]hler|semiregular|intersection theory|mukai|fukaya|lagrangian|de rham|jacobian|moduli|calabi|noether.lefschetz|fermat|octic|derived categor',
 'integral_group': r'homotop|cochain|chain complex|operad|syzyg|schreyer|group theor|lattice|coxeter|braid|loop space|fox calculus|cayley|menger|matroid|resolution|whitehead|postnikov|buildings|property.?t|categorical|monodromy|integral|turing|automata|rewrit|reversible|perfectoid|prismat|nygaard|crystalline|p.adic|condensed|solid|descent|derived complet',
 'analysis': r'ricci|dirichlet|heat kernel|spectral|entropy|sobolev|logarithm|von neumann|noncommutative|wavelet|haar|cantor|mellin|gamma|fox|hypergeometric|fisher|markov|stochastic|diffusion|semigroup|memory|hamilton|integrable|period|differential equation|optimal transport|optimization',
}
manifest = MIRROR/'corpus-runs/wave46-manifest.jsonl'
raw = manifest.read_bytes()
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
statuses = {r['arxiv_id']: r['status'] for r in events}
requested = Path('/tmp/arXiv.txt')
ids = [line.strip() for line in requested.read_text().splitlines() if line.strip()]
assert len(ids) == len(set(ids)) == 1321
assert set(statuses) <= set(ids)
(OUT/'requested-ids-v1.txt').write_bytes(requested.read_bytes())
(OUT/'download-manifest-snapshot-v1.jsonl').write_bytes(raw)
rows = []
for index, ident in enumerate(ids):
    exact = MIRROR/'sources/arxiv'/ident
    candidates = [exact] if exact.is_dir() else sorted((MIRROR/'sources/arxiv').glob(ident+'v*'))
    directory = candidates[-1] if candidates else None
    row = dict(index=index, arxiv_id=ident, original_status=statuses.get(ident, 'preexisting-not-fetched-in-wave46'),
               screen_shard=index % 3, source_directory=str(directory) if directory else None,
               source_directory_choices=[str(p) for p in candidates], official_url='https://arxiv.org/abs/'+ident,
               title='', abstract='', title_abstract_sources=[], tex_files=[], binary_tex_files=[],
               version='unversioned retrieval snapshot; archive digest identifies bytes', available=directory is not None)
    if directory:
        archive=directory/'source.tar'
        if archive.is_file():
            row['source_archive']=pin(archive)
        meta=directory/'metadata.md'
        if meta.is_file():
            row['metadata']=pin(meta)
            row['metadata_text']=meta.read_text(errors='replace')[:5000]
        texts=[]
        for p in sorted((directory/'source').rglob('*.tex')):
            b=p.read_bytes()
            if b.startswith((b'%PDF',b'\x1f\x8b')) or b'\x00' in b[:2048]:
                row['binary_tex_files'].append(str(p));continue
            row['tex_files'].append(str(p))
            # This is title/abstract screening only, not full-paper adjudication.
            text=b[:600000].decode('utf-8',errors='replace')
            titles,abstract=metadata(text)
            if titles or abstract:
                texts.append((bool(titles and abstract),len(abstract),p,titles,abstract))
        texts.sort(key=lambda x:(x[0],x[1]),reverse=True)
        for _,_,p,titles,abstract in texts:
            if titles and not row['title']:row['title']=titles[0]
            if abstract and not row['abstract']:row['abstract']=abstract
            row['title_abstract_sources'].append(pin(p))
            if row['title'] and row['abstract']:break
    searchable=(row['title']+' '+row['abstract']).lower()
    row['lexical_routing']={name:len(re.findall(pattern,searchable))for name,pattern in groups.items()}
    row['screening_authority']='unreviewed lexical candidate only; no rejection or promotion'
    rows.append(row)
    if (index+1)%200==0:print('Inventoried',index+1,flush=True)
target=OUT/'inventory-v1.jsonl'
assert not target.exists()
target.write_text(''.join(json.dumps(row,ensure_ascii=False)+'\n'for row in rows))
for shard in range(3):
    selection=[r for r in rows if r['screen_shard']==shard]
    (OUT/f'screen-shard-{shard}.jsonl').write_text(''.join(json.dumps({k:r[k]for k in ['index','arxiv_id','title','abstract','available','lexical_routing','source_directory','tex_files']},ensure_ascii=False)+'\n'for r in selection))
report=dict(schema='Wave46ReadOnlyInventory-v1',baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
    purpose='Pre-campaign source scouting; Theory434 unopened, no atlas/grammar promotion or mathematical execution.',
    requested_list=pin(requested),manifest=pin(manifest),wave_report=pin(MIRROR/'wave-46.md'),inventory=pin(target),
    counts=dict(requested=len(rows),manifest_statuses=dict(collections.Counter(statuses.values())),available=sum(r['available']for r in rows),
      preexisting=sum(r['original_status']=='preexisting-not-fetched-in-wave46'for r in rows),titles=sum(bool(r['title'])for r in rows),abstracts=sum(bool(r['abstract'])for r in rows),
      binary_tex_papers=sum(bool(r['binary_tex_files'])for r in rows)),
    blind_frontier=pin(OUT/'blind-frontier.json'),automatic_promotions=0,mirror_read_only=True,
    extraction_limits='Title/abstract heuristic, first600kB per TeX file; missing or macro-heavy metadata requires manual repair. Not a full-text relevance verdict.')
(OUT/'inventory-report-v1.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report['counts'],indent=2))
