"""Actual native channel-root descent; geometry is proved in theory317-hodge.md."""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json

from sage.all import QQ, NumberField, PolynomialRing, matrix, vector, identity_matrix
import theory315_hodge as maps315
import theory316_hodge as old

RECEIVER = "native-octic-N2222-channel-field-descent"
FIELDS = {"coefficient", "receiver", "base_modulus", "base_zeta8",
          "extension_modulus", "base_generator_image", "automorphism_images",
          "left_map", "right_map", "left_field_generator", "right_field_generator",
          "left_s", "right_s", "left_c", "right_c", "left_combined_root",
          "right_combined_root", "combination"}


def _channels(B, s, c, ii):
    """Check literal H_s -> J_s^c maps in the quadratic function algebra."""
    P = PolynomialRing(B, "v"); v = P.gen(); F = P.fraction_field()
    Q = PolynomialRing(F, "W"); W = Q.gen()
    H = v**8-2*s*v**4+s*s-4
    rows = []
    for q in (F(v+c/v), F(ii*(v-c/v))):
        Z = W/v**2
        X = 2*(Z+q*q)-4*c
        Y = 2*q*X
        defect = (Y*Y-X*(X*X+8*c*X+8*(c*c+s))) % (W*W-H)
        if defect:
            raise ValueError("literal degree16 channel identity fails")
        rows.append({"q": old._rf_data(q, B), "X": "2*(W/v^2+q^2)-4*c",
                     "Y": "2*q*X", "cubic_identity_checked": True, "curve_degree": 16})
    return rows


