"""Root-frozen activation of the reviewed literal Theory360 constructions."""
from hashlib import sha256
import json
from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
import theory360_receivers as receivers
DEPENDENCY_PATH='theory360-runtime-dependencies.json'
DEPENDENCY_SHA='e7fdc8921beece2e20b4e7d4f03a21d81c45db54122fb38ec6eab44ec370326c'
OUTPUTS=dict(two_star='ActualTwoStarConstruction360',d8_filtration='ActualD8FiltrationConstruction360',d8_cover='ActualWork2D8CoverConstruction360',triple_period='ActualTriplePochhammerConstruction360',mellin='ActualOriginalClockMellinConstruction360',complex_support='ActualComplexDeckSupportConstruction360')
def verify():
 verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
 m=json.loads((ROOT/DEPENDENCY_PATH).read_text());s=(ROOT/'apoly/theory360_services.py').read_text()
 active="DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'"
 if s.count(active)!=1 or m['reviewed_unactivated_service']['path']!='apoly/theory360_services.py':raise ValueError('sole reviewed service activation required')
 if sha256(s.replace(active,"DEPENDENCY_SHA='PENDING'",1).encode()).hexdigest()!=m['reviewed_unactivated_service']['sha256']:raise ValueError('changed reviewed service beyond activation')
def pins():
 verify();m=json.loads((ROOT/DEPENDENCY_PATH).read_text());p={r['path']:r['sha256'] for r in m['pins']}
 for f in [DEPENDENCY_PATH,'apoly/theory360_services.py','apoly/theory360_interfaces.py']:p[f]=file_sha(ROOT/f)
 return p
def _call(family,packet):
 verify();literal(packet);out=getattr(receivers,family)(packet)
 if type(out)is not dict or out.get('accepted')is not True or out.get('output_sort')!=OUTPUTS[family]:raise ValueError('exact declared literal output required')
 if type(out.get('automatic_promotions'))is not int or out['automatic_promotions']!=0:raise ValueError('strict zero promotions')
 verify();return dict(accepted=True,automatic_promotions=0,analysis=dict(result=out))
def two_star(p):return _call('two_star',p)
def d8_filtration(p):return _call('d8_filtration',p)
def d8_cover(p):return _call('d8_cover',p)
def triple_period(p):return _call('triple_period',p)
def mellin(p):return _call('mellin',p)
def complex_support(p):return _call('complex_support',p)
