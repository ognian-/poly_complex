"""Exact signed graph two-form and literal global-phase hostile."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
from hashlib import sha256
import json
D=Path(__file__).resolve().parent
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(D.parents[2])),bytes=len(b),sha256=sha256(b).hexdigest())
def wedge(out,a,b,c=1):
    for i,v in a.items():
        for j,w in b.items():
            if i!=j:out[min(i,j),max(i,j)]+=c*v*w*(1 if i<j else-1)
def main():
    g=D/'moment-chart-independent-goal-v1.json';assert json.load(open(g))['before_construction']
    # Ordered source coordinates phi0..2,mu0..2,theta0..2.
    z=Counter()
    for j in range(3):
        phi={j:1};mu={3+j:1};theta={6+j:1}
        wedge(z,mu,phi,-1);wedge(z,mu,theta,-1);wedge(z,mu,{j:1,6+j:1},1)
    assert not{k:v for k,v in z.items()if v}
    y,z,w=F(-3,5),F(1,5),F(1,5);x=1-y-z-w
    assert x==F(6,5)and x>0 and y*z*w!=0
    after=1-(-y)-z-w;assert after==0
    v=dict(schema='Theory368ActualLocalMomentExactCheck-v1',status='PASS',automatic_promotions=0,
           independent_goal=pin(g),code=pin(Path(__file__).resolve()),
           graph_source_coordinates=['phi0','phi1','phi2','mu0','mu1','mu2','theta0','theta1','theta2'],
           ambient_dimension=18,graph_dimension=9,pulled_twoform_nonzero_coefficients=[],
           actual_initial_point={'x':'6/5','y':'-3/5','z':'1/5','w':'1/5'},phase_flip_y_image_x='0',
           graph_parameter_recovered_by=['first angle coordinates','third U coordinates'],
           composition_covector_rule='shared eta; no addition',
           computed_periods=False,period_authority='written simple-root/coordinate winding proof',
           closed_Floer_theorem_applied=False,native_checker_calls=0,broader_parent_closed=False)
    with(D/'local-moment-exact-receipt-v1.json').open('x')as f:json.dump(v,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS actual signed9-dimensionalmomentgraph and global-phase hostile')
if __name__=='__main__':main()
