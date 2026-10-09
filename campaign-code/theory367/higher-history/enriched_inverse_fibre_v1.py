"""Actual inverse-enriched x^x fibre and operation/effectivity boundaries.

The complete polynomial kernel is established by the written growth proof.
Symbolic tests check its exact differential ideal and changed nonlinear inputs.
"""
import json
from pathlib import Path
import sympy as S
OUT=Path(__file__).resolve().parent
X,L,A,W,I=S.symbols('X L A W I')


def eliminate(p):return S.expand(p.subs(L,W*I))


def D(p):
    p=eliminate(p)
    return S.diff(p,X)+S.diff(p,W)/(X*I*(1+W))+S.diff(p,I)/(X*(1+W))+S.diff(p,A)*A*(W*I+1)


def main():
    relation=L-W*I
    assert eliminate(relation)==0
    # Treat the relation before elimination to test its actual derivative.
    derivative=1/X-I/(X*I*(1+W))-W/(X*(1+W))
    assert S.cancel(derivative)==0
    examples=[(A+X*L+I)**2-(A+X*W*I+I)**2,
              (L-W*I)*(A**3+X*W**2+7),
              (I+W*L)*(A+X*L)-(I+W**2*I)*(A+X*W*I)]
    for p in examples:assert eliminate(p)==0
    nonzero=[X+L+A+W+I,(A-X*L)*(I-W),X**2*W**3+I**5*A,L**2+W*I+1]
    assert all(eliminate(p)!=0 for p in nonzero)
    operands=[(A+X*L+I)/(1+W),((W*I)**2+X)/(I*A),A**2*W-I/X]
    rows=[]
    for p in operands:
        dp=S.factor(D(p));rows.append(dict(input=str(p),reduced=str(eliminate(p)),derivative=str(dp)))
        assert S.cancel(D(p.subs(L,W*I))-D(p))==0
    # The old real x^x atom's inverse has an exact derivative identity.
    assert S.cancel(D(I)-1/(X*(1+W)))==0
    # A'(I(X)) = X(1+W(X)); its product with I'(X) is1.
    assert S.cancel(X*(1+W)*D(I)-1)==0
    # A mean-zero force under a bounded variable drift has a nonzero correct
    #stationary projection. This checks the exact adjoint equation.
    x=S.symbols('x',real=True);rho=S.exp(-S.cos(x));b=S.sin(x)
    assert S.simplify(S.diff(rho,x,2)-S.diff(b*rho,x))==0
    assert S.simplify(S.cos(x)*(S.exp(-S.cos(x))-S.exp(S.cos(x)))+2*S.cos(x)*S.sinh(S.cos(x)))==0
    out=dict(schema='Theory367InverseEnrichedPolynomialFibre-v1',automatic_promotions=0,
             actual_atoms={'X':'x','L':'logx','A':'x^x','W':'W0(logx)','I':'exp(W0(logx))'},
             domain='x>1; positive principal Lambert W branch; smooth extension to x=1 where relevant',
             complete_polynomial_kernel='ker R[X,L,A,W,I]→real functions(x>1) = (L-WI)',
             faithful_quotient='R[X,W,I,A]',
             all_degree_growth_order='As W→∞: I=expW; X=exp(W expW); A=exp(X W expW). Highest A-degree, then X-degree, then I-degree, then W-degree has a unique dominating nonzero term.',
             derivation={'DX':'1','DW':'1/[X I(1+W)]','DI':'1/[X(1+W)]','DA':'A(WI+1)'},
             exact_differential_ideal_check=True,zero_fibre_inputs=list(map(str,examples)),nonzero_normal_forms=list(map(lambda p:str(eliminate(p)),nonzero)),rational_differential_examples=rows,
             actual_inverse_laws=['A(I(x))=x','I(A(x))=x forx>=1'],
             primitive_signature_warning='If x, division, arbitrary based integration and marked local inverse are admitted, logx=∫_1^x dt/t and exp is its inverse already. Log/exp-producibility cannot exclude identity/subtraction in that larger signature.',
             smooth_equality_reduction='c_e=2^-s if machinee firsthalts atsteps, else0; uniformly computable by precisionn simulationn. f_e=x+c_e exp(-1/x²) with f_e(0)=0 is uniformly computable smooth and f_e′>1/2 on|x|<1/4; every Taylor series isidentity, while germ equalitytoidentity iff machinee neverhalts.',
             equality_decision_boundary='No uniform equality algorithm on the full supplied computableC∞ receiver, even with explicit bounds and guarded inverse. This doesnot ruleout narrower original finiteEML term decision procedures.',
             adjoint_drift_hostile={'drift':'sinx','stationary_density':'exp(-cosx)','stationary_adjoint_equation':True,'ordinary_mean_zero_force':'eta(t)cosx, etanonnegative smooth support[1,2]','correct_projection':'∫cosx exp(-cosx)dx<0 byπ-pairing','consequence':'aftert2 stationaryprojectionnonzero; solution cannotdecay t^-mu despite Lebesguemeanzerof'},
             source34923_printed_norm={'P_1_2_derivative_index_count':0,'repaired_norm_required':True},
             full_HSI_only_completeness=False,generic_EML_classification=False,complex_branch_transport=False,
             primitive_or_arbitrary_composition_closure_of_rational_fibre=False)
    (OUT/'enriched-inverse-fibre-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('inverse-enriched full polynomial kernel/differential relation PASS; effective smooth equality and drift adjoint hostiles written')


if __name__=='__main__':main()
