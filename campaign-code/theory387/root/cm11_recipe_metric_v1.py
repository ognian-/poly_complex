"""Actual integral CM11 divisor recipes -> Rosati metric -> exact profile.

The fixed recipe basis is geometric over F243. User-supplied metrics, descent,
effectivity, integral saturation and characteristic-zero lifts are not inputs.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,signal
from sage.all import QQ,matrix
from metric_profile_service_v1 import need,no_duplicates,profile,encode

ROOT=Path(__file__).resolve().parents[3]
SOURCE='campaign-code/theory387/geometry/CM11-special-orbits-v1.json'
SOURCE_SHA='22a97a976cee84d14808ee3a2de61dd0da5e551bbf3a03a86080ee047a9cd999'

def construct(z):
    need(type(z) is dict and set(z)=={'schema','field','basis','divisors','simplices'},'exact divisor-recipe fields')
    need(z['schema']=='CM11IntegralDivisorMetricInput-v1','literal CM11 schema')
    need(z['field']=='F243' and z['basis']=='t387-CM11-25-integral-recipes','fixed geometric field and recipe marking')
    rows=z['divisors']
    need(type(rows) is list and 2<=len(rows)<=32,'2..32 actual divisor recipes')
    need(all(type(r) is list and len(r)==25 for r in rows),'25 coefficients per recipe')
    need(all(type(x) is int and abs(x)<=65535 for r in rows for x in r),'literal signed integral coefficients of magnitude<=65535')
    raw=(ROOT/SOURCE).read_bytes();need(sha256(raw).hexdigest()==SOURCE_SHA,'frozen geometric producer changed')
    source=json.loads(raw);G=matrix(QQ,source['rosati_gram']);T=matrix(QQ,source['galois_matrix'])
    need(T**5==1 and T*G*T.transpose()==G,'marked Galois metric identity')
    U=matrix(QQ,rows)
    result=profile(dict(schema='ExactMetricPointsInput-v1',points=rows,
        metric=dict(kind='matrix',matrix=source['rosati_gram']),simplices=z['simplices']))
    return dict(schema='CM11IntegralDivisorMetricResult-v1',status='checked',automatic_promotions=0,
        receiver='Jac(y^2=x^11-1) over F243',geometric_producer=dict(path=SOURCE,sha256=SOURCE_SHA),
        recipe_basis=source['divisor_labels'],recipe_coefficients=rows,
        galois_transported_recipes=encode(U*T),rosati_pairings=encode(U*G*U.transpose()),
        profile=result,local_checked_composition=True,native_composable=False,native_source_port=False,
        construction='Signed integral combinations of actual divisor pullback recipes; Rosati trace metric then exact Cayley-Menger/Gram profile.',
        retained_guards=['This basis spans rational NS but full integral NS saturation is not certified.',
            'Positive Rosati metric differs from the indefinite intersection pairing.',
            'No effectivity, Chow descent, characteristic-zero lift or rational H1 map is inferred.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('180second execution bound')));signal.alarm(180)
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=4_000_000,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        out=construct(z);out['input_sha256']=sha256(raw).hexdigest();print(json.dumps(out,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()
