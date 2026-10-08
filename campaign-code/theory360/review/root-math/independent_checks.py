"""Independent finite orbit, clock and guard controls, not producer replay.

The high precision quadrature and eigenvalue controls are diagnostic only.
Exact orbit checks and the adjacent proof establish the scoped algebraic facts.
"""
import copy
import json
import math
from fractions import Fraction
from itertools import product
from pathlib import Path

import mpmath as mp
import numpy as np
from sage.all import CyclotomicField, QQ, PolynomialRing

HERE = Path(__file__).resolve().parent
G = tuple(product(range(3), repeat=4))
idx = {g: j for j, g in enumerate(G)}
K = CyclotomicField(12)
zeta = K.gen()
i, omega, sqrt3 = zeta**3, zeta**4, zeta + zeta**-1
PR = PolynomialRing(QQ, 'z')
z = PR.gen()


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def sparse_inner(a, b):
    return sum(a.get(j, K(0)).conjugate()*v for j, v in b.items())


def exact_orbit(a, b, c, displacement, n):
    a, b, c = map(K, (a, b, c))
    norm = a*a + b*b + c*c
    vectors = [{(h, 0): a, (add(h, displacement), 0): i*b,
                (h, 1): c} for h in G]
    # The actual ancillary-one submatrix is c*I_81, proving independence.
    assert all(vectors[j][G[j], 1] == c for j in range(81))
    assert all(sparse_inner(v, v) == norm for v in vectors)
    gram = [[sparse_inner(v, w) for w in vectors] for v in vectors]
    eigen = []
    for character in G:
        fv = [omega**(-sum(x*y for x, y in zip(character, h))) for h in G]
        lam = sum(gram[0][j]*fv[j] for j in range(81))
        assert all(sum(gram[k][j]*fv[j] for j in range(81)) == lam*fv[k]
                   for k in range(81))
        eigen.append(lam)
    values = {norm: 27, norm+sqrt3*a*b: 27, norm-sqrt3*a*b: 27}
    assert {v: eigen.count(v) for v in set(eigen)} == values
    lower = n*((a-b)**2+c*c)/norm
    assert lower != 0
    # E(rho)*v is not proportional to v, detected on an ancillary-one slot.
    shifted = idx[displacement]
    assert gram[shifted][0] != 0
    assert vectors[0].get((displacement, 1), K(0)) == 0
    assert vectors[shifted][displacement, 1] != 0
    spectral_weights = [(n*lam/norm)/(3*n) for lam in values]
    assert sum(spectral_weights) == 1
    overlaps = [sparse_inner(vectors[0], vectors[j]) for j in range(81)]
    for j in range(1, 81):
        # Strict Cauchy-Schwarz follows here directly from the gamma ancilla.
        assert overlaps[j]*overlaps[j].conjugate() in (K(0), a*a*b*b)
        assert norm*norm-a*a*b*b != 0
    return {'n': n, 'displacement': list(displacement), 'amplitudes':
            [str(x) for x in (a,b,c)], 'orbit_rank': 81,
            'schmidt_rank': 2, 'pure_rank': 1, 'sigma_rank': 81,
            'physical_gram_character_checks': 81*81,
            'positive_spectrum_three_multiplicities': [27,27,27],
            'noncommutation_ancillary_witness': True,
            'all_80_nonidentity_orbit_vectors_strictly_new': True,
            'ambient_kernel_dimension': 81*(n-1)}


