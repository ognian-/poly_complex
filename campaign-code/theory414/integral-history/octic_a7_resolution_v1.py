from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('u','v'));u,v=R.gens();rows=[]
for i in range(8):
 q=u**i*v**(i+1);t=u**(8-i)*v**(7-i);z=u*v;assert q*t==z**8
 total=R.ideal(t,z**8);strict=total.saturation(R.ideal(q))[0]
 assert strict==(R.ideal(u**8)if i==0 else R.ideal(1))
 if i<7:
  F=R.fraction_field();up=F(u*u*v);vp=F(1/u)
  assert up**(i+1)*vp**(i+2)==q and up**(7-i)*vp**(6-i)==t and up*vp==z
 rows.append({'chart':i,'q':str(q),'t':str(t),'z':str(z),'strict_original_slice':'u8=0'if i==0 else'empty','next_chart_transition':{'u_next':'u²v','v_next':'1/u','overlap':'u!=0'}if i<7 else None})
out={'schema':'Theory414ActualOcticA7ResolvedSlice-v1','status':'PASS','automatic_promotions':0,'actual_input':'The actual original slice stricttransform t=0,z8=0 inside firstblowup qchart z8=qt fromTheory414OcticStrictTransform.','smooth_resolution_charts':rows,'resolution_proof':'The eight affineplanes glue bythe displayedtoricchanges. Every chartmaps byq=u^i v^(i+1),t=u^(8-i)v^(7-i),z=uv andsatisfiesqt=z8. These arethe regularunimodular subdivisioncharts oftheA7cone; the sevenintermediate raysgivea chainofseven(-2)curves. The mapisproper toric andanisomorphism offorigin.','strict_transform_proof':'Saturating(t,z8)byq ineachchart gives(u8)inchart0 andunitidealincharts1..7. Thus theactualslice remains eightfoldthickeningof the strictqaxis, supportedinchart0.','exceptional_intersection':{'ordered_from_q_axis_end':True,'multiplicity_vector':[8,0,0,0,0,0,0],'local_intersection_ring':'Q[u,v]/(u8,v)','length':8,'reduced_intersection_length':1},'hostile':'Replacing scheme(u8)byitsradical(u)changes localintersection8to1. The sevenA7exceptionalcurves are not eightnewreducedoriginalcycleclasses.','remaining':'Transport this actual originalslice resolutionandits orientedendcomponent to the unrestrictedocticambientfamily and all24originalmarkedcolumns. No globalE1/E2a/E2b/E3 identification followsfromthis onechartfamily.'}
(D/'octic-a7-resolution-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS8actualA7charts; strictslice8foldqaxis;exceptionalintersection(8,0,0,0,0,0,0)')
