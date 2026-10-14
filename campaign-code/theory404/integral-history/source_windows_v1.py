from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).parent
raw=json.load(open('campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json'))['source_actions'];routing=json.load(open('campaign-code/theory404/opening-continuity/lane-routing-v1.json'))['lanes']['integral-history'];follow=json.load(open('campaign-code/theory403/review-continuity/source-followups-v2.json'));out=[];seen=set()
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def walk(z,sourceid):
 if isinstance(z,dict):
  p=z.get('path')
  if isinstance(p,str)and ('poly-assist/sources/'in p or p.endswith('hesselholt-text-v1.txt')or p.endswith('BalancedThreeStack.lean'))and Path(p).is_file() and Path(p).suffix in ['.tex','.txt','.lean','.md']:
   lo=z.get('start_line',1);hi=z.get('end_line',min(lo+120,len(Path(p).read_text().splitlines())));key=(p,lo,hi)
   if key not in seen:
    seen.add(key);lines=Path(p).read_text().splitlines();window='\n'.join(lines[lo-1:hi]);out.append({'source_id':sourceid,'source':pin(p),'lines':[lo,hi],'window_sha256':hashlib.sha256(window.encode()).hexdigest(),'reading_only_protected_credit':0})
  for v in z.values():walk(v,sourceid)
 elif isinstance(z,list):
  for v in z:walk(v,sourceid)
for i in routing['literal_source_action_ordinals']:walk(raw[i],i)
for p,lo,hi,ident in [('campaign-code/theory402/integral-history/hesselholt-text-v1.txt',1296,1467,'hesselholt-big-de-rham-witt-notes'),('campaign-code/theory402/integral-history/dembele-sections10-v1.txt',115,177,'dembele-honda-tate-2023-dieudonne-kernel'),('../poly-assist/sources/arxiv/2609.14957v1/source/main.tex',480,660,'conditional-fibre'),('../poly-assist/sources/arxiv/2609.27301/source/sections/s02.tex',1,150,'pham-explicit-cycles-2609.27301'),('/home/ogi-agent/github/openai/math/lean/ComparatorChallenges/BalancedThreeStack.lean',1,58,'finite-machine'),('../poly-assist/sources/arxiv/2609.37610/source/main.tex',110,170,'signed-Schreyer'),('../poly-assist/sources/arxiv/2609.28677v1/source/H2-SL2.tex',172,232,'S-integer-H2')]:
 if Path(p).exists():
  lines=Path(p).read_text().splitlines();out.append({'source_id':ident,'source':pin(p),'lines':[lo,hi],'window_sha256':hashlib.sha256('\n'.join(lines[lo-1:hi]).encode()).hexdigest(),'reading_only_protected_credit':0})
(D/'source-read-windows-v1.json').write_text(json.dumps({'schema':'Theory404IntegralSourceWindows-v1','windows':out,'mirror_read_only':True,'automatic_promotions':0},indent=2)+'\n');print('Pinnedreadwindows',len(out));print([(a['source_id'],a['source']['path'],a['lines'])for a in out])
