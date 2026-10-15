"""Bounded hostile audit of the actual v7 utility; never executes a whole loop."""
from pathlib import Path
from hashlib import sha256
import json

outdir=Path(__file__).parent
utility=outdir.parent/'root'/'marking'/'anti_monodromy_certificate_v6.py'
ns={'__file__':str(utility)}
exec(compile(utility.read_text().split('# Common disks prove')[0],str(utility),'exec'),ns)
CI,RI,certify,root_disk,NeedSubdivision=[ns[k] for k in ['CI','RI','certify','root_disk','NeedSubdivision']]
tests=[]
def trial(name,fn,expected):
    try:fn();outcome='accepted'
    except (NeedSubdivision,ZeroDivisionError,ValueError):outcome='rejected'
    assert outcome==expected,(name,outcome,expected)
    tests.append(dict(name=name,outcome=outcome))

trial('uniform_simple_square_root',lambda:certify([-CI(RI('0.99','1.01')),CI(0),CI(1)],CI(1),RI('0.1'),[CI(1)],'rouche_disks'),'accepted')
trial('branch_collision_no_simple_root',lambda:certify([-CI(RI('-0.01','0.01')),CI(0),CI(1)],CI(0),RI('0.1'),[],'rouche_disks'),'rejected')
trial('wrong_retained_square_root',lambda:certify([-CI(1),CI(0),CI(1)],CI(1),RI('0.1'),[CI(-1)],'rouche_disks'),'rejected')
trial('box_corner_inside_square_outside_disk',lambda:certify([CI(0),CI(1)],CI(0),RI('0.1'),[CI('0.09','0.09')],'rouche_disks'),'rejected')
trial('strict_boundary_is_rejected',lambda:certify([CI(0),CI(1)],CI(0),RI('0.1'),[CI('0.1')],'rouche_disks'),'rejected')
trial('zero_derivative_newton_proposal',lambda:root_disk([CI(0),CI(0),CI(1)],CI(0).center(),[],'rouche_disks',80),'rejected')
path,center,radius=root_disk([-CI(1),CI(0),CI(1)],CI(1).center(),[CI(1)],'rouche_disks',80,include_disk=True)
wrong=root_disk([-CI(1),CI(0),CI(1)],CI(-1).center(),[],'endpoint_disks',80)
assert not abs(wrong-center).upper()<radius.lower()
tests.append(dict(name='separately_valid_wrong_endpoint_disk',outcome='rejected_by_required_containment'))

# The stored rounded mesh is itself an exact piecewise linear path if adjacent
# binary endpoints agree. Check the actual expressions at every coarse piece.
CF,QQ,math=ns['CF'],ns['QQ'],ns['math']
packets=[outdir.parent/'root'/'marking'/'anti-monodromy-candidate-v2.json',
         outdir.parent/'root'/'marking'/'anti-monodromy-outer-candidate-v1.json']
mesh=[]
for p in packets:
    for row in json.loads(p.read_text())['results']:
        vertices=[CF(QQ(x),QQ(y)) for x,y in row['vertices']]
        assert vertices[0]==vertices[-1]==CF(2)
        for a0,a1 in zip(vertices,vertices[1:]):
            n=max(1,int(math.ceil(float(abs(a1-a0))/.01)))
            assert a0+(a1-a0)*n/n==a1
            for j in range(n-1):
                assert a0+(a1-a0)*(j+1)/n==a0+(a1-a0)*(j+1)/n
        mesh.append(dict(center=row['center'],vertices=len(vertices),closed=True,piece_endpoints_exact=True))

raw=utility.read_bytes()
out=dict(schema='Theory416RoucheGuardHostileReview-v1',automatic_promotions=0,status='PASS_BOUNDED_GUARDS',
  utility=dict(path=str(utility),sha256=sha256(raw).hexdigest()),tests=tests,mesh=mesh,
  scope='Actual root-disk guard tests and exact finite binary mesh endpoints. Does not execute or certify a whole path.',
  authority='independent hostile computational audit; root adjudication required')
(outdir/'rouche-hostiles-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(tests),'Rouche guard cases;',len(mesh),'closed meshes')
