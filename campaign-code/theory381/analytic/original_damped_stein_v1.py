"""Certified original exp(-x) Thorin Laplace jets and damped Stein Grams.
Composite midpoint with analytic second-derivative and both-tail error bounds.
"""
from pathlib import Path
from fractions import Fraction as Q
from sage.all import RealIntervalField, QQ
import argparse,json,runpy
ROOT=Path(__file__).resolve().parents[3]
q=runpy.run_path(str(ROOT/'campaign-code/theory380/review-analytic/gamma_fixed_bits_v2.py'))['q']
R=RealIntervalField(160)
def ri(x):return R(QQ(x.numerator)/x.denominator)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def jet(s,u,n,cut):
    # Dyadic positive partition; last endpoint 32. No singular node evaluated.
    epsilon=Q(1,2**cut); x=epsilon; sums=[R(0),R(0),R(0)]; errors=[R(0),R(0),R(0)]; c=Q(4,3); A=Q(3,4)*s
    while x<32:
        end=min(2*x,Q(32)); h=(end-x)/n
        for i in range(n):
            l=x+i*h; r=l+h; m=(l+r)/2; den=s+c*l*l; dm=ri(s+c*m*m); em=(-ri(m)).exp(); el=(-ri(l)).exp()
            vals=[em*(1+ri(A)/(ri(m)**2)).log(),em/dm,em/dm**2]
            M0=el*((1+ri(A)/(ri(l)**2)).log()+ri(4/l+6/(l*l)))
            M1=el*ri(1/den+4*c*r/den**2+2*c/den**2+8*c*c*r*r/den**3)
            M2=el*ri(1/den**2+8*c*r/den**3+4*c/den**3+24*c*c*r*r/den**4)
            for j,M in enumerate((M0,M1,M2)):
                sums[j]+=ri(h)*vals[j]/2;errors[j]+=ri(h**3)*M/48
        x=end
    z=ri(epsilon);e32=(-R(32)).exp(); ss=ri(s); uu=ri(u)
    tails=[z*((1+ri(A)/(z*z)).log()+2)/2+ri(A)*e32/(2*32**2),z/(2*ss)+e32/(2*(ss+R(4)/3*32**2)),z/(2*ss**2)+e32/(2*(ss+R(4)/3*32**2)**2)]
    out=[]
    for j in range(3):
        lo=(sums[j]-errors[j]).lower();hi=(sums[j]+errors[j]+tails[j]).upper()
        out.append(uu*R(max(0,lo),hi))
    return out

def run(d):
    if not isinstance(d,dict) or set(d)!={'schema','clock','observers','subdivisions','cutoff_bits'} or d['schema']!='Theory381OriginalDampedSteinInput-v1':raise ValueError('schema')
    u=q(d['clock']);obs=d['observers'];n=d['subdivisions'];cut=d['cutoff_bits']
    if not isinstance(obs,list) or not 1<=len(obs)<=6:raise ValueError('observer count')
    cs=[q(x) for x in obs]
    if not Q(1,64)<=u<=16 or not all(Q(1,64)<=x<=64 for x in cs) or len(set(cs))!=len(cs):raise ValueError('positive damping/clock and distinct observers')
    if isinstance(n,bool) or not isinstance(n,int) or not 8<=n<=128 or isinstance(cut,bool) or not isinstance(cut,int) or not 8<=cut<=32:raise ValueError('resource range')
    args=sorted(set(cs+[c+d for c in cs for d in cs])); js={s:jet(s,u,n,cut) for s in args}; fs={s:(-js[s][0]).exp() for s in args}; gram=[]
    for c in cs:
        row=[]
        for d0 in cs:
            s=c+d0;k=js[s][1]; ell=js[s][2]
            row.append(enc(fs[s]*((k-js[c][1])*(k-js[d0][1])+ell)))
        gram.append(row)
    return {'schema':'Theory381OriginalDampedSteinOutput-v1','status':'checked-original-law-enclosures','clock':str(u),'observers':[str(x) for x in cs],'laplace_jets':[{'s':str(s),'u_Psi':enc(js[s][0]),'k':enc(js[s][1]),'minus_k_prime':enc(js[s][2]),'F':enc(fs[s])} for s in args],'gram_intervals':gram,'interpretation':'same-sample L2 Gram of centered damped features; PSD by integral representation, not interval entry signs','original_thorin':'(1/2) exp(-x) dx at rate 4 x^2/3','maximum_entry_width':str(max(Q(v[1])-Q(v[0]) for row in gram for v in row)),'undamped_mean':'infinite','fox_h_parameters_supplied':False,'native_ports':0,'automatic_promotions':0}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
    try:
        path=Path(args.input)
        if path.stat().st_size>100000:raise ValueError('input byte bound')
        result=run(json.loads(path.read_text()))
    except (ValueError,KeyError,TypeError,ZeroDivisionError) as e:
        print(json.dumps({'schema':'Theory381OriginalDampedSteinOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
    print(json.dumps(result,indent=2))
