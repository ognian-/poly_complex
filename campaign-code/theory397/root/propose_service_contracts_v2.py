from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
root='campaign-code/theory397/root/';ana='campaign-code/theory397/analytic/'
specs=[dict(tag='zeta',id='t397-two-producer-af-zeta',name='Actual shifted AF zeta with removable values and independent spectrum producer',input_schema='Theory397AFZetaRequest-v1',output_schema='Theory397AFZetaCheckedValue-v1',
 code=[root+'af_zeta_extension_v1.py','campaign-code/theory396/root/shifted_af_zeta_v1.py'],fixtures=['campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json'],
 examples=[root+'service-inputs/'+x+'-v1.json' for x in ['zeta-removable','zeta-spectrum-changed','zeta-pole-hostile']],
 sources=['oai290-modular-spectral-localization','pearson-bellissard-0802.1336v2'],evidence=[root+'af-zeta-extension-probe-v1.json',root+'current-root-derivations-v1.md'],
 guards=['Pinned actual shifted PF AF spectrum and Hilbert trace minus kernel; normalized PF state is a different trace.', 'Expansion: Re[-1,4], |Im|<=8, plus exact removable integers-8..0 in zeta mode only. Direct spectrum: 5/2<=Re<=4, |Im|<=8.', 'Precision24..80 with384working bits and explicit uniform tails; real poles1,2 rejected. GammaZeta at nonpositive integers is not supplied.', 'Both methods share an output sort but have different guards. Heat-Mellin integral onlyRe>2; other values are continuation. No native composition.']),
 dict(tag='nativebar',id='t397-native-itinerary-signed-bar',name='Actual full native itinerary restriction and signed bar coherence',input_schema='Theory397NativeItineraryBarRequest-v1',output_schema='Theory397NativeItineraryBarWitness-v1',
 code=[root+'native_itinerary_bar_v1.py','campaign-code/theory396/root/concurrent_bar_service_v2.py'],fixtures=['campaign-code/theory392/integral-history/native-three-connector-v1.json.gz','campaign-code/theory397/integral-history/two-independent-selectors-v1.json.gz'],
 examples=[root+'service-inputs/'+x+'-v1.json' for x in ['nativebar-positive','nativebar-changed','nativebar-hostile']],
 sources=['finite-transfer-2609.27799','lang-1998'],evidence=[root+'native-itinerary-bar-probe-v1.json',root+'current-root-derivations-v1.md'],
 guards=['Literal788by500 concurrent itinerary cells, boundedarity2..4, restrictiontoactualfirst2by1subrectangle; outsidecells can restricttozero.', 'Uniformfirstcoordinateweights arise fromactualretainedbase9selector floor(k/3); secondcoordinate has5/9,4/9 law. This is initialinputsampling, not occupation or physicalstationarity.', 'Positive-degree cells are concurrentproducts, not a primitivephysicalsingle-recorder2cell; noFloer or analyticbarcompletion.', 'Checked signed equations and written allfinitearitypostcomposition are distinct authorities. No native search rule is added.']),
 dict(tag='damping',id='t397-thorin-damping-threshold',name='Literal time-five Thorin damping threshold and dependency guard',input_schema='Theory397DampingRequest-v1',output_schema='Theory397DampingWitness-v1',
 code=[ana+'damping_service_v1.py'],fixtures=[],examples=[root+'service-inputs/'+x+'-v1.json' for x in ['damping-positive','damping-changed','damping-hostile']],
 sources=['literal-time5-Thorin-law','same-copy-damping-threshold'],evidence=[ana+'damping-probes-v1.json',ana+'primary-proofs-v1.md'],
 guards=['Exact rational a,p and compactpositive theta interval; derivativeorder0..4 and literalThorin receiver.', 'Sharp trace thresholdp>1+3a/2; the stronger p>1+2a is sufficient for the declareduniformderivativeenvelope.', 'Distinct primitive labels are only a dependencyguard; a productlaw must be supplied independently. Strings do not prove independence.', 'This checker decides declaredsummability/dependencyconditions; it does notconstruct a law or nativeatlascomposition.'])]
rows=[]
for s in specs:
 examples=[pin(p)for p in s['examples']]
 rows.append(dict(id=s['id'],name=s['name'],capability='checked-instance',authority='Candidate separately callable checked instance; independent mathematical/runtime review and root admission pending.',input_schema=s['input_schema'],output_schema=s['output_schema'],environment='sage',implementation=pin(D/'checked_service_entry_v2.py'),arguments=['--service',s['tag'],'--input','{input}'],command=f"python3 apoly/checked_source_service_qualified.py execute {s['id']} --input PATH.json",dependencies=[pin(p)for p in s['code']+s['fixtures']+['campaign-code/theory361/run-python.sh']],source_mechanisms=s['sources'],positive_example=examples[0],changed_example=examples[1],hostile_example=examples[2],guards=s['guards'],evidence=[pin(p)for p in s['evidence']],max_input_bytes=65536,timeout_seconds=60,native_source_port=False,native_composable=False,automatic_promotions=0))
(D/'candidate-service-contracts-v3.json').write_text(json.dumps(dict(schema='Theory397CandidateServiceContracts-v3',services=rows,root_admission_pending=True,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
print('Proposed3strictcheckedcontracts;195inheritedrowsunchanged; noadmission')
