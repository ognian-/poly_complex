"""Fresh source-to-execution attempt: normal invariant-state return guards."""
from sage.all import *
from pathlib import Path
import hashlib,json
from orbit_state_check_v1 import check
D=Path(__file__).parent
source=Path('../poly-assist/sources/arxiv/2610.01460/source/Amenable_AF.tex')
rows=[]
for M in [1,2,4,8,16]:
    N=2*M+1
    uniform=[[n,str(QQ(1)/N)]for n in range(-M,M+1)]
    r=check(uniform);assert QQ(r['defect'])==QQ(2)/N
    r['family']='uniform-interval';r['central_3_slice_mass']=str(QQ(3)/N);rows.append(r)
    norm=sum(QQ(2)**(-abs(n))for n in range(-M,M+1))
    geometric=[[n,str(QQ(2)**(-abs(n))/norm)]for n in range(-M,M+1)]
    r=check(geometric);assert QQ(r['defect'])==2/norm
    r['family']='truncated-original-geometric-state';rows.append(r)
# Changed carrier step: arithmetic progressions, not constant original generators.
rows.append(check([[0,'1/4'],[3,'1/4'],[6,'1/4'],[9,'1/4']],shift=3))
rejects=[]
for q in [dict(weights=[[0,'1']],receiver='original-unsuspended-building'),
          dict(weights=[[0,'1/2']]),dict(weights=[[0,'2'],[1,'-1']]),
          dict(weights=[[0,'1']],shift=0)]:
    try:check(**q)
    except ValueError as e:rejects.append(str(e))
    else:raise AssertionError('hostile input accepted')
out=dict(schema='Theory424FreshSourceSurprise-v1',source_path=str(source),
         source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
         source_locus='Amenable_AF.tex lines377-399: prefix probability maps b_N and their 2/N approximate-equivariance; lines188-190 distinguish invariant measures',
         question='Do the actual AF amenability witnesses give an invariant normal return on the suspended building carrier?',
         outcome='No automatic return. The new finite-probability adapter certifies the sharp support lower bound2/N, while uniform slice laws attain it and escape every finite set.',
         cross_lane_relation='Analytic AF boundary extension versus integral suspended building: approximate covariance does not supply an invariant normalized return. In the Z case normality is the lost guard; for the F2 boundary no invariant state exists at all.',
         checks=rows,hostile_rejections=rejects,
         exact_original_geometric_shift_defect='2/3',
         proof='For finite w, variation along each shift orbit is at least twice its maximum, so norm(w-shift(w))1 >=2/N. Uniform consecutive support attains equality. Any invariant countably additive law on Z has equal singleton masses, impossible at total mass1. Uniform interval laws have mass<=|K|/N on every fixed finite K, hence cannot converge in ell1 to a probability. This does not exclude singular invariant states on ell-infinity(Z).',
         authority='independently reconstructed receiver proof and separately callable exact checker',
         native_composable=False,automatic_promotions=0,
         residual='Any proposed equivariant normal return must change the carrier/action or supply a nonescaping tight probability construction; original noncompact building action remains separate.')
(D/'source-surprise-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
for name,req in [('changed',dict(weights=[[0,'1/4'],[3,'1/4'],[6,'1/4'],[9,'1/4']],shift=3)),('hostile',dict(weights=[[0,'1']],receiver='original-unsuspended-building'))]:
    (D/('orbit-state-'+name+'-request-v1.json')).write_text(json.dumps(req,indent=2)+'\n')
print('PASS fresh source adapter',len(rows),'valid and',len(rejects),'hostile')
