import json,pathlib,re,hashlib,tarfile
base=pathlib.Path('campaign-code/theory434/source-sweep/b');p=json.load(open(base.parent/'packet-2-v1.json'));out=[]
for n,x in enumerate(p['items']):
 r=x['original_record']; aid=r['arxiv_id']; folder=pathlib.Path(x['source_archive']['path']).parent/'source'; fs=list(folder.rglob('*.tex')); excerpts=[]
 for f in fs:
  try: s=f.read_text(); lines=s.splitlines()
  except Exception: continue
  spans=[]
  for m in re.finditer(r'\\begin\{(theorem|thm|proposition|prop|corollary|cor|lemma|lem|definition|defn)\}.*?\\end\{\1\}',s,re.S):
   a=s[:m.start()].count('\n')+1;b=s[:m.end()].count('\n')+1
   if len(spans)<12: spans.append((a,b,m.group()[:6500]))
  if spans: excerpts.append({'path':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'spans':spans})
 out.append({'n':n,'id':x['id'],'title':r['title'],'sources':excerpts})
(base/'source-statements-v1.json').write_text(json.dumps(out,indent=2))
for start in range(0,len(out),7):
 z=[]
 for o in out[start:start+7]:
  z.append('\nPAPER '+str(o['n'])+' '+o['id']+' '+o['title'])
  for f in o['sources']:
   z.append(f['path']+' SHA '+f['sha256'])
   for a,b,s in f['spans'][:6]: z.append(f'{a}-{b}: {s}')
 (base/f'read-batch-{start:02d}.txt').write_text('\n'.join(z))
print([(z['n'],len(z['sources'])) for z in out]);print('total statements',sum(len(f['spans']) for z in out for f in z['sources']))
