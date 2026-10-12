"""Actual three-recorder product cube, retained characters and nonlinear KL."""
import gzip
import hashlib
import json
import sys
from itertools import product
from pathlib import Path
from sage.all import QQ, ZZ, matrix, vector, RealIntervalField
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory389/root'))
sys.path.insert(0,str(ROOT/'campaign-code/theory390/integral-history'))
import theory348_integral as C
from native_tag_service_v1 import execute as native_tag
from cantor_chain_service_v1 import haar,expectation
from metric_profile_service_v1 import encode
OUT=Path(__file__).with_name('experiments')


def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())


def run():
    words=['00101','101100','010110']
    runs=[native_tag(dict(schema='Theory390TagRecorderInput-v1',word=w)) for w in words]
    for i,r in enumerate(runs):
        raw=(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n').encode()
        (OUT/('tag-component-'+str(i)+'-v1.json.gz')).write_bytes(gzip.compress(raw,mtime=0))
    src=sorted(product(('0','1','e'),repeat=3),key=lambda x:(x.count('e'),x))
    si={s:i for i,s in enumerate(src)};ds=matrix(ZZ,27)
    labels=[]
    for s in src:
        axes=tuple(i for i,x in enumerate(s) if x=='e')
        o=tuple(int(x) if x!='e' else 0 for x in s)+(0,)
        labels.append((len(axes),C.cell_address(o,axes)))
        j=si[s]
        for i,x in enumerate(s):
            if x=='e':
                sign=(-1)**s[:i].count('e')
                for endpoint,c in [('0',-sign),('1',sign)]:
                    q=list(s);q[i]=endpoint;ds[si[tuple(q)],j]+=c
    target=sorted(labels);ti={s:i for i,s in enumerate(target)}
    F=matrix(ZZ,27,27,lambda i,j:int(i==ti[labels[j]]));D=matrix(ZZ,27)
    for j,(k,a) in enumerate(target):
        if k:
            for b,c in C.boundary(k,{a:1}).items():D[ti[k-1,b],j]=c
    assert F.det() in (-1,1) and D*F==F*ds and ds*ds==0
    F0=F[:8,:8];A,_,_=haar(3);W=matrix(ZZ,8,8,lambda x,y:(-1)**((x&y).bit_count()))
    mappedA=F0*A;mappedW=F0*W
    multiplication=[]
    for u in range(8):
        for v in range(8):
            lhs=vector(ZZ,[mappedW[x,u]*mappedW[x,v] for x in range(8)])
            assert lhs==mappedW.column(u^v)
            multiplication.append([u,v,u^v])
    a,b,c=QQ(2)/5,QQ(1)/3,QQ(1)/7
    density=vector(QQ,[1+a*(-1)**x+b*int(x==0)*(-1)**y+c*int(x==y==0)*(-1)**z
                       for x,y,z in product(range(2),repeat=3)])
    assert all(v>0 for v in density) and sum(density)==8
    targetdensity=F0*density;expectations=[]
    for k in range(4):
        E=expectation(3,k);Et=F0*E*F0.transpose()
        assert Et*targetdensity==F0*(E*density)
        expectations.append(Et)
    R=RealIntervalField(192)
    ent=lambda f:sum(R(x)*R(x).log() for x in f)/8
    entropy=ent(density);increments=[]
    for k in range(1,4):
        f=expectation(3,k)*density;g=expectation(3,k-1)*density
        kl=sum(R(x)*(R(x)/R(y)).log() for x,y in zip(f,g))/8
        assert (ent(f)-ent(g)-kl).contains_zero() and kl.lower()>0
        increments.append([str(kl.lower()),str(kl.upper())])
    Fent=lambda x:((1+x)*(1+x).log()+(1-x)*(1-x).log())/2
    formula=Fent(R(a))+R(1+a)/2*Fent(R(b/(1+a)))+R(1+a+b)/4*Fent(R(c/(1+a+b)))
    assert (formula-entropy).contains_zero()
    assert abs(A.det())==128 and abs(W.det())==4096
    assert abs((A.change_ring(QQ).inverse()*W).det())==32
    vertices=[dict(bits=list(bits),words=[runs[i]['output_word'] if v else words[i] for i,v in enumerate(bits)],
                   actual_vertex=list(labels[si[tuple(map(str,bits))]])) for bits in product(range(2),repeat=3)]
    return dict(schema='Theory390ActualTagCubeEntropy-v1',automatic_promotions=0,
                service=pin('campaign-code/theory390/integral-history/native_tag_service_v1.py'),
                source='Three independent complete source376 recorder states with retained history; macro arrows act on disjoint components.',
                original_receiver='Actual addressed Work2 axes0,1,2 cube',
                component_inputs=words,component_outputs=[r['output_word'] for r in runs],
                component_steps=[r['native_steps'] for r in runs],
                every_order_step_total=sum(r['native_steps'] for r in runs),
                six_orders_commute_by_disjoint_product_proof=True,
                source_boundary=encode(ds),actual_boundary=encode(D),chain_isomorphism=encode(F),
                vertices=vertices,zero_cochain_multiplication=multiplication,
                transported_haar=encode(mappedA),transported_walsh=encode(mappedW),
                haar_index='128',walsh_index='4096',relative_index='32',
                density=list(map(str,density)),target_density=list(map(str,targetdensity)),
                conditional_KL_increments=increments,
                entropy=[str(entropy.lower()),str(entropy.upper())],
                third_detail_hessian_at_c_zero=str(1/(4*(1+a+b))),
                original_physical_law_claimed=False,
                guards=['Actual source is an explicitly changed asynchronous product, not one deterministic recorder.',
                        'The positive joint density is declared on actual configurations; it is not the original geometric physical law.',
                        'Only degree-zero pointwise cup multiplication is implemented here; higher cup/A-infinity comparison remains open.',
                        'Tensor/Walsh and hierarchical Haar integral lattices differ.',
                        'No atlas-native scheduler or original ODE force map follows.'])


if __name__=='__main__':
    r=run();(OUT/'actual-tag-cube-entropy-v1.json').write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
    print(json.dumps({k:r[k] for k in ['component_steps','component_outputs','every_order_step_total','third_detail_hessian_at_c_zero']}))
