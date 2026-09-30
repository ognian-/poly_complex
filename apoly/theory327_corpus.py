"""Collect exact read-only mirrored-source pins from completed role packets."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
 role=['theory327-hodge-evidence.json','theory327-spectral-evidence-v2.json','theory327-artin-evidence.json','theory327-geometric-evidence.json']
 pins={};families=set()
 for s in read(role[0])['sources']:
  assert file_sha(ROOT/s['path'])==s['raw_sha256'];pins[s['path']]=s['raw_sha256'];families.add(s['id'])
  p=str((ROOT/s['path']).parent.parent/'source.tar')
  assert file_sha(ROOT/p)==s['archive_sha256'];pins[p]=s['archive_sha256']
 for p in read(role[3])['source_pins']:
  assert file_sha(ROOT/p['path'])==p['sha256'];pins[p['path']]=p['sha256']
 families.update(('2609.33491v1','2609.33488v1','2609.33632v1'))
 for ep in role[1:3]:
  for s in read(ep)['sources']:
   base='../poly-assist/sources/arxiv/'+s['arxiv'].split('v')[0]
   ar=base+'/source.tar';assert file_sha(ROOT/ar)==s['source_archive_sha256'];pins[ar]=s['source_archive_sha256'];families.add(s['arxiv'])
   entries=s.get('files',[{'path':'source/main.tex','sha256':s.get('main_tex_sha256')}])
   for v in entries:
    p=base+'/'+v['path'];assert file_sha(ROOT/p)==v['sha256'];pins[p]=v['sha256']
 assert len(families)==8
 install('theory327-corpus.json',json_data({'schema':'Theory327Corpus-v1','review':pin('theory327-corpus.md'),
  'role_evidence':[pin(p) for p in role],'source_pins':pins,'primary_preprint_families':sorted(families),
  'standard_primary_premises':[
   {'url':'https://www.jmilne.org/math/CourseNotes/AV.pdf','anchors':'ChapterI2.8-2.9,Section6','scope':'polarization/projectivity and algebraic complex homomorphisms'},
   {'url':'https://dlmf.nist.gov/21.2','anchors':'21.2.1 and compact convergence','scope':'theta definition'},
   {'url':'https://dlmf.nist.gov/21.3','anchors':'21.3.2-21.3.3','scope':'theta automorphy'},
   {'url':'https://numdam.org/articles/10.5802/aif.59/','anchors':'projective coherent-sheaf GAGA','scope':'analytic divisor algebraicity'}],
  'standard_web_access_date':'2026-09-30','mirror_read_only':True,'mirror_downloads_or_changes':0,
  'blind_before_conditioned':True,'automatic_promotions':0}))
 print('PASS eight primary preprint families',len(pins),'source pins')
if __name__=='__main__':build()
