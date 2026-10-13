from pathlib import Path
from fractions import Fraction as Q
import json,runpy
D=Path(__file__).parent
# Use the actual primitiveinterpreter and full inverse, without replaying orwriting previous experiments.
s=Path('campaign-code/theory394/integral-history/crossed_tail_v1.py').read_text();prefix=s[:s.index('rows=[]')];ns={'__file__':str(D/'event_native_encoder_v1.py')};exec(prefix,ns);execute=ns['execute']
old=json.load(open('campaign-code/theory393/integral-history/six-vertex-conditional-native-law-v1.json'));verified=json.load(open('campaign-code/theory394/integral-history/crossed-tail-two-draw-v1.json'));physical=json.load(open('campaign-code/theory394/integral-history/positive-volume-baker-coding-v1.json'));mass=Q(physical['exact_mass']);rows=[]
for i,x in enumerate(old['rows']):
 for j,y in enumerate(old['rows']):
  word=x['word']+y['word'];saved=verified['two_draw_pairs'][6*i+j];assert saved['input_word']==word;z=saved['native'];assert z['status']=='accepted'and z['full_inverse'];lo=Q(i*6+j,36);hi=Q(i*6+j+1,36);assert int(6*(lo+hi)/2)==i and int(36*(lo+hi)/2)%6==j
  rows.append(dict(graphs=[i,j],h_interval=[str(2*lo-1),str(2*hi-1)],conditional_mass='1/36',absolute_mass=str(mass/36),source_profiles=[x['next_profile'],y['next_profile']],native=z,native_authority='Inheritedexact394fullstateexecution, consumedasnecessaryinputtonew395sourceencoder; notrecountedasfreshprimitiveexecution',input_word=word))
# The rejected history/marker alternatives are outside image of the initializedsourceencoder, not silently accepted.
reject=[]
for hist in['E','P','read|0']:
 for mark in[0,1]:
  for work in['_','0','1']:
   if hist=='E'and mark==0:continue
   z=next(r['result']for r in verified['tail_family']if r['tail_at_crossed_address7']==[work,hist,mark]);assert z['status']=='guard-rejected';reject.append(dict(tail=[work,hist,mark],result=z))
out=dict(schema='Theory395ActualEventNativeEncoder-v1',tests=[6,40],source_event='Same registered finitefuture/past cylinder E in Fz(z),Fu(u) from394, with h independentuniform[-1,1] in the actual rho=45/128(1-z²)²(1-u²) density.',source_encoder='H=(h+1)/2, i=floor6H,j=floor36H−6i; choosehalfopenbins modulo measurezeroboundaries. Encode the two retainedgraphwords i,j into one34bitworktape, emptyhistory andmarker0, literalhead0/controlS:read andoriginalP delimiter.',rows=rows,rejected_tail_classes=reject,exact_conditional_law='Because E depends onlyonz,u, h remainsuniformconditionedonE. Thus every pairhasconditionalmass1/36 andabsolute massmu(E)/36. The actualmachine retains both suppliedgraphprofiles atbothmacrocuts throughfullinverse; distributionis the pushforward ofthisexplicit sourceevent, not a randomnesscreatedbydeterministictransitions.',physical_guard='This constructs a sourceevent-to-initial-fullstate encoding and finiteconditionalobserver square. It doesnotintertwine the originalprescribedforce flow withthe machineclock. Analytic395wrapped-shear entropyobstruction excludes the proposedconstant-step Bernoullifactor onthatreceiver.',next='Bind actualoriginalphysicaltime/stoppinglabels tothis eventencoder or construct a differentforce-compatibleflow; extendfull-stateguardchecking to theoriginalgraded95markedadapter.',automatic_promotions=0)
(D/'event-native-encoder-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('registeredE source36pairs and15guardrejects')
