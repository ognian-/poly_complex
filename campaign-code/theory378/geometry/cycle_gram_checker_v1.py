"""Bounded exact rational coordinates from supplied cycle Gram pairings.

Pure Python CLI: python FILE INPUT.json. Supplied cycles, Poincare perfection,
spanning and full integral/Chow lattice identification remain manual premises.
"""
from fractions import Fraction
from pathlib import Path
import argparse,json,re,math

def q(x):
    if type(x)is int:
        if abs(x).bit_length()>512:raise ValueError('Bit limit')
        return Fraction(x)
    if type(x)is not str or len(x)>200 or not re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',x):raise ValueError('Strict rational required')
    y=Fraction(x)
    if max(abs(y.numerator).bit_length(),y.denominator.bit_length())>512:raise ValueError('Bit limit')
    return y

def check(d):
    if type(d)is not dict or d.get('schema')!='SuppliedCycleGramInput-v1':raise ValueError('Schema')
    a=d.get('gram');b=d.get('target_pairings')
    if type(a)is not list or not 1<=len(a)<=32 or type(b)is not list or len(b)!=len(a):raise ValueError('Dimensions')
    n=len(a)
    if any(type(r)is not list or len(r)!=n for r in a):raise ValueError('Square Gram required')
    G=[[q(x)for x in r]for r in a];v=[q(x)for x in b]
    if any(G[i][j]!=G[j][i]for i in range(n)for j in range(n)):raise ValueError('Symmetric even-degree cycle Gram required')
    A=[r[:]+[x]for r,x in zip(G,v)];det=Fraction(1)
    for k in range(n):
        p=next((i for i in range(k,n)if A[i][k]),None)
        if p is None:raise ValueError('Singular Gram: uniqueness/spanning cannot be inferred')
        if p!=k:A[p],A[k]=A[k],A[p];det=-det
        z=A[k][k];det*=z;A[k]=[x/z for x in A[k]]
        for i in range(n):
            if i!=k:
                z=A[i][k];A[i]=[x-z*y for x,y in zip(A[i],A[k])]
    x=[r[-1]for r in A]
    assert all(sum(G[i][j]*x[j]for j in range(n))==v[i]for i in range(n))
    denom=math.lcm(*(y.denominator for y in x))
    return dict(schema='SuppliedCycleGramResult-v1',status='ARITHMETIC-PASS',coordinates=list(map(str,x)),determinant=str(det),least_common_coordinate_denominator=denom,reconstructed_coordinates_integral=denom==1,target_in_supplied_integer_span_conditional_on_spanning=denom==1,full_lattice_saturation_claimed=False,cycle_existence_verified=False,Chow_equality_claimed=False,cohomological_membership_requires_supplied_spanning_premise=True,automatic_promotions=0,native_ports=0)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input');a=p.parse_args()
    try:
        raw=Path(a.input).read_bytes()
        if len(raw)>1000000:raise ValueError('Input byte limit')
        result=check(json.loads(raw))
    except (ValueError, OSError, TypeError) as error:
        print(json.dumps(dict(schema='SuppliedCycleGramResult-v1',status='rejected',reason=str(error),automatic_promotions=0),sort_keys=True))
        raise SystemExit(2)
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
