"""Advisory association audit. Classifications are manually chosen, not lexical."""
import json,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[3]; O=Path(__file__).parent
p=R/'campaign-code/theory388/root/selected-records-input-v1.json'; obj=json.loads(p.read_text())
# A: the displayed source mechanism is executed on this record's declared receiver.
# B: source premise/guard is tested against the record, without invoking its conclusion.
# C: separately reviewed campaign investigation; no map to this record established.
# D: real adjacent mathematics independently derived, not a consequence of this source.
choices={
0:{19:'B'},1:{19:'B'},2:{22:'B'},3:{7:'A',52:'A'},
4:{9:'A',45:'A'},5:{9:'A',45:'A'},6:{34:'A'},7:{12:'B'},
8:{5:'A',16:'C'},9:{46:'B'},10:{23:'B',24:'B',32:'B',33:'B'},
11:{20:'B',33:'C'},12:{25:'B'},13:{26:'D',27:'D'},
14:{36:'B',30:'B',52:'B'},15:{6:'C'},16:{6:'C',53:'C'},
17:{6:'A',53:'C',30:'B'},18:{36:'C'},19:{1:'D',55:'D'},20:{4:'C'},
21:{42:'D',48:'D'},22:{6:'B',8:'B',30:'B',52:'B'},23:{14:'A'},
24:{44:'A'},25:{28:'B',37:'A',53:'D'},26:{28:'C',38:'B'},
27:{40:'A',44:'A',48:'B'},28:{13:'A',14:'A'},29:{41:'A'},30:{3:'A'},
31:{3:'C'},32:{4:'C',38:'D',53:'A'},33:{6:'A',30:'B'},
34:{2:'B',4:'C',53:'B',16:'D'},35:{22:'B'},36:{21:'B'},
37:{15:'D',23:'D',31:'D',47:'A',50:'D',57:'D'},38:{12:'A'},
39:{35:'A'},40:{12:'A'},41:{29:'A'},42:{15:'D',17:'B',18:'B',31:'D',50:'D',57:'D'},
43:{39:'A'},44:{40:'A',53:'B'},45:{10:'A'}}
classes={'A':'receiver-local-mechanism-execution','B':'receiver-local-source-guard-investigation','C':'campaign-context-only','D':'independently-derived-adjacent-mathematics'}
reasons={
'A':'The reviewed changed calculation instantiates the stated mechanism on this record\'s declared finite/local receiver. Its exact coefficient, domain and missing-original-map guards still apply; no full source action closes.',
'B':'The source antecedent, missing operand or authority guard is compared with this record\'s actual receiver. This is a local source investigation, not an invocation of the source conclusion and not a new executable producer by itself.',
'C':'The association points to a valid separately reviewed campaign investigation, but supplies no receiver-local map from that investigation into this record. Preserve as a contextual link; do not label it an application or count it as this record\'s paper execution.',
'D':'The associated exact calculation is independently derived adjacent mathematics. Source review informs the guard/comparison, but the paper theorem does not imply this record\'s construction. Preserve the independent derivation and do not infer paper transport.'}
special={
(13,26):'Perfect scalar tensor/limit exchange is on the specified specialized pro-system. The source Nygaard length/minor example and original Ainf input are distinct.',
(13,27):'Contractible perfect-scalar exchange cone is exact adjacent mathematics; source Nygaard semilinear structure is not supplied.',
(19,1):'The cochain correction J and source norm bound are separately verified on the marked carrier. They are not the proof of the radius/KKT wall statement.',
(19,55):'The cochain correction/source norm estimate is distinct from the Cayley–Menger marked wall determinant computation, despite sharing marked rows.',
(21,42):'Geometric H1 norm, candidate character lattice and finite-field tame residue are separate exact computations; neither primitive Tate marking nor paper Milnor/Kummer comparison is supplied.',
(21,48):'Critical nilpotent recursion and Milnor residues are independently reconstructed. Source21 does not establish the native Kummer comparison.',
(37,47):'Actual q=2 Hermitian lines and explicit unimodular Picard basis implement the cycle/Gram mechanism locally; general integral saturation is not imported.',
(9,46):'Formal-Lie comparison antecedents are tested and fail for the proposed alphap analogy: no unital F2→Z/32. The chain ghost remains independent valid mathematics.',
(42,17):'Finite Weil phases are compared with the CM construction, but no common arithmetic cover, rational H1 maps or global source switch is supplied.',
(42,18):'The actual Jacobian quotient and Hom(E,B)=0 cup obstruction test an intended source route; they do not realize its H1 switch.'}
rows=[]
for i,r in enumerate(obj['records']):
 for j,a in enumerate(r['source_action_results']):
  ordinal=a.get('source_action_ordinal'); test=r.get('test_ordinal')
  if ordinal is None:
   code='A'; reason={'2609.34751':'Exact constrained positive quadratic Schur method is independently reconstructed in graded chain sections; no p-convex PDE theorem is transported.','2609.40042v1':'The Nomizu trace mechanism is implemented with explicit zero isotropy and sign conventions on the actual positive metric; no Einstein conclusion is imported.','2609.17183v1':'Signature-aware Koszul/Ricci contraction is implemented with separate timelike controls; the positive metric result does not import a Lorentzian soliton theorem.'}[a['paper']]
  else:
   code=choices[ordinal].get(test,'C');reason=special.get((ordinal,test),reasons[code])
   if ordinal==37 and code=='D':reason='Actual CM11/order or K3 graph integral lattice computation is independent of the Hermitian paper\'s rational-span theorem. General integral saturation is expressly not supplied by that source.'
  rows.append({'record_id':r['id'],'record_index':i,'association_index':j,'source_action_ordinal':ordinal,'paper':a.get('paper'),'test_ordinal':test,'classification':classes[code],'reason':reason,'literal_source_action_closed':False,'automatic_promotions':0,'counts_as_new_independent_experiment':False,'may_label_as_this_record_paper_mechanism_execution':code=='A','original_association_sha256':hashlib.sha256(json.dumps(a,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()})
out={'schema':'Theory388PublicSourceAssociationAudit-v1','root_adjudicated':False,'automatic_promotions':0,'input':{'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'classification_is_advisory':True,'classification_not_new_execution_credit':'This audit never counts source associations as independent experiments. Only original implementation/derivation work can earn paper-to-execution credit.','counts':dict(collections.Counter(x['classification'] for x in rows)),'rows':rows}
(O/'source-association-classifications-v1.json').write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
print(len(rows),out['counts'])
