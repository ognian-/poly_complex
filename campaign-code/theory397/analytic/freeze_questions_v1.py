from pathlib import Path
import json,hashlib,subprocess,datetime
D=Path(__file__).parent
P=json.load(open('campaign-code/theory396/root/successor-test-portfolio-v1.json'))
ords={8,9,10,11,12,13,14,26,27,30,34,35,41,45,49,52,59,62,64,65,70}
qs={'module':'PF infinite AF geometric matrix state preserving conditional expectation spatial Lipschitz core', 'law':'Thorin five residues BetaPrime positive scale mixture Mellin entropy Gamma', 'entropy':'matrix entropy pinching no lower spectral bound evolution LlogL', 'topology':'localized Ainf insertion tower retained cohomology common denominator', 'metric':'punctured torus weighted Hodge original physical metric force', 'clock':'native two selector original force clock measurable excursion', 'angular':'angular imaginary phase stationary Hessian coupled entangled entropy'}
def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
x={'schema':'Theory397AnalyticQuestions-v1','baseline':'16fbd11e58ea8b0a8c6aeca1f7769331277d83dc','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'tests':[{'ordinal':t['ordinal'],'question':t['next_exact_test'],'receiver':t['actual_receiver'],'full_inherited_test':t} for t in P['tests'] if t['ordinal'] in ords],'search_questions':qs,'inputs':[pin('campaign-code/theory396/root/successor-test-portfolio-v1.json'),pin('campaign-code/theory396/root/selected-records-input-v4.json'),pin('campaign-code/theory397/root/blind-adjudication-v1.json')],'allocation':{'substantive_units':44,'protected_implementation_units':24},'automatic_promotions':0}
(D/'question-frozen-v1.json').write_text(json.dumps(x,indent=2)+'\n')
for f in ['search-manual.md','search-current.json']:(D/f.replace('.', '-frozen-v1.',1)).write_bytes(Path(f).read_bytes())
