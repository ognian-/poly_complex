"""Partial composition DAG checks for actual x^x and principal inverse.

This checks exact chain-rule identities, not full term-language equality.
"""
import sys,json
from pathlib import Path
sys.dont_write_bytecode=True
import sympy as S
OUT=Path(__file__).resolve().parent
def main():
    g,g1,g2,w,i=S.symbols('g g1 g2 w i',positive=True)
    # w=W0(log(g)), i=exp(w), log(g)=w*i.
    i1=1/(g*(1+w));w1=1/(g*i*(1+w))
    i2=-1/(g*g*(1+w))-w1/(g*(1+w)**2)
    composed_first=i1*g1;composed_second=i2*g1**2+i1*g2
    assert S.cancel(composed_second-(g2/(g*(1+w))-g1**2/(g*g*(1+w))-g1**2/(g*g*i*(1+w)**3)))==0
    A=S.symbols('A',positive=True)
    A1=A*(w*i+1);A2=A*((w*i+1)**2+1/g)
    # I'(A(g))*A'(g)=1 and second derivative cancellation.
    # At A(g), W0(log(A(g)))=log(g)=w*i and I(A(g))=g.
    inv1_at_A=1/(A*(1+w*i))
    inv2_at_A=-1/(A*A*(1+w*i))-1/(A*A*g*(1+w*i)**3)
    assert S.cancel(inv1_at_A*A1-1)==0
    assert S.cancel(inv2_at_A*A1**2+inv1_at_A*A2)==0
    # Different operand charts must not be identified by a coincident value.
    x=S.symbols('x',real=True);f=x*x;h=x*x*x
    assert f.subs(x,1)==h.subs(x,1)
    assert S.diff(f,x).subs(x,1)!=S.diff(h,x).subs(x,1)
    result=dict(schema='Theory368RestrictedEMLCompositionDAG-v1',automatic_promotions=0,domain='positive real based charts; each A/I operand stays>=1; nonzero rational denominators retained; marked principal W0 branch',composition_first=str(composed_first),composition_second=str(composed_second),inverse_first_second_chain_rules_exact=True,dag_reductions=['L(g)=W(g) I(g) on guarded chart','A(I(g))=g, I(A(g))=g only on admitted positive principal branch','rational normalization at identical argument DAG node','chain rule with literal operand derivatives'],unproved_cross_argument_fibre_equalities_are_not_reductions=True,field_composition_failure={'I_composed_I':'At t=W0(logx), I(I(x))=exp(W0(t))~t/logt, not in R(X,W,I,A).','proof':'Every nonzero rational current-atom expression has leading c A^a X^b exp(t)^c t^d, integer exponents, by necessary old nested-growth polynomial kernel. The growth t/logt fits none of these: a=b=c=0 is forced, then no integer d has ratio tending to finite nonzero constant.','A_composed_A':'exp(A logA) grows faster than every fixed rational current-atom expression.'},narrow_HSI_or_EML_generating_classification_closed=False,smooth_equality_boundary='A finite composition DAG does not make generic computable smooth germ equality decidable; all flat functions have zero Taylor data.',hostile_same_value_different_derivative={'f':'x^2','g':'x^3','basepoint':'1','derivatives':['2','3']})
    (OUT/'restricted-composition-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
    print('restricted DAG inverse composition first/second chain rules PASS; rational-field composition failure written',flush=True)
if __name__=='__main__':main()
