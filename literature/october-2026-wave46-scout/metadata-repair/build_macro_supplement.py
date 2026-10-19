import json,pathlib,re,hashlib
O=pathlib.Path(__file__).resolve().parent
ids=['2610.'+x for x in ['10269','21169','20311','08676','13469','11209','12626','19791','16214','12912','21680']]
rows={r['arxiv_id']:r for r in map(json.loads,(O.parent/'inventory-v1.jsonl').read_text().splitlines())}
def clean(s):return re.sub(r'\s+',' ',s).strip()
def brace(s,pos):
 d=0
 for i in range(pos,len(s)):
  j=i-1
  while j>=0 and s[j]=='\\':j-=1
  if(i-1-j)%2:continue
  if s[i]=='{':d+=1
  elif s[i]=='}':
   d-=1
   if d==0:return s[pos+1:i],i+1
 return '',pos
qs={
'2610.10269':('integral_group','Can a small knot state sum reconstruct the positive-root product of inverse Alexander polynomials at q=exp(h/d), with dominant integral weight and formal semiclassical-limit conventions recorded?'),
'2610.21169':('integral_group','Can the reduced derivative and rank/cofactor certificates be checked for an odd-dimensional quadratic APN permutation, retaining n≥5, the exceptional n=3 case, and Galois-ring lifting hypotheses? Lean existence is an author report here.'),
'2610.20311':('integral_group','Can an explicit prime-power box Phi_N and Pythagorean-pair-free subset test the construction, without treating a finite count as proof of the asymptotic N^(N−1) log log log N lower bound?'),
'2610.08676':('integral_group','Can exact rational-function Penrose identities and maximal-minor rank-drop loci produce a guarded specialization checker over an explicitly specified Moore–Penrose field and involution?'),
'2610.13469':('integral_group','Can the reported mixed-characteristic dimension-four Quillen parameter argument supply a receiver-local projective-module completion criterion after independently auditing its Milnor–Witt and alternating-Witt vanishing inputs? No general conjecture is promoted from the abstract.'),
'2610.11209':('analysis','Can the one-regular-level hypothesis of parallel second fundamental form plus parallel intrinsic Ricci tensor reconstruct a multiply warped soliton model, with completeness, nonsteadiness and constant-scalar-curvature rigidity assumptions kept separate?'),
'2610.12626':('geometry','Can finite pointed l^p-wedge sums independently check the proposed two-sided pointed Gromov–Hausdorff estimate, while distinguishing this from the unbounded-space l-infinity isometric-embedding conclusion?'),
'2610.19791':('analysis','Can a finite SU(2) Peter–Weyl or Dirac truncation reconstruct the operator-system invariants and test spectral-localizer index stability across kappa, treating the reported suitable-interval observation as numerical evidence?'),
'2610.16214':('integral_group','Can explicit bound-quiver modules for two, three and four arrangement hyperplanes independently check finite/tame/wild and Schurian-finiteness claims, retaining finite central real arrangement and algebraically closed arbitrary-characteristic guards?'),
'2610.12912':('integral_group','Can exact subset enumeration for small dihedral groups test product-versus-quotient dominance and the character-based first-moment formula, while keeping eventual family asymptotics distinct from each finite case?'),
'2610.21680':('analysis','Can a fixed nonlinear initial-value problem independently check the modified projected-parareal local error order O(h^(p+1)) against the Krylov-enhanced O(h) comparison, with solver order, projection, grid and regularity assumptions pinned?')}
out=[]
for ident in ids:
 r=rows[ident];assert r['available']
 rec=dict(arxiv_id=ident,original_missing_fields=[],original_title=r['title'],original_abstract=r['abstract'],recovered_title='',recovered_abstract='',bounded_metadata_excerpts=[],source_pins=[],authority='source-scoped macro/abstract/header inspection only; no claim verification',promising_question=qs[ident][1],proposed_lane=qs[ident][0],triage='retain guarded question for '+qs[ident][0],guards=['Abstract statements are source claims, not independently reconstructed results.','No atlas mutation, native execution, novelty finding, or automatic promotion.','Mathematical macro notation is preserved; metadata indirection alone is resolved.'])
 # These fields are present but semantically unresolved metadata, not literally missing.
 rec['original_unresolved_fields']=[k for k in ['title','abstract']if re.fullmatch(r'\\[A-Za-z]+|\\input\{[^}]+\}',r[k].strip())]
 sources={};definitions={}
 for path in r['tex_files']:
  p=pathlib.Path(path);b=p.read_bytes();raw=b.decode(errors='replace');s=re.sub(r'(?m)(?<!\\)%[^\n]*',lambda m:' '*len(m[0]),raw)
  sources[p]=(b,raw,s)
  for pat in [r'\\(?:newcommand|renewcommand|providecommand)\*?\s*\{\\([A-Za-z]+)\}\s*\{',r'\\def\\([A-Za-z]+)\s*\{']:
   for m in re.finditer(pat,s):
    val,end=brace(s,m.end()-1);definitions.setdefault(m[1],(val,p,m.start(),end))
 spans={}
 def evidence(p,a,z,kind):spans.setdefault(p,[]).append((a,z,kind))
 for k in ['title','abstract']:
  text=r[k];m=re.fullmatch(r'\\([A-Za-z]+)',text.strip())
  if m and m[1] in definitions:
   val,p,a,z=definitions[m[1]];rec['recovered_'+k]=clean(val);evidence(p,a,z,'resolved '+m[1]+' macro definition')
  elif k=='abstract' and re.fullmatch(r'\\input\{[^}]+\}',text.strip()):
   target=re.fullmatch(r'\\input\{([^}]+)\}',text.strip())[1];path=pathlib.Path(r['source_directory'])/'source'/target
   if not path.suffix:path=path.with_suffix('.tex')
   if path in sources:
    b,raw,s=sources[path];rec['recovered_abstract']=clean(s);evidence(path,0,len(raw),'resolved input abstract')
 # Pin and inspect main title/abstract occurrences as well as definitions.
 for p,(b,raw,s) in sources.items():
  for pat in [r'\\title(?:\[[^\]]*\])?\s*\{',r'\\begin\{abstract\}']:
   m=re.search(pat,s)
   if m:
    a=max(0,m.start()-150);z=min(len(raw),m.start()+2800);evidence(p,a,z,'title/abstract use-site header')
 for p,items in spans.items():
  b,raw,s=sources[p];rec['source_pins'].append(dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),ranges=[dict(start_line=raw.count('\n',0,a)+1,end_line=raw.count('\n',0,z)+1,kind=k)for a,z,k in items]))
  for a,z,k in items:rec['bounded_metadata_excerpts'].append(dict(path=str(p),start_line=raw.count('\n',0,a)+1,end_line=raw.count('\n',0,z)+1,kind=k,text=raw[a:z]))
 rec['remaining_missing_fields']=[]
 rec['remaining_unresolved_fields']=[k for k in rec['original_unresolved_fields']if not rec['recovered_'+k]]
 rec['metadata_status']='resolved originally nonempty metadata indirection' if not rec['remaining_unresolved_fields']else'bounded source excerpt retained; incomplete macro resolution'
 if ident=='2610.21169':rec['guards'].append('Lean verification is author report only; no local build or theorem/axiom audit.')
 out.append(rec)
