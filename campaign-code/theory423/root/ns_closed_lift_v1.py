"""Certified winding for a literal elliptic-base loop in the original C49 tower.

Run with the repository Sage runner. Interval boxes certify homotopy to the
endpoint polygons. Finite floating-point agreement alone is not used.
"""
from sage.all import QQ, ZZ, RealIntervalField, ComplexIntervalField, binomial
from pathlib import Path
import json

RF = RealIntervalField(160)
CF = ComplexIntervalField(160)
ii = CF.gen()


def values(theta, radius):
    v = RF(radius) * (CF(theta.cos()) + ii * CF(theta.sin()))
    a = 1 + 1 / v**2
    b = 1 + v**2 / 9
    assert a.real().lower() > 0 and b.real().lower() > 0
    w = 3 * v * a.sqrt() * b.sqrt()
    t = ((v**2 + 1) * w - 8 * v) / (16 * v)
    return dict(v=v, w=w, t=t, t_plus_one=t+1, two_t_plus_one=2*t+1,
                h_square=(t+1)/v, s_cube=1/t, p_cube=(2*t+1)/t)


def sign(x):
    if x.lower() > 0:
        return 1
    if x.upper() < 0:
        return -1
    raise ValueError('Undetermined strict sign')


def avoids_zero(z):
    return (z.real().lower() > 0 or z.real().upper() < 0 or
            z.imag().lower() > 0 or z.imag().upper() < 0)


def certify(radius=QQ(2), subdivisions=1024):
    ends = [values(2*RF.pi()*k/subdivisions, radius)
            for k in range(subdivisions+1)]
    keys = list(ends[0])
    winding = dict.fromkeys(keys, 0)
    # Rotate the test ray to avoid vertices on it. This is an orientation-
    # preserving real linear transformation with positive determinant.
    rotation = 1 + ii/7
    for k in range(subdivisions):
        lo = (2*RF.pi()*k/subdivisions).lower()
        hi = (2*RF.pi()*(k+1)/subdivisions).upper()
        boxes = values(RF(lo,hi), radius)
        for key in keys:
            assert avoids_zero(boxes[key]), (radius,k,key,'arc meets zero box')
            a,b = ends[k][key]*rotation, ends[k+1][key]*rotation
            sa,sb = sign(a.imag()),sign(b.imag())
            if sa != sb:
                det = a.real()*b.imag()-a.imag()*b.real()
                sd = sign(det)
                if sa < sb and sd > 0:
                    winding[key] += 1
                if sa > sb and sd < 0:
                    winding[key] -= 1
    assert winding == dict(v=1,w=1,t=2,t_plus_one=0,two_t_plus_one=2,
                           h_square=-1,s_cube=-2,p_cube=0), winding
    # Monodromy is read from the winding of each nonvanishing radical.
    deck = dict(h_mod2=winding['h_square'] % 2,
                s_mod3=winding['s_cube'] % 3,p_mod3=winding['p_cube'] % 3)
    closure = [n for n in range(1,7) if all(
        (n*deck[key]) % modulus == 0
        for key,modulus in [('h_mod2',2),('s_mod3',3),('p_mod3',3)])]
    assert closure == [6]
    return dict(radius=str(radius),subdivisions=subdivisions,
                certified_convex_arc_boxes=subdivisions*len(keys),
                windings=winding,one_turn_deck=deck,least_closing_turns=6)


def period_bound(terms):
    # Integral of dv/w on six turns is 4*pi*i*S. All coefficients positive.
    coefficients = [QQ(binomial(2*n,n)**2)/144**n for n in range(terms+1)]
    partial = sum(coefficients[:-1],QQ(0))
    tail_upper = QQ((9,8))*coefficients[-1]
    interval = 4*RF.pi()*RF(partial,partial+tail_upper)
    assert interval.lower() > 0
    return dict(terms=terms,partial_sum=str(partial),
                remaining_tail_upper=str(tail_upper),
                imaginary_period_interval=[str(interval.lower()),str(interval.upper())],
                real_period_exact=0)


def main():
    loops = [certify(r) for r in [QQ((5,3)),QQ(2),QQ((7,3))]]
    old = json.loads(Path('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json').read_text())
    rows=[]
    for b in old['blocks']:
        eps,j,k = b['epsilon'],b['s_exponent'],b['p_exponent']
        # The lifted closed cycle is the six-edge orbit of its first lift.
        exponent = (3*eps+2*j) % 6
        rows.append(dict(epsilon=eps,s_exponent=j,p_exponent=k,
                         dimension=b['dimension'],deck_exponent_mod6=exponent,
                         pairing_forced_zero=exponent!=0))
    vanished=sum(r['dimension'] for r in rows if r['pairing_forced_zero'])
    assert vanished == 42 and sum(r['dimension'] for r in rows)==49
    result=dict(schema='Theory423NSClosedLiftComputation-v1',status='PASS',
        automatic_promotions=0,root_adjudicated=False,
        coefficient_authority='Rigorous160-bit real/complex interval enclosures and exact rational arithmetic',
        receiver='Actual Theory422 C49 normalization of E0(h,s,p)',
        geometric_basepoint='v=2,w=sqrt(65)>0,t=(5sqrt(65)-16)/32; h,s,p positive real roots',
        loops=loops,periods=[period_bound(24),period_bound(48)],
        character_pairing_selection=rows,forced_zero_forms=vanished,
        potentially_nonzero_forms=7,
        hostile_controls=[dict(case='Call one turn closed on C49',rejected=True,reason='h changes sign and s gains zeta3'),
          dict(case='Call three turns closed',rejected=True,reason='h still changes sign'),
          dict(case='Call two turns closed',rejected=True,reason='s still gains zeta3 squared'),
          dict(case='Infer full98-period marking from this cycle',rejected=True,reason='42of49 forms pair tozero by exactdeckcharacter')],
        residuals=['Original18/84/134 and Work2/K3/octic tether comparison',
                   'A full integral symplectic98-cycle marking and cup/polarization comparison',
                   'Periods in the remaining Prym character directions and full144 action'])
    dest=Path('campaign-code/theory423/root/ns-closed-lift-output-v1.json')
    assert not dest.exists()
    dest.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',windings=loops[1]['windings'],
                         least_closing_turns=6,forced_zero_forms=vanished,
                         period=result['periods'][-1]['imaginary_period_interval'])))


if __name__=='__main__':
    main()
