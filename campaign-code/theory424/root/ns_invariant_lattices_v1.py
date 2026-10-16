"""Saturated integral invariant lattices inside the new actual C49 marking."""
from sage.all import *
import json,pathlib
D=pathlib.Path(__file__).resolve().parent;d=json.load(open(D/'ns-ribbon-homology-output-v2.json'))
J=matrix(ZZ,d['basis_intersection']);h,s,p=[matrix(ZZ,x['matrix'])for x in d['deck_generators']];Id=identity_matrix(ZZ,98)
rows=[]
for name,gens in [('h-order2',[h]),('s-order3',[s]),('p-order3',[p]),('sp-order3',[s*p]),('spp-order3',[s*p*p]),('C3square',[s,p]),('full18',[h,s,p])]:
 L=block_matrix([[g-Id for g in gens]]).left_kernel().basis_matrix();Q=L*J*L.transpose();assert Q.rank()==L.nrows()
 diag=[abs(x)for x in Q.smith_form(transformation=False).diagonal()];assert all(diag[2*i]==diag[2*i+1]for i in range(len(diag)//2))
 rows.append(dict(subgroup=name,rank=L.nrows(),basis=[list(map(int,x))for x in L.rows()],pairing=[list(map(int,x))for x in Q.rows()],polarization_type=[int(diag[2*i])for i in range(len(diag)//2)]))
 print(name,L.nrows(),rows[-1]['polarization_type'],flush=True)
assert rows[-1]['rank']==2 and rows[-1]['polarization_type']==[9]
assert rows[-2]['basis']==rows[-1]['basis']
assert rows[0]['rank']==50 and rows[0]['polarization_type']==[1]+[2]*24
out=dict(schema='Theory424C49InvariantLattices-v1',automatic_promotions=0,authority='Exact saturated kernels and integral intersection restriction on actualC49 marking; independent review pending',rows=rows,full18_invariant_pairing=9,comparison='Full18 saturated invariants equalC3square invariants. The actual unramified double cover Eprime→E0 has pullback index2, whereas C49→Eprime has degree9 and inertia generatesC3square; its H1pullback is primitive. Thus E0pullback has index2 in the saturated invariant lattice. The older crosspairing−2 was not a primitive basis.',nonclaims=['No full144action or original18/84/134marking comparison.','Invariant lattice pairings do not compute all Prym inclusion maps or all periods.'])
(D/'ns-invariant-lattices-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n')
