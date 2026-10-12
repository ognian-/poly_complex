"""Public callable contract for the proposed discrete outward interval primitive."""
from common_v1 import *
from interval_lowering_v1 import primitive

def run(d):
 strict(d,'schema operation inputs bits','Theory388IntervalPrimitive-v1')
 if not isinstance(d['operation'],str)or not isinstance(d['inputs'],list):raise ValueError('literal operation and operand list')
 value=primitive(d['operation'],d['inputs'],d['bits'])
 return dict(status='constructed',value=value,authority='campaign-local checked interval operation; directed MPFI320 elementary functions',native_rule_installed=False,rounding='exact rational floor/ceil to declared dyadic grid',source_law_provided=False)
if __name__=='__main__':cli(run)
