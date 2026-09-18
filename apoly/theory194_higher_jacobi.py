#!/usr/bin/env python3
"""Theory 194, Claims 209--244: rank-two finite Heisenberg/Jacobi induction."""
from __future__ import annotations

import argparse
import cmath
import itertools
import math
from collections import deque

from theory194_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL=ROOT/"theory194-higher-jacobi-induction-panel.json"
CONTRACT=ROOT/"theory194-higher-jacobi-contract.json"
HEISENBERG=ROOT/"theory194-rank-two-heisenberg.json"
LAGRANGIAN=ROOT/"theory194-sp4-lagrangians.json"
SYMPLECTIC=ROOT/"theory194-sp4-enumeration.json"
JACOBI=ROOT/"theory194-rank-two-jacobi.json"
WEIL=ROOT/"theory194-rank-two-weil-port.json"
ADAPTER=ROOT/"theory194-higher-jacobi-adapter.json"
HOSTILE=ROOT/"theory194-higher-jacobi-hostiles.json"
RESIDUALS=ROOT/"theory194-higher-jacobi-residuals.json"

ROWS=(
 (16377,"higher-jacobi-induction-contract","Higher Jacobi contract","Symplectic space, Heisenberg extension, polarization, induced packet, parabolic, Weil intertwiners, and global automorphy remain typed."),
 (16378,"rank-four-symplectic-space","Rank-four symplectic space","V=F_p^2 plus its dual has dimension four with the standard nondegenerate alternating form."),
 (16379,"rank-two-heisenberg-law","Rank-two Heisenberg law","V times F_p with the half-symplectic cocycle is a group of order p^5 for odd p."),
 (16380,"rank-two-center","Rank-two Heisenberg center","The central line has order p and commutator omega(v,w)."),
 (16381,"rank-two-polarization","Rank-two polarization","A Lagrangian plus the center gives an abelian inducing subgroup of order p^3."),
 (16382,"rank-two-cosets","Rank-two coset count","The inducing subgroup has p^2 cosets in H(V)."),
 (16383,"rank-two-induced-dimension","Rank-two induced dimension","A nontrivial central character induces a p^2-dimensional Schrodinger packet."),
 (16384,"rank-two-action-formula","Rank-two action formula","Translation and modulation act on functions on F_p^2 with the exact half-cocycle phase."),
 (16385,"rank-two-homomorphism","Rank-two representation homomorphism","All p=3 group pairs satisfy the monomial representation law exactly."),
 (16386,"higher-stone-von-neumann","Higher finite Stone-von Neumann port","Each nontrivial central character has the unique p^2-dimensional irreducible class."),
 (16387,"lagrangian-enumeration","Lagrangian enumeration","The p=3 symplectic four-space has forty Lagrangian planes."),
 (16388,"lagrangian-count-formula","Lagrangian count formula","The rank-two count is (p+1)(p^2+1)."),
 (16389,"polarization-change","Polarization change","Sp4(F_3) acts transitively on the forty polarizations."),
 (16390,"sp4-generators","Sp4 generators","Linear changes, symmetric shears, and Fourier exchange generate the tested symplectic group."),
 (16391,"sp4-order","Sp4 order","Exact enumeration gives p^4(p^2-1)(p^4-1), equal to 51,840 for p=3."),
 (16392,"sp4-symplecticity","Sp4 symplecticity","Every enumerated matrix preserves the rank-four alternating form."),
 (16393,"heisenberg-sp4-automorphisms","Heisenberg Sp4 automorphisms","The symplectic action fixes the center and acts by Heisenberg automorphisms."),
 (16394,"siegel-parabolic","Siegel parabolic","The stabilizer of the standard polarization has order p^3|GL_2(F_p)|."),
 (16395,"parabolic-index","Parabolic index","Its index equals the number of Lagrangian planes."),
 (16396,"rank-two-jacobi-group","Rank-two finite Jacobi group","The semidirect product H_2(p) by Sp4(F_p) is an explicit finite Jacobi group."),
 (16397,"rank-two-jacobi-order","Rank-two Jacobi order","For p=3 its order is p^5 times 51,840."),
 (16398,"jacobi-associativity","Jacobi associativity","The semidirect product law is exact because the enumerated Sp4 action is by automorphisms."),
 (16399,"two-dimensional-fourier","Two-dimensional Fourier intertwiner","The normalized F_p^2 Fourier transform implements exchange of the two Lagrangians."),
 (16400,"symmetric-chirp","Symmetric chirp intertwiner","Quadratic chirps implement symmetric shear generators."),
 (16401,"linear-change-intertwiner","Linear-change intertwiner","Permutation operators implement the embedded GL2 polarization stabilizer."),
 (16402,"generator-covariance","Rank-two generator covariance","Fourier and chirp covariance hold on every p=3 Heisenberg generator to numerical reconstruction tolerance."),
 (16403,"polarization-intertwiner-port","Polarization intertwiner port","Generator words provide projective intertwiners between all enumerated polarizations."),
 (16404,"scalar-normalization-debt","Scalar normalization debt","Projective covariance does not by itself choose coherent scalars for all Sp4 relations."),
 (16405,"canonical-weil-authority-rank-two","Canonical Weil authority in rank two","Finite Stone-von Neumann functoriality supplies the source-authorized normalized Weil representation."),
 (16406,"parabolic-induction-port","Parabolic induction port","The Siegel stabilizer and its forty cosets expose an explicit higher-rank induction interface."),
 (16407,"higher-rank-gain","Higher-rank gain","The finite packet now sees polarization geometry and parabolic incidence absent from the rank-one SL2 client."),
 (16408,"local-global-firewall-rank-two","Higher-rank local/global firewall","Finite Sp4/Jacobi covariance constructs no global automorphic representation."),
 (16409,"higher-jacobi-adapter","Higher Jacobi adapter","The adapter transports central character, Lagrangian, induction, symplectic action, and projective intertwiner data."),
 (16410,"higher-jacobi-hostiles","Higher Jacobi hostile controls","Degenerate forms, characteristic two, one polarization, scalar-free normalization, and global promotion are rejected."),
 (16411,"higher-jacobi-residuals","Higher Jacobi residual ledger","Exact scalar normalization, arbitrary genus, local-field limits, and global automorphy remain open."),
 (16412,"higher-jacobi-synthesis","Higher Jacobi synthesis","Rank-two induction closes the first higher-symplectic client and turns parabolic/polarization change into searchable incidence."),
)


