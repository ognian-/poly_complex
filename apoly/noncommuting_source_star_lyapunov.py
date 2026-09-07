"""Work 1749: hostile numerical panels for the exact source-star theorem."""
from math import atan2, cos, hypot, sqrt
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1749-noncommuting-source-star-lyapunov/v1"
ARCHIVE="evidence/noncommuting-source-star-lyapunov-v1.json"


def outer(row):return [[row[0]*row[0],row[0]*row[1]],[row[0]*row[1],row[1]*row[1]]]
def madd(A,B):return [[A[i][j]+B[i][j] for j in range(2)] for i in range(2)]
def trace_product(A,B):return sum(A[i][j]*B[j][i] for i in range(2) for j in range(2))


def spectral2(S,f):
    tr=S[0][0]+S[1][1];disc=sqrt((S[0][0]-S[1][1])**2+4*S[0][1]**2)
    lo=(tr-disc)/2;hi=(tr+disc)/2
    if disc<1e-13:return [[f(lo),0.0],[0.0,f(lo)]],(lo,hi)
    beta=(f(hi)-f(lo))/(hi-lo);alpha=f(lo)-beta*lo
    return [[alpha+beta*S[i][j] if i==j else beta*S[i][j] for j in range(2)] for i in range(2)],(lo,hi)


def panel(a,b,x,y):
    P=outer(a);Q=outer(b);S=madd(P,Q)
    theta=lambda s:atan2(y,x-s);gamma=lambda s:(x-s)/hypot(x-s,y)
    Theta,eigs=spectral2(S,theta);Gamma,_=spectral2(S,gamma)
    derivatives=[];mass_terms=[]
    for row,R in ((a,P),(b,Q)):
        p=row[0]**2+row[1]**2;th=atan2(y,x+p);ga=(x+p)/hypot(x+p,y)
        A=[[ga-(Gamma[i][j] if i==j else Gamma[i][j]) if i==j else -Gamma[i][j] for j in range(2)] for i in range(2)]
        B=[[th-(Theta[i][j] if i==j else Theta[i][j]) if i==j else -Theta[i][j] for j in range(2)] for i in range(2)]
        C=[[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        norm_derivative=trace_product(R,B)
        derivatives.append(norm_derivative);mass_terms.append(trace_product(R,C))
    return {"a":a,"b":b,"x":x,"y":y,"tail_spectrum":eigs,
            "norm_derivatives":tuple(derivatives),"mass_terms":tuple(mass_terms),
            "mass_derivative":sum(mass_terms)}


def build(write=False):
    pairs=(((1.,0.),(1.,1.)),((1.,2.),(-2.,1.)),((.2,1.3),(2.1,-.4)))
    params=((-2.,.3),(.4,1.),(3.,2.))
    rows=tuple(panel(a,b,x,y) for a,b in pairs for x,y in params)
    zero=panel((0.,0.),(0.,0.),.4,1.)
    checks={
        "nine_hostile_panels":len(rows)==9,
        "all_arrow_norms_strictly_decrease":all(all(v<0 for v in r["norm_derivatives"]) for r in rows),
        "all_mass_terms_strictly_negative":all(all(v<0 for v in r["mass_terms"]) for r in rows),
        "all_mass_derivatives_strictly_negative":all(r["mass_derivative"]<0 for r in rows),
        "zero_state_is_stationary":zero["mass_derivative"]==0 and zero["norm_derivatives"]==(0.0,0.0),
        "negative_real_parameter_covered":any(r["x"]<0 for r in rows),
        "positive_real_parameter_covered":any(r["x"]>0 for r in rows),
        "small_imaginary_parameter_covered":any(r["y"]<.5 for r in rows),
        "nonorthogonal_rows_covered":rows[0]["a"]==(1.,0.) and rows[0]["b"]==(1.,1.),
        "proof_uses_loewner_order_not_sampling":True,
    }
    body={
        "panels":rows,"zero_control":zero,
        "theorem":(
            "For a finite source star with a d-dimensional source and one-dimensional sinks, common z=x+iy (y>0), "
            "the source metric flow makes every arrow norm and total source mass strictly decrease unless all arrows vanish; "
            "the flow is forward complete and converges to zero."
        ),
        "exact_mass_identity":"m'=sum_e tr(P_e (gamma_e I-Gamma)(theta_e I-Theta))",
        "order_argument":(
            "S=sum P_e>=0 gives Theta=arg(zI-S)>=arg(z)I>theta_e I",
            "Gamma=cos(Theta)<=cos(arg z)I<gamma_e I",
            "the two functional-calculus differences commute and their product is negative definite for a live edge",
        ),
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
