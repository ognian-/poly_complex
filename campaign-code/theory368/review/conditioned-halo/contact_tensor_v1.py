#!/usr/bin/env python3
"""Literal left-invariant tensor and normalized circle connection controls."""
from pathlib import Path
from hashlib import sha256
import json
import datetime
import sympy as S

HERE=Path(__file__).resolve().parent
def pin(p):
    b=Path(p).read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
    choice=HERE/'orthogonal-constructor-choice-v2.json'
    assert json.loads(choice.read_text())['automatic_promotions']==0
    x,y,t,a,b,c=S.symbols('x y t a b c',real=True)
    points=S.Matrix([x,y,t])
    left=S.Matrix([x+a,y+b,t+c+b*x-a*y])
    J=left.jacobian(points)
    oneform=S.Matrix([-y,x,1])
    translated=S.Matrix([-left[1],left[0],1])
    assert S.simplify(J.T*translated-oneform)==S.zeros(3,1)
    metric=S.diag(1,1,0)+oneform*oneform.T
    transformed=S.diag(1,1,0)+translated*translated.T
    assert S.simplify(J.T*transformed*J-metric)==S.zeros(3)
    assert S.expand(metric.det())==1
    assert S.diag(1,1,0).rank()==2
    Hx=S.Matrix([1,0,y]);Hy=S.Matrix([0,1,-x])
    assert (oneform.T*Hx)[0]==0==(oneform.T*Hy)[0]
    bracket=Hy.jacobian(points)*Hx-Hx.jacobian(points)*Hy
    assert bracket==S.Matrix([0,0,-2])
    connection=-oneform/2
    central=S.Matrix([0,0,-2])
    assert (connection.T*central)[0]==1
    curvature=S.zeros(3)
    for i in range(3):
        for j in range(3):
            curvature[i,j]=S.diff(connection[j],points[i])-S.diff(connection[i],points[j])
    assert curvature[0,1]==-1 and curvature[1,0]==1
    out=dict(schema='Theory368ContactTensorConnectionExactReceipt-v1',
             created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='PASS',automatic_promotions=0,authoritative=False,
             choice_pin=pin(choice),code_pin=pin(__file__),
             metric=[[str(z) for z in metric.row(i)] for i in range(3)],
             full_metric_determinant='1',horizontal_tensor_rank=2,
             contact_left_invariant=True,full_metric_left_invariant=True,
             horizontal_bracket=[0,0,-2],normalized_central_period='1',
             connection='-theta/2',curvature='-dx wedge dy',
             circle_orientation='standard c generator t=-2c',
             quotient_cover_and_cocompactness_proved_in_written_argument=True,
             original_Rdic_heat_metric_or_native_benchmark_adapter=False,
             formal_kernel_verified=False)
    with (HERE/'contact-tensor-connection-receipt-v1.json').open('x') as f:
        json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS: contact/full tensor invariance, bracket, central period and integral curvature')
if __name__=='__main__':main()
