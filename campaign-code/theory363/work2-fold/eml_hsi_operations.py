"""Exact actual primitive operations; semantic real domains are written guards."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as s
OUT=Path(__file__).resolve().parent
x=s.symbols('x',positive=True);alpha=s.symbols('a',positive=True);beta=s.symbols('b',nonnegative=True);C=s.symbols('C',positive=True)
F=C*s.exp((alpha*x+beta)*s.log(x));L=(s.diff(F,x)/F-alpha-beta/x)/alpha
assert s.simplify(L-s.log(x))==0
rows=[]
for a,b,c in [(1,0,1),(2,3,5),(3,1,2)]:
 f=c*s.exp((a*x+b)*s.log(x));law=s.simplify((s.diff(f,x)/f-a-b/x)/a)
 assert law==s.log(x)
 rows.append(dict(a=a,b=b,C=c,primitive=f'{c}*x^({a}*x+{b})',logarithmic_derivative=str(s.simplify(s.diff(f,x)/f)),recovered_log=str(law),inverse='exp on allR; log positivechart→R is bijective'))
# New guarded source estimate control; repair the prime-grid operand ratherthan theorem.
p=3;d=1;n=1;point=p*p;printed_bound=n*(d+1)*p**d
assert point>printed_bound
receipt=dict(schema='Theory363RetainedHSIRealEMLOperations-v1',automatic_promotions=0,actual_primitives=rows,general_operation_identity='(Fprime/F-a-b/x)/a=logx for F=C x^(a x+b), x>0,C>0,a!=0',coefficient_domain='source term family C,a positive integers,b nonnegative integer; analytic formula more generalreal a!=0,C>0',operation_guards=['positive real x','actual chosen real powerexp((a x+b)logx)','derivative and rationaldivision admitted','Fnever0,anever0,xnever0','constantsa,b,1 and coefficientcontent retained','inverse log chart allR yields exp; no inversex^x globally'],source_quotient_scope='large exponential natural-term quotient lacks derivative and functioninverse operations',same_source_exponential_block_hostile=dict(F='x^x',G='2^x',F_logarithmic_derivative_minus1='logx',G_logarithmic_derivative_minus1='log2-1',F_real_inverse_at4='2 on x>1',scaledF='2x^x',scaledF_inverse_at4='strictly between1and2'),source_primegrid_control=dict(path='../poly-assist/sources/arxiv/2609.16922v1/source/IdempotentHSI2.tex',printed_operand='choose m in S={ip}; then evaluate at mp',d=d,n=n,p=p,operand_value=point,printed_upper=printed_bound,inequality_false=True,local_repair='evaluate at m=ip directly; bound n(d+1)^d p^d <p^p when p>max(n(d+1)^d,d)',full_source_conclusion_refuted=False),formal_verification=False,native_EML_port=False)
(OUT/'eml-hsi-operation-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print('general logarithmic derivative exactly reconstructed; source bound9>6; inverse/source quotient guards retained')
