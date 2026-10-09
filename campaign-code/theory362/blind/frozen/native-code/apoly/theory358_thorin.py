"""Certified rational quadrature on the actual finite Thorin measure.

The atomic Thorin approximation is not an atomic approximation of its
infinitely divisible law. Every interval encloses the actual integral.
"""
from fractions import Fraction as Q
from math import isqrt

INPUT_SORT = "Theory358ThorinQuadratureInput"
OUTPUT_SORT = "Theory358ThorinQuadratureConstruction"
PRECISION = 10**12


def down(x):
    return Q((x.numerator*PRECISION)//x.denominator, PRECISION)


def up(x):
    return -down(-x)


def exp_negative(x):
    if x < 0 or x > 20:
        raise ValueError("bounded positive exponential argument")
    n = 80
    term = total = Q(1)
    for k in range(1, n+1):
        term *= x/k
        total += term
    tail = term*x/(n+1)/(1-x/(n+2))
    return down(1/(total+tail)), up(1/total)


def log_unit(x):
    y = (x-1)/(x+1)
    if not 0 <= y <= Q(1, 3):
        raise ValueError("unit logarithm range")
    total = Q(0)
    power = y
    for k in range(40):
        total += 2*power/(2*k+1)
        power *= y*y
    tail = 2*power/(81*(1-y*y))
    return down(total), up(total+tail)


def logarithm(x):
    if x < 1 or x > 10**8:
        raise ValueError("positive bounded logarithm ratio")
    k = 0
    while x >= 2:
        x /= 2
        k += 1
    lo, hi = log_unit(x)
    l2, u2 = log_unit(Q(2))
    return down(lo+k*l2), up(hi+k*u2)


def fixture():
    return dict(schema="Theory358ThorinQuadratureInput-v1", a="1", cells=64,
                near_zero="1/64", tail="8", automatic_promotions=0)


def receive_packet(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError("literal Thorin quadrature packet")
    if (packet["schema"] != fixture()["schema"]
            or type(packet["automatic_promotions"]) is not int
            or packet["automatic_promotions"] != 0):
        raise ValueError("schema and exact zero automatic promotions")
    numbers = []
    for key in ("a", "near_zero", "tail"):
        text = packet[key]
        if type(text) is not str or len(text) > 32:
            raise ValueError("bounded canonical positive rational")
        value = Q(text)
        if str(value) != text or value <= 0 or max(abs(value.numerator),value.denominator)>10**6:
            raise ValueError("bounded canonical positive rational")
        numbers.append(value)
    a, eta, radius = numbers
    n = packet["cells"]
    if (type(n) is not int or not 8 <= n <= 512 or not eta < radius <= 12
            or a > 100 or 1+a/eta**2 > 10**8):
        raise ValueError("finite cells, tail and logarithmic resource guards")
    scale = 10**8
    s0 = Q(isqrt(3*scale**2),scale)
    s1 = s0+Q(1,scale)
    c0,c1,b0,b1 = s0/8,s1/8,s0/2,s1/2
    h = (radius-eta)/n
    psi_lo = psi_hi = Q(0)
    atoms = []
    for i in range(n):
        left,right = eta+i*h,eta+(i+1)*h
        elo,_ = exp_negative(b1*right)
        _,ehi = exp_negative(b0*left)
        llo,_ = logarithm(1+a/right**2)
        _,lhi = logarithm(1+a/left**2)
        psi_lo += 2*c0*h*elo*llo
        psi_hi += 2*c1*h*ehi*lhi
        atoms.append(dict(lambda_node=str(((left+right)/2)**2),
                          mass_interval=[str(down(2*c0*h*elo)),str(up(2*c1*h*ehi))]))
    _,near_log = logarithm(1+a/eta**2)
    zero_error = 2*c1*eta*(near_log+2)
    _,tail_exp = exp_negative(b0*radius)
    tail_error = 2*c1*a*tail_exp/(b0*radius**2)
    psi_hi += zero_error+tail_error
    # Psi' is nonsingular at zero: monotone rectangles on [0,R].
    width = radius/n
    prime_lo=prime_hi=Q(0)
    for i in range(n):
        left,right = i*width,(i+1)*width
        elo,_ = exp_negative(b1*right)
        _,ehi = exp_negative(b0*left)
        prime_lo += 2*c0*width*elo/(a+right**2)
        prime_hi += 2*c1*width*ehi/(a+left**2)
    prime_tail = 2*c1*tail_exp/(b0*(a+radius**2))
    prime_hi += prime_tail
    construction=dict(a=str(a), Psi_interval=[str(down(psi_lo)),str(up(psi_hi))],
        Psi_prime_interval=[str(down(prime_lo)),str(up(prime_hi))],
        Thorin_atoms=atoms, near_zero_error=str(up(zero_error)), tail_error=str(up(tail_error)),
        prime_tail_error=str(up(prime_tail)), sqrt3_interval=[str(s0),str(s1)],
        measure="actual nu(dlambda)=c exp(-sqrt3 sqrt(lambda)/2) dlambda/sqrt(lambda)",
        total_Thorin_mass="1/2", law_atomic_masses_supplied=False,
        first_moment_of_law_required=False, broad_Stein_chart_adapter_supplied=False)
    return dict(accepted=True,automatic_promotions=0,
        analysis=dict(result=dict(output_sort=OUTPUT_SORT,
            authority="rational enclosures with written integral monotonicity and tail bounds",
            construction=construction)))
