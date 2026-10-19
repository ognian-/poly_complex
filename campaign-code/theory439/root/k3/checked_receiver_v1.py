#!/usr/bin/env python3
from pathlib import Path
import json,sys,argparse
from sage.all import QQ
from integral_gluing_checker_v1 import run
SCHEMA='Theory439IntegralGluingReceiver-v1'
p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
try:
 d=json.loads(Path(a.input).read_text())
 if type(d) is not dict or set(d)!={'schema','parameter','mode'} or d['schema']!='Theory439IntegralGluingRequest-v1':raise ValueError('exact receiver fields/schema required')
 if type(d['parameter']) is not str or len(d['parameter'])>64 or type(d['mode']) is not str or d['mode'] not in ['gluing','cm']:raise ValueError('bounded literal rational parameter and mode required')
 q=QQ(d['parameter'])
 if max(q.numerator().nbits(),q.denominator().nbits())>256:raise ValueError('rational bit budget')
 r=run(q,d['mode']);r.update(schema=SCHEMA,accepted=True)
except (ValueError,TypeError,ZeroDivisionError) as e:
 print(json.dumps(dict(schema=SCHEMA,status='REJECT',accepted=False,reason=str(e),automatic_promotions=0)));sys.exit(2)
print(json.dumps(r))