assert len(out)==11 and all(not r['remaining_unresolved_fields']for r in out)
assert all(r['bounded_metadata_excerpts']and r['source_pins']for r in out)
target=O/'macro-repairs-v1.jsonl';assert not target.exists();target.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n'for r in out))
summary=dict(rows=len(out),titles_resolved=sum(bool(r['recovered_title'])for r in out),abstracts_resolved=sum(bool(r['recovered_abstract'])for r in out),guarded_questions=11,all_requested_ids_accounted=True,automatic_promotions=0,repairs_jsonl_sha256=hashlib.sha256((O/'repairs.jsonl').read_bytes()).hexdigest(),macro_repairs_sha256=hashlib.sha256(target.read_bytes()).hexdigest(),mirror_read_only=True)
(O/'macro-validation-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
(O/'addendum.md').write_text('''# Wave46 nonempty macro metadata addendum

This append-only supplement accounts for the 11 reader-flagged available papers whose inventory fields were nonempty but contained title macros or abstract input directives. It preserves the original 70-row `repairs.jsonl`, inventory-v1 and integrated packets. The two HTTP-404 IDs are excluded.

`macro-repairs-v1.jsonl` follows the original repair schema and adds `original_unresolved_fields` and `remaining_unresolved_fields` to distinguish literal absence from nonempty metadata indirection. All requested indirections were resolved from the read-only local mirror. Complete-file SHA-256 digests and line-bounded definition, use-site and abstract-file excerpts are supplied. Ordinary mathematical macros remain intact. `macro-validation-v1.json` records coverage and digests.

The supplement retains eleven guarded questions: semisimple state-sum limits; APN derivative/Galois-ring lifting; Pythagorean-pair-free prime-power boxes; rational-function Moore–Penrose specialization; the reported mixed-characteristic dimension-four Quillen parameter theorem; Ricci-soliton regular-level rigidity; pointed wedge-sum Gromov–Hausdorff estimates; SU(2) spectral truncations and localizer parameter intervals; Tits-algebra representation type; finite-group product/quotient dominance; and nonlinear projected parareal errors.

These are metadata/header observations only. In particular, 2610.13469's headline theorem requires independent checking of its vanishing/comparison inputs, 2610.21169's Lean statement remains an author report, and 2610.19791's localizer interval observation remains numerical evidence. No full-proof audit, receiver execution, novelty finding, atlas promotion, shared edit or commit was performed.
''')
print(json.dumps(summary,indent=2))
for r in out:print(r['arxiv_id'],'TITLE',r['recovered_title']or r['original_title'],'ABSTRACT',(r['recovered_abstract']or r['original_abstract'])[:200])
