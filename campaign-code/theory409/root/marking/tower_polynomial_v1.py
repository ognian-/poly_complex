"""Small exact polynomial kernels avoiding unsupported Singular tower coercion."""
def divide(f, divisor):
    R=f.parent();q=R(0);rem=R(0);lc=divisor.leading_coefficient();ed=tuple(divisor.leading_monomial().exponents()[0])
    original=f
    while f:
        ef=tuple(f.leading_monomial().exponents()[0]);a=f.leading_coefficient()
        if all(x>=y for x,y in zip(ef,ed)):
            term=R(a/lc)
            for x,e in zip(R.gens(),[x-y for x,y in zip(ef,ed)]):term*=x**e
            q+=term;f-=term*divisor
        else:
            term=f.leading_term();rem+=term;f-=term
    assert original==q*divisor+rem
    return q,rem

def det3(rows):
    a,b,c=rows
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
