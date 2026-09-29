"""Exact local curvature/filtered-real obstruction on P_quot(O+O(1))/CP2.

The positive complex ddbar comparison is a written analytic construction,
not an executable boolean producer. This service checks its local real
strict-comparison obstruction, with the actual coefficient exterior algebra.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
import json
import re

RECEIVER="projective-bundle-split-filtered-real-comparison"
FIELDS={"coefficient","receiver","fiber_norm_squared","generator","requested_map"}


def rational(x):
    if type(x) is not str or len(x)>80 or not re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?",x):
        raise ValueError("canonical rational string required")
    q=Q(x)
    if str(q)!=x or max(abs(q.numerator).bit_length(),q.denominator.bit_length())>128:
        raise ValueError("canonical bounded rational required")
    return q


def plus(a,b,scale=Q(1)):
    r=dict(a)
    for k,v in b.items():r[k]=r.get(k,Q(0))+scale*v
    return {k:v for k,v in r.items() if v}


def wedge(a,b):
    r={}
    for I,x in a.items():
        for J,y in b.items():
            if set(I)&set(J):continue
            parity=sum(i>j for i in I for j in J)
            K=tuple(sorted(I+J));r[K]=r.get(K,Q(0))+(-1)**parity*x*y
    return {k:v for k,v in r.items() if v}


def scaled(q,a):return {k:q*v for k,v in a.items() if q*v}


def terms(a):return [{"indices":list(k),"coefficient":str(v)} for k,v in sorted(a.items())]


def receive_packet(packet):
    if type(packet) is not dict or set(packet)!=FIELDS:
        raise ValueError("exact local filtered-comparison packet required")
    if packet["coefficient"]!="Q-local-exterior-coefficients" or packet["receiver"]!=RECEIVER:
        raise ValueError("literal local projective-bundle receiver required")
    if packet["generator"]!="b:degree3,F2,db=C^2-XC" or packet["requested_map"]!="real-and-F-preserving-with-fixed-Chern-curvatures":
        raise ValueError("fixed generator and actual comparison request required")
    rho=rational(packet["fiber_norm_squared"])
    if not 0<=rho<=100:raise ValueError("fiber norm square must be in [0,100]")
    lam=rho/(1+rho);nu_scale=1/(1+rho)**2
    omega={(0,1):Q(1),(2,3):Q(1)};nu={(4,5):nu_scale}
    eta=plus(scaled(lam,omega),nu)
    theta=plus(wedge(eta,eta),wedge(omega,eta),Q(-1))
    formula=plus(scaled(lam*lam-lam,wedge(omega,omega)),scaled(2*lam-1,wedge(omega,nu)))
    if theta!=formula or not theta:raise ValueError("curvature relation witness failed")
    # A real degree-three form in F^2 also belongs to bar(F^2); no bidegree
    # (p,q) with p+q=3 satisfies p>=2 and q>=2.
    real_F2_types=[(p,3-p) for p in range(4) if p>=2 and 3-p>=2]
    assert not real_F2_types
    return {"output_kind":"NativeProjectiveBundleFilteredRealObstruction",
            "input":deepcopy(packet),"input_sha256":sha256(json.dumps(packet,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
            "receiver":RECEIVER,"lambda":str(lam),"vertical_curvature_scale":str(nu_scale),
            "omega":terms(omega),"eta":terms(eta),"theta_eta_squared_minus_omega_eta":terms(theta),
            "real_degree3_F2_bidegrees":real_F2_types,
            "strict_real_filtered_map_exists":False,
            "obstruction":"b must map to zero by reality and F2, but d(b) must map to the displayed nonzero theta",
            "scope":"fixed Chern curvature images and split F on K; not an obstruction to complex filtered maps, comparison zigzags or mixed Hodge formality",
            "complex_analytic_comparison":"written ddbar construction in theory317-transfer.md; not executed here",
            "automatic_promotions":0}


def example_packet(rho="1"):
    return {"coefficient":"Q-local-exterior-coefficients","receiver":RECEIVER,
            "fiber_norm_squared":rho,"generator":"b:degree3,F2,db=C^2-XC",
            "requested_map":"real-and-F-preserving-with-fixed-Chern-curvatures"}


HOM_RECEIVER="truncated-polynomial-odd-differential-SDR"
HOM_BASIS=((0,0),(0,1),(1,0),(1,1),(2,0),(2,1))
HOM_LABELS=("1","y","x","xy","x^2","x^2y")


def _linear(op,v):
    result={}
    for a,q in v.items():result=plus(result,op(a),q)
    return result


def _d(a):
    j,e=a
    return {(j+1,0):Q(1)} if e and j<2 else {}


def _h(a):
    j,e=a
    return {(j-1,1):Q(1)} if not e and j>0 else {}


def _ip(a):return {a:Q(1)} if a in ((0,0),(2,1)) else {}


def _mul(a,b):
    j,e=a;k,f=b
    return {(j+k,e+f):Q(1)} if j+k<3 and e+f<2 else {}


def _product(a,b):
    result={}
    for i,x in a.items():
        for j,y in b.items():result=plus(result,_mul(i,j),x*y)
    return result


def _p2(a,b):
    A=_product(_h(a),{b:Q(1)})
    B=_product(_ip(a),_h(b))
    return _linear(_ip,plus(A,B,Q((-1)**(2*a[0]+a[1]))))


def receive_hom_packet(packet):
    if type(packet) is not dict or set(packet)!={"receiver","coefficient","left","right"}:
        raise ValueError("exact singular coefficient Hom fields required")
    if packet["receiver"]!=HOM_RECEIVER or packet["coefficient"]!="Q":
        raise ValueError("fixed rational coefficient-CDGA SDR receiver required")
    if any(type(packet[k]) is not str or packet[k] not in HOM_LABELS for k in ("left","right")):
        raise ValueError("literal coefficient basis labels required")
    for a in HOM_BASIS:
        defect=plus(_linear(_d,_h(a)),_linear(_h,_d(a)))
        if defect!=plus({a:Q(1)},_ip(a),Q(-1)):raise ValueError("SDR identity fails")
        if _linear(_h,_h(a)) or _linear(_ip,_h(a)) or _linear(_h,_ip(a)):
            raise ValueError("SDR side condition fails")
    for a in HOM_BASIS:
        for b in HOM_BASIS:
            left={}
            for da,q in _d(a).items():left=plus(left,_p2(da,b),q)
            for db,q in _d(b).items():left=plus(left,_p2(a,db),(-1)**a[1]*q)
            right=plus(_linear(_ip,_mul(a,b)),_product(_ip(a),_ip(b)),Q(-1))
            if left!=right:raise ValueError("arity-two morphism equation fails")
    a=HOM_BASIS[HOM_LABELS.index(packet["left"])];b=HOM_BASIS[HOM_LABELS.index(packet["right"])]
    out=_p2(a,b)
    return {"output_kind":"NativeSingularCoefficientHomComparison","input":deepcopy(packet),
            "receiver":HOM_RECEIVER,"basis":list(HOM_LABELS),"source_dimension":6,"cohomology_dimension":2,
            "singular_ip_rank":2,"strict_inverse_exists":False,"chain_homotopy_inverse_supplied":True,
            "SDR_basis_checks":6,"arity_two_pair_checks":36,
            "p2":[{"basis":"1" if k==(0,0) else "v","coefficient":str(q)} for k,q in out.items()],
            "nonmultiplicativity":{"inputs":["y","x^2"],"p_product":"v","product_p":"0"},
            "higher_arity_claimed":False,"same_as_native_ST_receiver":False,"automatic_promotions":0}


def example_hom_packet(left="x^2",right="x"):
    return {"receiver":HOM_RECEIVER,"coefficient":"Q","left":left,"right":right}


def evidence():
    return {"schema":"Theory317FilteredGeometry-v1","automatic_promotions":0,
            "receipts":[receive_packet(example_packet(rho)) for rho in ("0","1","2","100")],
            "singular_hom":receive_hom_packet(example_hom_packet())}


if __name__=="__main__":print(json.dumps(evidence(),sort_keys=True,indent=2))