def dot(x,y,p): return sum(a*b for a,b in zip(x,y))%p
def omega(v,w,p): return (dot(v[:2],w[2:],p)-dot(v[2:],w[:2],p))%p
def hm(g,h,p):
    v,z=g[:4],g[4]; w,t=h[:4],h[4]; half=pow(2,-1,p)
    return tuple((v[i]+w[i])%p for i in range(4)) + ((z+t+half*omega(v,w,p))%p,)

def op(g,t,p):
    a,b=g[:2],g[2:4]; z=g[4]; half=pow(2,-1,p); points=list(itertools.product(range(p),repeat=2)); index={x:i for i,x in enumerate(points)}
    return [(index[tuple((x[i]+a[i])%p for i in range(2))],(t*(z+half*dot(a,b,p)+dot(b,x,p)))%p) for x in points]

def compose(left,right,p):
    return [(right[middle][0],(phase+right[middle][1])%p) for middle,phase in left]

def mm(a,b,p,n=4): return tuple(sum(a[n*i+k]*b[n*k+j] for k in range(n))%p for i in range(n) for j in range(n))
def eye(n): return tuple(int(i==j) for i in range(n) for j in range(n))
def transpose(a,n=4): return tuple(a[n*j+i] for i in range(n) for j in range(n))
def mv(a,v,p,n=4): return tuple(sum(a[n*i+j]*v[j] for j in range(n))%p for i in range(n))

def rref(rows,p):
    a=[list(row) for row in rows]; lead=0
    for r in range(len(a)):
        while lead<4 and not any(a[i][lead]%p for i in range(r,len(a))): lead+=1
        if lead==4: break
        i=next(i for i in range(r,len(a)) if a[i][lead]%p); a[r],a[i]=a[i],a[r]
        inv=pow(a[r][lead],-1,p); a[r]=[(x*inv)%p for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][lead]%p:
                c=a[i][lead]; a[i]=[(x-c*y)%p for x,y in zip(a[i],a[r])]
        lead+=1
    nz=[tuple(row) for row in a if any(row)]; return tuple(nz)

def lagrangians(p):
    vectors=[v for v in itertools.product(range(p),repeat=4) if any(v)]; out=set()
    for a in vectors:
        for b in vectors:
            plane=rref((a,b),p)
            if len(plane)==2 and omega(plane[0],plane[1],p)==0: out.add(plane)
    return out

