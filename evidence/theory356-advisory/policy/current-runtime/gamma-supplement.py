#!/usr/bin/env python3
"""Independent exact finite-character/tangent check; writes only --out."""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
import sympy as s


def pin(path):
    b=Path(path).read_bytes();return dict(path=str(path),sha256=sha256(b).hexdigest(),bytes=len(b))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',default='/home/ogi-agent/github/poly_complex')
    ap.add_argument('--out',default='/tmp/theory356-policy')
    args=ap.parse_args();repo=Path(args.repo);out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    # Different reconstruction: Kronecker-sum matrix and trigonometric character,
    # rather than the producer's address-wise translation loops.
    L3=s.Matrix([[2,-1,-1],[-1,2,-1],[-1,-1,2]])
    char=s.Matrix([s.cos(2*s.pi*j/3) for j in range(3)])
    ones=s.ones(3,1)
    vector=s.kronecker_product(char,ones,ones,ones)
    L81=s.zeros(81,81)
    for factor in range(4):
        mats=[s.eye(3)]*4;mats[factor]=L3
        L81+=s.kronecker_product(*mats)
    assert vector.rows==81 and L81*vector==3*vector
    assert sum(vector)==0 and sum(v*v for v in vector)/81==s.Rational(1,2)
    assert list(vector).count(s.Integer(1))==27
    assert list(vector).count(-s.Rational(1,2))==54
    eps,t,k=s.symbols('eps t k',real=True)
    eigenvalues=[1+eps*value for value in vector]
    D=s.simplify(sum(v*s.log(v) for v in eigenvalues)/81)
    derivative=s.simplify(s.diff(D,eps))
    production=s.simplify(-s.diff(D.subs(eps,eps*s.exp(-k*t)),t).subs(t,0))
    expected_D=((1+eps)*s.log(1+eps)+2*(1-eps/2)*s.log(1-eps/2))/3
    expected_EP=k*eps*(s.log(1+eps)-s.log(1-eps/2))/3
    assert s.simplify(D-expected_D)==0
    assert s.simplify(production-expected_EP)==0
    assert s.simplify(production-k*eps*derivative)==0
    assert s.diff(D,eps,2).subs(eps,0)==s.Rational(1,2)
    assert s.diff(production,eps,2).subs(eps,0)==k
    ratio=s.simplify(s.diff(production,eps,2).subs(eps,0)/s.diff(D,eps,2).subs(eps,0))
    assert ratio==2*k
    assert min(v.subs(eps,2) for v in eigenvalues)==0
    assert min(v.subs(eps,-1) for v in eigenvalues)==0
    assert D.subs(eps,0)==production.subs(eps,0)==0
    root_evidence=json.loads((repo/'theory356-gamma-evidence.json').read_text())
    assert root_evidence['lim_EP_over_D']=='2Psi(3)' and root_evidence['optimality_proved'] is False
    pins=[pin(repo/p) for p in ('theory356-gamma.md','theory356-gamma-evidence.json',
        'campaign-code/theory356/gamma-tangent.py','theory355-entropy.md','theory353-levy.md')]
    pins.append(pin(Path(__file__).resolve()))
    evidence=dict(schema='Theory356GammaPolicySupplementAdvisory-v1',automatic_promotions=0,
        authority='independent exact character/derivative check plus written tangent necessity',pins=pins,
        question='Does this actual E-centered diagonal character bound a uniform entropy-production constant?',
        proposal='rho_eps=I+eps A on inherited actual M81 clock, principal matched Psi',
        probe=dict(matrix_size=81,graph_eigenvalue=3,E_A=0,tau_A2='1/2',
            eigenvalue_multiplicities=[27,54],density_values=['1+eps','1-eps/2'],
            D=str(D),production=str(production),D_second_derivative_at0='1/2',
            production_second_derivative_at0='Psi(3)',ratio_limit='2Psi(3)'),
        inherited_input='Subordinate generator eigenaction G0 A=-Psi(3) A from retained353--355 receiver',
        guards=['-1<eps<2','actual normalized Tr81/81','E rho=I',
            'Psi is the inherited matched principal Gamma/determinant response',
            'eps=0 is only a limit, not a defined quotient',
            'eps endpoints have zero eigenvalues; faithful log-production formula not used there'],
        feedback=dict(terminal='useful-partial',scalar_uniform_upper_bound='c_opt<=2Psi(3)',
            finite_complete_uniform_upper_bound='same bound because n=1 included',
            inherited_lower_bound='81q4',optimality=False,automatic_promotions=0,
            residuals=['sharp scalar/complete constant','noncommuting witness beyond this diagonal tangent',
                'diffuse RDIC and unbounded-domain identification']),
        family='finite-relative-entropy-tangent',companion_receipts_one_family=True,
        training_performed=False,learned_policy_score=None,
        initial_24_call_comparison_unchanged=True,
        all_campaign_families_upper_bound_after_supplement=4,
        temporal_or_lineage_holdout_gain_claimed=False,
        hostile_checks=dict(eps2_zero_eigenvalue=True,eps_minus1_zero_eigenvalue=True,
            eps0_quotient_undefined=True,substitution_Psi3_by_log6_authorized=False),
        main_agent_manual_adjudication_required=True)
    (out/'gamma-supplement.json').write_text(json.dumps(evidence,sort_keys=True,indent=2)+'\n')
    # Keep the already frozen conditioned halo; issue an explicit semantic
    # refinement so generic v31 Hodge receivers are not read as a fixed octic.
    old=json.loads((out/'conditioned-halo.json').read_text())
    new=json.loads(json.dumps(old))
    new['schema']='Theory356ConditionedBenchmarkHaloAdvisory-v2'
    new['supersedes_advisory']=pin(out/'conditioned-halo.json')
    for client in new['clients']:
        if client['change']:
            client['change'].pop('standing_octic_receiver_match',None)
            client['change']['standing_v31_receiver_scope']='candidate-named smooth projective variety, not a fixed octic'
            client['change']['missing_standing_outputs']=['full target class coverage','filtered comparison square and coefficients']
    new['supplemental_gamma_family']=pin(out/'gamma-supplement.json')
    new['gamma_standing_client_effect']='No v31 native standing gate output; finite entropy tangent narrows its own in-house constant frontier only.'
    (out/'conditioned-halo-v2.json').write_text(json.dumps(new,sort_keys=True,indent=2)+'\n')
    print('PASS independent Kronecker81 character, entropy derivative and finite faithful tangent necessity')


if __name__=='__main__':main()
