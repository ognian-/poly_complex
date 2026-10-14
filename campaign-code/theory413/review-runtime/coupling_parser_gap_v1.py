from independent_runtime_review_v1 import *
from fractions import Fraction
import inspect
s='1e10000';q=Fraction(s);need(q.numerator.bit_length()>33000,'short exponent expansion')
req=dict(schema='Theory413FiniteCouplingRequest-v1',p=['0e10000','1'],q=['0','1'])
r=execute('coupling-zero-exponent-expansion','coupling',req)
source=inspect.getsource(Fraction.__new__);a=source.index('decimal =');b=source.index('elif type(numerator)',a);excerpt=source[a:b]
f=D/'fraction-parser-source-excerpt-v1.txt';f.write_text(excerpt)
dump(D/'coupling-parser-gap-v1.json',dict(schema='Theory413IndependentCouplingParserGap-v1',status='REVISION_REQUIRED',automatic_promotions=0,root_adjudicated=False,short_string=s,string_length=len(s),constructed_numerator_bits=q.numerator.bit_length(),actual_admitted_request=req,actual_execution=records[-1],python_fraction_source=pin(f),mathematics_affected=False,issue='String length does not bound decimal exponent expansion. Fraction accepts scientific notation and computes powers of ten before the probability-sum test. A zero-valued scientific-notation input can pass all mathematical law guards while requesting unboundedly large intermediate work within the declared text limit.',safe_probe_only=True,extreme_resource_input_executed=False,recommendation='Append a versioned coupling wrapper which validates bounded integer or integer/integer syntax before Fraction conversion. Preserve frozen v1 and admit only the reviewed v2 wrapper. Recheck new and old valid laws plus exponent hostiles.'))
print(json.dumps(dict(status='REVISION_REQUIRED',safe_string_length=len(s),expanded_bits=q.numerator.bit_length(),zero_exponent_status=r['status'])))
