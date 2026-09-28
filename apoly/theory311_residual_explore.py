"""Bounded next native zero-tail candidates, retaining incomplete traversals."""
import json
from sage.all import ZZ,QQ,GF,matrix,vector,pari
from theory257_adjudication import ROOT,install,json_data
from theory308_integral import receiver
from theory307_integral import rational_ldl,exact_coset_enumeration,binary_hex
from theory304_lattice import unpack_matrix
d=receiver();Q=d['Q'];L=d['L'];F=matrix(GF(2),L[:,12:]);Z=F*F[127:,:].right_kernel().basis_matrix().transpose()
M=(2*matrix.identity(ZZ,127)).stack(matrix(ZZ,Z[:127,:].transpose())).row_module().basis_matrix()
G=M*Q[:127,:127]*M.transpose()/4;U=matrix(ZZ,pari(G).qflllgram());W=U.transpose()*M
assert abs(U.det())==1
packet=json.loads((ROOT/'theory310-residual.json').read_text())
V=matrix(ZZ,unpack_matrix(packet['minimum_six']['LLL_unimodular_change']));Vi=V.inverse();Qr=V.transpose()*Q*V;ld=rational_ldl(Qr)
known={int(r['full_parity_hex'],16) for r in packet['minimum_six']['orbit']};seen=set(known);out=[]
for idx,w0 in enumerate(W.rows()):
    w=vector(ZZ,list(w0)+[0]*48);p=vector(GF(2),w);key=int(binary_hex(p),16);norm=w*Q*w/4
    if not key or key in seen or norm>10:continue
    address=matrix(GF(2),L).solve_right(p)
    assert address[:12]==0
    if d['B'].augment(matrix(GF(2),175,1,list(p))).rank()==48:continue
    orbit={key:w};queue=[w]
    while queue:
        x=queue.pop()
        for S in d['actions']:
            y=S*x;k=int(binary_hex(y),16)
            if k not in orbit:orbit[k]=y;queue.append(y)
    seen.update(orbit)
    parity=[int(x)%2 for x in Vi*w]
    low=exact_coset_enumeration(Qr,parity,int(norm)-2,node_limit=30000,decomposition=ld)
    row={'LLL_row':idx,'norm':int(norm),'witness':list(map(int,w)),'full_parity_hex':hex(key),
         'orbit_size':len(orbit),'lower_enumeration':low}
    out.append(row);print('candidate',idx,norm,len(orbit),low['complete'],low['nodes'],len(low['vectors_twice']),flush=True)
    if len(out)>=8:break
install('theory311-residual-exploration.json',json_data({'candidates':out,'old_orbit_excluded':12,
 'scope':'at most eight new LLL-column orbit representatives, norm<=10,30000 nodes per coset; not global enumeration','automatic_promotions':0}))
