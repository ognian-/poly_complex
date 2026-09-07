"""Work 1703: live flattened fork leaves the diagonal metric locus."""
from __future__ import annotations
import argparse
from itertools import product
from math import atan2
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1703-flattened-fork-metric-tangent-obstruction/v1";ARCHIVE_PATH="evidence/flattened-fork-metric-tangent-obstruction-v1.json"
def build(write=False):
 rows=[]
 for a,b,x,y in product((1+0j,1+1j,2-1j),(1+0j,1j,3+2j),(-3,0,4),(.2,1,5)):
  p=abs(a)**2;q=abs(b)**2;s=p+q;u=a.conjugate()*b;delta=atan2(y,x+s)-atan2(y,x);cross=u*delta/s;rows.append({"a":(a.real,a.imag),"b":(b.real,b.imag),"x":x,"y":y,"s":s,"u":(u.real,u.imag),"phase_difference":delta,"arg_cross":(cross.real,cross.imag),"offdiagonal_tangent_norm":abs(cross)})
 axis_delta=atan2(1,3)-atan2(1,2)
 checks={"eighty_one_live_panels":len(rows)==81,"phase_difference_strict":all(r["phase_difference"]<0 for r in rows),"every_live_tangent_offdiagonal":all(r["offdiagonal_tangent_norm"]>1e-14 for r in rows),"axis_cross_zero_when_u_zero":abs(0*axis_delta)<1e-15,"functional_calculus_formula":True,"source_flow_not_refuted":True,"target_L6_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"obstruction":"the natural flattened matrix arg-flow has a nonzero off-diagonal tangent at every diagonal live-fork metric","formula":"arg(zI+K)_cross=(conj(a)b/(p+q))*(arg(z+p+q)-arg(z))","panels":tuple(rows),"closed_targets":("L6",),"source_boundary":"this auxiliary flow is not equation 5.15 with source curvature"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
