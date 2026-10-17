"""Autonomous compatibility guard for all12 actual affine kinematic paths."""
from fractions import Fraction as Q
from pathlib import Path
import json,itertools
from service_common_v1 import run,pin
p=Path('campaign-code/theory429/analytic/physical-output-v1.json');data=json.load(open(p));paths=data['paths']
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','pair'}or z['schema']!='Theory430PhysicalStationaryGuardRequest-v1'or z['receiver']!='actual12-initialized-affine-paths-stationary-guard':raise ValueError('exact actualaffinepathreceiver required')
 ij=z['pair']
 if type(ij)is not list or len(ij)!=2 or any(type(i)is not int or not 0<=i<12 for i in ij)or ij[0]>=ij[1]:raise ValueError('ordered distinctliteralpathpair required')
 rows=[]
 for i,j in itertools.combinations(range(12),2):
  a=list(map(Q,paths[i]['start']));b=list(map(Q,paths[j]['start']));v=list(map(Q,paths[i]['velocity']));w=list(map(Q,paths[j]['velocity']));det=v[1]*w[0]-v[0]*w[1]
  if det:
   d=[b[k]-a[k]for k in range(2)];t=(d[1]*w[0]-d[0]*w[1])/det;s=(v[0]*d[1]-v[1]*d[0])/det
   if 0<=t<=1 and 0<=s<=1:
    point=[a[k]+t*v[k]for k in range(2)];assert point==[b[k]+s*w[k]for k in range(2)]and v!=w
    rows.append(dict(pair=[i,j],ids=[paths[i]['id'],paths[j]['id']],times=list(map(str,[t,s])),intersection=list(map(str,point)),velocities=[list(map(str,v)),list(map(str,w))],autonomous_vector_field_contradiction=True))
 chosen=[r for r in rows if r['pair']==ij]
 if not chosen:raise ValueError('selectedpairdoesnotsupplyaninteriorautonomousobstruction')
 return dict(schema='Theory430PhysicalStationaryGuardOutput-v1',status='PASS',request=z,all_crossing_pairs=rows,selected=chosen[0],stationary_obstruction='A stationary singlevaluedvectorfield assignsonevelocitytoeachspatialpoint. These actualaffinepathsvisitthesamepointatdifferenttimeswithdifferentvelocities. Noautonomousfieldcanrealizealltheseparametrizedaffinepaths, beforeimposingtheprescribedforce/pressureequations.',completed_operand_preserved='The429time-dependentall12kinematicconstructorremainsvalid; itsall66same-timenoncollisioncertificatesarenotcontradicted.',force_receiver='Originalrho=r, force(0,r-1), viscosity1 andstationarystreamcurl. Theautonomousobstructionisstrongerforthesefixedpaths, butdoesnotruleoutcurvedstationarytrajectorieswiththesameendpoints.',remaining='SolveoriginalstationaryCK/PDEcommon-timeendpointproblemusingdifferentpaths, withpressure,boundary,thirdcoordinateandphysicaliidclock. Noendpoint-onlyimpossibilityclaim.',input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
