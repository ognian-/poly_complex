from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent;K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);M=M12*M23;N=M12*M23*M12
G=[diagonal_matrix(K,[g**(728//4*i),g**(728//14*j),1])for i in range(4)for j in range(14)];H=[diagonal_matrix(K,[g**(728//14*i),g**(728//7*j),1])for i in range(14)for j in range(7)]
def key(A):
 b=next(x for x in A.list()if x);return tuple(x/b for x in A.list())
Hs={key(h)for h in H};rows=[]
for name,Q in [('M',M),('N',N)]:
 rows.append({'map':name,'intersection_order':sum(key(Q*x*Q.inverse())in Hs for x in G),'intersection_elements':[str(x)for x in G if key(Q*x*Q.inverse())in Hs]})
assert all(x['intersection_order']==1 for x in rows)
out={'schema':'Theory404HermitianReducedCorrespondences-v1','status':'PASS','receiver':'LiteralH/F729andG56,H98quotientmapswithM=M12M23,N=M12M23M12','rows':rows,'conclusion':'Bothactualpairmaps(p,qM)aregenericallydegree1ontoimage. Thereisnomultiplicity2reduced-image shortcuttodivide eitherHommapby2.','does_not_prove_Hom_primitive':True,'next_test':'ActualactionofM,N,M+NonsourceJacobian2torsionorintegralTate2lattice; dividebyschemefactorizationthrough[2]ifzero.','automatic_promotions':0};(P/'Hermitian-intersection-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS intersectionorders',[r['intersection_order']for r in rows])
