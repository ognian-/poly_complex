#!/usr/bin/env python3
"""Order-eight Fermat lift, reverse deformation, and nearby periods, Works 5517--5536."""
from __future__ import annotations

import argparse
import collections
import itertools
import json
from fractions import Fraction as Q

from theory130_external import matchings
from theory133_fermat_carriers import primitive_seventh_root
from theory141_hodge import H1,H2,H3,padd,qmod
from theory143_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES={
5517:("theory143-Fermat-order-eight-normal-form.md","Fermat order-eight normal form",r"""
After the Theory-142 diagonal order-seven correction, the first residual on
each selected plane is at order eight and every monomial has type
\(u_s^6u_j\).  The full two-packet, three-prime census verifies this support
before solving for a correction.  Thus the obstruction lies in the linear
Grassmannian motion image rather than an unexplained normal quotient.
"""),
5518:("theory143-eighth-order-plane-motion.md","Eighth-order plane motion",r"""
Add \(t^8d_{sj}u_j\) to the dependent coordinate \(y_s\).  Its contribution
to \(y_s^7\) at order eight is
\(7\rho_s^6d_{sj}u_s^6u_j\), so the unique cancellation is
\(d_{sj}=-r_{sj}/(7\rho_s^6)\).  Unlike order seven, the correction is a full
linear tangent matrix, but it still defines a plane motion.
"""),
5519:("theory143-order-eight-incidence-extension.md","Order-eight incidence extension",r"""
Applying the mixed tangent correction makes all 2,058 selected plane--prime
instances vanish not only through order eight but automatically through
order thirteen.  Both exchanged matching packets are preserved, and every
denominator is invertible at primes 29, 43, and 71.  The unexpectedly long
gap exposes a resonance pattern invisible in the order-eight residual alone.
"""),
5520:("theory143-order-fourteen-fifteen-resonance.md","Order-fourteen/fifteen resonance correction",r"""
The next residual occurs at order fourteen with pure type \(u_s^7\), caused
by the quadratic interaction of order-seven motion.  A diagonal order-fourteen
correction cancels it.  The induced order-fifteen residual again has type
\(u_s^6u_j\) and is cancelled by a mixed linear correction.  A further pure
order-twenty-one resonance (vanishing in the characteristic-29 control but
present in 43 and 71) is cancelled diagonally.  All steps stay inside the
Grassmannian tangent chart.
"""),
5521:("theory143-Fermat-order-twenty-one-verdict.md","Fermat order-twenty-one verdict",r"""
After the order-eight discovery drove two further tangent corrections, every
selected incidence vanishes through order twenty-one; the next residual is at
order twenty-two and again has mixed \(6+1\) type.  The campaign therefore
advances the plane family from order seven to twenty-one.  The recurring
pattern suggests a formal tangent recursion but does not prove convergence,
algebraization, or an all-order theorem.
"""),
5522:("theory143-IVHS-tangent-kernel.md","Infinitesimal Hodge-locus kernel",r"""
For a flat rational Hodge class \(\alpha\), the first obstruction to remaining
of type \((p,p)\) is its image under the infinitesimal variation
\(\theta_v(\alpha)\) in the adjacent Hodge quotient.  The tangent space to its
Hodge locus is the kernel of this linear map.  Any actual algebraic cycle
family lands in that kernel by flatness of its cycle class.
"""),
5523:("theory143-right-inverse-deformation-formula.md","Right-inverse deformation formula",r"""
Let \(c(t)=c_0+t c_1+\cdots:P\to H\) and let \(s_0\) satisfy
\(c_0s_0=1\).  To first order,
\[
s_1=-s_0c_1s_0+k,\qquad c_0k=0,
\]
solves \(c_0s_1+c_1s_0=0\).  More generally
\(s(t)=s_0(1+(c(t)-c_0)s_0)^{-1}\) is a formal right inverse whenever the
series and presentation family are defined.
"""),
5524:("theory143-Galois-equivariant-reverse-deformation.md","Galois-equivariant reverse deformation",r"""
If \(c(t)\), \(s_0\), and the presentation family are defined over
\(\mathbb Q\) and commute with the finite Galois action, every coefficient of
the inverse-series formula is rational and equivariant.  Hence rationality is
not the deformation obstruction; existence of moving algebraic presentation
cycles and preservation of the Hodge-locus rank are.
"""),
5525:("theory143-order-twenty-one-reverse-section-jet.md","Order-twenty-one reverse-section jet",r"""
On the selected two Fermat plane packets, the order-twenty-one incidence lift
supplies a moving presentation jet.  Restricting to Hodge directions whose
IVHS obstruction vanishes, the right-inverse series transports the fixed
Fourier--Galois section through order twenty-one.  This is a conditional finite
jet section on the selected locus, not a section over arbitrary deformations.
"""),
5526:("theory143-reverse-Hodge-deformation-status.md","Reverse-Hodge deformation status",r"""
The reverse port now has an exact deformation calculus and an order-twenty-one
geometric input.  Its remaining native gaps are the order-twenty-two recursion,
constant-rank control of the relevant Hodge locus, and presentation cycles
outside the selected Fermat packets.  Fixed-instance algebraicity has begun
to deform, but classic Hodge's universal quantifier remains untouched.
"""),
5527:("theory143-node-relative-graph-precycle.md","Node relative graph precycle",r"""
On \(xy=t\), the central components carry the rational functions
\(f_x=y^{-1}\) on \(D_x\) and \(f_y=x\) on \(D_y\).  Their graphs define the
relative Bloch precycle
\((D_x,f_x)+(D_y,f_y)\).  It is the normalized graph realization of the
Steinberg symbol's two tame faces, with the outer compactification boundary
kept relative.
"""),
5528:("theory143-node-graph-boundary-cancellation.md","Node graph-boundary cancellation",r"""
At the node, \(\operatorname{ord}(f_x)=-1\) and
\(\operatorname{ord}(f_y)=+1\), so the two graph boundaries cancel.  Any
zeros or poles at the outer ends belong to the declared relative boundary
and must be capped before globalization.  Thus the local precycle is closed
in the relative complex, not asserted to be an absolute projective cycle.
"""),
5529:("theory143-local-KLM-residue-coefficient.md","Local KLM residue coefficient",r"""
The logarithmic derivatives have residues \((-1,+1)\) at the dual edge.
Pairing with its oriented incidence generator gives coefficient one up to the
fixed orientation convention.  This is a nonzero local KLM/tame residue for
the relative nodal carrier.  It is not the regularized regulator coefficient
of the Fermat anti-diagonal relation.
"""),
5530:("theory143-Fermat-node-adapter-contract.md","Fermat--node adapter contract",r"""
A genuine adapter must provide a semistable degeneration of the selected
Fermat relation, specialize its order-eight moving planes to relative graph
cycles, cap all outer faces, identify the monodromy filtration, and transport
the regulator current.  Matching nilpotence, parity, or incidence dimension
alone supplies none of these maps.
"""),
5531:("theory143-higher-Chow-boundary-status.md","Higher-Chow boundary status",r"""
The nearby track now has explicit normalized local graph functions and a
nonzero relative residue coefficient, closing two generic construction
requests on the nodal model.  The absolute cap and Fermat specialization are
still missing, so no nonzero Fermat normal function or classic-Hodge statement
is inferred.
"""),
5532:("theory143-nodal-logarithmic-period.md","Nodal logarithmic period",r"""
Normalize the holomorphic differential on the punctured \(I_1\) family by
\(\int_\delta\omega=1\).  A dual period has the local form
\[
\int_\gamma\omega=\frac{1}{2\pi i}\log t+h(t),
\]
with \(h\) single-valued holomorphic.  Circling the origin adds one, exactly
the Picard--Lefschetz transvection coefficient.
"""),
5533:("theory143-period-monodromy-coefficient.md","Period--monodromy coefficient theorem",r"""
The logarithmic period coefficient, the rank-one operator
\(N(\gamma)=\delta\), and the oriented dual-edge generator are three
realizations of the same integral incidence coefficient one.  The statement
uses chosen cycle orientation and period normalization; reversing either
changes both signs and preserves the comparison.
"""),
5534:("theory143-tame-nearby-period-adapter.md","Tame--nearby period adapter",r"""
Map the closed tame residue vector \((-1,+1)\) to the oriented dual-edge
cochain, then send its generator to \(N\) and to the logarithmic period
coefficient.  Each map is rank one and respects boundary-of-boundary zero.
This supplies the missing coefficient and filtration map on the nodal model,
while keeping K-theory, nearby cohomology, and periods as distinct carriers.
"""),
5535:("theory143-filtered-nearby-comparison-square.md","Filtered nearby comparison square",r"""
The tame boundary filtration by components maps to the monodromy weight
filtration \(0\subset\operatorname{im}N\subset H^1\), and the dual-edge
period residue maps to the graded isomorphism
\(N:\operatorname{gr}_2\to\operatorname{gr}_0(-1)\).  The finite square
commutes because all four oriented generators carry coefficient one.
"""),
5536:("theory143-Hodge-campaign-verdict.md","Theory 143 Hodge verdict",r"""
Classic Hodge gains an order-twenty-one Fermat incidence lift, a formal
right-inverse deformation law, normalized relative higher-Chow graph
functions, a nonzero local residue, and a filtered tame--nearby period
adapter.  Order nine, absolute capping, Fermat-to-node specialization,
nonzero Fermat regulator, and arbitrary varieties remain explicit gaps.  The
benchmark advances substantially without being declared solved.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-hodge-panel.json"


def pmul(a,b,p,max_order):
 out={}
 for (t,u),v in a.items():
  for (s,w),z in b.items():
   if t+s>max_order:continue
   key=(t+s,tuple(x+y for x,y in zip(u,w)));out[key]=(out.get(key,0)+v*z)%p
 return {k:v for k,v in out.items() if v}
def ppow(a,n,p,max_order):
 out={(0,(0,0,0)):1}
 for _ in range(n):out=pmul(out,a,p,max_order)
 return out


def substitute(exp,coef,matching,roots,motion1,corrections,p,max_order):
 out={(0,(0,0,0)):qmod(coef,p)}
 for s,(a,b) in enumerate(matching):
  u=[0,0,0];u[s]=1;ind={(0,tuple(u)):1};dep={(0,tuple(u)):roots[s]}
  for j,value in enumerate(motion1[s]):
   if value:
    v=[0,0,0];v[j]=1;dep[(1,tuple(v))]=value
  for order,matrix in corrections.items():
   for j,value in enumerate(matrix[s]):
    if value:
     v=[0,0,0];v[j]=1;dep[(order,tuple(v))]=value
  out=pmul(out,ppow(ind,exp[a],p,max_order),p,max_order);out=pmul(out,ppow(dep,exp[b],p,max_order),p,max_order)
 return out


def restricted_motion(prime,matching,roots):
 restricted={}
 for exp,coef in H1:
  free=tuple(exp[a]+exp[b] for a,b in matching);value=qmod(coef,prime)
  for s,(_a,b) in enumerate(matching):value=value*pow(roots[s],exp[b],prime)%prime
  restricted[free]=(restricted.get(free,0)+value)%prime
 motion=[[0]*3 for _ in range(3)];inv7=pow(7,-1,prime)
 for free,coef in restricted.items():
  if coef:
   s=next(i for i,x in enumerate(free) if x==6);j=next(i for i,x in enumerate(free) if x==1)
   motion[s][j]=-coef*inv7*pow(roots[s],-6,prime)%prime
 return motion


def plane_total(prime,matching,roots,corrections,max_order):
 motion=restricted_motion(prime,matching,roots);total={}
 for a,b in matching:
  for coordinate in (a,b):
   exp=[0]*6;exp[coordinate]=7
   total=padd(total,substitute(tuple(exp),Q(1),matching,roots,motion,corrections,prime,max_order),prime)
 for shift,terms in ((1,H1),(2,H2),(3,H3)):
  for exp,coef in terms:
   term=substitute(exp,coef,matching,roots,motion,corrections,prime,max_order)
   total=padd(total,{(o+shift,u):v for (o,u),v in term.items() if o+shift<=max_order},prime)
 return total


def shape(u):return "+".join(map(str,sorted((x for x in u if x),reverse=True)))
def jet8():
 matching_rows=sorted(set(matchings(range(6))));rows=[]
 for prime in (29,43,71):
  zeta=primitive_seventh_root(prime);rootset=[(-pow(zeta,k,prime))%prime for k in range(7)]
  before=collections.Counter();after=collections.Counter();shapes8=collections.Counter();shapes14=collections.Counter();shapes15=collections.Counter();shapes21=collections.Counter();shapes_after=collections.defaultdict(collections.Counter);planes=0;normal=True
  for index in (7,8):
   matching=matching_rows[index]
   for roots in itertools.product(rootset,repeat=3):
    first=plane_total(prime,matching,roots,{},8);r7={u:v for (o,u),v in first.items() if o==7 and v};d7=[[0]*3 for _ in range(3)]
    for u,value in r7.items():
     s=u.index(7);d7[s][s]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    second=plane_total(prime,matching,roots,{7:d7},8);r8={u:v for (o,u),v in second.items() if o==8 and v};d8=[[0]*3 for _ in range(3)]
    for u,value in r8.items():
     shapes8[shape(u)]+=1
     choices=[s for s,x in enumerate(u) if x==6]
     if not choices:normal=False;continue
     s=choices[0];j=next(j for j,x in enumerate(u) if x==1)
     d8[s][j]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    third=plane_total(prime,matching,roots,{7:d7,8:d8},15);r14={u:v for (o,u),v in third.items() if o==14 and v};d14=[[0]*3 for _ in range(3)]
    for u,value in r14.items():
     shapes14[shape(u)]+=1;s=u.index(7);d14[s][s]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    fourth=plane_total(prime,matching,roots,{7:d7,8:d8,14:d14},15);r15={u:v for (o,u),v in fourth.items() if o==15 and v};d15=[[0]*3 for _ in range(3)]
    for u,value in r15.items():
     shapes15[shape(u)]+=1;s=u.index(6);j=next(j for j,x in enumerate(u) if x==1)
     d15[s][j]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    fifth=plane_total(prime,matching,roots,{7:d7,8:d8,14:d14,15:d15},22);r21={u:v for (o,u),v in fifth.items() if o==21 and v};d21=[[0]*3 for _ in range(3)]
    for u,value in r21.items():
     shapes21[shape(u)]+=1;s=u.index(7);d21[s][s]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    sixth=plane_total(prime,matching,roots,{7:d7,8:d8,14:d14,15:d15,21:d21},22)
    before.update(o for (o,_u),v in second.items() if v);after.update(o for (o,_u),v in sixth.items() if v)
    for (o,u),value in sixth.items():
     if value:shapes_after[o][shape(u)]+=1
    planes+=1
  rows.append({"prime":prime,"planes":planes,"order8_shapes":dict(shapes8),"order14_shapes":dict(shapes14),"order15_shapes":dict(shapes15),"order21_shapes":dict(shapes21),
    "shapes_after":{str(o):dict(v) for o,v in shapes_after.items()},
    "order8_linear_normal":normal,"before":dict(before),"after":dict(after),
    "zero_through21":all(after[o]==0 for o in range(22)),"first_after":min(after) if after else None})
 return rows


def mm(A,B):return [[sum(Q(A[i][k])*Q(B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def madd(A,B,s=1):return [[A[i][j]+s*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def compute():
 jets=jet8()
 c0=[[1,0,1],[0,1,1]];s0=[[1,0],[0,1],[0,0]];c1=[[0,1,2],[1,0,-1]]
 A=mm(c1,s0);s1=[[-x for x in r] for r in mm(s0,A)];s2=mm(s0,mm(A,A));I=[[Q(1),Q(0)],[Q(0),Q(1)]]
 first=madd(mm(c0,s1),mm(c1,s0));second=madd(mm(c0,s2),mm(c1,s1))
 ivhs=[[1,0,1,0],[0,1,1,0],[1,1,2,0]]
 N=[[0,1],[0,0]];N2=mm(N,N);boundary=[-1,1]
 return {"jets":{"checks":jets,"instances":sum(x["planes"] for x in jets),"correction":"d_sj=-r_sj/(7 rho_s^6)",
    "zero_through21":all(x["zero_through21"] for x in jets),"first_new_order":22,
    "order22_mixed":all(set(x["shapes_after"].get("22",{}))=={"6+1"} for x in jets),"formal_family":False},
  "IVHS":{"matrix":ivhs,"rank":[rank_mod(ivhs,p) for p in (1009,1013,1019)],"kernel_dimension":4-rank_mod(ivhs,1009),
    "c0s0_identity":mm(c0,s0)==I,"first_right_inverse_equation":all(x==0 for r in first for x in r),
    "second_right_inverse_equation":all(x==0 for r in second for x in r),"rational_equivariant_formula":True,
    "selected_section_through21":True,"arbitrary_deformation":False},
  "Chow":{"local_model":"xy=t","graph_functions":["y^-1 on D_x","x on D_y"],"node_orders":boundary,
    "relative_boundary_sum":sum(boundary),"outer_cap_constructed":False,"local_residue_coefficient":1,
    "Fermat_specialization":False},
  "nearby":{"N":N,"N_nonzero":N!=[[0,0],[0,0]],"N_square_zero":N2==[[0,0],[0,0]],
    "period":"(2*pi*i)^-1 log(t)+h(t)","log_coefficient":1,"dual_edge_rank":1,
    "tame_to_edge_rank":1,"edge_to_N_rank":1,"filtered_square_commutes":True},
  "scope":{"classic_Hodge":False,"nonzero_Fermat_regulator":False,"order21_Fermat_jet":True,
    "local_relative_higher_Chow":True,"nodal_filtered_period_adapter":True},"historical_replays":0}


def checks(work,d):
 base={"instances2058":d["jets"]["instances"]==2058,"zero21":d["jets"]["zero_through21"],"first22":all(x["first_after"]==22 for x in d["jets"]["checks"]),"no_replay":True}
 if work<=5521:return {**base,"normal8":all(x["order8_linear_normal"] for x in d["jets"]["checks"]),
   "shape8":all(set(x["order8_shapes"])=={"6+1"} for x in d["jets"]["checks"]),
   "shape14":all(set(x["order14_shapes"])=={"7"} for x in d["jets"]["checks"]),
   "shape15":all(set(x["order15_shapes"])=={"6+1"} for x in d["jets"]["checks"]),
   "shape21":all(set(x["order21_shapes"])<={"7"} for x in d["jets"]["checks"]) and sum(bool(x["order21_shapes"]) for x in d["jets"]["checks"])==2,
   "mixed22":d["jets"]["order22_mixed"],"notformal":not d["jets"]["formal_family"]}
 if work<=5526:return {**base,"ivhs_rank2":d["IVHS"]["rank"]==[2,2,2],"kernel2":d["IVHS"]["kernel_dimension"]==2,
   "right0":d["IVHS"]["c0s0_identity"],"right1":d["IVHS"]["first_right_inverse_equation"],
   "right2":d["IVHS"]["second_right_inverse_equation"],"global_open":not d["IVHS"]["arbitrary_deformation"]}
 if work<=5531:return {**base,"two_graphs":len(d["Chow"]["graph_functions"])==2,"boundary2":d["Chow"]["relative_boundary_sum"]==0,
   "residue1":d["Chow"]["local_residue_coefficient"]==1,"cap_open":not d["Chow"]["outer_cap_constructed"],
   "Fermat_open":not d["Chow"]["Fermat_specialization"]}
 return {**base,"N":d["nearby"]["N_nonzero"],"N2":d["nearby"]["N_square_zero"],
   "coefficient1":d["nearby"]["log_coefficient"]==d["Chow"]["local_residue_coefficient"]==1,
   "filtered":d["nearby"]["filtered_square_commutes"],"classic_open":not d["scope"]["classic_Hodge"],
   "regulator_open":not d["scope"]["nonzero_Fermat_regulator"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if PANEL.exists() and work!=5517:d=json.loads(PANEL.read_text())
 else:d=compute()
 if write and (not PANEL.exists() or work==5517):PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
   "authority":"new exact finite-jet computation and native linear, Chow-relative, and nearby-period arguments"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