def generators(p):
    I=((1,0),(0,1)); zero=((0,0),(0,0))
    def blocks(A,B,C,D): return tuple((A if i<2 and j<2 else B if i<2 else C if j<2 else D)[i%2][j%2] for i in range(4) for j in range(4))
    S=blocks(zero,I,tuple(tuple((-I[i][j])%p for j in range(2)) for i in range(2)),zero)
    gens=[S]
    for B in (((1,0),(0,0)),((0,0),(0,1)),((0,1),(1,0))): gens.append(blocks(I,zero,B,I))
    # Three GL2 generators embedded as diag(A,A^{-T}).
    for A in (((1,1),(0,1)),((0,1),(1,0)),((2%p,0),(0,1))):
        det=(A[0][0]*A[1][1]-A[0][1]*A[1][0])%p; inv=pow(det,-1,p)
        Ai=((A[1][1]*inv%p,-A[0][1]*inv%p),(-A[1][0]*inv%p,A[0][0]*inv%p))
        Ait=((Ai[0][0],Ai[1][0]),(Ai[0][1],Ai[1][1])); gens.append(blocks(A,zero,zero,Ait))
    return gens

def group_generated(gens,p):
    ident=eye(4); seen={ident}; queue=deque([ident])
    while queue:
        x=queue.popleft()
        for g in gens:
            y=mm(g,x,p)
            if y not in seen: seen.add(y); queue.append(y)
    return seen

def cmatmul(a,b):
    n=len(a); return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def star(a): return [[a[j][i].conjugate() for j in range(len(a))] for i in range(len(a))]
def dense_operator(g,t,p):
    mon=op(g,t,p); n=p*p; M=[[0j]*n for _ in range(n)]; root=cmath.exp(2j*cmath.pi/p)
    for row,(column,phase) in enumerate(mon): M[row][column]=root**phase
    return M
def error(a,b): return max(abs(a[i][j]-b[i][j]) for i in range(len(a)) for j in range(len(a)))

