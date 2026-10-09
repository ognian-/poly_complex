"""Independent exact Laurent comparisons for the genuine central cover.

Homology/exactness is proved by the regular-pair argument in the written
packet; these exact symbol calculations verify the declared generators.
"""
import sympy as S,json
from pathlib import Path
T,Y=S.symbols('T Y');OUT=Path(__file__).resolve().parent
def main():
 def zero(M):return all(S.expand(v)==0 for v in M)
 d1=S.Matrix([Y-1,0,T-1]);d2=S.Matrix([[0,Y-1,0],[T-1,T,1-Y],[0,T-1,0]]);d3=S.Matrix([[T-1,0,1-Y]])
 z=S.Matrix([[0,1,0]]);w=S.Matrix([[1-T,0,Y-1]])
 assert zero(d2*d1)and zero(d3*d2)
 assert zero(z*d1)and zero(w*d1)
 assert d2.row(0)==(Y-1)*z and d2.row(1)==T*z-w and d2.row(2)==(T-1)*z
 out=dict(schema='Theory365ActualHeisCentralCoverDerived-v1',automatic_promotions=0,
  right_Rmodule='Rprime=Z[T±,Y±],t->T,y->Y,z->1',source='genuine untruncated finitefree Heis resolution',
  exact_generators=dict(kernel_d1=['z','w=(Y-1)t-(T-1)y'],relations=['(Y-1)z','Tz-w','(T-1)z'],kernel_d2='u*(T-1,0,1-Y)=im d3',d3_injective=True),
  homology=['Z','Z','0','0'],H1_class='central z edge class;w=Tz',group_ring_flat=False,
  regular_pair_proof='Reduce a*(Y-1)+c*(T-1)=0 mod(T-1);Z[Y±]hasnozerodivisors,soa=(T-1)uandc=-(Y-1)u.No fielddivision.',
  exact_symbol_checks=True,finite_PBW_truncation_used=False,faithful_native_map=False)
 (OUT/'central-cover-derived-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('genuine centralcover Laurent generators and relations PASS; derivedH=(Z,Z,0,0) written',flush=True)

if __name__=='__main__':main()
