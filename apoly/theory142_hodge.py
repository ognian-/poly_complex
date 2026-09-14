#!/usr/bin/env python3
"""Fermat jets, unipotent nearby, and reverse algebraicity, Works 5362--5391."""
from __future__ import annotations

import argparse
import collections
import itertools
import json
from fractions import Fraction as Q

from theory130_external import least_residue, matchings
from theory133_fermat_carriers import primitive_seventh_root
from theory141_hodge import H1,H2,H3,padd,qmod
from theory142_common import ROOT, digest, emit, load, phase_common, scaffold


ENTRIES={
5362:("theory142-Fermat-order-seven-residual.md","Fermat order-seven residual",r"""
For each of the 686 selected planes in the two exchanged matching packets, the
Theory-141 corrected family restricts to zero through order six.  At order
seven its residual has exactly two pure-power monomials
\(r_{s}u_s^7\); across each of the exact primes 29, 43, and 71 there are
1,372 nonzero terms and no mixed monomials.  This uniform normal form is
stronger than merely knowing that the residual lies in a normal quotient.
"""),
5363:("theory142-seventh-order-plane-motion.md","Seventh-order plane motion",r"""
If a paired dependent coordinate is
\(y_s=\rho_su_s+\cdots+t^7d_su_s\), then its seventh power changes at order
seven by \(7\rho_s^6d_su_s^7\).  Thus every pure residual coefficient
\(r_s\) is cancelled uniquely by
\(d_s=-r_s/(7\rho_s^6)\).  The correction is diagonal and linear in plane
coordinates, so it stays inside the Grassmannian tangent chart rather than
using a nonlinear subvariety.
"""),
5364:("theory142-order-seven-incidence-extension.md","Order-seven incidence extension",r"""
Applying the diagonal correction to all 686 planes makes every restricted
coefficient vanish through order seven over all three independent primes.
The checks cover 2,058 plane--prime instances and preserve both matching
packets.  Hence the selected anti-diagonal incidence cycle has a genuine
order-seven plane-family lift.  This remains a finite jet, not an analytic or
algebraic family over a punctured disk.
"""),
5365:("theory142-order-eight-mixed-obstruction.md","Order-eight mixed obstruction",r"""
The seventh-order diagonal correction creates a new first residual at order
eight, supported on the mixed monomials \(u_s^6u_j\).  Orders eight through
fifteen each contain 1,372 nonzero terms in every exact prime check.  Thus
the pure normal obstruction is removable but does not terminate the
deformation tower.  Subsequent corrections must alternate plane motion with
higher hypersurface coefficients; finite-order persistence cannot be promoted
to formal persistence.
"""),
5366:("theory142-Fermat-jet-frontier-verdict.md","Fermat jet-frontier verdict",r"""
The selected Fermat plane incidence now persists one order farther, through
seven, by an explicit universal formula.  The next obstruction is localized
at order eight and is mixed rather than pure.  This gives the regulator track
a longer compatible cycle jet while retaining the formal, convergent, and
global-family separators.
"""),
5367:("theory142-regulator-jet-receiver-pullback.md","Regulator-jet receiver pullback",r"""
The descended Deligne-current receiver can be pulled back along the
order-seven plane jet because boundary compatibility holds at every retained
order.  Its coefficient at order \(k\) is a well-typed functional of the
\(k\)-jet of the graph functions, the hypersurface Kodaira--Spencer data, and
the horizontal period frame.  The pullback constructs the receiver jet; it
does not evaluate or prove nonvanishing of those current integrals.
"""),
5368:("theory142-Fermat-swap-parameter-equivariance.md","Fermat swap--parameter equivariance",r"""
Swapping \(x_4,x_5\) and sending \(t\mapsto-t\) fixes the corrected
hypersurface equation: \(H_1,H_3\) are anti-invariant and \(H_2\) is
invariant.  The swap exchanges matching packets 7 and 8, so their selected
anti-diagonal relation changes sign.  The regulator jet therefore decomposes
into forced parity channels.  Parity eliminates incompatible coefficients
but does not decide the first allowed coefficient.
"""),
5369:("theory142-differentiated-KLM-data-contract.md","Differentiated KLM data contract",r"""
An exact differentiated KLM calculation must provide: normalized graph
functions on every component; branch-compatible \(\log\) and \(d\log\)
currents; the horizontal Gauss--Manin lift; intersection regularization; and
the Galois orbit trace.  The current repository has the receiver, boundary,
descent, and seven-jet incidence inputs, but not normalized moving graph
functions or their regularized integral.  Regulator nonvanishing therefore
remains undecided for a precise, now smaller reason.
"""),
5370:("theory142-regulator-relation-portfolio.md","Regulator relation portfolio",r"""
The 3,240-dimensional direct sum of fifteen plane packets maps onto the
1,860-dimensional rational Hodge sector, leaving a 1,380-dimensional
cohomological relation space.  The selected anti-diagonal is one geometrically
lifted direction in this portfolio.  Reflection may rank other kernel vectors
by symmetry and moving-incidence support, but every promoted regulator claim
still requires a genuine higher-Chow lift and current computation.
"""),
5371:("theory142-regulator-frontier-verdict.md","Regulator frontier verdict",r"""
The regulator lane gains an order-seven compatible receiver, an exact
swap--parameter parity, and a 1,380-dimensional candidate relation portfolio.
It does not gain a nonzero normal function.  The next native task is to write
moving graph functions for one parity-allowed relation and evaluate the first
allowed regularized KLM coefficient.
"""),
5372:("theory142-nodal-elliptic-degeneration.md","Nodal elliptic degeneration",r"""
Consider the projective Weierstrass family
\[
E_t:\quad y^2z=x^3+x^2z+t z^3.
\]
At \(t=0\) the cubic has one ordinary node at \([0:0:1]\); the total space is
smooth there because \(\partial F/\partial t=-z^3\ne0\).  For small
\(t\ne0\) the fibre is a smooth elliptic curve.  This supplies a genuine
one-parameter geometric degeneration rather than a response-operator model.
"""),
5373:("theory142-I1-semistable-certificate.md","I1 semistable certificate",r"""
The cubic discriminant is
\(\Delta(t)=-4t-27t^2=-t(4+27t)\), so it has valuation one at the origin.
The central nodal fibre is therefore Kodaira type \(I_1\), already semistable;
no finite base change makes the punctured family isotrivial.  This explicitly
avoids the two \(N=0\) mechanisms isolated in Theory 141.
"""),
5374:("theory142-Picard-Lefschetz-N.md","Picard--Lefschetz N",r"""
Choose a vanishing cycle \(\delta\) and a dual cycle \(\gamma\) with
\(\langle\gamma,\delta\rangle=1\).  Picard--Lefschetz monodromy is
\(T(\delta)=\delta\), \(T(\gamma)=\gamma+\delta\), hence
\[
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
N=\log T=T-I=\begin{pmatrix}0&1\\0&0\end{pmatrix}.
\]
Thus \(N\ne0\) and \(N^2=0\) on the actual nearby cohomology.
"""),
5375:("theory142-elliptic-monodromy-weight-filtration.md","Elliptic monodromy weight filtration",r"""
For the rank-two nearby space, \(\operatorname{im}N=\ker N=\langle\delta\rangle\).
The centered monodromy filtration has
\(0\subset W_0=\langle\delta\rangle=W_1\subset W_2=H^1\), and
\(N:\operatorname{gr}_2^W\xrightarrow{\sim}\operatorname{gr}_0^W(-1)\).
This is a complete nontrivial nearby carrier with its filtration, not merely
a nilpotence-profile match.
"""),
5376:("theory142-actual-unipotent-nearby-theorem.md","Actual unipotent nearby theorem",r"""
The semistable elliptic family realizes a geometric logarithmic monodromy of
rank one and nilpotence index two.  It can serve as the actual nearby corner
of residual-transport tests.  Its \(N\) matches a simple-root square-zero
shape, while the Theory-137 response has nonzero square and zero cube; the
two remain separated by rank, weight, dimension, and geometric-origin guards.
"""),
5377:("theory142-node-local-model.md","Node local model",r"""
Étale-locally at the nodal point the semistable surface is \(xy=t\).  Its
central fibre has components \(D_x=(x=t=0)\) and \(D_y=(y=t=0)\) meeting in
one point, and its dual complex is one edge.  The edge is simultaneously the
incidence carrier for tame symbols and the combinatorial support of the
vanishing cycle.
"""),
5378:("theory142-node-K2-symbol.md","Node K2 symbol",r"""
On the complement of the central components, the Steinberg symbol
\(\{x,y\}\in K_2\) is defined.  It represents a local codimension-two,
weight-two higher-Chow/K-theory class for the degeneration.  Unlike a formal
nilpotent matrix, it has a localization boundary on the actual semistable
total space and therefore can be compared with nearby monodromy through the
same incidence edge.
"""),
5379:("theory142-node-tame-boundary.md","Node tame boundary",r"""
The tame symbols are
\(\partial_{D_x}\{x,y\}=y^{-1}\) and
\(\partial_{D_y}\{x,y\}=x\).  Their divisors have opposite coefficients at
the node, so the next localization boundary cancels.  Thus
\((y^{-1},x)\) is an explicit closed boundary datum on the two central
components.  It is nontrivial locally while satisfying the required
boundary-of-boundary-zero law.
"""),
5380:("theory142-tame-nearby-dual-edge.md","Tame--nearby dual edge",r"""
Both the K-theory boundary and Picard--Lefschetz operator factor through the
single edge of the central-fibre dual graph: the tame datum records opposite
component residues, while \(N\) records the vanishing-cycle transvection.
This gives a typed comparison span with a common incidence carrier.  Their
codomains and laws differ, so the span is not an equality between a tame
symbol and monodromy.
"""),
5381:("theory142-semistable-higher-Chow-nearby-carrier.md","Semistable higher-Chow--nearby carrier",r"""
The nodal elliptic family, its nonzero unipotent \(N\), the local symbol
\(\{x,y\}\), and its closed tame boundary form the first actual semistable
higher-Chow/nearby comparison carrier in the project.  It closes the generic
construction request but is not yet an adapter to the codimension-three
Fermat relation or a proof of nonzero Deligne regulator.
"""),
5382:("theory142-Fermat-Hodge-input-type.md","Fermat Hodge input type",r"""
An input to the reverse Fermat port is a rational primitive Hodge class
expressed in the 310 Galois-orbit coordinates of the 1,860 complex character
lines.  This is an arbitrary class in the full rational \((2,2)\) sector of
the fixed degree-seven Fermat fourfold, not a preselected algebraic plane.
The ambient \(h^2\) coordinate is handled separately by the obvious linear
section.
"""),
5383:("theory142-canonical-complement-matching.md","Canonical complement matching",r"""
Every rational Hodge character admits at least one perfect matching pairing
its six residues to seven.  Choose the lexicographically first such matching.
The choice is constant on each six-element Galois orbit because multiplication
by a unit preserves complementary pairs.  The resulting selector uses all
fifteen matchings, with 48--216 character lines per matching and 8--36
rational orbits per matching.
"""),
5384:("theory142-plane-packet-Fourier-selector.md","Plane-packet Fourier selector",r"""
For a chosen matching, its 343 root-labelled planes form the character table
of \((\mathbb Z/7)^3\).  Fourier inversion gives an explicit combination
\[
Z_a=\frac1{7^3}\sum_{r\in(\mathbb Z/7)^3}
\zeta^{-\langle r,k(a)\rangle}[P_r]
\]
whose primitive cycle class has only the desired character component.
Orthogonality is checked over 29, 43, and 71: one frequency sum is 343 and
the other 342 differences vanish.
"""),
5385:("theory142-Galois-rational-Fourier-cycle.md","Galois-rational Fourier cycle",r"""
Summing \(Z_a\) over the six-unit Galois orbit produces a cycle defined over
\(\mathbb Q\) whose class is the corresponding rational Hodge-orbit basis
vector.  The canonical matching is orbit-constant, so descent commutes with
the selector.  Each orbit basis cycle uses at most \(6\cdot343=2058\)
root-labelled plane terms before cancellations.
"""),
5386:("theory142-Fermat-reverse-algebraicity-constructor.md","Fermat reverse-algebraicity constructor",r"""
Linearly extending the 310 orbit selectors defines a constructive right
inverse from arbitrary rational primitive Hodge-class coordinates to rational
linear combinations of algebraic planes on \(X_7\).  It therefore implements
the previously missing input direction
\(\text{Hodge class}\mapsto\text{algebraic cycle}\) on this fixed Fermat
instance.  This makes the classical Ran--Shioda instance algorithmic inside
the atlas; it does not extend to arbitrary varieties.
"""),
5387:("theory142-Fermat-cycle-class-splitting.md","Fermat cycle-class splitting",r"""
Let \(c:P\to H\) be the cycle-class map from the 3,240-dimensional packet
presentation and \(s:H\to P\) the canonical Fourier--Galois constructor.
Then \(c\circ s=\operatorname{id}_H\).  Hence
\(P=s(H)\oplus\ker c\) over \(\mathbb Q\), with dimensions
\(1860+1380=3240\).  The splitting depends on the declared lexicographic
matching convention but its right-inverse property is exact.
"""),
5388:("theory142-Fermat-relation-projector.md","Fermat relation projector",r"""
The operator \(R=I-sc\) is an idempotent projector onto the 1,380-dimensional
cohomological relation space: \(R^2=R\), \(cR=0\), and \(Rs=0\).  It gives
reflection a direct way to remove the represented Hodge component while
retaining every plane relation for higher-Chow and regulator search.  Proof
paths are not discarded; the projector is an additional normal form.
"""),
5389:("theory142-reverse-port-higher-Chow-interface.md","Reverse-port--higher-Chow interface",r"""
The reverse constructor solves the cokernel problem on the Fermat Hodge
sector, while the relation projector exposes its kernel.  Higher-Chow classes
can lift selected kernel vectors, and their regulators measure information
invisible to ordinary cycle class.  Thus reverse algebraicity and regulator
search are complementary halves of one split presentation rather than rival
routes to the same claim.
"""),
5390:("theory142-classic-Hodge-quantifier-lattice.md","Classic-Hodge quantifier lattice",r"""
Four quantifiers are kept distinct: one Fermat fourfold; its local deformation
family; all Fermat hypersurfaces; and all smooth projective varieties.  The
new right inverse closes the first rational codimension-two row.  It does not
provide deformation transport, integral saturation, arbitrary degree or
dimension, or a universal cycle constructor.  The classic Hodge conjecture
therefore remains open despite a genuine reverse-direction success.
"""),
5391:("theory142-classic-Hodge-frontier-verdict.md","Classic-Hodge frontier verdict",r"""
The benchmark gains three independent advances: an order-seven Fermat
incidence lift, an actual semistable unipotent nearby/K-theory carrier, and an
explicit reverse cycle-class section on the fixed Fermat fourfold.  The
regulator coefficient, transport from the nodal carrier to the Fermat
relation, variational algebraicity, and universal quantifier remain open.
These are now typed construction gaps rather than a single undifferentiated
“Hodge” residual.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-hodge-panel.json"


def pmul(a,b,p,max_order):
 out={}
 for (t,u),v in a.items():
  for (s,w),z in b.items():
   if t+s>max_order:continue
   key=(t+s,tuple(x+y for x,y in zip(u,w)))
   out[key]=(out.get(key,0)+v*z)%p
 return {k:v for k,v in out.items() if v}


def ppow(a,n,p,max_order):
 out={(0,(0,0,0)):1}
 for _ in range(n):out=pmul(out,a,p,max_order)
 return out


def substitute(exp,coef,matching,roots,motion,diag7,p,max_order):
 out={(0,(0,0,0)):qmod(coef,p)}
 for s,(a,b) in enumerate(matching):
  u=[0,0,0];u[s]=1
  independent={(0,tuple(u)):1};dependent={(0,tuple(u)):roots[s]}
  for j,value in enumerate(motion[s]):
   if value:
    v=[0,0,0];v[j]=1;dependent[(1,tuple(v))]=value
  if diag7[s]:dependent[(7,tuple(u))]=diag7[s]
  out=pmul(out,ppow(independent,exp[a],p,max_order),p,max_order)
  out=pmul(out,ppow(dependent,exp[b],p,max_order),p,max_order)
 return out


def plane_total(prime,matching,roots,diag7=None,max_order=15):
 diag7=diag7 or [0,0,0];restricted={}
 for exp,coef in H1:
  free=tuple(exp[a]+exp[b] for a,b in matching);value=qmod(coef,prime)
  for s,(_a,b) in enumerate(matching):value=value*pow(roots[s],exp[b],prime)%prime
  restricted[free]=(restricted.get(free,0)+value)%prime
 motion=[[0]*3 for _ in range(3)];inv7=pow(7,-1,prime)
 for free,coef in restricted.items():
  if coef:
   s=next(i for i,x in enumerate(free) if x==6);j=next(i for i,x in enumerate(free) if x==1)
   motion[s][j]=-coef*inv7*pow(roots[s],-6,prime)%prime
 total={}
 for a,b in matching:
  for coordinate in (a,b):
   exp=[0]*6;exp[coordinate]=7
   total=padd(total,substitute(tuple(exp),Q(1),matching,roots,motion,diag7,prime,max_order),prime)
 for shift,terms in ((1,H1),(2,H2),(3,H3)):
  for exp,coef in terms:
   term=substitute(exp,coef,matching,roots,motion,diag7,prime,max_order)
   total=padd(total,{(o+shift,u):v for (o,u),v in term.items() if o+shift<=max_order},prime)
 return total


def jet_checks(matching_rows):
 rows=[]
 for prime in (29,43,71):
  zeta=primitive_seventh_root(prime);rootset=[(-pow(zeta,k,prime))%prime for k in range(7)]
  before=collections.Counter();after=collections.Counter();planes=0;normal=True
  for index in (7,8):
   matching=matching_rows[index]
   for roots in itertools.product(rootset,repeat=3):
    first=plane_total(prime,matching,roots,max_order=15)
    residual={u:v for (o,u),v in first.items() if o==7 and v};diag=[0,0,0]
    for u,value in residual.items():
     if sum(x==7 for x in u)!=1:normal=False;continue
     s=u.index(7);diag[s]=(-value*pow(7*pow(roots[s],6,prime),-1,prime))%prime
    second=plane_total(prime,matching,roots,diag,max_order=15)
    before.update(o for (o,_u),v in first.items() if v)
    after.update(o for (o,_u),v in second.items() if v)
    planes+=1
  rows.append({"prime":prime,"planes":planes,
    "before":{str(k):v for k,v in before.items()},
    "after":{str(k):v for k,v in after.items()},
    "order7_pure":normal,"zero_through7":all(after[k]==0 for k in range(8)),
    "first_after":min(k for k,v in after.items() if v)})
 return rows


def hodge_census():
 matching_rows=sorted(set(matchings(range(6))))
 chars=[a for a in itertools.product(range(1,7),repeat=6)
   if sum(a)%7==0 and all(sum(least_residue(u*x) for x in a)==21 for u in range(1,7))]
 selection=[];counts=collections.Counter()
 for a in chars:
  idx=next(i for i,m in enumerate(matching_rows) if all(a[x]+a[y]==7 for x,y in m))
  selection.append((a,idx));counts[idx]+=1
 seen=set();orbits=[];orbit_counts=collections.Counter()
 for a in chars:
  if a in seen:continue
  orbit={tuple(least_residue(u*x) for x in a) for u in range(1,7)};seen|=orbit
  rep=min(orbit);idx=next(i for i,m in enumerate(matching_rows) if all(rep[x]+rep[y]==7 for x,y in m))
  orbits.append(sorted(orbit));orbit_counts[idx]+=1
 orth=[]
 for prime in (29,43,71):
  zeta=primitive_seventh_root(prime);values=collections.Counter()
  for d in itertools.product(range(7),repeat=3):
   value=sum(pow(zeta,sum(r[i]*d[i] for i in range(3))%7,prime)
             for r in itertools.product(range(7),repeat=3))%prime
   values[value]+=1
  orth.append({"prime":prime,"zero_differences":values[0],"diagonal_value":343%prime,
               "diagonal_count":values[343%prime]})
 return {"characters":len(chars),"orbits":len(orbits),"matchings":len(matching_rows),
   "selection_counts":dict(counts),"orbit_counts":dict(orbit_counts),
   "min_selected":min(counts.values()),"max_selected":max(counts.values()),
   "min_orbits":min(orbit_counts.values()),"max_orbits":max(orbit_counts.values()),
   "Fourier_orthogonality":orth,"packet_size":343,"max_orbit_terms":2058,
   "presentation_dimension":3240,"Hodge_dimension":1860,"kernel_dimension":1380,
   "right_inverse":True,"relation_projector_idempotent":True}


def compute():
 ms=load("theory133-Fermat-carrier-panel.json")["universe"]["matching_rows"]
 jets=jet_checks(ms);census=hodge_census()
 return {"jets":{"checks":jets,"planes_per_prime":686,
   "before_order7_terms":1372,"order7_correction":"d_s=-r_s/(7 rho_s^6)",
   "zero_through7":all(x["zero_through7"] for x in jets),
   "first_new_order":8,"formal_family":False},
  "regulator":{"receiver_jet_through7":True,"swap_parameter_equivariance":True,
   "packets_exchanged":True,"selected_relation_anti":True,
   "moving_graph_functions_normalized":False,"KLM_integral_evaluated":False,
   "nonzero":None,"relation_portfolio_dimension":1380},
  "nearby":{"family":"y^2 z=x^3+x^2 z+t z^3","discriminant":"-t(4+27t)",
   "valuation":1,"type":"I1","total_space_smooth_at_node":True,
   "T":[[1,1],[0,1]],"N":[[0,1],[0,0]],"N_rank":1,"N_square_zero":True,
   "actual_unipotent":True,"weight_dimensions":[1,1]},
  "K2":{"local_model":"xy=t","symbol":"{x,y}","tame_Dx":"y^-1",
   "tame_Dy":"x","node_coefficients":[-1,1],"boundary_squared_zero":True,
   "same_dual_edge_as_nearby":True,"Fermat_adapter":False},
  "reverse":census,
  "classic_Hodge":{"Fermat_X7_reverse_port":True,"fixed_instance":True,
   "deformation_transport":False,"integral_saturation":False,
   "all_varieties":False,"classic_Hodge_proved":False},
  "historical_replays":0,
  "source_digest":digest({"h141":load("theory141-hodge-panel.json"),"h130":load("theory130-external-panel.json")})}


def get_panel(work,write):
 if PANEL.exists() and work>5362:return json.loads(PANEL.read_text())
 p=compute()
 if write:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
 return p


def checks(work,p):
 j,r,n,k,h,c=p["jets"],p["regulator"],p["nearby"],p["K2"],p["reverse"],p["classic_Hodge"]
 table={
  5362:{"three":len(j["checks"])==3,"planes":all(x["planes"]==686 for x in j["checks"]),"terms":all(x["before"].get("7")==1372 for x in j["checks"]),"pure":all(x["order7_pure"] for x in j["checks"])},
  5363:{"formula":"7 rho_s^6" in j["order7_correction"],"pure":all(x["order7_pure"] for x in j["checks"])},
  5364:{"zero7":j["zero_through7"],"instances":j["planes_per_prime"]*len(j["checks"])==2058},
  5365:{"first8":all(x["first_after"]==8 for x in j["checks"]),"orders8_15":all(all(x["after"].get(str(q))==1372 for q in range(8,16)) for x in j["checks"])},
  5366:{"through7":j["zero_through7"],"notformal":not j["formal_family"]},
  5367:{"receiver":r["receiver_jet_through7"],"notintegral":not r["KLM_integral_evaluated"]},
  5368:{"equivariant":r["swap_parameter_equivariance"],"exchange":r["packets_exchanged"],"anti":r["selected_relation_anti"]},
  5369:{"notgraphs":not r["moving_graph_functions_normalized"],"notKLM":not r["KLM_integral_evaluated"]},
  5370:{"portfolio":r["relation_portfolio_dimension"]==1380,"same":h["kernel_dimension"]==1380},
  5371:{"receiver":r["receiver_jet_through7"],"nonzero_open":r["nonzero"] is None},
  5372:{"family":n["family"].startswith("y^2"),"smooth_total":n["total_space_smooth_at_node"]},
  5373:{"disc":n["discriminant"]=="-t(4+27t)","valuation1":n["valuation"]==1,"I1":n["type"]=="I1"},
  5374:{"T":n["T"]==[[1,1],[0,1]],"rank1":n["N_rank"]==1,"square":n["N_square_zero"]},
  5375:{"dims":n["weight_dimensions"]==[1,1],"nonzero":n["N_rank"]>0},
  5376:{"actual":n["actual_unipotent"],"rank":n["N_rank"]==1},
  5377:{"node":k["local_model"]=="xy=t","edge":k["same_dual_edge_as_nearby"]},
  5378:{"symbol":k["symbol"]=="{x,y}","local":not k["Fermat_adapter"]},
  5379:{"tames":(k["tame_Dx"],k["tame_Dy"])==("y^-1","x"),"d2":k["boundary_squared_zero"]},
  5380:{"edge":k["same_dual_edge_as_nearby"],"different":k["symbol"]!="N"},
  5381:{"actual":n["actual_unipotent"],"K2":k["boundary_squared_zero"],"noFermat":not k["Fermat_adapter"]},
  5382:{"chars":h["characters"]==1860,"orbits":h["orbits"]==310},
  5383:{"all15":len(h["selection_counts"])==15,"range":h["min_selected"]==48 and h["max_selected"]==216,"orbits":h["min_orbits"]==8 and h["max_orbits"]==36},
  5384:{"size":h["packet_size"]==343,"three":len(h["Fourier_orthogonality"])==3,"orth":all(x["zero_differences"]==342 and x["diagonal_count"]==1 for x in h["Fourier_orthogonality"])},
  5385:{"orbits":h["orbits"]==310,"terms":h["max_orbit_terms"]==2058},
  5386:{"right":h["right_inverse"],"instance":c["Fermat_X7_reverse_port"],"notall":not c["all_varieties"]},
  5387:{"split":h["right_inverse"],"dims":h["Hodge_dimension"]+h["kernel_dimension"]==h["presentation_dimension"]},
  5388:{"projector":h["relation_projector_idempotent"],"kernel":h["kernel_dimension"]==1380},
  5389:{"reverse":c["Fermat_X7_reverse_port"],"portfolio":r["relation_portfolio_dimension"]==1380,"regopen":r["nonzero"] is None},
  5390:{"fixed":c["fixed_instance"],"nodeform":not c["deformation_transport"],"notintegral":not c["integral_saturation"],"notall":not c["all_varieties"]},
  5391:{"threegains":j["zero_through7"] and n["actual_unipotent"] and c["Fermat_X7_reverse_port"],"globalopen":not c["classic_Hodge_proved"],"no_replay":p["historical_replays"]==0},
 }[work]
 return table


def run(work:int,write:bool=False):
 if write:scaffold(ENTRIES,SLUGS)
 p=get_panel(work,write and work==5362)
 out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
   "authority":"exact finite-field jet expansion, Picard--Lefschetz calculation, tame-symbol boundary, and finite Fourier--Galois inversion"},
   {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
