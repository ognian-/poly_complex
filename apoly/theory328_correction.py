"""Preserve exact initial proof bytes and append the review correction."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 old=json.loads((ROOT/'theory328-spectral-evidence.json').read_text())
 row=next(p for p in old['pins'] if p['path']=='theory328-spectral.md')
 archive='history/theory328-spectral-v1.md'
 assert file_sha(ROOT/archive)==row['sha256']
 install('theory328-spectral-correction.json',json_data({'schema':'Theory328SpectralCorrection-v1',
  'prior_receipt':{'path':'theory328-spectral-evidence.json','sha256':file_sha(ROOT/'theory328-spectral-evidence.json')},
  'prior_proof':{'path':archive,'sha256':row['sha256']},
  'corrected_proof':{'path':'theory328-spectral.md','sha256':file_sha(ROOT/'theory328-spectral.md')},
  'reason':'A diverging upper bound does not imply actual Green divergence at every detuning; actual crossing required.',
  'mathematical_gap_inequality_changed':False,'public_runtime_changed':False,
  'correction_before_authoritative_publication':True,'automatic_promotions':0}))
if __name__=='__main__':build()
