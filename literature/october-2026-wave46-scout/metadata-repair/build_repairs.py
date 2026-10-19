import json,re,hashlib,pathlib,subprocess
OUT=pathlib.Path(__file__).resolve().parent
INV=OUT.parent/'inventory-v1.jsonl'
rows=[json.loads(x) for x in INV.read_text().splitlines()]
def pin(p,b):return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def clean(s):return re.sub(r'\s+',' ',s).strip()
def brace(s,p):
 depth=0
 for i in range(p,len(s)):
  k=i-1
  while k>=0 and s[k]=='\\':k-=1
  escaped=(i-1-k)%2
  if s[i]=='{' and not escaped:depth+=1
  if s[i]=='}' and not escaped:
   depth-=1
   if not depth:return s[p+1:i],i+1
 return '',p
out=[]
for r in rows:
 if not(r['available'] and (not r['title'] or not r['abstract'])):continue
 rec=dict(arxiv_id=r['arxiv_id'],original_missing_fields=[k for k in ['title','abstract'] if not r[k]],original_title=r['title'],original_abstract=r['abstract'],recovered_title='',recovered_abstract='',bounded_metadata_excerpts=[],source_pins=[],authority='source-scoped metadata/header inspection only; no claim verification',triage='pending semantic header review',promising_question=None)
 files=r['tex_files'][:]
 for bp in r['binary_tex_files']:
  b=pathlib.Path(bp).read_bytes()
  if b.startswith(b'%PDF'):
   rec['source_pins'].append(dict(**pin(bp,b),inspection='PDF signature verified; pdftotext unavailable in environment'))
   rec['bounded_metadata_excerpts'].append(dict(path=bp,range='first 16 bytes only',text=repr(b[:16]),limitation='PDF text not inspected: pdftotext and Python PDF libraries unavailable'))
   continue
 for path in files:
  p=pathlib.Path(path);b=p.read_bytes();raw=b.decode(errors='replace')
  # Preserve line offsets while removing TeX comments; slash parity handles \\ before braces.
  s=re.sub(r'(?m)(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),raw)
  doc=re.search(r'\\begin\{document\}',s); start=doc.end() if doc else 0
  sec=re.search(r'\\(?:section|chapter)\*?\s*\{',s[start:]); end=start+sec.start() if sec else min(len(s),start+14000)
  header=s[start:min(max(end,start+2500),start+14000)]
  title='';abstract='';spans=[]
  patterns=[r'\\(?:title|TITLE|Title|titleen)\*?\s*(?:\[[^\]]*\]\s*)?\{',r'\\(?:re)?newcommand\s*\{\\title\}\s*\{',r'\\def\\(?:title|Title|EnglishTitle)\s*\{']
  for pat in patterns:
   for m in re.finditer(pat,s[:max(start+3000,18000)]):
    val,stop=brace(s,m.end()-1)
    if val and '#1' not in val:title=clean(val);spans.append((m.start(),stop));break
   if title:break
  m=re.search(r'\\begin\s*\{(?:abstract\*?|Abstract|ABSTRACT)\}(.*?)\\end\s*\{(?:abstract\*?|Abstract|ABSTRACT)\}',s,re.S)
  if m:abstract=clean(m[1]);spans.append(m.span())
  if not abstract:
   for pat in [r'\\abstract\s*\{',r'\\(?:re)?newcommand\s*\{\\(?:abstract|EnglishAbstract)\}\s*\{']:
    m=re.search(pat,s)
    if m:
     val,stop=brace(s,m.end()-1)
     if val:abstract=clean(val);spans.append((m.start(),stop));break
  if not abstract:
   m=re.search(r'\\paperabstract\s*',s)
   if m:
    pos=m.end();vals=[]
    for _ in range(3):
     while pos<len(s) and s[pos].isspace():pos+=1
     if pos<len(s) and s[pos]=='{':val,pos=brace(s,pos);vals.append(val)
    if len(vals)==3:abstract=clean(vals[2]);spans.append((m.start(),pos))
  if not abstract and p.name.lower()=='abstract.tex':abstract=clean(re.sub(r'^\s*\\section\*?\{Abstract\}','',s));spans.append((0,len(s)))
  if title and not rec['recovered_title']:rec['recovered_title']=title
  if abstract and not rec['recovered_abstract']:rec['recovered_abstract']=abstract
  # Every affected paper receives bounded source-header evidence even if nonstandard metadata remains unresolved.
  useful=bool(title or abstract or doc or re.search(r'Abstract|ABSTRACT|abstract',header))
  if useful:
   intervals=spans+[(start,min(start+6500,len(s)))]
   rec['source_pins'].append(dict(**pin(p,b),ranges=[dict(start_line=raw.count('\n',0,a)+1,end_line=raw.count('\n',0,z)+1,kind='metadata extraction/header window')for a,z in intervals]))
   rec['bounded_metadata_excerpts'].append(dict(path=path,start_line=raw.count('\n',0,start)+1,end_line=raw.count('\n',0,min(start+6500,len(s)))+1,text=raw[start:start+6500]))
 if not rec['source_pins']:
  for path in files[:2]:
   b=pathlib.Path(path).read_bytes();txt=b.decode(errors='replace')[:6500];rec['source_pins'].append(dict(**pin(path,b),ranges=[dict(start_line=1,end_line=txt.count('\n')+1,kind='fallback header')])) ;rec['bounded_metadata_excerpts'].append(dict(path=path,start_line=1,end_line=txt.count('\n')+1,text=txt))
 out.append(rec)
(OUT/'repairs-draft.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in out))
for r in out:
 print('\n'+r['arxiv_id'],'TITLE:',(r['recovered_title'] or r['original_title'])[:230]);print('ABSTRACT:',(r['recovered_abstract'] or r['original_abstract'])[:900])
 if not r['recovered_title'] or not (r['recovered_abstract'] or r['original_abstract']):
  print('HEADER:',next(iter(r['bounded_metadata_excerpts']),{}).get('text','')[:1800].replace('\n',' '))