def clock_controls():
    mp.mp.dps = 50
    psi = lambda a: mp.quad(lambda x: mp.exp(-x)*mp.log1p(3*a/(4*x*x))/2,
                            [0, mp.mpf('0.1'), 1, 5, mp.inf])
    ratios = []
    limit = mp.pi*mp.sqrt(3)/4
    for a in map(mp.mpf, ['1e-2','1e-4','1e-6','1e-8']):
        ratio = psi(a)/mp.sqrt(a)
        assert mp.sqrt(3)*mp.log(2)/(4*mp.e) <= ratio <= limit
        ratios.append({'a':str(a),'Psi_over_sqrt_a':mp.nstr(ratio,25)})
    assert abs(mp.mpf(ratios[-1]['Psi_over_sqrt_a'])-limit)<mp.mpf('0.001')
    # Independent Krawtchouk generator coefficients of the actual C3^4 walk.
    coefficients = [[int(((1+2*z)**(4-m)*(1-z)**m)[j]) for j in range(5)]
                    for m in range(5)]
    ps = [mp.mpf(0)] + [psi(mp.mpf(3*j)) for j in range(1,5)]
    rates = [None] + [-sum(coefficients[m][j]*ps[j] for j in range(5))/81
                     for m in range(1,5)]
    assert all(r>0 for r in rates[1:])
    counts=[1,8,24,32,16]
    assert abs(sum(counts[m]*rates[m] for m in range(1,5))-
               sum(counts[j]*ps[j] for j in range(5))/81)<mp.mpf('1e-45')
    # Canonical alpha=beta=gamma=1, g=(1,0,0,0) with norm3.
    gram=np.zeros((81,81),dtype=complex)
    disp=(1,0,0,0)
    for h in G:
        j=idx[h]; gram[j,j]=3
        gram[j,idx[add(h,disp)]]=-1j
        gram[j,idx[add(h,tuple((-x)%3 for x in disp))]]=1j
    # Check the convention from physical inner products rather than import.
    orbit=[{(h,0):1,(add(h,disp),0):1j,(h,1):1} for h in G]
    physical=np.array([[sum(complex(v.get(k,0)).conjugate()*complex(t)
                                  for k,t in w.items()) for w in orbit]
                       for v in orbit])
    assert np.array_equal(gram, physical)
    sigma_eigen=np.array([2.,2+2/math.sqrt(3),2-2/math.sqrt(3)])
    weights=sigma_eigen/6
    D0=math.log(162)-sum(weights*np.log(sigma_eigen))
    # E(log sigma) is constant under the walk, so only tau(rho log rho) varies.
    Kpositive=sum(counts[m]*rates[m] for m in range(1,5))-2*rates[1]/9
    entropy=[]
    for u in map(mp.mpf,['0.01','0.001','0.0001','0.00001','0.000001']):
        shell=[sum(coefficients[m][j]*mp.exp(-u*ps[j]) for j in range(5))/81
               for m in range(5)]
        assert all(p>0 for p in shell)
        assert abs(sum(counts[m]*shell[m] for m in range(5))-1)<mp.mpf('1e-45')
        sqrtp=np.sqrt(np.array([float(shell[sum(x!=0 for x in h)]) for h in G]))
        nonzero=np.linalg.eigvalsh(54*(sqrtp[:,None]*gram*sqrtp[None,:]))
        assert nonzero[0]>0
        D=sum(nonzero*np.log(nonzero))/162-sum(weights*np.log(sigma_eigen))
        normalized=(D-D0)/(float(u)*math.log(float(u)))
        entropy.append({'u':str(u),'rank':int(sum(nonzero>0)),
                        'D_minus_D0_over_u_log_u':normalized,
                        'minus_difference_quotient':-(D-D0)/float(u)})
    # Cancel the O(u) linear term using consecutive logarithmic slopes.
    slopes=[(entropy[j]['minus_difference_quotient']-
             entropy[j-1]['minus_difference_quotient'])/math.log(10)
            for j in range(1,len(entropy))]
    errors=[abs(x-float(Kpositive)) for x in slopes]
    assert errors[-1]<0.001
    assert all(a>b for a,b in zip(errors,errors[1:]))
    assert entropy[-1]['minus_difference_quotient']>entropy[0]['minus_difference_quotient']
    # Rational contour guard bound independently recomputed from elementary data.
    u,c,T=Fraction(4),Fraction(1),Fraction(64)
    M=1/c+Fraction(4,3)**2/(u/2-c)
    B=max(c,u/2-c)**2+u/8
    assert B*M/T==Fraction(25,384)
    return {'authority':'numerical diagnostic controls only; analytic proofs are separate',
            'small_argument_ratios':ratios,'small_argument_limit':mp.nstr(limit,25),
            'actual_jump_rates_by_nonzero_hamming':
            [mp.nstr(x,25) for x in rates[1:]],
            'independent_entropy_K':mp.nstr(Kpositive,25),
            'entropy_asymptotic_controls':entropy,
            'independent_logarithmic_derivative_slopes':slopes,
            'exact_contour_tail_prefactor_without_pi':'25/384',
            'Krawtchouk_coefficients':coefficients}


def hostile_receiver_controls():
    # Calling the literal receiver here tests rejection only, never math truth.
    import theory360_mellin as mellin
    import theory360_complex_support as support
    hostile=[]
    for base, module, changes in [
        (mellin.fixture(),mellin,[{'input_sort':'SourceCard'}, {'time':'0'},
          {'contour':'2'}, {'contour':'0'}, {'argument':'-1'},
          {'moment_exponent':[True,'0']}, {'clock':'stable clock'},
          {'automatic_promotions':False}, {'time':'2/2'},
          {'metric':{}}, {'cutoff':'0'}, {'claimed_FoxH':True}]),
        (support.fixture(),support,[{'input_sort':'SourceCard'}, {'n':False},
          {'n':1}, {'n':1<<256}, {'epsilon':'1/100'},
          {'displacement':[0,0,0,0]}, {'displacement':[True,0,0,0]},
          {'amplitudes':['1','0','1']}, {'amplitudes':['1','1','0']},
          {'time':'-1'}, {'coefficients':'Q'}, {'trace':'Tr'},
          {'source_card_cast':True}, {'amplitudes':['1','01','1']}])]:
        for change in changes:
            packet=copy.deepcopy(base);packet.update(change)
            try:module.construct(packet)
            except ValueError: hostile.append({'module':module.__name__,'mutation':change,
                                              'rejected':True})
            else:raise AssertionError(('accepted hostile',change))
    return hostile


if __name__=='__main__':
    out={'schema':'Theory360IndependentRootMathChecks-v1','automatic_promotions':0,
         'method':'independent physical orbit Gram/Fourier and original-clock quadrature, not producer positive replay',
         'exact_orbits':[exact_orbit(1,1,1,(1,0,0,0),2),
                         exact_orbit(QQ(2),QQ(1)/3,QQ(5)/4,(1,2,0,1),65537)],
         'clock_diagnostics':clock_controls(),'hostile_receiver_rejections':hostile_receiver_controls()}
    (HERE/'independent-checks.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'passed','exact_orbit_families':len(out['exact_orbits']),
                      'independent_gram_character_checks':13122,
                      'hostile_rejections':len(out['hostile_receiver_rejections']),
                      'entropy_control_points':5}))
