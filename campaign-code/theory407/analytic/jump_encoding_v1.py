"""Exact geometric partition jump service with the literal original L81 clock.

python campaign-code/theory407/analytic/jump_encoding_v1.py request.json
The paired coordinates are two equal conditional subcells in each actual
Rosenblatt cell. They expose a nonzero geometric complement, not smooth modes.
"""
from fractions import Fraction as Q
from pathlib import Path
import json,re,sys,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
P=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
def exact(v):
    if type(v)is not str or not re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',v):raise ValueError('exact rational strings required')
    return Q(v)
def check(req):
    try:
        if type(req)is not dict or set(req)!={'schema','receiver','kappa','values'}:raise ValueError('exact schema and fields required')
        if req['schema']!='Theory407GeometricJumpRequest-v1' or req['receiver']!='original-L81-Rosenblatt-sharp-partition':raise ValueError('exact original receiver required')
        k=exact(req['kappa']);v=req['values']
        if type(v)is not list or len(v)!=81 or any(type(x)is not list or len(x)!=2 for x in v):raise ValueError('81 pairs required')
        f=[[exact(x)for x in row]for row in v]
        L=[[Q(x)for x in row]for row in json.loads(P.read_text())['boundary_capacitance']]
        assert all(sum(row)==0 for row in L) and all(L[i][j]==L[j][i]for i in range(81)for j in range(81))
        assert all(L[i][j]<=0 for i in range(81)for j in range(81)if i!=j)
        maximum=max(L[i][i]for i in range(81))
        if k<maximum:raise ValueError('kappa must be at least original maximum exit rate '+str(maximum))
        means=[sum(row)/2 for row in f]
        coarse=[sum(L[i][j]*means[j]for j in range(81))for i in range(81)]
        image=[[coarse[i]+k*(f[i][j]-means[i])for j in range(2)]for i in range(81)]
        assert sum(sum(row)for row in image)==0
        return {'schema':'Theory407GeometricJumpResponse-v1','status':'checked-instance','automatic_promotions':0,
          'positive_generator_image':[[str(x)for x in row]for row in image],
          'coarse_positive_generator_image':list(map(str,coarse)),
          'kappa':str(k),'original_maximum_exit_rate':str(maximum),
          'reference':'actual geometric mu through T_geo first coordinate; equal81 cells, equal conditional halves',
          'literal_original_L81_retained':True,'whole_L2_domain':True,'smooth_diffusion':False,
          'input_pin':{'path':str(P.relative_to(ROOT)),'sha256':hashlib.sha256(P.read_bytes()).hexdigest()},
          'native_composable':False}
    except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:
        return {'schema':'Theory407GeometricJumpResponse-v1','status':'rejected','guard':str(e),'automatic_promotions':0}
if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('usage: jump_encoding_v1.py request.json')
    try:q=json.loads(Path(sys.argv[1]).read_text())
    except (ValueError,OSError)as e:print(json.dumps({'status':'rejected','guard':'invalid JSON or input file','automatic_promotions':0}));raise SystemExit(2)
    out=check(q);print(json.dumps(out,indent=2));raise SystemExit(0 if out['status']=='checked-instance'else 2)
