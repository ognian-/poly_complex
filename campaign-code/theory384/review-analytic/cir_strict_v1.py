"""Reviewed array boundary; immutable Theory384 CIR mathematics is unchanged."""
from pathlib import Path
import sys,runpy
P=Path(__file__).resolve().parents[1]/'analytic'
sys.path.insert(0,str(P))
from common_v1 import cli
original=runpy.run_path(str(P/'cir_excursion_v1.py'))['run']
def run(d):
 if not isinstance(d,dict) or not isinstance(d.get('shapes'),list):
  raise ValueError('shapes must be a JSON array')
 return original(d)
if __name__=='__main__':cli(run)
