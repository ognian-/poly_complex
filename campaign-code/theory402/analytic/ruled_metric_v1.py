"""Full original ruled overlap plus rank-eight coefficient metric/connection."""
from sage.all import QQ, PolynomialRing, matrix, vector, identity_matrix
from pathlib import Path
import json
D=Path(__file__).parent
P=PolynomialRing(QQ,'t,w,z,vt,vw,vz,at,aw,az,bt,bw,bz');t,w,z,vt,vw,vz,at,aw,az,bt,bw,bz=P.gens()
F=P.fraction_field();gens=P.gens();
def total(f):
 return sum(f.derivative(g)*h for g,h in zip(gens[:9],gens[3:12]))
phi=[t,t*w,z];jets=phi+[total(x)for x in phi]+[total(total(x))for x in phi]+[total(total(total(x)))for x in phi]
assert jets[10]==t*bw+w*bt+3*vt*aw+3*at*vw
inverse=[t,w/t,z];invjets=inverse+[total(x)for x in inverse]+[total(total(x))for x in inverse]+[total(total(total(x)))for x in inverse]
for a,b in zip(invjets,gens):assert F(a).subs(dict(zip(gens,jets)))==b
# Independent full shear square through the actual overlap, including every lower jet.
shear=[t,w+12*t*t,z];shearjets=shear+[total(x)for x in shear]+[total(total(x))for x in shear]+[total(total(total(x)))for x in shear]
shearP=[t,w+12*t**3,z];shearPjets=shearP+[total(x)for x in shearP]+[total(total(x))for x in shearP]+[total(total(total(x)))for x in shearP]
assert all(a.subs(dict(zip(gens,shearjets)))==b.subs(dict(zip(gens,jets)))for a,b in zip(jets,shearPjets))
Q=PolynomialRing(F,'v0,v1,v2,b0,b1,b2');v=Q.gens()[:3];b=Q.gens()[3:]
symbols=[v[l]*(v[i]*b[j]-v[j]*b[i])for i,j in [(0,1),(0,2),(1,2)]for l in range(3)]
mons=sorted(set(m for f in symbols for m in f.monomials()),key=str)
M=matrix(F,[[f.monomial_coefficient(m)for m in mons]for f in symbols]);ids=M.transpose().pivots();basis=[symbols[i]for i in ids];B=matrix(F,[[f.monomial_coefficient(m)for m in mons]for f in basis])
J=matrix(F,[[1,0,0],[w,t,0],[0,0,1]]);vv=J*vector(Q,v);bb=J*vector(Q,b);sub=dict(zip(Q.gens(),list(vv)+list(bb)))
rhs=matrix(F,[[f.subs(sub).monomial_coefficient(m)for m in mons]for f in basis]);C=B.transpose().solve_right(rhs.transpose()).transpose();T=C.inverse().transpose();G=T.inverse().transpose()*T.inverse()
assert C.det()==t**8 and G.det()==t**16
Omega={x:-(T.apply_map(lambda f:f.derivative(x)))*T.inverse()for x in [t,w]}
curvature=Omega[w].apply_map(lambda f:f.derivative(t))-Omega[t].apply_map(lambda f:f.derivative(w))+Omega[t]*Omega[w]-Omega[w]*Omega[t]
assert curvature==0
for x in [t,w]:assert G.apply_map(lambda f:f.derivative(x))==Omega[x].transpose()*G+G*Omega[x]
rows=[]
for tv,wv in [(QQ(1)/3,QQ(2)/5),(QQ(-1)/2,QQ(3)/7),(QQ(2),QQ(-4)/3)]:
 evalm=lambda A:A.apply_map(lambda f:QQ(f.subs({t:tv,w:wv})))
 TT=evalm(T);GG=evalm(G);a=vector(QQ,range(1,9));ap=TT*a
 assert (ap*GG*ap)==(a*a) and GG.is_positive_definite()
 rows.append({'t':str(tv),'w':str(wv),'rank8_metric_det':str(GG.det()),'coefficient_energy_preserved':True,
  'base_orientation':1 if tv>0 else -1,'rank8_symbol_orientation':1,'connection_t_rank':int(evalm(Omega[t]).rank()),'connection_w_rank':int(evalm(Omega[w]).rank())})
out={'schema':'Theory402ActualRuledFullJetMetricConnection-v1','actual_overlap':'(t,w,z)->(t,t*w,z), spectatorz declared, t!=0; full ordinary third jet and transformed original12t^2 shear',
 'full_jet_components':[str(x)for x in jets],'full_inverse_and_shear_squares':True,'symbol_rank':8,
 'variance':'Symbols sP=C sU. Coefficients aP=C^-T aU=T aU. Transported metric GP=T^-T GU T^-1=C GU C^T with GU=I, so aP^T GP aP=aU^T GU aU.',
 'connection':'OmegaP=-(dT)T^-1, curvaturezero, dGP=OmegaP^T GP+GP OmegaP; exact on this original overlap',
 'extension_defect':'detGP=t^16 tends tozero at the omitted t0 divisor. This particular transported constantU coefficient metric has no nondegenerate continuous extension in P frame. A different originalU metric may repair this; globalmetric impossibility is not claimed.',
 'signed_boundary_guard':'For realt<0 the base overlap reverses orientation while detC=t^8>0. The rank8determinant therefore does not encode the original signed boundary orientation.',
 'changed_checks':rows,'physical_guard':'Neither this symbolmetric nor its flat overlapconnection identifies the original85 cohomological marks, cable observation, force or Gamma law. A degree-correct originalobject map remains required.',
 'automatic_promotions':0,'native_ports':0}
(D/'ruled-metric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('full jet square, rank8metric and connection verified',len(rows))
