"""Independent checker implementation for complete dense84 certificates.

No scipy, LP or discovery-code import. It reconstructs the native cycles,
strict integer choices, all cardinality assignments and exact branch duals.
"""
import sys,json,math,itertools,hashlib
from pathlib import Path
from fractions import Fraction as Q
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N,theory349_integral as P,theory359_work2 as W
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dec(c):return {int(a):Q(v)for a,v in c}
def main():
    paths=[ROOT/'campaign-code/theory367/higher-history/global84-window-receipt-v1.json',OUT/'joint-star-cover-receipt-v1.json',OUT/'survivor-branch-certificates-receipt-v1.json']
    old,joint,branches=[json.loads(p.read_text())for p in paths]
    stars=[W.star(v)for v in range(81)];coords=[N.coordinate_inclusion(3,{axes:1})for axes in N.AXIS_SETS[3]];basis=list(N.top_dual(0).values());rows=[]
    for o,j,b in zip(old['rows'],joint['rows'],branches['rows']):
        f=dec(o['base']);g=dec(o['g']);h=dec(o['h']);J=dec(o['J']);r=Q(o['exact_upper'])
        assert N.inf_norm(g)==r and g==N.add((f,1),(P.arithmetic_delta(2,h),1),(J,1))
        assert all((x-P.periods(f)[k]).denominator==1 for k,x in P.periods(g).items())
        periods=[N.evaluate(f,c)for c in stars];options=[]
        for value in periods:
            options.append([value+k for k in range(math.floor(-8*r-value)-1,math.ceil(8*r-value)+2)if abs(value+k)<8*r])
        assert options==[[Q(x)for x in c]for c in j['strict_star_choices']]
        variables=[v for v,c in enumerate(options)if len(c)==2];ix={v:i for i,v in enumerate(variables)}
        need=int(-sum(c[0]for c in options));all_assignments={sum(1<<v for v in chosen)for chosen in itertools.combinations(range(len(variables)),need)}
        rejected={int(a)for a in j['rejection_cover']};survivors=set(j['surviving_assignments'])
        assert not rejected&survivors and rejected|survivors==all_assignments
        cache={}
        for text,record in j['rejection_cover'].items():
            assignment=int(text);S=tuple(record['witness']['subset'])
            if S not in cache:
                c=N.add(*[(stars[v],1)for v in S]);assert not N.boundary(3,c);cache[S]=sum(abs(x)for x in c.values())
            assert cache[S]==record['witness']['l1']
            value=sum(options[v][1 if v in ix and assignment&(1<<ix[v])else 0]for v in S)
            assert abs(value)>=r*cache[S]
        cp=[N.evaluate(f,c)for c in coords];bounds=[(math.ceil(-sum(abs(x)for x in c.values())*r-p),math.floor(sum(abs(x)for x in c.values())*r-p))for c,p in zip(coords,cp)]
        want={(a,tuple(k))for a in survivors for k in itertools.product(*(range(lo,hi+1)for lo,hi in bounds))}
        got={(row['star_assignment'],tuple(row['coordinate_offsets']))for row in b['cases']};assert got==want and len(got)==len(b['cases'])
        certs={}
        for record in b['dual_certificates']:
            c=dec(record['cycle']);assert all(x.denominator==1 for x in c.values())
            c={a:int(v)for a,v in c.items()};assert not N.boundary(3,c)
            norm=sum(abs(x)for x in c.values());assert norm==record['l1']
            certs[record['id']]=(N.evaluate(f,c),[N.evaluate(v,c)for v in basis],norm)
        for row in b['cases']:
            assignment=row['star_assignment'];values=[options[v][1 if v in ix and assignment&(1<<ix[v])else 0]for v in range(81)]
            offsets=[int(a-p)for a,p in zip(values[1:],periods[1:])]+row['coordinate_offsets']
            phase,coeff,norm=certs[row['dual_id']];bound=abs(phase+sum(k*a for k,a in zip(offsets,coeff)))/norm
            assert bound==Q(row['exact_branch_lower']) and bound>=r
        rows.append(dict(fixture=o['fixture'],exact_global_radius=str(r),all324_upper_equations=True,all85_integral_periods=True,complete_star_assignments=len(all_assignments),exact_joint_rejections=len(rejected),all_remaining_coordinate_branches=len(want),unique_closed_native_duals=len(certs),unique_rejection_cycles=len(cache),global_optimum_proved=True))
        print('independent exact replay fixture',o['fixture'],'radius',r,'star branches',len(all_assignments),'remaining full84branches',len(want),'PASS',flush=True)
    result=dict(schema='Theory368IndependentDense84ExactCertificateReplay-v1',automatic_promotions=0,status='PASS',input_pins=[pin(p)for p in paths],rows=rows,scipy_or_solver_imports=0,all_proposal_claims_rechecked_in_exact_native_receiver=True,authority='Independently implemented computational certificate plus written finite cover proof; root admission required.',arbitrary_phase_torus_family_closed=False)
    (OUT/'independent-dense-replay-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
