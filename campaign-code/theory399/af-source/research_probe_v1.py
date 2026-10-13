"""Current execution of changed receiver controls and rigorous block tails."""
from sage.all import QQ, RealIntervalField, ZZ
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0,str(HERE))
import boundary_service_v1 as bd
import block_spectral_service_v1 as sp


def pin(path):
    b=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())


def rejects(fn,p):
    try:fn(p)
    except ValueError as e:return dict(input=p,rejected=str(e))
    raise AssertionError('Hostile input accepted')


def scalar_average(k,x):
    values=F(0)
    for letters in product(bd.LETTERS,repeat=k):
        g=bd.reduce_word(''.join(letters))
        values += F(bd.reduce_word(bd.inverse(g)+x).startswith('a'))-F(1,4)
    return values/F(4**k)


def main():
    inputs=[bd.request(g,n,g[0])for g in bd.LETTERS for n in [2,4,6]]
    inputs += [bd.request('ab',4,'ab'),bd.request('Aba',3,'Ab'),bd.request('bAB',3,'a'),bd.request('ababa',2,'a')]
    boundary=[bd.evaluate(p)for p in inputs]
    rn_cocycle=0
    for g,h in [('a','b'),('ab','BA'),('Ab','ba')]:
        gh=bd.reduce_word(g+h)
        for x in bd.words(7):
            assert bd.derivative(gh,x)==bd.derivative(g,x)*bd.derivative(h,bd.reduce_word(bd.inverse(g)+x))
            rn_cocycle+=1
    stationary=[]
    for x in bd.words(3):
        density=sum(bd.derivative(s,x)for s in bd.LETTERS)/4
        assert density==1
        stationary.append(dict(cylinder=x,density=str(density)))
    no_finite_erasure=[]
    for k in range(1,6):
        x='a'*(k+2)
        y='a'*k+'bb'
        a,b=scalar_average(k,x),scalar_average(k,y)
        assert a-b==F(1,4**k)
        no_finite_erasure.append(dict(steps=k,ray_prefix_1=x,ray_prefix_2=y,
                                     value_1=str(a),value_2=str(b),difference=str(a-b)))
    def average_cylinder(w,x):
        return sum(F(bd.reduce_word(bd.inverse(s)+x).startswith(w))for s in bd.LETTERS)/4
    pair_left=sum(bd.cylinder_mass(x)*F(x.startswith('a'))*average_cylinder('aa',x)for x in bd.words(4))
    pair_right=sum(bd.cylinder_mass(x)*average_cylinder('a',x)*F(x.startswith('aa'))for x in bd.words(4))
    assert (pair_left,pair_right)==(F(5,72),F(1,24))
    # An explicitly wrong RN orientation fails on [a]: 3/4 !=1/12.
    wrong_density=F(1,3)*F(1,4)
    assert wrong_density!=F(boundary[0]['pushforward_cylinder_mass'])
    boundary_hostile=[]
    for change in [dict(word='aA'),dict(prefix_length=True),dict(density_convention='pullback-at-source'),dict(receiver='original-unital-simple-PF-AF'),dict(extra='not-allowed')]:
        p=bd.request();p.update(change);boundary_hostile.append(rejects(bd.evaluate,p))
    expected=bd.evaluate(bd.request('a',4,'a'))
    assert expected['pushforward_cylinder_mass']=='3/4'
    assert expected['expectation_after_beta_g']=='1/12'
    assert expected['scalar_expectation_equivariance_defect']=='-1/6'
    boundary_result=dict(schema='Theory399BoundaryAFProbe-v1',outputs=boundary,hostile=boundary_hostile,
        exact_density_cocycle_cylinders=rn_cocycle,stationary_density_partition=stationary,
        finite_memory_hostile=no_finite_erasure,
        stationary_not_selfadjoint=dict(first_cylinder='a',second_cylinder='aa',
            inner_first_Tsecond=str(pair_left),inner_Tfirst_second=str(pair_right),difference=str(pair_left-pair_right)),
        wrong_density_orientation=dict(wrong_mass=str(wrong_density),correct_pushforward_mass='3/4',rejected=True),
        all_original_parents_pending=True,automatic_promotions=0,native_composition=False)
    (HERE/'boundary-probe-v1.json').write_text(json.dumps(boundary_result,indent=2,sort_keys=True)+'\n')
    spectral_requests=[sp.request('heat','1/1000'),sp.request('heat','1/1000000',2,'3/2'),
                       sp.request('heat','1/1000000000000',3,'2/3'),
                       sp.request('zeta-real','3'),sp.request('zeta-real','5/2',2,'3/2'),
                       sp.request('zeta-real','9/4',4,'2/3')]
    values=[sp.evaluate(p)for p in spectral_requests]
    # Independent fine-level dimensions from the inherited fifteen explicit rows.
    I=RealIntervalField(512)
    inherited=json.loads((ROOT/'campaign-code/theory398/root/af-block-form-v1.json').read_text())['rows']
    reconstructions=[]
    for p,result in zip(spectral_requests[:3],values[:3]):
        h,q,t=p['block_group_size'],QQ(p['spectral_scale']),QQ(p['argument'])
        total=I(314568)*(-I(4*q*t)).exp()
        max_groups=len(inherited)//h
        for j in range(max_groups):
            group=inherited[j*h:(j+1)*h]
            mu=q*QQ(group[-1]['block_eigenvalue'])
            for n in range(group[0]['previous_end'],group[-1]['end']):
                # Original two-detail multiplicities, independently of telescope.
                total += I(419004*(3+32)*36**n)*(-I(t*mu)).exp()
        outer=I(*[QQ(x)for x in result['value_interval']])
        assert outer.overlaps(total)
        reconstructions.append(dict(request=p,fine_level_groups=max_groups,overlap=True,
            independently_summed_detail_multiplicities='419004*(3+32)*36^n'))
    # Integer exponent permits independent exact rational partial sum and tail.
    exact=QQ(314568)/4**3
    exact_rows=list(sp.blocks(21))
    for row in exact_rows[:20]:exact += row['multiplicity']/row['eigenvalue']**3
    tail=QQ(186224)/exact_rows[20]['eigenvalue']/(1-QQ(1)/6)
    assert I(exact,exact+tail).overlaps(I(*[QQ(x)for x in values[3]['value_interval']]))
    reconstructions.append(dict(argument='3',exact_rational_terms=20,overlap=True,tail_bound=str(tail)))
    # Phase samples certify finite values only; the all-scale proof is separate.
    phases=[]
    rows=list(sp.blocks(9))
    for j in range(8):
        mu,nxt=rows[j]['eigenvalue'],rows[j+1]['eigenvalue']
        peak_time=2/mu
        midpoint_time=QQ(1)/isqrt(int(mu*nxt))
        vals=[]
        for label,t in [('peak',peak_time),('gap',midpoint_time)]:
            out=sp.evaluate(sp.request('heat',str(t)))
            interval=I(*[QQ(x)for x in out['value_interval']])*t*t
            vals.append(dict(phase=label,time=str(t),scaled_heat=str(interval),
                             scaled_interval=[str(interval.lower().exact_rational()),str(interval.upper().exact_rational())],
                             certified_terms=out['series_terms']))
        phases.append(dict(block=j+1,end=rows[j]['end'],gap_ratio=str(nxt/mu),values=vals))
    hostile=[]
    for change in [dict(argument='0'),dict(argument='-1'),dict(trace='normalized-PF-state'),
                   dict(block_group_size=True),dict(spectral_scale='0'),dict(extra=1),
                   dict(mode='zeta-real',argument='2'),dict(mode='zeta-real',argument='3',term_budget=1),
                   dict(trace='boundary-amplified-Hilbert-trace'),dict(mode='meromorphic-zeta')]:
        p=sp.request();p.update(change);hostile.append(rejects(sp.evaluate,p))
    result=dict(schema='Theory399BlockSpectrumProbe-v1', outputs=values,hostile=hostile,
                independent_reconstructions=reconstructions,phase_samples=phases,
                asymptotic_constant='94275900/529',asymptotic_limsup='(94275900/529)*4/exp(2)',
                service_guard='Positive Hilbert heat trace and real zeta in[9/4,8], whole inherited block coarsenings1..4, scales[1/100,100].',
                automatic_promotions=0,native_composition=False)
    (HERE/'block-spectrum-probe-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True,default=str)+'\n')
    invocation=dict(schema='Theory399AFSourceCurrentExecution-v1',
        invocation='/home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python /home/ogi-agent/github/poly_complex/campaign-code/theory399/af-source/research_probe_v1.py',
        source_freeze=pin('campaign-code/theory399/af-source/source-windows-v1.json'),
        proposal=pin('campaign-code/theory399/af-source/question-proposal-v1.json'),
        scripts=[pin('campaign-code/theory399/af-source/'+x)for x in ['boundary_service_v1.py','block_spectral_service_v1.py','research_probe_v1.py']],
        outputs=[pin('campaign-code/theory399/af-source/'+x)for x in ['boundary-probe-v1.json','block-spectrum-probe-v1.json']],
        counts=dict(boundary_requests=len(boundary),boundary_hostile=len(boundary_hostile),
                    rn_cocycle_cylinders=rn_cocycle,stationary_cells=len(stationary),finite_erasure_hostile=len(no_finite_erasure),
                    spectral_requests=len(values),spectral_hostile=len(hostile),independent_reconstructions=len(reconstructions),
                    certified_phase_values=16),
        status='pass',automatic_promotions=0,native_composition=False)
    (HERE/'current-execution-v1.json').write_text(json.dumps(invocation,indent=2,sort_keys=True)+'\n')
    print(json.dumps(invocation['counts'],sort_keys=True))


if __name__=='__main__':main()
