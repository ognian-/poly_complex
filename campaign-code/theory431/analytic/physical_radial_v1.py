"""Original common-time radial endpoint obstruction in the entire linear-y stream family."""
from fractions import Fraction as Q
from pathlib import Path
import json
from service_common_v1 import run,pin
p=Path('campaign-code/theory429/analytic/physical-output-v1.json');paths=json.load(open(p))['paths']
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','pair'}or z['schema']!='Theory431PhysicalRadialRequest-v1'or z['receiver']!='actual12-common-time-endpoints-stationary-stream-B(r)y+C(r)':raise ValueError('exact original endpoint and linear-y stationary receiver required')
 ij=z['pair']
 if type(ij)is not list or len(ij)!=2 or any(type(i)is not int or not 0<=i<12 for i in ij)or ij[0]>=ij[1]:raise ValueError('ordered actual path pair required')
 rows=[]
 for i in range(12):
  for j in range(i+1,12):
   a,b=paths[i],paths[j]
   if Q(a['start'][0])==Q(b['start'][0])and Q(a['end'][0])!=Q(b['end'][0]):rows.append(dict(pair=[i,j],ids=[a['id'],b['id']],common_initial_radius=a['start'][0],different_terminal_radii=[a['end'][0],b['end'][0]],terminal_squared_radius_gap=str(Q(a['end'][0])**2-Q(b['end'][0])**2)))
 chosen=[r for r in rows if r['pair']==ij]
 if not chosen:raise ValueError('selected actual pair has no radial endpoint contradiction')
 return dict(schema='Theory431PhysicalRadialOutput-v1',status='PASS',request=z,selected=chosen[0],all_obstructed_pairs=rows,exact_radial_equation='For rho=r and stream psi=B(r)y+C(r), dr/dt=B(r)/r, equivalently d(r²)/dt=2B(r).',proof='Analytic B on r>0 gives unique scalar initial-value solutions. Identical initial r at common time0 implies identical r at every common time in their domain. The displayed unequal required final radii contradict this for every B,C in the entire stationary linear-y stream family, including curved trajectories.',scope='This newly excludes the full stationary linear-y stream ansatz for the actual12 common-time endpoint data. It does not exclude higher-y stationary streams, general stationary vector fields, third coordinates or all physical realizations. The430 fixed-affine-path obstruction and completed429 time-dependent constructor remain distinct.',original_force='rho=r,force(0,r-1),viscosity1. The endpoint obstruction holds before the additional force/pressure/boundary conditions, hence also for the426 local analytic8parameter physical subfamily.',remaining='A stationary stream nonlinear in y satisfying original force,pressure,boundary andall12common-time constraints; physicaliidclock andnative lowering.',input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
