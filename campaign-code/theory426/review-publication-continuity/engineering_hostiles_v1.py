import sys,pathlib,json,importlib,hashlib
R=pathlib.Path(__file__).resolve().parents[3];D=pathlib.Path(__file__).resolve().parent;E=R/'campaign-code/theory426/publication-engineering'
sys.path.insert(0,str(E));c=importlib.import_module('common_v1');m=importlib.import_module('materialize_successor_v1');p=importlib.import_module('publish_admitted_v1');z=importlib.import_module('close_segmented_v1')
checks=[]
def refuse(name,f):
 try:f()
 except (ValueError,KeyError,FileNotFoundError,IndexError) as e:checks.append(dict(name=name,status='REFUSED',reason=str(e)[:300]))
 else:raise AssertionError(name)
fixture=D/'fixture-v1.json';fixture.write_text('{"rows":[{"x":3}]}\n');q=c.pin(str(fixture));s=c.Store();assert s.resolve(c.ref(q,'/rows/0/x'))==3;s.finish()
refuse('wrong-size',lambda:c.Store().checked(dict(q,bytes=q['bytes']+1)))
refuse('wrong-digest',lambda:c.Store().checked(dict(q,sha256='0'*64)))
refuse('missing-input',lambda:c.Store().checked(dict(q,path=str((D/'missing.json').relative_to(R)))))
refuse('duplicate-fields',lambda:c.parse('{"x":1,"x":2}'))
refuse('nonfinite',lambda:c.parse('{"x":NaN}'))
refuse('external-input',lambda:c.location('/tmp/not-authorized.json'))
refuse('parent-traversal',lambda:c.location('campaign-code/theory426/../wrong.json'))
refuse('pointer-escape',lambda:c.Store().resolve(c.ref(q,'/rows/0/x~2')))
refuse('pointer-missing',lambda:c.Store().resolve(c.ref(q,'/rows/0/y')))
refuse('pointer-noncanonical-index',lambda:c.Store().resolve(c.ref(q,'/rows/00/x')))
s=c.Store();s.checked(q);fixture.write_text('{"rows":[{"x":4}]}\n');refuse('changed-after-read',s.finish);fixture.write_text('{"rows":[{"x":3}]}\n')
refuse('bad-portfolio-schema',lambda:m.materialize_tests(dict(schema='unknown',test_occurrences=[])))
refuse('duplicate-test-order',lambda:m.materialize_tests(dict(tests=[dict(ordinal=1),dict(ordinal=1)])))
refuse('publication-no-root-flag',lambda:p.install('none','none'))
refuse('closure-no-root-flag',lambda:z.install('none','none'))
refuse('publication-unadmitted',lambda:p.validate_admission(c.Store(),str(E/'publication-admission-template-v2.json')))
refuse('closure-unadmitted',lambda:z.validate_admission(c.Store(),str(E/'closure-admission-template-v2.json')))
files=[c.pin(str(E/f))for f in ['common_v1.py','materialize_successor_v1.py','assemble_continuity_v1.py','publish_admitted_v1.py','close_segmented_v1.py']]
out=dict(schema='Theory426IndependentEngineeringHostiles-v1',status='PASS',checks=checks,implementation_pins=files,scope='Read-only rejection and private fixtures. No publication, closure, alias activation or mathematical authority.',automatic_promotions=0)
(D/(sys.argv[1] if len(sys.argv)>1 else 'engineering-hostiles-output-v1.json')).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',hostiles=len(checks),implementation_pins=files),indent=2))
