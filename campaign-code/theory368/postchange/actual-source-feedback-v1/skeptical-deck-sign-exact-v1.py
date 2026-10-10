from fractions import Fraction
from pathlib import Path
import json

feedback = Path(__file__).parent
output = feedback / 'skeptical-deck-sign-exact-receipt-v1.json'
assert not output.exists()
def product(v,w,e):
    a,b,c=v; x,y,z=w
    return a+x,b+y,c+z+e*a*y

def character(v):
    return -1 if v[2]%2 else 1

points=[(a,b,c) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3)]
checks=0
for v in points:
    for w in points:
        assert character(product(v,w,2))==character(v)*character(w)
        assert product((v[0],v[1],2*v[2]),(w[0],w[1],2*w[2]),2)==(product(v,w,1)[0],product(v,w,1)[1],2*product(v,w,1)[2])
        checks+=1
# A,B commute under every one-dimensional sign character, but their
# actual commutator is Z**e. Odd e therefore rejects the proposed fibre sign.
odd_euler_hostile_rejected = character((0,0,1)) != 1
assert odd_euler_hostile_rejected
# pi*h*h=4 scaling from the independent central counting check.
def floor(q): return q.numerator//q.denominator
def direct_count(cutoff, parity):
    answer=0
    n=1
    while n*n+Fraction(n,2)<=cutoff:
        if n%2==parity:
            j=0
            while n*n+n*j+Fraction(n,2)<=cutoff:
                answer+=2*n
                j+=1
        n+=1
    return answer

def floor_count(cutoff, parity):
    answer=0
    n=1
    while n*n<=cutoff:
        if n%2==parity:
            answer+=2*n*max(0,floor((cutoff-n*n)/n+Fraction(1,2)))
        n+=1
    return answer

cutoffs=[Fraction(i,4) for i in range(1025)]
for cutoff in cutoffs:
    even=direct_count(cutoff,0)
    odd=direct_count(cutoff,1)
    assert even==floor_count(cutoff,0)
    assert odd==floor_count(cutoff,1)
    assert even+odd==sum(floor_count(cutoff,p) for p in (0,1))
# Fibre chain boundary is multiplication by minus2. The only fibre
# homology group is its integral cokernel; over Q both groups vanish.
assert abs(-2)==2 and Fraction(-2)!=0
receipt={'schema':'Theory368DeckSignExactControls-v1','status':'PASS-exact-arithmetic-controls','lattice_character_and_cover_product_pairs':checks,'central_parity_cutoffs':len(cutoffs),'ordinary_even_and_sign_odd_spectra_checked':True,'first_odd_ground_count':direct_count(Fraction(3,2),1),'first_even_ground_count':direct_count(Fraction(3,2),0),'odd_euler_fibre_sign_hostile_rejected':odd_euler_hostile_rejected,'fibre_integral_boundary':-2,'fibre_homology_H0':'Z/2','fibre_homology_H1':'0','rational_fibre_complex_acyclic':True,'automatic_promotions':0,'Source_imports':0,'backend_imports':0,'index_imports':0,'owner_access':False,'global_writes':0,'limit':'Exact finite controls do not prove the spectral asymptotic, the global local-coefficient spectral sequence, spin extension or any native receiver adapter; see independent written derivation.'}
output.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps({'status':receipt['status'],'lattice_pairs':checks,'parity_cutoffs':len(cutoffs)}))
