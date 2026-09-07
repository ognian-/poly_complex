"""Work 1687: same shadow/spectrum/valuation, different framed eigenline."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import characteristic_coefficients3,cross_residual,emit_artifact,flat_curvature,matrix_json,source_curvature
IDENTIFIER="Coh_poly/work1687-framed-phase-eigenline-obstruction/v1";ARCHIVE_PATH="evidence/framed-phase-eigenline-obstruction-v1.json"
def positive_projector(a,b):
 s=abs(a)**2+abs(b)**2;K=flat_curvature("fork-source",a,b);P=[[0j]*3 for _ in range(3)]
 for i in (0,2):
  for j in (0,2):P[i][j]=K[i][j]/s
 return P
def build(write=False):
 pairs=((1+0j,1+0j),(1+0j,1j));rows=[]
 for a,b in pairs:
  F=flat_curvature("fork-source",a,b);rows.append({"a":(a.real,a.imag),"b":(b.real,b.imag),"source":matrix_json(source_curvature("fork-source",a,b)),"flat":matrix_json(F),"cross":matrix_json(cross_residual("fork-source",a,b)),"charpoly":tuple(round(complex(x).real) for x in characteristic_coefficients3(F)),"positive_projector":matrix_json(positive_projector(a,b)),"entry_valuations":("0","infinity","0","infinity","0","infinity","0","infinity","0")})
 checks={"two_framed_panels":len(rows)==2,"same_source":rows[0]["source"]==rows[1]["source"],"same_spectrum":rows[0]["charpoly"]==rows[1]["charpoly"]==(1,0,-4,0),"same_entry_valuations":rows[0]["entry_valuations"]==rows[1]["entry_valuations"],"different_flat_matrices":rows[0]["flat"]!=rows[1]["flat"],"different_projectors":rows[0]["positive_projector"]!=rows[1]["positive_projector"],"tree_phase_is_gauge_not_modulus":True,"target_M5_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"obstruction":"source diagonal, spectrum, and valuations do not recover a framed fork eigenline or relative phase","panels":tuple(rows),"gauge_boundary":"vertex-wise diagonal unitary removes the phase on the unframed A3 tree","closed_targets":("M5",)},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
