from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t=time.time();d=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6,order='degrevlex');x=R.gens();F=R(d['integral_cubic']);S=R.ideal([R(q)for q in d['scroll_ideal']]);q1=R(d['scroll_ideal'][1])+x[5]*x[0];q2=R(d['scroll_ideal'][2])+x[5]*x[3]
I=R.ideal([F,q1,q2]);assert I.dimension()==3;assert all(q in S for q in I.gens())
J=I.quotient(S);print('quotient',len(J.gens()),time.time()-t,flush=True)
# Linked residual target, certify degree with exact Hilbert polynomials.
HP=J.hilbert_polynomial();HS=S.hilbert_polynomial();HI=I.hilbert_polynomial();assert J.dimension()==3
print('HP',HP,HS,HI,time.time()-t,flush=True)
out={'schema':'Theory389CubicLiaison-v1','automatic_promotions':0,'literal_cubic_pin':'theory329-scroll-receiver.json','complete_intersection_equations':[str(q)for q in I.gens()],'seed_scroll_ideal':[str(q)for q in S.gens()],'actual_residual_ideal':[str(q)for q in J.gens()],'projective_dimension':2,'residual_hilbert_polynomial':str(HP),'seed_hilbert_polynomial':str(HS),'complete_intersection_hilbert_polynomial':str(HI),'residual_degree':int(2*HP[2]),'seed_degree':int(2*HS[2]),'linked_class_frozen_before_incidence':'[R]=4h²−[S], subject to complete-intersection residual purity; exactideal/hilbert verification above','proper_incidence_class':'4g−Phi(S)','membership_in_oldV':'0 becausebothg andPhi(S) are retainedproducers','new_family_obstruction':'Any finite succession ofcomplete-intersection links fromseeds inV stays inV:eachstepreplacesZ byab h²−Z. Increasingnonlinearitythroughliaison alone cannotescapethe frozenproducer span.','outsideV_surface_or_target_supplied':False,'field':'Q','smoothness_not_claimed':True,'seconds':time.time()-t}
(P/'cubic-liaison-v1.json').write_text(json.dumps(out,indent=2)+'\n')
