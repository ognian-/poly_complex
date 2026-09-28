"""Native orthogonal gluing and a certified nonframe minimum-six orbit.

Discovery by LLL is not the certificate: unimodularity, an exact LDL identity,
complete rational enumeration and evenness are checked before any minimum claim.
"""
import json
from collections import Counter
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory304_lattice import pack_matrix
from theory308_integral import receiver
from theory307_integral import exact_coset_enumeration, rational_ldl, binary_hex

def pack(M): return pack_matrix([list(map(int,row)) for row in M.rows()])
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    from sage.all import ZZ, QQ, GF, matrix, vector, pari
    d=receiver(); Q,R,H,L=d['Q'],d['R'],d['H'],d['L']
    K=Q[:127,:127];B=Q[:127,127:];D=Q[127:,127:]
    A=K.inverse()*B
    assert R[:127,:]==-A and D-B.transpose()*A==16*matrix.identity(ZZ,48)
    assert A.denominator()==2 and matrix(GF(2),2*A).rank()==4
    # W consists of integral frame vectors, with tails in the index16 code.
    tails=(2*matrix.identity(ZZ,48)).stack(matrix(ZZ,d['C'])).row_module().basis_matrix()
    W=matrix(ZZ,R*tails.transpose()); J=matrix(ZZ,175,127)
    for i in range(127):J[i,i]=1
    split=J.augment(W)
    assert abs(tails.det())==16 and abs(split.det())==16
    snf=[int(x) for x in split.elementary_divisors()]
    assert [x for x in snf if x!=1]==[2]*4
    assert J.transpose()*Q*W==0
    # The actual radical extension has even integral norms, not merely a
    # positive rational observer. This supplies the enumeration cutoff4.
    radical=matrix(ZZ,L[:,12:]);half_basis=(2*matrix.identity(ZZ,175)).stack(radical.transpose()).row_module().basis_matrix()
    half_gram=half_basis*Q*half_basis.transpose()/4
    assert half_gram.denominator()==1 and all(x%2==0 for x in half_gram.diagonal())
    v=vector(ZZ,175);v[26]=-1;v[27]=v[33]=v[45]=1
    v2=vector(GF(2),v);full=matrix(GF(2),L).solve_right(v2)
    assert full[:12]==0 and matrix(GF(2),L)*full==v2
    assert v[127:]==0 and v*Q*v==24
    assert d['B'].augment(matrix(GF(2),175,1,list(v2))).rank()==49
    # LLL only supplies an integral change of coordinates; all following
    # identities and pruning are exact. No float output enters the proof.
    U=matrix(ZZ,pari(Q).qflllgram());assert abs(U.det())==1
    G=U.transpose()*Q*U
    parity=[int(x)%2 for x in U.inverse()*v]
    ld=rational_ldl(G)
    low=exact_coset_enumeration(G,parity,4,node_limit=100000,decomposition=ld)
    assert low['complete'] and low['negative_answer_certified'] and not low['vectors_twice']
    # Isometries transport the full minimum certificate, not just the tail.
    seen={tuple(map(int,v2)):(v,[])};pending=[tuple(map(int,v2))]
    while pending:
        key=pending.pop();w,word=seen[key]
        for g,S in enumerate(d['actions']):
            new=S*w;k=tuple(int(x)%2 for x in new)
            assert new*Q*new==24 and new[127:]==0
            if k not in seen:seen[k]=(new,word+[g]);pending.append(k)
    orbit=[]
    for key,(w,word) in sorted(seen.items()):
        address=matrix(GF(2),L).solve_right(vector(GF(2),key))
        assert address[:12]==0
        assert d['B'].augment(matrix(GF(2),175,1,list(key))).rank()==49
        orbit.append({'full_parity_hex':binary_hex(key),'native_123_address_hex':binary_hex(address),
                      'twice_half_vector':list(map(int,w)),'native_word':word,'minimum':6})
    f=lambda n:dict(sorted(Counter(map(int,n)).items()))
    out={'schema':'Theory310NativeResidual-v1','producer':pin('apoly/theory310_residual.py'),
      'inputs':[pin('theory305-integral.json'),pin('theory306-integral.json')],
      'coefficient':'Z/Q; parity F2','receiver':'actual-octic-175-native-lattice',
      'orthogonal_split':{'ambient_rank':175,'residual_rank':127,'frame_rank':48,
        'integer_gluing_group':[2]*4,'index':16,'projector_denominator':2,
        'residual_gram_smith_multiplicities':f(K.elementary_divisors()),
        'residual_gram_determinant':str(K.det()),'frame_tail_basis':pack(tails),
        'norm_identity':'Q[(a,w)]=K[a+K^-1 B w]+16||w||²',
        'finite_coupling':'syndrome H(w mod2); residual projection class [K^-1 B w] mod Z^127'},
      'minimum_six':{'twice_half_vector':list(map(int,v)),'native_123_address_hex':binary_hex(full),
        'full_parity_hex':binary_hex(v2),'outside_frame':True,'tail':[0]*48,
        'exact_norm':6,'even_radical_extension_verified':True,
        'LLL_unimodular_change':pack(U),'transformed_parity':parity,
        'exact_enumeration':low,'orbit_size':len(orbit),'orbit':orbit},
      'incomplete_control':{'description':'separate rank127 zero-tail superlattice enumeration through4',
        'complete':False,'nodes':50000,'minimum_claim':False,
        'purpose':'incomplete universal search is not used for this particular complete coset proof'},
      'remaining_debt':['all other nonframe coset minima','global zero-tail minimum','effectivity and ambient cycle saturation'],
      'automatic_promotions':0}
    install('theory310-residual.json',json_data(out))
    print('PASS actual nonframe minimum6 orbit',len(orbit),'exact nodes',low['nodes'],flush=True)
    return out

if __name__=='__main__':build()
