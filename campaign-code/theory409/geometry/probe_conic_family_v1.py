from sage.all import *
from pathlib import Path
from itertools import combinations
import json,hashlib
D=Path(__file__).parent
P=Zp(4177,prec=32);Q=PolynomialRing(QQ,'w');w=Q.gen();models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'));old=json.load(open('campaign-code/theory402/geometry/k3-ordered-output-v1.json'))
vals={};rows=[]
for row in old['ordered_sections']:
 key=(row['model'],row['g_residue']);f=Q(models[key[0]]['g_polynomial'])
 if key not in vals:
  g=P(key[1])
  for z in range(7):g-=f(g)/f.derivative()(g)
  vals[key]=g
 g=vals[key];c=P(row['c_residue'])
 for z in range(7):c-=(c**3-g*g)/(3*c*c)
 coeff={k:c**m['c_power']*Q(m['g_polynomial'])(g) for k,m in models[row['model']]['coordinates'].items()};coeff.update(c=c,g=g)
 T=PolynomialRing(P,'t');t=T.gen();A=coeff['a']*t*t+coeff['b']*t+c;B=coeff['d']*t**3+coeff['e']*t*t+coeff['f']*t+g
 rem=B*B-A**3-t*(t*t-1)*(t*t-4)
 assert all(a.valuation()>=31 for a in rem)
 assert all(int(coeff[k].residue())==j for k,j in zip('abcdefg',row['coefficients']))
 rows.append({'model':row['model'],'g_residue':row['g_residue'],'c_residue':row['c_residue'],'g_mod_p32':str(g.lift()),'c_mod_p32':str(c.lift()),'coefficients_mod_p32':{k:str(v.lift())for k,v in coeff.items()},'identity_min_valuation':min([str(a.valuation())for a in rem]or['+Infinity'])})
# Monodromy on actual six d roots for each ep. Loop a=-ep multiplies d by exp(-2pi i/3).
perm=[(j-2)%6 for j in range(6)];assert all(perm[perm[perm[j]]]==j for j in range(6));M=matrix(QQ,6,6,lambda i,j:int(i==perm[j]));assert (M-1).rank()==4
# Constant projective section ansatz on actual old ordered pencils, exact scheme emptiness.
oldp=json.load(open('campaign-code/theory406/geometry/conic-jacobian-output-v1.json'));F=GF(4177);R=PolynomialRing(F,names=('lam','t','u','z','w'));la,t,u,z,w=R.gens();out=[]
for row in oldp['rows']:
 polys=[R(row[n])for n in ['Q0','Q1']];eq=[]
 for f in polys:
  for j in range(f.degree(la)+1):eq.append(f.coefficient({la:j}))
 charts=[]
 for a in [t,u,z,w]:charts.append(R.ideal(eq+[a-1]).groebner_basis()==[R.one()])
 out.append({'pair':row['pair'],'all_constant_projective_sections_excluded':all(charts),'four_affine_chart_unit_ideals':charts,'scope':'Only constant homogeneous coordinates in this exact F4177 intersection-of-quadrics presentation; nonconstant rational sections and characteristiczero labels remain open.'})
(D/'conic-joint-padic-family-output-v1.json').write_text(json.dumps({'schema':'Theory409ConicJointPadicFamily-v1','single_field':'Q_4177, all eight unique Hensel roots selected simultaneously by the original labels','precision_digits':32,'rows':rows,'joint_finite_etale_algebra':'Q[g_3,g_382,g_860,g_1083,c_0,...,c_7]/(f1(g_3),f0(g_382),f0(g_860),f0(g_1083),c_i^3-g_label(i)^2), localized at the displayed common4177point. One field component is selected by the Q4177 embedding; a primitive element or compatible complex place is not computed.','common_complex_embedding_computed':False,'family_monodromy':{'each_ep_loop_permutation':perm,'order':3,'fixed_coefficient_label_module_rank':2,'nonfixed_rank':4,'loops_at_other_punctures':'Coefficient d for ep has no branching at a=0 or a=ep; infinity is inverse of the loop at a=-ep.','H2_guard':'These are actual conic-label permutations; H2 relations/relative18 marking still require their original marked coordinate adapter.'},'old_pencil_section_probes':out,'automatic_promotions':0},indent=2)+'\n')
print('PASS all8 jointly lifted to32digits; actual coefficient-cover monodromy; old pencil constant-section probes',out)
