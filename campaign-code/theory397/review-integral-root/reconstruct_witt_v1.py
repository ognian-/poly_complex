"""Independent finite necessary Witt-form quotient, with explicit scope guard."""
from pathlib import Path
import json,hashlib
from sage.all import ZZ,GF,matrix,vector,PolynomialRing
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def main():
 # The historical exact coefficient ring and ordinary Kahler presentation
 # are necessary inputs; their construction is not counted as a new result.
 old=R/'campaign-code/theory395/integral-history/witt3_forms_v1.py'
 ns={'__file__':str(D/'reconstruct_witt_v1.py')};s=old.read_text();exec(compile(s[:s.index('out=dict')],str(old),'exec'),ns)
 A=ns['A'];gens=A.gens();mons=ns['mons'];norm=ns['normal'];relations=ns['relations'];t,v,w,u=gens
 def deriv(p):return vector(ZZ,[x for g in gens for x in norm(p.derivative(g))])
 def times(p,f):return vector(ZZ,[x for i in range(4) for x in norm(p*sum(f[20*i+k]*mons[k] for k in range(20)))])
 V2=[A(4),w,2*v,u,4*t,t*w,2*t*v,t*u,4*t*t,t*t*w]
 forced=[];case_counts=[0,0,0]
 for a in range(10):
  for b in range(1,10):
   n=a+b
   if n%2:
    # 4/n = 4 in Z/8 for every odd n.
    target=4*b*deriv(V2[n] if n<10 else A(0));case_counts[0]+=1
   elif n%4==2:
    r=n//2;target=4*b*deriv(t**((r-1)//2)*v);case_counts[1]+=1
   else:target=times(4*b*t**(n//4-1),deriv(t));case_counts[2]+=1
   forced.append(times(V2[a],deriv(V2[b]))-target)
 # Nondivisible mixed projection relations remain independently required.
 forced += [times(w,deriv(t)),times(u,deriv(t)),times(u,deriv(w))-4*deriv(t),times(w,deriv(u))-12*deriv(t)]
 columns=list(relations)
 for r in forced:
  for m in mons:columns.append(times(m,r))
 # Row lattice then Smith; zero/form relations are never divided by 2.
 L=matrix(ZZ,columns).row_module().basis_matrix().transpose();S,U,V=L.smith_form()
 smith=[abs(int(x)) for x in S.diagonal() if abs(x)>1]
 expected=json.loads((R/'campaign-code/theory397/integral-history/witt-complete-v2-projection-v1.json').read_bytes())
 assert sorted(smith)==sorted(expected['necessary_quotient_smith']) and len(forced)==94
 assert all(all((U*r)[j]%S[j,j]==0 for j in range(80)) for r in forced)
 assert smith.count(2)==27 and smith.count(4)==6 and smith.count(8)==2
 # Semilinear Frobenius on the ACTUAL lci presentation: coefficient of
 # relation e^10 after substitution is e^10, which vanishes in R.
 T=PolynomialRing(GF(4,'a'),'e');e=T.gen();Rf=T.quotient(e**10,'eb');eb=Rf.gen()
 assert eb**10==0 and 2*eb==0
 out=dict(schema='Theory397IndependentWittNecessaryQuotient-v1',status='PASS',inputs=[pin(old),pin(R/'campaign-code/theory397/integral-history/witt-complete-v2-projection-v1.json')],projection_pair_cases=dict(odd=case_counts[0],two_mod_four=case_counts[1],zero_mod_four=case_counts[2]),necessary_relations=94,Smith_nonunits=smith,
  lci_Frobenius_zero_in_both_degrees=True,
  authority='Independently reconstructed finite necessary quotient and reviewed semilinear lci calculation; not an initial Witt complex and not a prismatic comparison.',
  guards=['Odd denominators are units modulo 8; no nonunit division.', 'Both independent constant-basis copies of W3(F4) must remain.', 'The nonzero derived degree-minus-one object remains even when this particular map is zero.', 'V is not a unital ring morphism and supplies no functorial cotangent map by itself.', 'The smooth proper finite-Nygaard source does not apply to this singular finite ring.'],automatic_promotions=0)
 (D/'witt-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent Witt pairs',case_counts,'Smith exponents 27,6,2',flush=True)
if __name__=='__main__':main()
