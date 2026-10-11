"""Re-certify the literal existing 512-component inputs with exact endpoint differences.

No old files are altered. This does not certify a random source or the law
conditioned on successful finite execution.
"""
from sage.all import QQ, RealIntervalField
from pathlib import Path
import json, hashlib
P=Path(__file__).resolve().parent
A=P.parent/'analytic'
ROOT=P.parents[2]
R=RealIntervalField(256)
H=RealIntervalField(1024)

def pin(path):
    data=path.read_bytes()
    return {'path':str(path.relative_to(ROOT)),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()}

def enc(x):
    return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]

def exact_discrepancy(enclosure, rational):
    return max(abs(enclosure.lower().exact_rational()-rational),abs(enclosure.upper().exact_rational()-rational))

def write(name,obj):
    (P/name).write_text(json.dumps(obj,indent=2)+'\n')

receipts=[]
for original, suffix, threshold in [('cusp-marginal-input-v1.json','input','11/40000'),('cusp-marginal-changed-input-v1.json','changed-input','11/20000')]:
    d=json.loads((A/original).read_text())
    old=d['external_error_certificate']
    u=QQ(old['u'])
    shape_cost=R(0);rate_cost=R(0)
    high_shape=H(0);high_rate=H(0)
    rate_underbounds=0;true_rate_underbounds=0
    rows=[]
    for j,c in enumerate(d['components']):
        left=R(2)**(-20+QQ(3)*j/64);right=R(2)**(-20+QQ(3)*(j+1)/64)
        ah=R(u)*((-left).exp()-(-right).exp())/2
        bh=4*left*right/3
        aq=QQ(c['shape']);bq=QQ(c['rate'])
        da=exact_discrepancy(ah,aq)
        db=exact_discrepancy(1/bh,1/bq)
        old_db=max(abs((1/bh).lower()-1/bq),abs((1/bh).upper()-1/bq)).exact_rational()
        rate_underbounds+=int(old_db<db)
        bound_shape=R(9)/2*R(da)*R(min(bh.lower().exact_rational(),bq))**(-R(1)/4)
        bound_rate=R(9)/2*R(aq)*R(db)**(R(1)/4)
        shape_cost+=bound_shape;rate_cost+=bound_rate
        lh=H(2)**(-20+QQ(3)*j/64);rh=H(2)**(-20+QQ(3)*(j+1)/64)
        aexact=H(u)*((-lh).exp()-(-rh).exp())/2;bexact=4*lh*rh/3
        # At 1024 bits compare against the actual parameter discrepancy;
        # this supplementary check is separate from the 256-bit proof bound.
        true_db=abs(1/bexact-H(1/bq))
        actual_underbound=old_db<true_db.lower().exact_rational()
        true_rate_underbounds+=int(actual_underbound)
        high_shape+=H(9)/2*abs(aexact-H(aq))*H(min(bexact.lower().exact_rational(),bq))**(-H(1)/4)
        high_rate+=H(9)/2*H(aq)*true_db**(H(1)/4)
        rows.append({'j':j,'shape':str(aq),'rate':str(bq),'shape_difference_exact_endpoint_upper':str(da),'inverse_rate_difference_exact_endpoint_upper':str(db),'v1_inverse_rate_difference':str(old_db),'v1_below_exact_endpoint_bound':bool(old_db<db),'v1_below_1024bit_true_discrepancy_lower':bool(actual_underbound),'shape_cost_outward':enc(bound_shape),'rate_cost_outward':enc(bound_rate)})
    low=QQ(9)*u/(2*1024)
    total=R(low)+shape_cost+rate_cost
    upper=total.upper().exact_rational()
    assert upper<QQ(threshold)
    assert upper>QQ(old['total_external_p_cost_upper'])
    cert={
        'schema':'Theory379ChangedCuspCouplingCertificate-v2',
        'receiver':'Theory375/376 changed low-continuum plus 512-atom law only',
        'u':str(u),'p':'1/4','original_literal_input':pin(A/original),
        'same_literal_512_components':True,
        'low_continuum_omission_p_cost_upper':str(low),
        'shape_rounding_p_cost_interval':enc(shape_cost),
        'rate_rounding_p_cost_interval':enc(rate_cost),
        'total_external_p_cost_upper':str(upper),
        'coarse_rational_upper':threshold,
        'Gamma_one_quarter_upper':'9/2',
        'arithmetic_repair':'Exact QQ endpoint subtraction and reciprocal rational differences before directed interval conversion.',
        'sampler_validation_status':'External metadata: sampler does not validate this certificate; independent reviewer script and pinned rows are evidence.',
        'probability_scope':'Coupling of the mathematical changed law and declared finite independent Gamma sum. No bound on successful-run conditional law or unbounded execution-failure probability.',
        'additional_enclosure_error':'For an output choice Y inside a successful interval J containing X_finite, |f(Y)-f(X_finite)| <= width(J)^(1/4) for unit 1/4-Holder f, pathwise on success.',
        'failure_guard':'E[|X_actual-Y|^(1/4) 1_success] <= external_cost + E[width(J)^(1/4) 1_success] under the ideal bitstream coupling. Conditional bounds divide by P(success); no success probability bound is supplied.',
        'non_claims':['original exp(-t) clock equality','density','TV','score','first moment','unconditional finite algorithm output law','independent physical random bits'],
        'automatic_promotions':0
    }
    detail={'certificate':cert,'rows':rows,'v1_rate_endpoint_underbounds':rate_underbounds,'v1_rate_true_discrepancy_underbounds_1024bits':true_rate_underbounds,'v1_total_upper':old['total_external_p_cost_upper'],'corrected_minus_v1_upper':str(upper-QQ(old['total_external_p_cost_upper'])),'actual_parameter_cost_1024bit_interval':enc(H(low)+high_shape+high_rate)}
    detail_name='cusp-'+suffix+'-rounding-audit-v2.json'
    write(detail_name,detail)
    d['external_error_certificate']={**cert,'independent_review_artifact':pin(P/detail_name)}
    new_name='cusp-marginal-'+suffix+'-v2.json'
    write(new_name,d)
    receipts.append({'input':pin(P/new_name),'certificate_audit':pin(P/detail_name),'u':str(u),'strict_coarse_bound':threshold,'v1_endpoint_underbounds':rate_underbounds,'v1_true_discrepancy_underbounds':true_rate_underbounds,'old_total_vs_actual_high_precision_lower':bool(QQ(old['total_external_p_cost_upper'])<(H(low)+high_shape+high_rate).lower().exact_rational())})
write('cusp-independent-certificates-v2.json',{'schema':'Theory379IndependentCuspReview-v2','inputs':receipts,'automatic_promotions':0})
print(json.dumps(receipts,indent=2))
