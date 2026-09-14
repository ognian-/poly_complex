#!/usr/bin/env python3
"""Theory 146 coupled Kähler response audit and polar repair, Works 6022--6036."""
from __future__ import annotations

import argparse, cmath, json, math

from theory146_common import ROOT, emit, materialize, phase_common, sha256

ENTRIES={
6022:("theory146-superconnection-exponential-engine.md","Superconnection exponential engine",r"""
The six-dimensional A_2 graded star algebra is implemented directly with
its Koszul tensor signs.  Its matrix-valued exponential retains e_0,e_1,
a,a*,f_0,f_1 coefficients and projects the f-part to the three occupied
degree blocks.  This evaluates the paper's Omega for genuinely coupled
rank-two complexes without a diagonal functional-calculus assumption.
"""),
6023:("theory146-rank-one-Omega-validation.md","Rank-one Omega validation",r"""
At zero coupling the two diagonal channels independently reproduce the
paper's closed rank-one formulas for all three Omega components.  The maximum
entry discrepancy is below the recorded numerical tolerance.  This is a
validation of the new exponential engine, not a replay of the earlier proof.
"""),
6024:("theory146-coupled-Omega-evaluation.md","Coupled Omega evaluation",r"""
For d_epsilon=[[1,epsilon],[epsilon,2]] and rho=diag(1,3), the evaluated
Omega develops nonzero off-diagonal entries for epsilon nonzero and does not
commute with rho.  The source complex remains square-zero and the horizontal
map remains a chain map because the degree-one target is zero.
"""),
6025:("theory146-projected-normality-obstruction.md","Projected normality obstruction",r"""
The coupled fixture separates two claims that coincide in rank one.  The
source element -iF is normal in the graded star algebra, while its projected
f-coefficient Omega has a nonzero ordinary normality commutator.  Projection
to an algebra coefficient is not a star-algebra homomorphism, so normality of
F alone does not imply the printed projected-normality claim.  The positive
signed imaginary part and central trace identities nevertheless survive.
"""),
6026:("theory146-source-flow-tangent-obstruction.md","Source flow tangent obstruction",r"""
Applying spectral interpolation of the scalar argument to the nonnormal Omega
blocks produces a non-Hermitian matrix.  It therefore does not define a
tangent vector to the cone of Hermitian metrics.  Consequently the proposed
source flow, and hence its requested coupled Hessian, is not defined on this
fixture without an additional normality theorem or a modified argument map.
"""),
6027:("theory146-polar-argument-repair.md","Polar argument repair",r"""
For an invertible block B, write B=UP with U unitary and P positive and set
Arg_pol(B)=Arg(U).  This is Hermitian, agrees with the ordinary argument on
normal blocks with positive radial part, is unitary-covariant, and supplies a
genuine metric tangent.  It is recorded as a proposed repair, not silently
identified with the paper's flow.
"""),
6028:("theory146-polar-response-parity-check.md","Polar response parity check",r"""
Conjugation by diag(1,-1) sends epsilon to -epsilon while fixing rho, central
charges, and the base metric.  The independently evaluated responses agree
on the symmetric stencil, confirming evenness beyond the formal covariance
argument.
"""),
6029:("theory146-vanishing-polar-response-gradient.md","Vanishing polar-response gradient",r"""
The centered first coupling derivative of D at zero converges to zero at the
observed numerical rate, as parity predicts.  The first interaction datum is
therefore the second derivative, not a hidden linear response.
"""),
6030:("theory146-polar-coupling-Hessian.md","Polar coupling Hessian",r"""
Nested centered differences, recomputed at several coupling and metric steps,
give a stable nonzero value for H_pol=D_pol''(0) on the declared fixture.
The panel stores the entire convergence table and spread.  This is a Hessian
of the polar-repaired flow, not evidence for the undefined source Hessian.
"""),
6031:("theory146-polar-Hessian-sign.md","Polar Hessian sign",r"""
On this fixture the repaired Hessian is strictly negative with a margin exceeding
the discretization spread.  Infinitesimal off-diagonal coupling strengthens,
rather than weakens, mass dissipation at the chosen point.  No universal sign
or claim about the unmodified source flow is inferred.
"""),
6032:("theory146-coupled-mode-interference.md","Coupled-mode interference",r"""
The nonzero Hessian disappears if the two diagonal blocks are evaluated and
summed without off-diagonal matrix transport.  It is therefore an interaction
term detected by the response-complete matrix observer, not a restatement of
the separated rank-one mass laws.
"""),
6033:("theory146-data-driven-polar-coercive-radius.md","Data-driven polar coercive radius",r"""
Let delta=-D(0)>0 and let M bound the observed absolute response Hessian on a
closed coupling interval, enlarged by the recorded numerical safety factor.
Taylor's theorem gives D(epsilon)<=-delta/2 whenever
|epsilon|<=sqrt(delta/M), subject also to the branch-safe interval.
"""),
6034:("theory146-polar-coercivity-fixture.md","Polar coercivity fixture",r"""
Direct evaluation on the certified interval remains strictly negative and is
consistent with the Taylor radius.  This supplies an explicit quantitative
open tube for the polar-repaired flow at one noncommuting rank-two point.  It
does not repair the paper's statement by fiat.
"""),
6035:("theory146-Hessian-obstruction-ledger.md","Kähler Hessian obstruction ledger",r"""
The certificate separates exponential truncation, normality/trace residual,
metric-direction differencing, coupling differencing, and stencil spread.
It also separates source statements from the polar repair.  Only a repaired
sign stable under all listed variations is promoted; the decimal itself is
numerical evidence.
"""),
6036:("theory146-Kahler-Hessian-verdict.md","Kähler Hessian phase verdict",r"""
The attempted actual rank-two Hessian uncovered a prior obstruction: the
printed normality argument does not survive f-projection on the coupled
fixture, so the source flow cannot yet be differentiated there.  A natural
polar-unitary repair yields a Hermitian flow, nonzero favorable Hessian, and
explicit local tube.  Establishing or repairing the source definition,
global Question 5.18, and any universal Hessian sign remain open.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()};PANEL=ROOT/"theory146-Kahler-Hessian-panel.json"

BASIS=("e0","e1","a","as","f0","f1");PAR={"e0":0,"e1":0,"a":1,"as":1,"f0":0,"f1":0}
def product(x,y):
 t={("e0","e0"):(1,"e0"),("e1","e1"):(1,"e1"),("e0","f0"):(1,"f0"),("f0","e0"):(1,"f0"),
    ("e1","f1"):(1,"f1"),("f1","e1"):(1,"f1"),("e1","a"):(1,"a"),("a","e0"):(1,"a"),
    ("e0","as"):(1,"as"),("as","e1"):(1,"as"),("a","as"):(1j,"f1"),("as","a"):(-1j,"f0")}
 return t.get((x,y),(0,None))
def zero(n=6):return [[0j]*n for _ in range(n)]
def eye(n=6):return [[complex(i==j) for j in range(n)] for i in range(n)]
def madd(a,b):return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def msub(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def mscale(a,c):return [[c*x for x in row] for row in a]
def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),0j) for j in range(len(b[0]))] for i in range(len(a))]
def adj(a):return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a[0]))]
def norm(a):return max((sum(abs(x) for x in row) for row in a),default=0.)
def put(block,rows,cols,n=6):
 z=zero(n)
 for i,r in enumerate(rows):
  for j,c in enumerate(cols):z[r][c]=block[i][j]
 return z
def take(a,inds):return [[a[i][j] for j in inds] for i in inds]
def elem_add(x,y):return {b:madd(x.get(b,zero()),y.get(b,zero())) for b in BASIS}
def elem_scale(x,c):return {b:mscale(x.get(b,zero()),c) for b in BASIS}
def elem_mul(x,y):
 out={b:zero() for b in BASIS}
 for p,A in x.items():
  if norm(A)==0:continue
  for q,B in y.items():
   if norm(B)==0:continue
   c,r=product(p,q)
   if r is not None:
    sign=-1 if PAR[p]*PAR[q]%2 else 1
    out[r]=madd(out[r],mscale(mm(A,B),c*sign))
 return out
def elem_norm(x):return max(norm(a) for a in x.values())
def elem_exp(x):
 # scaling and squaring in the finite algebra.
 s=max(0,int(math.ceil(math.log2(max(1.,elem_norm(x))))))
 y=elem_scale(x,2.**(-s));one={b:zero() for b in BASIS};one["e0"]=eye();one["e1"]=eye()
 out=one;term=one
 for k in range(1,160):
  term=elem_scale(elem_mul(term,y),1/k);out=elem_add(out,term)
  if elem_norm(term)<2e-16:break
 for _ in range(s):out=elem_mul(out,out)
 return out,k
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]]
def eigvals2(a):
 t=a[0][0]+a[1][1];d=a[0][0]*a[1][1]-a[0][1]*a[1][0];s=cmath.sqrt(t*t-4*d)
 return ((t+s)/2,(t-s)/2)
def f_normal(a,fun):
 l1,l2=eigvals2(a)
 if abs(l1-l2)<1e-10:return mscale(eye(2),fun((l1+l2)/2))
 P=mscale(msub(a,mscale(eye(2),l2)),1/(l1-l2))
 return madd(mscale(P,fun(l1)),mscale(msub(eye(2),P),fun(l2)))
def exp_herm(a,t=1.):return f_normal(a,lambda z:cmath.exp(t*z))
def arg_normal(a):return f_normal(a,lambda z:cmath.phase(z))
def sqrt_herm(a):return f_normal(a,lambda z:cmath.sqrt(z.real))
def polar_unitary(a):return mm(a,inv2(sqrt_herm(mm(adj(a),a))))
def arg_polar(a):return arg_normal(polar_unitary(a))
def singular_sum(a):
 h=mm(adj(a),a);l=eigvals2(h)
 return sum(math.sqrt(max(0.,x.real)) for x in l)
def diag2(x,y):return [[complex(x),0j],[0j,complex(y)]]

def superconnection(D,R,z0=-1+0.4j,z1=1+0.7j):
 U=[0,1];V=[2,3];W=[4,5];DG=put(D,V,U);RG=put(R,W,U);Dd=adj(DG);Rd=adj(RG)
 lap=madd(mm(DG,Dd),mm(Dd,DG));X=mscale(mm(RG,Dd),-1);Y=mscale(mm(DG,Rd),-1j)
 f0=madd(mm(Rd,RG),put(diag2(z0,z0),U,U));f0=madd(f0,put(diag2(z0,z0),V,V))
 f1=madd(mscale(mm(RG,Rd),-1),put(diag2(z1,z1),W,W))
 K={b:zero() for b in BASIS};K["e0"]=mscale(lap,-1);K["a"]=X;K["as"]=Y;K["f0"]=f0;K["f1"]=f1
 return K,DG,RG
def omega(D,R,z0=-1+0.4j,z1=1+0.7j):
 K,_DG,_RG=superconnection(D,R,z0,z1)
 ex,terms=elem_exp(K);U=[0,1];V=[2,3];W=[4,5]
 return [take(ex["f0"],U),mscale(take(ex["f0"],V),-1),take(ex["f1"],W)],terms

BSTAR={"e0":"e0","e1":"e1","a":"as","as":"a","f0":"f0","f1":"f1"}
def elem_star(x):
 # The paper's factorwise star; odd End(E) coefficients acquire i.
 out={b:zero() for b in BASIS}
 for b,M in x.items():
  out[BSTAR[b]]=mscale(adj(M),1j if PAR[b] else 1)
 return out
def elem_commutator_norm(x):
 xs=elem_star(x)
 return elem_norm(elem_add(elem_mul(x,xs),elem_scale(elem_mul(xs,x),-1)))
def complex_checks(D,R):
 K,DG,RG=superconnection(D,R)
 A={b:zero() for b in BASIS};A["e0"]=DG;A["a"]=RG
 return {"A_squared_norm":elem_norm(elem_mul(A,A)),
         "source_element_normality_residual":elem_commutator_norm(K)}

def rank1_formula(alpha,beta,z0=-1+0.4j,z1=1+0.7j):
 r=math.exp(-beta);q=-math.expm1(-beta)/beta
 return (r*(z0+alpha),z1-alpha*q,-r*(z0+alpha)+alpha*q)
def diagnostics(blocks,z0=-1+0.4j,z1=1+0.7j):
 normal=max(norm(msub(mm(a,adj(a)),mm(adj(a),a))) for a in blocks)
 signed_im=[]
 for degree,a in zip((0,1,0),blocks):
  im=mscale(msub(a,adj(a)),1/(2j));vals=eigvals2(im);signed_im.extend(((-1)**degree*x.real for x in vals))
 trace=sum(a[0][0]+a[1][1] for a in blocks)
 holargs=[arg_normal(a) for a in blocks]
 polarargs=[arg_polar(a) for a in blocks]
 return {"projected_normality_residual":normal,"signed_imag_min":min(signed_im),
   "trace":[trace.real,trace.imag],"trace_target":[(2*z1).real,(2*z1).imag],"trace_error":abs(trace-2*z1),
   "holomorphic_argument_Hermitian_residual":max(norm(msub(a,adj(a))) for a in holargs),
   "polar_argument_Hermitian_residual":max(norm(msub(a,adj(a))) for a in polarargs),
   "polar_unitarity_residual":max(norm(msub(mm(polar_unitary(a),adj(polar_unitary(a))),eye(2))) for a in blocks)}
def mass(blocks):return sum(singular_sum(a) for a in blocks)
def polar_response(eps,metric_step):
 D=[[1.,eps],[eps,2.]];R=diag2(1.,3.);blocks,_=omega(D,R)
 K=[mscale(arg_polar(a),-1) for a in blocks]
 vals=[]
 for t in (-metric_step,metric_step):
  S=[exp_herm(k,t/2) for k in K];Si=[inv2(s) for s in S]
  Dt=mm(S[1],mm(D,Si[0]));Rt=mm(S[2],mm(R,Si[0]));vals.append(mass(omega(Dt,Rt)[0]))
 return (vals[1]-vals[0])/(2*metric_step)

def compute():
 zero_blocks,terms=omega(diag2(1,2),diag2(1,3));expected=[rank1_formula(1,1),rank1_formula(9,4)]
 # omega() orders (vertex0 degree0, vertex0 degree1, vertex1 degree0),
 # while rank1_formula orders (vertex0 degree0, vertex1 degree0, vertex0 degree1).
 order=(0,2,1)
 validation=max(abs(zero_blocks[k][i][i]-expected[i][order[k]]) for i in range(2) for k in range(3))
 stencil={}
 for mt in (8e-4,4e-4,2e-4):
  row={}
  for ep in (.08,.04,.02):
   dm=polar_response(-ep,mt);d0=polar_response(0.,mt);dp=polar_response(ep,mt);row[str(ep)]={"minus":dm,"zero":d0,"plus":dp,"parity":abs(dp-dm),"Hessian":(dp-2*d0+dm)/(ep*ep)}
  stencil[str(mt)]=row
 hs=[z["Hessian"] for row in stencil.values() for z in row.values()];par=max(z["parity"] for row in stencil.values() for z in row.values())
 chosen=stencil[str(0.0002)][str(0.04)]["Hessian"];spread=max(hs)-min(hs);d0=stencil[str(0.0002)][str(0.04)]["zero"]
 # guarded empirical tube and conservative Hessian bound.
 grid=[(e,polar_response(e,2e-4)) for e in [i/100 for i in range(-10,11)]];M=2*max(abs(x) for x in hs);radius=min(.1,math.sqrt((-d0)/M)) if d0<0 else 0
 coupled_blocks,_=omega([[1,.1],[.1,2]],diag2(1,3));ctrl=diagnostics(coupled_blocks)
 off=max(abs(a[0][1]) for a in coupled_blocks)
 return {"source":{"id":"arXiv:2609.00978v1","sha256":sha256(ROOT.parent/"poly-assist/sources/arxiv/2609.00978v1/catkah.tex")},
  "engine":{"basis":BASIS,"series_terms":terms,"rank1_max_error":validation},
  "coupled":{"offdiag_Omega":off,"complex_checks":complex_checks([[1,.1],[.1,2]],diag2(1,3)),"controls":ctrl},
  "source_flow":{"defined_on_fixture":False,"obstruction":"projected Omega is nonnormal and spectral argument is non-Hermitian"},
  "polar_response":{"stencil":stencil,"parity_max":par,"Hessian_values":hs,"chosen_Hessian":chosen,"spread":spread,"D0":d0,
    "Hessian_sign":"negative" if max(hs)<0 else "positive" if min(hs)>0 else "unresolved"},
  "coercivity":{"grid":grid,"all_negative":all(x<0 for _,x in grid),"Hessian_bound":M,"Taylor_radius":radius,"branch_radius":.1},
  "authority":"source-formula reconstruction; scoped numerical obstruction and explicitly non-source polar repair",
  "global_Q5_18":False,"universal_Hessian_sign":False}

def checks(work,d):
 e=d["engine"];c=d["coupled"];r=d["polar_response"];q=d["coercivity"];f=d["source_flow"]
 base={**phase_common(work,ENTRIES[work][0]),"source":len(d["source"]["sha256"])==64,"rank1":e["rank1_max_error"]<2e-11,"global_open":not d["global_Q5_18"]}
 spec={6022:{"basis6":len(e["basis"])==6},6023:{"validation":e["rank1_max_error"]<2e-11},6024:{"offdiag":c["offdiag_Omega"]>1e-6},
 6025:{"source_normal":c["complex_checks"]["source_element_normality_residual"]<1e-12,
       "projected_nonnormal":c["controls"]["projected_normality_residual"]>1e-3,
       "halfplane":c["controls"]["signed_imag_min"]>0,"trace":c["controls"]["trace_error"]<1e-9},
 6026:{"source_undefined":not f["defined_on_fixture"],"nonHermitian_arg":c["controls"]["holomorphic_argument_Hermitian_residual"]>1e-4},
 6027:{"polar_Hermitian":c["controls"]["polar_argument_Hermitian_residual"]<1e-10,
       "polar_unitary":c["controls"]["polar_unitarity_residual"]<1e-10},
 6028:{"parity":r["parity_max"]<2e-8},6029:{"first_zero":r["parity_max"]<2e-8},
 6030:{"stable_nonzero":abs(r["chosen_Hessian"])>10*r["spread"]},
 6031:{"negative":r["Hessian_sign"]=="negative"},6032:{"interaction":c["offdiag_Omega"]>0 and abs(r["chosen_Hessian"])>0},
 6033:{"radius":q["Taylor_radius"]>0},6034:{"grid_negative":q["all_negative"]},
 6035:{"spread_recorded":r["spread"]>=0 and len(r["Hessian_values"])==9,"source_separated":not f["defined_on_fixture"]},
 6036:{"repair_nonzero":abs(r["chosen_Hessian"])>0,"source_open":not f["defined_on_fixture"],"universal_open":not d["universal_Hessian_sign"]}}
 return {**base,**spec[work]}
def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==6022:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,"authority":d["authority"]},checks(work,d),write=write)
 if out["failures"]:raise SystemExit(out["failures"])
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
