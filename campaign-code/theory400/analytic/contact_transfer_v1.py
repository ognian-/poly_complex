"""Exact degree-three crossing multiplicities and anisotropic generator transport."""
from sage.all import QQ,ZZ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180);pi=R.pi();t=17-1/(2*pi);nstar=t.sqrt()
rows=[]
for d in [2,3,4,5]:
 tor=[(a,b)for a in range(-5*d,5*d+1)for b in range(-5*d,5*d+1)if a*a+b*b==17*d*d]
 src=[(a,b)for a in range(-5,6)for b in range(-5,6)if a*a+b*b==17]
 lift=[(d*a,d*b)for a,b in src];assert all(x in tor for x in lift)
 # Equating rational and pi^-1 coefficients forces m=d²,k=0.
 m=d*d;k=0;assert 17*m*m==17*d**4 and -m*m+d*d*m*(2*k+1)==0
 charged=2*d*d;full=len(tor)+charged
 rows.append({'cover_d':d,'cover_degree':d**4,'target_parameter_interval':str(nstar/d),'source_toral_labels':src,'image_toral_labels':lift,'target_full_toral_labels':tor,'target_charged_m':[-m,m],'target_charged_multiplicity':charged,'target_full_rank':full,'transported_projector_rank':10,'proper_spectral_subprojection':full>10,'horizontal_factor':d*d,'central_factor':d**4,'common_clock_possible_for_both_nonzero':d*d==d**4})
assert next(r for r in rows if r['cover_d']==3)['target_full_rank']==26
out={'schema':'Theory400ContactCrossingTransfer-v1','tests':[12,59,52,64],'rows':rows,'proof':'A_n J_d=J_d A_(dn) on smooth core and then common elliptic domain. At source nstar²=17-1/(2pi), pullback m becomes d²m and toral labels multiply by d. Equality for any target charged label gives17m²+(d²m(2k+1)-m²)/(2pi)=17d^4; pi irrational impliesm=d²,k=0. The target full charged multiplicity is2d²; normalized averaging selects the source two-dimensional sector. HenceJPT is a proper spectral subprojection.','force':'For source L=A_h+A_v, pulled evolution under target A1 is J(9Ah+81Av), so required source forcing defect isJ(8Ah+80Av)u for d3 at unchanged time. Choosing only horizontal or only central states evades one equation but cannot supply both original components.','source_hypotheses':'Robin simple-eigenvalue derivatives fail at the rank jump; use Riesz projector for whole isolated cluster. Contact-collapse uniform curvature and short-geodesic assumptions require independent bounds; positive elliptic domain excludes timelike pseudo-Riemannian heat substitution.','automatic_promotions':0,'native_ports':0}
(D/'contact-transfer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['cover_d'],r['target_full_rank'])for r in rows])
