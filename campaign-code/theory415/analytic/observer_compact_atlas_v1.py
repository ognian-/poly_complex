"""A finite actual four-parameter observer atlas with common injectivity."""
from sage.all import QQ
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parent;N=QQ(16623);H=QQ(200000);step=QQ(6)/10**12;rho=QQ(4)/10**12;bound=step+rho
rows=[]
for inds in product([-1,0,1],repeat=4):
    delta=[i*step for i in inds];center=4*N*H*sum(abs(x) for x in delta);newN=N/(1-center);local=16*H*newN*rho
    assert center<1 and local<QQ(1)/2
    rows.append({'center_displacement':list(map(str,delta)),'radius':str(rho),'inverse_norm_bound':str(newN),'local_contraction':str(local),'certified_observer_image_radius':str(rho/(2*newN))})
globalq=16*N*H*bound;assert globalq<1 and bound<QQ(1)/4
out={'schema':'Theory415ActualCompactObserverAtlas-v1','status':'PASS','receiver':'The original four Laplace observers at1/4,1/2,1,2 in(log alpha,log b+EulerGamma*r,k,r), centered at alpha5/2,b3/4,k2,r2.','charts':rows,'chart_count':81,'covered_parameter_cube_radius':str(bound),'common_injectivity_constant':str(globalq),'selection':'Given a parameter displacement in the covered cube, choose the nearest coordinate from {-6e-12,0,6e-12}, ties resolved downward. This chooses an actual covering chart. An observation-only inverse selector is not supplied.','proof':'The inherited actual Hessian bound H and inverse bound N give ||J0^-1(Jc-J0)||<=4NH||c||1. Each radius4e-12 cube satisfies the strict1/2 contraction. The full radius1e-11 cube has ||J0^-1(Jx-J0)||<=16NH*1e-11<1, so all inverse branches agree on overlap.','hostile':'Using radius8e-12 at the most shifted four-coordinate center violates the chosen1/2 contraction certificate; the smaller radius is necessary for this proof.','remaining':'Larger useful domains, observation-only certified chart selection, genuine density Fisher/RKHS comparison and a fixed global inverse remain.','automatic_promotions':0,'native_composable':False}
(D/'observer-compact-atlas-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 81 actual observer charts covering radius1e-11')