def receive_packet(packet):
    old._literal_budget(packet)
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact native channel-field packet fields required")
    if packet["coefficient"] != "Q" or packet["receiver"] != RECEIVER:
        raise ValueError("Q cycles on the literal native octic receiver required")
    B = old._field(packet["base_modulus"], "base317", 32)
    L = old._field(packet["extension_modulus"], "theta317", 32)
    nb,nl = int(B.degree()),int(L.degree())
    if nl % nb or not 1 <= nl//nb <= 4:
        raise ValueError("relative Galois degree at most four required")
    eta = old._element(packet["base_generator_image"], L)
    if B.defining_polynomial()(eta):
        raise ValueError("base embedding fails")
    incl = B.hom([eta], L)
    zeta0 = old._element(packet["base_zeta8"], B)
    if zeta0**4 != -1:
        raise ValueError("primitive eighth root required in base")
    zeta=incl(zeta0); ii=zeta*zeta; h=zeta-zeta**3
    roots=[old._element(v,L) for v in packet["automorphism_images"]]
    if len(roots)!=nl//nb or len(set(roots))!=len(roots):
        raise ValueError("complete distinct Galois automorphism list required")
    autos=[]
    for r in roots:
        if L.defining_polynomial()(r):
            raise ValueError("automorphism modulus fails")
        a=L.hom([r],L)
        if a(eta)!=eta:
            raise ValueError("automorphism must fix full channel base")
        autos.append(a)
    if L.gen() not in roots or any(a(r) not in roots for a in autos for r in roots):
        raise ValueError("automorphism identity or closure fails")
    native=[]; gammas=[]; degrees=[]; raw_maps=[]
    for side in ("left","right"):
        m=old._embed_map(packet[side+"_map"],packet[side+"_field_generator"],B,L,incl)
        s0=old._element(packet[side+"_s"],B); c0=old._element(packet[side+"_c"],B)
        s,c=incl(s0),incl(c0)
        if not c or s*s==4 or c**4!=s*s-4 or m["u"]!=s/(c*c):
            raise ValueError("actual smooth native s,c,u branch equations fail")
        gamma=old._element(packet[side+"_combined_root"],L)
        if not gamma or gamma**4!=-c*c*m["p"]:
            raise ValueError("combined root must satisfy gamma^4=-c^2*p")
        S=m["ring"]; X=S.gen(); D=m["V"](X/c)+m["a"]/3
        Q=m["W"](X/c)/(c*h*gamma*D)
        E=c*(D*D-m["p"])/(2*gamma*gamma*D)
        f=X*(X*X+8*c*X+8*(c*c+s))
        if E*E-1-f*f*Q**4:
            raise ValueError("native composite quartic identity fails")
        if (f*Q.derivative()+f.derivative()*Q/2)/E != m["lambda"]*gamma/h:
            raise ValueError("native differential multiplier fails")
        native.append({"degree16_channels":_channels(B,s0,c0,zeta0*zeta0),
                       "q_equals_Y_times":old._rf_data(Q,L),"R_equals":old._rf_data(E,L),
                       "quartic_identity_checked":True,"differential_checked":True,
                       "normalization_sqrt_c_field":{"polynomial":"r^2-c", "degree_over_base":1 if c0.is_square() else 2},
                       "full_factorization_field":"L(r), r^2=c; ell=gamma/r, ell^4=-p",
                       "composite_defined_over":"K(gamma)","quotient_map":m["checked"]})
        gammas.append(gamma); degrees.append(m["checked"]["map_degree"])
        raw_maps.append((S,Q,E))
    units=[L(1),ii,L(-1),-ii]; G=matrix(QQ,[[0,-1],[1,0]])
    rows=[]; actions=[]
    for sigma in autos:
        exponents=[]
        for gamma,(S,Q,E) in zip(gammas,raw_maps):
            ratio=sigma(gamma)/gamma
            if ratio not in units:
                raise ValueError("native combined-root phase outside mu4")
            change=lambda a:S([sigma(c) for c in a.numerator().list()])/S([sigma(c) for c in a.denominator().list()])
            if change(Q)!=ratio**-1*Q or change(E)!=ratio**-2*E:
                raise ValueError("literal native map covariance fails")
            exponents.append(units.index(ratio))
        power=sum(exponents)%4; A=G**((-power)%4); actions.append(A)
        rows.append({"combined_root_exponents":exponents,"product_exponent":power,
                     "native_class_action":[[int(x) for x in row] for row in A.rows()]})
    projection=sum(actions,matrix(QQ,2,2))/len(autos)
    order=len({r["product_exponent"] for r in rows})
    if projection!=(identity_matrix(QQ,2) if order==1 else matrix(QQ,2,2)):
        raise ValueError("native trace projector failed")
    combo=packet["combination"]
    if type(combo) is not list or len(combo)!=2:
        raise ValueError("literal two-dimensional rational combination required")
    v=vector(QQ,[maps315.rational(x) for x in combo]); trace=projection*v
    beta=gammas[0]*gammas[1]
    U=PolynomialRing(L,"T"); poly=U(1)
    for a in set(sigma(beta) for sigma in autos):poly*=U.gen()-a
    basis=matrix(QQ,[old._coords(eta**j,L) for j in range(nb)]).transpose()
    coeffs=[]
    for a in poly.list():
        sol=basis.solve_right(vector(QQ,old._coords(a,L)))
        if incl(B(list(sol)))!=a:raise ValueError("relative minimal polynomial failed")
        coeffs.append([str(x) for x in sol])
    scale=4096*degrees[0]*degrees[1]
    return {"output_kind":"ActualNativeChannelCycleDescent", "coefficient":"Q", "receiver":RECEIVER,
            "input":deepcopy(packet),"input_sha256":sha256(json.dumps(packet,sort_keys=True,separators=(",",":")).encode()).hexdigest(),
            "base_degree":nb,"extension_degree":nl,"relative_galois_degree":len(autos),
            "actual_maps":native,"relative_character_table":rows,
            "native_resolution":{"degree":64,"base_field":"K", "map":"[A*w*x:A*w*y:C*z*w:B*z*u:B*z*v:D*z*w]",
                                 "centres_defined_over_base":True,"nonzero_pair_exceptional_exclusion":"beta=(2,2,2,2) and conjugate"},
            "trace_projection":[[str(x) for x in row] for row in projection.rows()],
            "trace_class":[str(x) for x in trace],"requested_class_realizable_over_base":trace==v,
            "base_realizable_subspace_rank":2 if order==1 else 0,
            "minimal_nonzero_class_field":{"generator":"beta_native=gamma_left*gamma_right", "generator_coordinates_in_extension":old._coords(beta,L),"relative_degree":order,"relative_minimal_polynomial":coeffs},
            "cycle_recipe":"C=(1/64) Gamma_Psi,* K_average (e_left,+ x e_right,+ x id)^*Theta_N; D_E=pi_*(a C+b g^*C)/[L:E]",
            "class_gram":[[scale,0],[0,scale]],"class_span_rank":2,
            "geometry_authority":"written proof using pinned actual inherited correspondences; not formalized by this arithmetic receiver",
            "generator_descent_asserted":False,"automatic_promotions":0}


