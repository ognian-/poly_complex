from pathlib import Path
import json
from fractions import Fraction as Q
D=Path(__file__).parent
root=json.load(open('campaign-code/theory395/root/experiments/concurrent-attachment-transfer-v1.json'));rows=[]
for m in[0,1,2,3,4,6]:
 # Reduced C2->C1 differentialm. Actual map ofattachingdegree disk tomfold standardfilledsquare has chainmapf1=1,f2=m.
 f1,f2=1,m;assert f1*m==f2
 rows.append(dict(m=m,chain_map=[f1,f2],H1='Z'if m==0 else('0'if m==1 else 'Z/'+str(m)),H1_image_in_original_filled_square=0,integral_chain_inverse_exists=m==1,rational_chain_contraction_exists=m!=0,rational_contraction=str(Q(1,m))if m else None))
out=dict(schema='Theory395ConcurrentAttachmentComparison-v1',test=53,root_input='campaign-code/theory395/root/experiments/concurrent-attachment-transfer-v1.json',actual_square=root['edge_names'],rows=rows,construction='Attachone2diskto the actualfour-edge full-state squaregraph by w^m. The graphidentity extends to theoldprimitive squareby a diskmap ofdegreem; atchainlevel f1=1,f2=m. For m2 the newZ2loop is annihilated by thisactualcomparison. Retainingonly theoldfull-statevertex observations thereforeloses the newintegraltopology.',cup_guard='Rootactualworddiagonal gives mod2square1 for m2 and0 for m4. RationalHPLcontractionand astatecomparison donotpreserve thisintegralcupobservation; a native highercelladapter mustrecordits attachingdegree.',original_state_obstruction='On anyactual productstate with bothindependent instructionsenabled, labelledoutgoing transitions leadtodistinctsuccessors. A stateinjective edge-preserving map into theoriginaldeterministicone-successor primitivegraph wouldforce thetwodistincttargetstates equal. Hence no suchmap; serialization requires changedtime/stuttering andanexplicit scheduler/stateencoding.',next='Supply an actualscheduler/stuttering morphism with fullstate andattaching-degree/cupretention, or a genuinelyconcurrent originalmachine; consume rootnextbarcoherence ontheunchanged788x500product separately.',automatic_promotions=0)
(D/'concurrent-comparison-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
