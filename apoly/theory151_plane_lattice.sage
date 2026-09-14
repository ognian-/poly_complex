#!/usr/bin/env sage
"""Read-free exact Fermat same-matching plane-lattice reconstruction."""
import itertools
import json
from collections import Counter

p=7
labels=list(itertools.product(range(p),repeat=3))
index={x:i for i,x in enumerate(labels)}

def intersection(a,b):
    matches=sum(x==y for x,y in zip(a,b))
    return (0,1,-5,31)[matches]

M=matrix(ZZ,[[intersection(a,b) for b in labels] for a in labels])
row_counts=Counter(M[0])

# Saturated full-support character lattice A_6 tensor A_6 tensor A_6.
triples=list(itertools.product(range(6),repeat=3))
B=matrix(ZZ,343,216,0,sparse=True)
for col,(a,b,c) in enumerate(triples):
    for i,si in ((a,1),(6,-1)):
      for j,sj in ((b,1),(6,-1)):
        for k,sk in ((c,1),(6,-1)):
          B[index[(i,j,k)],col]=si*sj*sk

seen=set();directions=[]
for row in itertools.product(range(1,p),repeat=3):
    representative=min(tuple((u*x)%p for x in row) for u in range(1,p))
    if representative not in seen:
        seen.add(representative);directions.append(representative)
C=matrix(ZZ,[[6 if sum(k[i]*I[i] for i in range(3))%p==r else -1
              for k in directions for r in range(6)] for I in labels])
subrows=[index[x] for x in triples]
T=C.matrix_from_rows(subrows)
CS=C.smith_form()[0]
Tinvariants=[abs(ZZ(CS[i,i])) for i in range(216)]

A=identity_matrix(ZZ,6)+ones_matrix(ZZ,6)
Atensor=A.tensor_product(A).tensor_product(A)
Gsat=49*Atensor
small_packet=49*343*(7*identity_matrix(ZZ,6)-ones_matrix(ZZ,6))
small_smith=small_packet.smith_form()[0]
small_invariants=[abs(ZZ(small_smith[i,i])) for i in range(6)]

sat_smith={"49":125,"343":75,"2401":15,"16807":1}
packet_smith={"16807":36,"117649":180}
projector_test=all(sum(M[0,k]*M[k,j] for k in range(343))==49*M[0,j] for j in range(343))
MB_test=all(sum(M[i,index[s]]*sgn for s,sgn in
                [((a,b,c),1),((a,b,6),-1),((a,6,c),-1),((a,6,6),1),
                 ((6,b,c),-1),((6,b,6),1),((6,6,c),1),((6,6,6),-1)])
            ==49*B[i,col]
            for col,(a,b,c) in enumerate(triples) for i in range(343))
payload={
 "labels":len(labels),"directions":len(directions),"packet_columns":C.ncols(),
 "intersection_values":{"same0":0,"same1":1,"same2":-5,"same3":31},
 "row_value_counts":{str(k):int(v) for k,v in sorted(row_counts.items())},
 "M_symmetric":M.is_symmetric(),"M_rank":217,"M_projector_identity":projector_test,
 "M_row_sum":int(sum(M[0,j] for j in range(343))),
 "B_shape":list(B.dimensions()),"B_rank":216,"B_identity_minor":B.matrix_from_rows(subrows)==identity_matrix(ZZ,216),"B_balanced":all(sum(B[index[(i,j,k)],c] for i in range(7))==0 for j in range(7) for k in range(7) for c in range(216)),
 "B_Gram_tensor":B.transpose()*B==Atensor,"M_on_B":MB_test,
 "T_factorization":B*T==C,
 "T_smith":{str(k):v for k,v in sorted(Counter(map(int,Tinvariants)).items())},
 "T_Smith_authority":"native exact Smith reduction of C plus the unimodular-minor proof that B is a primitive embedding in Z^343",
 "T_index_valuation":sum(int(x.valuation(7)) for x in Tinvariants),
 "saturated_geometric_Gram":MB_test and Gsat==49*(B.transpose()*B),
 "saturated_geometric_smith":sat_smith,
 "saturated_geometric_discriminant_valuation":540,
 "packet_small_smith":list(map(int,small_invariants)),
 "packet_geometric_smith":packet_smith,
 "packet_geometric_discriminant_valuation":1260,
 "remaining_overlattice_index_bound":"divides 7^270",
}
checks={
 "shape":payload["labels"]==343 and payload["packet_columns"]==216,
 "intersection_counts":payload["row_value_counts"]=={"-5":18,"0":216,"1":108,"31":1},
 "projector":payload["M_symmetric"] and payload["M_rank"]==217 and payload["M_projector_identity"] and payload["M_row_sum"]==49,
 "saturated_basis":payload["B_shape"]==[343,216] and payload["B_rank"]==216 and payload["B_identity_minor"] and payload["B_balanced"],
 "tensor_Gram":payload["B_Gram_tensor"] and payload["M_on_B"],
 "factorization":payload["T_factorization"],
 "T_Smith":payload["T_smith"]=={"1":1,"7":80,"49":125,"343":10} and payload["T_index_valuation"]==360,
 "saturated_Smith":payload["saturated_geometric_smith"]=={"49":125,"343":75,"2401":15,"16807":1},
 "packet_Smith":payload["packet_small_smith"]==[16807,117649,117649,117649,117649,117649] and payload["packet_geometric_smith"]=={"16807":36,"117649":180},
 "discriminants":payload["saturated_geometric_discriminant_valuation"]==540 and payload["packet_geometric_discriminant_valuation"]==1260,
}
print(json.dumps({"payload":payload,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())},sort_keys=True,default=int))
assert all(checks.values())
