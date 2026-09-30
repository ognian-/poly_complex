"""Prospective baseline/questions; no mathematical claim or native binding."""
import json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
QUESTIONS=[
 ('Q1','actual cubic scroll residual surface geometric producer rational equivalence explicit divisor'),
 ('Q2','Chow correspondence pencil rational function native cycle relation target membership'),
 ('Q3','marked Kummer cut principal part tubular current boundary residue normalization'),
 ('Q4','radial contraction triple overlap Cech Hom descent total complex signs'),
 ('Q5','Laurent torus cover derived specialization Koszul Tor cup intersection'),
 ('Q6','A1 Dirichlet conormal flux interface harmonic extension Schur gluing'),
 ('Q7','continuous sections compact profinite polynomial fracture uniform tail lifting'),
 ('Q8','stationary injective tower continuous Roos derived limit finite support'),
 ('Q9','metric boundary response relative current overlap correction native filler'),
 ('Q10','full incidence retained fibre residual coefficient transition nonconservative scalar')]
def build():
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 closure=json.loads((ROOT/'theory330-closure.json').read_text())
 assert subprocess.check_output(['git','show',head+':theory330-closure.json'],cwd=ROOT)==(ROOT/'theory330-closure.json').read_bytes()
 cfg=json.loads((ROOT/'search-current.json').read_text())
 paths=['AGENTS.md','SETUP.md','theory331-plan.md','search-current.json','search-manual.md',
  'benchmark-halo-protocol.md','corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
  'mechanism-discovery-protocol.md','theory330-successor-seed.md','theory330-main-integration.md',
  'theory330-conditioned-halo.json','theory330-closure.json']+list(cfg['data'].values())
 install('theory331-baseline.json',json_data({'schema':'Theory331Baseline-v1','commit':head,
  'data':cfg['data'],'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
  'standing_broad_gates_open':15,'automatic_promotions':0}))
 install('theory331-search-questions.json',json_data({'schema':'Theory331FrozenQuestions-v1',
  'baseline_commit':head,'origin':'authorized Theory330 successor before concrete new ASTs',
  'questions':[{'id':i,'query':q} for i,q in QUESTIONS],'not_blind_literature_discovery':True,
  'automatic_promotions':0}))
 print('PASS baseline freeze',head)
if __name__=='__main__':build()
