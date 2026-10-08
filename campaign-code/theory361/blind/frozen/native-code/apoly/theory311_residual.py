"""Five new native orbit minima, exact exclusion and full address transport."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory308_integral import receiver
from theory307_integral import rational_ldl,exact_coset_enumeration,binary_hex
from theory304_lattice import unpack_matrix
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    from sage.all import ZZ,GF,matrix,vector
    d=receiver();Q,L=d['Q'],d['L'];L2=matrix(GF(2),L)
    previous=json.loads((ROOT/'theory310-residual.json').read_text())
    U=matrix(ZZ,unpack_matrix(previous['minimum_six']['LLL_unimodular_change']))
    assert abs(U.det())==1
    G=U.transpose()*Q*U;ld=rational_ldl(G)
    half_basis=(2*matrix.identity(ZZ,175)).stack(matrix(ZZ,L[:,12:].transpose())).row_module().basis_matrix()
    hg=half_basis*Q*half_basis.transpose()/4
    assert hg.denominator()==1 and all(x%2==0 for x in hg.diagonal())
    old={r['full_parity_hex'] for r in previous['minimum_six']['orbit']};seen=set(old);orbits=[]
    candidates=json.loads((ROOT/'theory311-residual-exploration.json').read_text())['candidates']
    for c in candidates:
        if c['LLL_row'] not in (1,9,11,12,14):continue
        w=vector(ZZ,c['witness']);norm=int(w*Q*w/4);parity=[int(x)%2 for x in U.inverse()*w]
        bound=norm-2;exclusion=exact_coset_enumeration(G,parity,bound,node_limit=100000,decomposition=ld)
        assert exclusion['complete'] and exclusion['negative_answer_certified']
        assert not exclusion['vectors_twice']
        start=binary_hex(w);orbit={start:(w,[])};queue=[start]
        while queue:
            key=queue.pop();x,word=orbit[key]
            for g,S in enumerate(d['actions']):
                y=S*x;k=binary_hex(y)
                if k not in orbit:orbit[k]=(y,word+[g]);queue.append(k)
        rows=[]
        for key,(x,word) in sorted(orbit.items()):
            assert key not in seen and key!='0x0';seen.add(key)
            address=L2.solve_right(vector(GF(2),x));assert address[:12]==0
            assert x[127:]==0 and x*Q*x==4*norm
            assert d['B'].augment(matrix(GF(2),175,1,list(vector(GF(2),x)))).rank()==49
            rows.append({'full_parity_hex':key,'native_123_address_hex':binary_hex(address),
              'twice_half_vector':list(map(int,x)),'generator_word':word,'minimum':norm})
        orbits.append({'seed_LLL_row':c['LLL_row'],'seed_twice_half_vector':list(map(int,w)),
          'transformed_parity':parity,'minimum':norm,'exact_lower_exclusion':exclusion,
          'orbit_size':len(rows),'orbit':rows})
        print('PROVED orbit',c['LLL_row'],norm,len(rows),exclusion['nodes'],flush=True)
    assert sum(r['orbit_size'] for r in orbits if r['minimum']==6)==36
    assert sum(r['orbit_size'] for r in orbits if r['minimum']==8)==48
    packet={'schema':'Theory311NativeResidual-v1','producer':pin('apoly/theory311_residual.py'),
      'inputs':[pin(p) for p in ['theory305-integral.json','theory306-integral.json','theory310-residual.json',
       'theory310-proof-dependencies.json','theory311-residual-exploration.json','theory311-residual-stratum-exploration.json']],
      'receiver':'actual-octic-175-native-lattice','coefficient':'Z/Q; parity F2',
      'even_radical_extension_checked':True,'unimodular_LLL_source':'theory310-residual.json',
      'orbits':orbits,'new_minimum_six_classes':36,'new_minimum_eight_classes':48,
      'cumulative_minimum_six_zero_tail_classes':48,'cumulative_registered_zero_tail_classes':96,
      'disjoint_from_old_twelve':True,'all_outside_frame':True,
      'remaining':['three selected norm10 candidates with incomplete30000-node exclusions',
        'all unregistered native parity classes','global zero-tail minimum','cycle effectivity and integral saturation'],
      'automatic_promotions':0}
    install('theory311-residual.json',json_data(packet));return packet
if __name__=='__main__':build()
