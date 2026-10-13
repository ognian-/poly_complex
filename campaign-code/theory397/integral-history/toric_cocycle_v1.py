from pathlib import Path
from sage.all import *
import json
D=Path(__file__).parent;r=json.load(open('campaign-code/theory395/integral-history/adjacent-valued-stars-v1.json'));F=diagonal_matrix(QQ,[2,QQ(1)/2,1]);rows=[]
for B0 in r['lattice_vertices']:
 B=matrix(QQ,B0);C=F*B
 # Rational lattices: scale by a common denominator, intersect their integral row lattices, then unscale.
 den=lcm([x.denominator()for x in list(B)+list(C)]);LB=matrix(ZZ,den*B).transpose().row_module(ZZ);LC=matrix(ZZ,den*C).transpose().row_module(ZZ);M=LB.intersection(LC).basis_matrix().transpose()/den
 J=B.inverse()*M;K=C.inverse()*M;assert J.denominator()==1 and K.denominator()==1,(B,C,M,J,K,LB.base_ring());a=abs(J.det());b=abs(K.det());assert a==b
 rows.append(dict(original=B0,transported=[[str(x)for x in v]for v in C.rows()],intersection=[[str(x)for x in v]for v in M.rows()],source_index=int(a),target_index=int(b),same_lattice=a==1))
P=PolynomialRing(QQ,'z0,z1,z2');Q=P.fraction_field();z=Q.gens();trans={}
for i in range(3):
 for j in range(3):trans[i,j]=diagonal_matrix(Q,[z[j]/z[i],z[i]/z[j],1])
assert all(trans[i,j]*trans[j,k]==trans[i,k]for i in range(3)for j in range(3)for k in range(3))
out=dict(schema='Theory397ActualToricThreeChartCocycle-v1',test=25,source='source12 extended-apartment cocharacters; explicit C toric P2receiver',bundle='O(1) directsum O(-1) directsum O',transitions={str(k):[[str(x)for x in row]for row in M.rows()]for k,M in trans.items()},triple_cocycle_checks=27,cocharacter='lambda(t)=diag(t,t^-1,1)',determinant=1,first_chern=0,second_chern=-1,H0_dimension=4,nontriviality='c2=-H² onP2 and h0=4 distinguish theactualbundle fromO³ despite determinant1. The triplecocycle isverified onall3charts.',valued_specialization='lambda(2)=diag(2,1/2,1) overQ2 transportsall57actual lattices and alltheirintersectioncosheafmaps; itsdeterminant1doesnot mean itpreservesanyfixed lattice.',all57_lattice_intersections=rows,nontrivial_fixed_lattice_count=sum(not q['same_lattice']for q in rows),guard='The Ctoricbundle andQ2valued lattices are related by this explicit cocharacter. No equivalence ofbasefields, arbitrarynoncommutingbundleclassification, or largeroriginalbuildingcompletion is inferred.',next='Extend the actual original buildingcarrier by another declared lattice orbit and compare its complete coefficientboundary withthese transported bases; test noncommutingtransitiondata againsta specifiedfan.',automatic_promotions=0)
(D/'toric-three-chart-cocycle-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('torictriplecocycles27;fixedlatticechanges',out['nontrivial_fixed_lattice_count'],flush=True)
