"""Reviewed frozen activation of actual literal359 receivers."""
from hashlib import sha256
import json
from autonomous_runtime import verify_manifest
from theory257_adjudication import ROOT,file_sha
from theory316_services import literal
import theory359_receivers as receivers

DEPENDENCY_PATH='theory359-runtime-dependencies.json'
DEPENDENCY_SHA='6571373d8f74458ece41730a1fa338ec903d25ea99a0650a9bc1111bc01da8f6'
OUTPUTS=dict(star='ActualAlignedStarFlowConstruction359',higher='ActualChosenWork2HigherConstruction359',full_metric='ActualSNCFullLogMetricConstruction359',local_moment='ActualSNCLocalMomentConstruction359',gamma_trace='ActualSNCGammaTraceConstruction359',elliptic='ActualSNCEllipticTubeConstruction359')
OUTPUTS.update(hermitian='ActualHermitianFourfoldConstruction359',milnor='ActualInseparableMilnorConstruction359',cube_prior='ActualUpperSphereCubePriorConstruction359')
OUTPUTS['galois_norm']='ActualHermitianGaloisNormConstruction359'

def verify():
    verify_manifest(DEPENDENCY_PATH,DEPENDENCY_SHA)
    m=json.loads((ROOT/DEPENDENCY_PATH).read_text());s=(ROOT/'apoly/theory359_services.py').read_text()
    if m['reviewed_unactivated_service']['path']!='apoly/theory359_services.py':raise ValueError('wrong reviewed service provenance')
    active="DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'"
    if s.count(active)!=1:raise ValueError('sole activation literal required')
    draft=s.replace(active,"DEPENDENCY_SHA='PENDING'",1)
    if sha256(draft.encode()).hexdigest()!=m['reviewed_unactivated_service']['sha256']:raise ValueError('service changed beyond reviewed activation')

def pins():
    verify();m=json.loads((ROOT/DEPENDENCY_PATH).read_text());p={r['path']:r['sha256']for r in m['pins']}
    for f in [DEPENDENCY_PATH,'apoly/theory359_services.py','apoly/theory359_interfaces.py']:p[f]=file_sha(ROOT/f)
    return p

def _call(family,packet):
    verify();literal(packet);out=getattr(receivers,family)(packet)
    if type(out)is not dict or out.get('accepted')is not True or out.get('output_sort')!=OUTPUTS[family]:raise ValueError('exact declared accepted actual output required')
    if type(out.get('automatic_promotions'))is not int or out['automatic_promotions']!=0:raise ValueError('strict zero promotions')
    verify();return dict(accepted=True,automatic_promotions=0,analysis=dict(result=out))

def star(p):return _call('star',p)
def higher(p):return _call('higher',p)
def full_metric(p):return _call('full_metric',p)
def local_moment(p):return _call('local_moment',p)
def gamma_trace(p):return _call('gamma_trace',p)
def elliptic(p):return _call('elliptic',p)
def hermitian(p):return _call('hermitian',p)
def milnor(p):return _call('milnor',p)
def cube_prior(p):return _call('cube_prior',p)
def galois_norm(p):return _call('galois_norm',p)