@lru_cache(maxsize=2)
def _fixture(kind):
    R=PolynomialRing(QQ,"z"); B=NumberField(R.gen()**4+1,"zeta317"); z=B.gen();h=z-z**3
    P=PolynomialRing(B,"c"); K1=B.extension(P.gen()**2-9*z*z*h/4,"c1")
    c1=K1.gen()
    if kind=="shared-native-degree1":
        K=K1.absolute_field("base317");_,toa=K.structure()
        z=toa(K1(z));c1=toa(c1);c2=c1;u1=u2=K(7)/9
        raw=[maps315.certificate("degree1-old")]*2;source=[K(0),K(0)]
    elif kind=="mixed-native-degree1-degree2":
        u2=(-57-352*h)/441
        P=PolynomialRing(K1,"c2"); polynomial=P.gen()**4-K1(4/(u2*u2-1))
        K2=K1.extension(polynomial.factor()[0][0],"c2")
        K=K2.absolute_field("base317");_,toa=K.structure()
        z=toa(K2(z));c1=toa(K2(c1));c2=toa(K2.gen());h=z-z**3
        u1=K(7)/9;u2=(-57-352*h)/441
        raw=[maps315.certificate("degree1-old"),maps315.certificate("degree2-new")];source=[K(0),h]
    else:raise ValueError("unknown native fixture")
    h=z-z**3;k1=K(8)/3;k2=k1 if kind=="shared-native-degree1" else 32*(1+2*h)/21
    a1=c1*k1;a2=c2*k2
    if a1==a2:
        P=PolynomialRing(K,"g"); Lrel=K.extension(P.gen()**2-a1,"gamma");gamma1=gamma2=Lrel.gen()
    else:
        if not a1.is_square() or a2.is_square():raise ValueError("mixed fixture quadratic pattern changed")
        P=PolynomialRing(K,"g");Lrel=K.extension(P.gen()**2-a2,"gamma");gamma1=Lrel(a1.sqrt());gamma2=Lrel.gen()
    L=Lrel.absolute_field("theta317");torel,toL=L.structure()
    autos=[L.hom([toL(Lrel.hom([sgn*Lrel.gen()],Lrel)(torel(L.gen())))],L) for sgn in (1,-1)]
    result={"coefficient":"Q","receiver":RECEIVER,"base_modulus":[str(x) for x in K.defining_polynomial().list()],
            "base_zeta8":old._coords(z,K),"extension_modulus":[str(x) for x in L.defining_polynomial().list()],
            "base_generator_image":old._coords(toL(Lrel(K.gen())),L),
            "automorphism_images":[old._coords(a(L.gen()),L) for a in autos],"combination":["1","0"]}
    for side,c,u,m,e,gamma in zip(("left","right"),(c1,c2),(u1,u2),raw,source,(gamma1,gamma2)):
        result.update({side+"_map":m,side+"_field_generator":old._coords(e,K),side+"_s":old._coords(u*c*c,K),
                       side+"_c":old._coords(c,K),side+"_combined_root":old._coords(toL(gamma),L)})
    return result


def example_packet(kind="shared-native-degree1"):
    if kind=="mixed-native-minimal-base":
        return minimal_field_packet(example_packet("mixed-native-degree1-degree2"))
    return deepcopy(_fixture(kind))


def minimal_field_packet(packet):
    receipt=receive_packet(packet)
    L=old._field(packet["extension_modulus"],"theta317",32)
    B=old._field(packet["base_modulus"],"base317",32)
    eta=old._element(packet["base_generator_image"],L);incl=B.hom([eta],L)
    beta=old._element(receipt["minimal_nonzero_class_field"]["generator_coordinates_in_extension"],L)
    degree=int(B.degree())*receipt["minimal_nonzero_class_field"]["relative_degree"]
    if degree==int(L.degree()):
        primitive=L.gen()
    else:
        for c in range(1,17):
            primitive=eta+c*beta
            if primitive.minpoly().degree()==degree:break
        else:raise ValueError("bounded primitive-element search exhausted")
    K=NumberField(primitive.minpoly(),"minimal317")
    basis=matrix(QQ,[old._coords(primitive**j,L) for j in range(degree)]).transpose()
    def back(x):
        sol=basis.solve_right(vector(QQ,old._coords(x,L)))
        if sum(sol[j]*primitive**j for j in range(degree))!=x:raise ValueError("rebasing inverse fails")
        return K(list(sol))
    result=deepcopy(packet)
    result["base_modulus"]=[str(x) for x in K.defining_polynomial().list()]
    result["base_generator_image"]=old._coords(primitive,L)
    for key in ("base_zeta8","left_field_generator","right_field_generator","left_s","right_s","left_c","right_c"):
        result[key]=old._coords(back(incl(old._element(packet[key],B))),K)
    result["automorphism_images"]=[v for v in packet["automorphism_images"] if L.hom([old._element(v,L)],L)(beta)==beta]
    if receive_packet(result)["base_realizable_subspace_rank"]!=2:raise ValueError("minimal base failed")
    return result


def evidence():
    return {"schema":"Theory317NativeHodge-v1","automatic_promotions":0,
            "receipts":{k:receive_packet(example_packet(k)) for k in ("shared-native-degree1","mixed-native-degree1-degree2","mixed-native-minimal-base")}}


if __name__=="__main__":print(json.dumps(evidence(),sort_keys=True,indent=2))
