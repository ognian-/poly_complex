"""Allocate requested absolute sum error across actual independent law legs."""
from sage.all import QQ
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;p=Path('campaign-code/theory402/analytic/law_family_v1.py')
s=importlib.util.spec_from_file_location('budget402',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
request=dict(total_sum_accuracy='1/1000',total_failure_probability='1/10000',legs=2)
per=QQ(request['total_sum_accuracy'])/request['legs'];plan=m.budget(dict(accuracy=str(per),failure_probability=request['total_failure_probability'],legs=2))
perbound=QQ(plan['combined_good_event_error_upper']);assert 2*perbound<=QQ(request['total_sum_accuracy'])
out=dict(schema='Theory403TwoLegAbsoluteErrorSchedule-v1',request=request,per_leg_accuracy=str(per),plan=plan,
 sum_error_upper=str(2*perbound),failure_union_bound=plan['combined_failure_probability_upper'],
 stopping='All loops use the displayed finite terms,digits,logterms,rootbits. The corrected per-leg allocation proves absolute sum error<=requestedtotal on the common good event.',
 guard='This is a separately callable exact arithmetic stopping schedule. A literal unary implementation of all large registers and physical random-stream readout is not executed or admitted.',automatic_promotions=0,native_ports=0)
(D/'sum-budget-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Sum budget',plan['terms'],plan['ternary_digits_per_uniform'],plan['fifth_root_bits'])