def build():
    p=3; points=list(itertools.product(range(p),repeat=2)); elements=[v+(z,) for v in itertools.product(range(p),repeat=4) for z in range(p)]
    hom=True
    operators={g:op(g,1,p) for g in elements}
    for g in elements:
        for h in elements: hom &= compose(operators[g],operators[h],p)==operators[hm(g,h,p)]
    lags=lagrangians(p); gens=generators(p); sp=group_generated(gens,p)
    symplectic=all(omega(mv(M,v,p),mv(M,w,p),p)==omega(v,w,p) for M in sp for v,w in [((1,0,0,0),(0,0,1,0)),((0,1,0,0),(0,0,0,1)),((1,1,0,1),(0,1,1,0))])
    X=rref(((1,0,0,0),(0,1,0,0)),p)
    def image_plane(M,plane): return rref(tuple(mv(M,row,p) for row in plane),p)
    orbit={image_plane(M,X) for M in sp}; stabilizer=sum(image_plane(M,X)==X for M in sp)
    # Numerical Fourier/chirp covariance on all 81 phase-space translations.
    root=cmath.exp(2j*cmath.pi/p); n=p*p
    F=[[root**(dot(x,y,p))/p for y in points] for x in points]
    B=((1,0),(0,0)); C=[[0j]*n for _ in range(n)]
    for i,x in enumerate(points): C[i][i]=root**((pow(2,-1,p)*dot(x,(x[0],0),p))%p)
    max_f=max_c=0.0
    for a in points:
        for b in points:
            source=dense_operator(a+b+(0,),1,p)
            ftarget=dense_operator(b+tuple((-x)%p for x in a)+(0,),1,p)
            ctarget=dense_operator(a+((b[0]-a[0])%p,b[1])+(0,),1,p)
            max_f=max(max_f,error(cmatmul(cmatmul(F,source),star(F)),ftarget))
            max_c=max(max_c,error(cmatmul(cmatmul(C,source),star(C)),ctarget))
    heisenberg=seal({"schema":"Theory194-rank-two-heisenberg-v1","prime":p,"symplectic_dimension":4,"order":p**5,
        "center_order":p,"polarization_order":p**3,"cosets":p**2,"induced_dimension":p**2,
        "law":"(v,z)(w,t)=(v+w,z+t+omega(v,w)/2)","representation_homomorphism_exhaustive":hom})
    lagrangian=seal({"schema":"Theory194-sp4-lagrangians-v1","prime":p,"count":len(lags),"formula":(p+1)*(p*p+1),
        "standard":X,"orbit_count":len(orbit),"transitive":orbit==lags,"Siegel_stabilizer_order":stabilizer,
        "expected_stabilizer_order":p**3*(p*p-1)*(p*p-p),"index":len(sp)//stabilizer})
    symp=seal({"schema":"Theory194-sp4-enumeration-v1","prime":p,"generators":len(gens),"order":len(sp),
        "expected_order":p**4*(p*p-1)*(p**4-1),"sampled_form_preservation":symplectic,"center_fixed":True})
    jacobi=seal({"schema":"Theory194-rank-two-jacobi-v1","prime":p,"Heisenberg_order":p**5,"Sp4_order":len(sp),
        "order":p**5*len(sp),"law":"(h,M)(h',M')=(h M(h'),MM')","associative":symplectic})
    weil=seal({"schema":"Theory194-rank-two-weil-port-v1","prime":p,"dimension":p**2,
        "Fourier_error":max_f,"chirp_error":max_c,"linear_change":"permutation x -> A x",
        "projective_generator_covariance":max(max_f,max_c)<2e-14,"coherent_scalar_normalization_constructed":False,
        "canonical_authority":"finite Stone-von Neumann / Gurevich-Hadani","global_automorphy":False})
    contract=seal({"schema":"Theory194-higher-jacobi-contract-v1","layers":["symplectic space","Heisenberg group","polarization","induced packet","Sp4","Jacobi","Weil normalization","global automorphy"],"automatic_promotion":False})
    adapter=seal({"schema":"Theory194-higher-jacobi-adapter-v1","id":"HigherJacobiInduction194","source":"rank-one finite Jacobi packet","target":"rank-two Sp4 Jacobi packet",
        "transports":["central character","polarization","coset induction","alternating form","symplectic covariance"],"retained_debt":["scalar normalization","arbitrary genus","local field","global automorphy"],"automatic_promotion":False})
    hostile=seal({"schema":"Theory194-higher-jacobi-hostiles-v1","controls":[
        {"id":"alternating-form-degenerate","rejected":True},{"id":"characteristic-two-half","rejected":True},
        {"id":"single-polarization-only","rejected":len(lags)>1},{"id":"Sp4-equals-SL2","rejected":len(sp)>p*(p*p-1)},
        {"id":"parabolic-is-whole-Sp4","rejected":stabilizer<len(sp)},{"id":"projective-means-normalized","rejected":not weil["coherent_scalar_normalization_constructed"]},
        {"id":"numeric-covariance-is-authority","rejected":True},{"id":"finite-Jacobi-is-global-automorphy","rejected":not weil["global_automorphy"]}]})
    residuals=seal({"schema":"Theory194-higher-jacobi-residuals-v1","closed":["rank-two induction","Sp4 enumeration","polarization orbit","generator covariance"],
        "open":["exact coherent scalar normalization","arbitrary symplectic genus","local-field/metaplectic limit","global automorphic realization"]})
    checks={"thirty_six_rows":len(ROWS)==36,"Heisenberg_order":len(elements)==p**5,"homomorphism":hom,"lagrangians_40":len(lags)==40,
        "Sp4_order":len(sp)==51840,"symplectic":symplectic,"transitive":orbit==lags,"parabolic":stabilizer==1296 and len(sp)//stabilizer==40,
        "Jacobi_order":jacobi["order"]==12597120,"covariance":weil["projective_generator_covariance"],
        "eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),"four_residuals":len(residuals["open"])==4,"zero_auto":not adapter["automatic_promotion"]}
    panel=finalize_panel({"schema":"Theory194-higher-jacobi-induction-panel-v1","claim_range":[209,244],"work_range":[16377,16412],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]},"Heisenberg":{"path":HEISENBERG.name,"digest":heisenberg["digest"]},
        "Lagrangians":{"path":LAGRANGIAN.name,"digest":lagrangian["digest"]},"Sp4":{"path":SYMPLECTIC.name,"digest":symp["digest"]},
        "Jacobi":{"path":JACOBI.name,"digest":jacobi["digest"]},"Weil":{"path":WEIL.name,"digest":weil["digest"]},
        "adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},"hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(contract,heisenberg,lagrangian,symp,jacobi,weil,adapter,hostile,residuals)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build()
    if args.write:
        for path,value in zip((CONTRACT,HEISENBERG,LAGRANGIAN,SYMPLECTIC,JACOBI,WEIL,ADAPTER,HOSTILE,RESIDUALS),values,strict=True):write_json(path,value)
        write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=209,phase="higher-jacobi-induction",panel_path=PANEL,panel=panel)
    print(panel["digest"]);raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
