#!/usr/bin/env python3
"""Append a same-family finite-density bound; preserve frozen24-call packet."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sympy as s


def pin(path):
    b=Path(path).read_bytes();return dict(path=str(path),sha256=sha256(b).hexdigest(),bytes=len(b))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',default='/home/ogi-agent/github/poly_complex')
    ap.add_argument('--out',default='/tmp/theory356-policy')
    a=ap.parse_args();repo=Path(a.repo);out=Path(a.out)
    eps=s.Rational(1,2)
    # Actual normalized multiplicities27/54, evaluated before simplification.
    u=1+eps;v=1-eps/2
    D=(27*u*s.log(u)+54*v*s.log(v))/81
    EPnorm=eps*(s.log(u)-s.log(v))/3
    assert u==s.Rational(3,2) and v==s.Rational(3,4)
    assert (27*u+54*v)/81==1
    assert s.simplify(s.expand_log(D-s.log(s.Rational(9,8))/2,force=True))==0
    assert s.simplify(s.expand_log(EPnorm-s.log(2)/6,force=True))==0
    integer_witness=9**6-2*8**6
    assert integer_witness==7153 and integer_witness>0
    evidence=dict(schema='Theory356GammaFixedDensityPolicySupplementAdvisory-v1',
        automatic_promotions=0,authority='independent exact same-family finite-density witness',
        prior_tangent_supplement=pin(out/'gamma-supplement.json'),
        pins=[pin(repo/p) for p in ('theory356-gamma.md','theory356-gamma-evidence.json',
            'campaign-code/theory356/gamma-tangent.py')]+[pin(Path(__file__).resolve())],
        family='finite-relative-entropy-tangent',independent_new_family=False,
        question='Does an admitted fixed faithful density improve the tangent upper bound?',
        proposal='same actual E-centered rho_eps, eps=1/2',
        probe=dict(epsilon='1/2',density_eigenvalues=['3/2','3/4'],multiplicities=[27,54],
            trace='Tr81/81',tau_rho=1,E_rho='I',D='log(9/8)/2',EP='Psi(3)*log2/6',
            quotient='Psi(3)*log2/(3log(9/8))',strict_tangent_improvement=True,
            exact_integer_witness='9^6-2*8^6=7153>0'),
        feedback=dict(terminal='useful-partial',
            scalar_uniform_bound='c_opt<=Psi(3)*log2/(3log(9/8))<2Psi(3)',
            finite_complete_uniform_bound='same upper because n=1 included',
            inherited_lower='81q4',optimality=False,
            remaining='Determine sharp scalar/complete constant; no diffuse/native-domain bridge inferred'),
        initial_24_call_comparison_unchanged=True,
        effective_campaign_family_upper_bound=4,
        all_gamma_companion_receipts_one_family=True,
        learned_training=False,holdout_gain=None,readiness_gate=False,
        main_agent_manual_adjudication_required=True)
    (out/'gamma-fixed-density-supplement.json').write_text(json.dumps(evidence,sort_keys=True,indent=2)+'\n')
    print('PASS exact faithful eps1/2 density and log bound, 9^6-2*8^6=7153')


if __name__=='__main__':main()
