"""Actual branch operand with an explicitly changed smooth receiver weight."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib
P=Path(__file__).resolve().parent;ROOT=P.parents[2];src=ROOT/'campaign-code/theory385/integral-history/law-positive-output-v1.json';raw=src.read_bytes();o=json.loads(raw)
b=o['branches'][0];alpha,vx,inv,vy=map(Q,b['affine']);x,y=map(Q,b['physical_source_origin']);s=Q(b['physical_source_side']);assert alpha==inv==1
# Time frozen where theta'=1 and theta''=0: exact translating branch velocity.
# On Q=[x,x+s]x[y,y+s], mu=1+x coordinate, f=x, g=1.
weighted_bulk=vx*s*s*(1+2*x+s)
boundary=vx*s*((x+s)*(1+x+s)-x*(1+x))
omitted_divergence=vx*s*s*(x+s/2)
assert weighted_bulk==boundary and omitted_divergence>0
out=dict(schema='Theory385ActualWeightedBranchProbe-v1',producer_pin=dict(path=str(src.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),source_action_ordinal=14,branch=b,
    changed_receiver='Same actual branch rectangle, reviewer-specified smooth weight mu(x,y)=1+x; this is not the initialized atomic law or the missing original RDIC weight.',
    velocity=[str(vx),str(vy)],flat_divergence='0',weighted_divergence='v_x/(1+x)',
    test_functions=['f=x','g=1'],weighted_transposition_bulk=str(weighted_bulk),all_face_boundary_flux=str(boundary),flat_divergence_substitution_error=str(omitted_divergence),
    half_divergence='B_mu=v.grad+0.5 div_mu(v) is formally skew only after retaining boundary flux or imposing an actual zero-flux domain.',
    source_force='For this translating branch and frozen theta_prime=1,theta_second=0 the material acceleration is0. For the full cutoff/isotopy retain c_second, a_prime and a_squared, plus H grad chi; this probe supplies no global pressure/force solution.',
    Stokes_dimension='A1form pairs with a1chain; its exterior derivative pairs with a2chain. The parameter3prism requires a2form on its2dimensional boundary. Retain all six faces; no literal integral of a2form over a3chain.',
    residual='Original smooth density, metric, pressure, force, boundary/core conditions and simultaneous all-branch routing remain missing; initialization is atomic.',automatic_promotions=0)
(P/'weighted-branch-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual branch weighted transposition')
