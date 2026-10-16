"""Receiver-guarded actual C49 closed-period checker (Sage)."""
import json,sys
from pathlib import Path
from sage.all import QQ
from ns_closed_lift_v1 import certify,period_bound

def run(x):
 if type(x) is not dict or set(x)!={'receiver','radius','orientation','turns','terms','subdivisions'}:
  raise ValueError('Exact request fields required')
 if x['receiver']!='actual-C49-E0-annular-A': raise ValueError('Wrong geometric receiver')
 if type(x['radius']) is not str or len(x['radius'])>40: raise ValueError('Exact rational radius string required')
 r=QQ(x['radius'])
 if not QQ(5)/3<=r<=QQ(7)/3: raise ValueError('Outside certified annular subfamily')
 for k in ['orientation','turns','terms','subdivisions']:
  if type(x[k]) is not int: raise ValueError('Exact integers required')
 if x['orientation'] not in [-1,1]: raise ValueError('Orientation must be +1 or -1')
 if x['turns']!=6: raise ValueError('This service certifies the primitive six-turn closed lift')
 if not 1<=x['terms']<=64: raise ValueError('Operational term cap 1..64')
 if not 512<=x['subdivisions']<=4096: raise ValueError('Operational arc-box cap 512..4096')
 try: loop=certify(r,x['subdivisions'])
 except (AssertionError,ValueError) as e:
  return dict(status='bounded-refusal',reason='Requested boxes did not certify all strict branch and winding guards',detail=str(e),automatic_promotions=0)
 period=period_bound(x['terms'])
 # Keep certified positive endpoints and a separate orientation, avoiding any
 # decimal-rounding arithmetic on a published enclosure.
 return dict(status='checked-instance',schema='Theory423NSClosedPeriodResponse-v1',receiver=x['receiver'],loop=loop,orientation=x['orientation'],period_expression='orientation * i * enclosed_positive_magnitude',positive_magnitude=period,least_closing_turns=6,automatic_promotions=0,native_composable=False,authority='Rigorous interval branch certification plus exact rational series tail',guards=['Actual E0 radical tower and specified annular lift only','Not a full98 integral marking, original134 comparison, or general period solver'])

if __name__=='__main__':
 try:
  p=Path(sys.argv[1])
  if p.stat().st_size>100000: raise ValueError('Input cap')
  result=run(json.loads(p.read_text()));code=0
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as e:
  result=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(result,sort_keys=True));sys.exit(code)
