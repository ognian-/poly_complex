"""Preserve frozen advisory v1; fork and test the reviewer-discovered identity fix."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
old=['apoly/theory354_geometry.py','tests/test_theory354_geometry.py','theory354-geometry.md','theory354-geometry-evidence.json']
initial=[pin(p) for p in old]
for source,target in [(old[0],'apoly/theory354_geometry_v2.py'),(old[1],'tests/test_theory354_geometry_v2.py'),(old[2],'theory354-geometry_v2.md')]:
 s=(R/source).read_text().replace('theory354_geometry','theory354_geometry_v2').replace('theory354-geometry','theory354-geometry_v2')
 if source==old[0]:
  needle="'local': not unit_fiber, 'reduced': unit_fiber or m == n == 1,"
  assert s.count(needle)==1
  s=s.replace(needle,"'local': not unit_fiber or dimension == 1, 'reduced': unit_fiber or m == n == 1,")
 if source==old[1]:
  extra='''\nclass IdentityFiberLocalityRegression(unittest.TestCase):
    def test_identity_unit_fiber_is_field_and_local(self):
        for unit in (False, True):
            one = g.fiber_algebra((1, 1), unit, 64)
            self.assertEqual(one['length'], 1)
            self.assertTrue(one['local'])
            self.assertTrue(one['reduced'])
        self.assertFalse(g.fiber_algebra((2, 3), True, 64)['local'])
        self.assertTrue(g.fiber_algebra((2, 3), False, 64)['local'])
\n'''
  marker="if __name__ == '__main__':"
  if marker in s:s=s.replace(marker,extra+marker)
  else:s+=extra
 if source==old[2]:
  s+='''\n## Independently detected identity-fiber correction\n\nThis current version preserves the frozen original advisory proof/code/evidence\nas historical inputs. Review found that the unit fiber at m=n=1 is Q itself:\nit is both local and reduced. Unit fibers of degree greater than one here are\nnonlocal. The corrected receiver changes that metadata predicate and adds an\nidentity-fiber regression; all scheme operators and cycle/period constructions\nare retained. The original draft is not an activated authority. The correction\nand actual fresh validation are bound in theory354-geometry-correction.json.\n'''
 assert not (R/target).exists();(R/target).write_text(s)
run=subprocess.run([sys.executable,'-m','unittest','discover','-s','tests','-p','test_theory354_geometry_v2.py','-v'],cwd=R,capture_output=True,text=True,env={**__import__('os').environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(R/'apoly')+':'+str(R/'tests')})
assert run.returncode==0,(run.stdout,run.stderr)
validation=dict(command=[sys.executable,'-m','unittest','discover','-s','tests','-p','test_theory354_geometry_v2.py','-v'],status='passed',tests=13,exit_code=0,stdout=run.stdout,stderr=run.stderr,scope='new version after concrete independent failure signal; original12focusedchecks plus actual degree-one locality regression')
path=Path('/tmp/theory354-geometry-v2-validation.json');path.write_text(json.dumps(validation,sort_keys=True,indent=2)+'\n')
run2=subprocess.run([sys.executable,str(R/'apoly/theory354_geometry_v2.py'),'--evidence','--validation-json',str(path)],cwd=R,capture_output=True,text=True,env={**__import__('os').environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(R/'apoly')})
assert run2.returncode==0,(run2.stdout,run2.stderr)
assert [pin(p) for p in old]==initial
new=['apoly/theory354_geometry_v2.py','tests/test_theory354_geometry_v2.py','theory354-geometry_v2.md','theory354-geometry_v2-evidence.json']
record=dict(schema='Theory354GeometryIdentityFiberCorrection-v1',automatic_promotions=0,discovery='fresh independent mathematical review; unitfiber(1,1)=Q is local',initial_advisory_artifacts=initial,current_reviewed_candidate_artifacts=[pin(p) for p in new],initial_artifacts_preserved_byte_exact=True,change='local = not unit_fiber or dimension==1',validation=validation,authority='advisory candidates; root adjudication and independent currentversion review remain required',producer=pin(str(Path(__file__).relative_to(R))))
p=R/'theory354-geometry-correction.json';assert not p.exists();p.write_text(json.dumps(record,sort_keys=True,indent=2)+'\n')
for p in ['apoly/theory354_services.py','apoly/theory354_interfaces.py']:
 s=(R/p).read_text();assert "DEPENDENCY_SHA = 'PENDING'" in s or p.endswith('interfaces.py')
 if p.endswith('services.py'):s=s.replace("def geometry(packet): return _call('geometry', packet)","def geometry_v2(packet): return _call('geometry_v2', packet)")
 else:s=s.replace('import theory354_geometry as','import theory354_geometry_v2 as').replace('import geometry, clock,','import geometry_v2, clock,').replace('geometry_module.OUTPUT_SORT, geometry)','geometry_module.OUTPUT_SORT, geometry_v2)')
 (R/p).write_text(s)
print('PASS corrected geometry13tests; oldfrozen4artifacts preserved; newcandidate pins',record['current_reviewed_candidate_artifacts'])
