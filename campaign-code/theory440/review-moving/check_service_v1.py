"""Fresh bounded CLI checks; no imports from the service under review."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import lcm
import json
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
AUTHOR=ROOT/'campaign-code/theory440/moving'
OUT=HERE/'service-calls';OUT.mkdir(exist_ok=True)
request=dict(schema='Theory440MarkedInverseRequest-v1',domain='retained-smooth-marked-plane-and-eight-translates',component_delta=5,p='7/3',q='-5/2')
(HERE/'independent-changed-request-v1.json').write_text(json.dumps(request,indent=2)+'\n')
cases=[('independent-changed',HERE/'independent-changed-request-v1.json',True)]
for name in ['positive','changed','fractional','zero','wrong-domain','boolean-component','false-authority','zero-denominator','duplicate-json-key','nonfinite-json']:
    cases.append((name,AUTHOR/'requests'/f'{name}.json',name in ['positive','changed','fractional','zero']))
rows=[]
for name,path,accepted in cases:
    cp=subprocess.run([sys.executable,'-B',str(AUTHOR/'marked_inverse_checker_v1.py'),'--input',str(path)],cwd=ROOT,text=True,capture_output=True)
    (OUT/f'{name}.stdout.json').write_text(cp.stdout)
    (OUT/f'{name}.stderr.txt').write_text(cp.stderr)
    result=json.loads(cp.stdout)
    assert not cp.stderr and cp.returncode==(0 if accepted else 2)
    assert result['accepted'] is accepted and result['automatic_promotions']==0
    if accepted:
        req=json.loads(path.read_text());p,q=Fraction(req['p']),Fraction(req['q'])
        expected=lcm((p/8).denominator,(q/8).denominator)
        assert result['least_multiplier_for_integral_Betti_class']==expected
        assert result['uniform_pointwise_integral_algebraic_multiple']==4096*expected
        assert result['original_ambient_integral']==(expected==1)
        assert result['source_pullback_nonintegrality_claimed'] is False
        assert result['integral_cycle_constructed'] is False
        assert result['cycle_equations_or_field_descent_supplied'] is False
        assert result['graph_norm']==64 and result['final_Tate_coefficients_zero']==1024
        assert result['native_atlas_constructor'] is False
        assert result['zero_target']==(p==q==0)
        if name=='independent-changed':assert expected==48
    rows.append(dict(case=name,input_sha256=sha256(path.read_bytes()).hexdigest(),exit_code=cp.returncode,accepted=accepted,output_sha256=sha256(cp.stdout.encode()).hexdigest(),expected_integrality_multiplier=expected if accepted else None))
out=dict(schema='Theory440MovingIndependentServiceReview-v1',status='PASS',cases=rows,count=len(rows),automatic_promotions=0)
(HERE/'service-review-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
