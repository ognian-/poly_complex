"""Conservative exact-operand source-role recheck for every frozen binding.

Grouping uses literal question plus all literal guards. No keyword classifier,
mathematical-family equality, or inferred native transport is used. These are
bounded packet-relative missing-substitution investigations, not source theorems
or finished producer actions.
"""
import json,pathlib,gzip,hashlib,collections,datetime
P=pathlib.Path(__file__).parent;G=P.parent/'geometry'
def load(p):
 p=pathlib.Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def can(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def dh(v):return hashlib.sha256(can(v)).hexdigest()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
rp=load(G/'complete-receiver-passes-v1.json.gz')['passes'];reads=load(G/'primary-source-reads-before-constructor-v1.json.gz');q=load(G/'questions-before-constructor-v1.json');actions=load(P/'literal-action-corrections-v1.json')['rows']
groups=collections.defaultdict(list)
for r in rp:groups[dh({'literal_question':r['literal_current_operand'],'literal_guards':r['literal_guards']})].append(r)
def operand(s):
 try:t=json.loads(s)if isinstance(s,str)else s
 except Exception:t=s
 if isinstance(t,dict):
  t=t.get('exact_prepared_pending_mathematics',t)
  t=t.get('inherited_typed_remaining_operand',t.get('original_remaining_operand',t))
  if isinstance(t,dict):t=t.get('original_remaining_operand',t)
 return t
# These endpoint declarations are read from the independently checked evidence,
# not ranked from words in the original query. They retain the actual receivers.
actual_outputs=[
 {'id':'pair','receiver':'two original rank2 E/F CM15 Hermitian spaces','supplied':'two exact rational isometries','missing_interface':'No common finite Schwartz input, surface H1 maps, period/cycle or target transport'},
 {'id':'ramified','receiver':'literal cubic329 seed2 nine-variable Grassmann chart in the declared local fields','supplied':'specific complete finite branch deaths13/17 and GF4 series64/256 at7/9','missing_interface':'No characteristic-zero point/cycle, full other-chart inventory or nonzero Betti residual'},
 {'id':'Abel','receiver':'actual smooth C5 Jacobian and its symmetric products','supplied':'actual principal polarization, q5 and restricted type(3,3), Abel maps and RR fibres','missing_interface':'No original nodal/universal sheaf family, strong target correspondence or full physical84 periods'},
 {'id':'MHS','receiver':'A minus A[3], explicitly translated to A minus(c0+A[3]) over C','supplied':'rational algebraic G81 projector and actual coset translation','missing_interface':'No integral equivariant split, original same-open Fermat/SNC comparison or boundary-period forms'},
 {'id':'W5','receiver':'genus7 C15 Jacobian','supplied':'actual effective W5 with integral Betti class theta^2/2','missing_interface':'No twelve exceptional CH2 producers, cross-piece gluer or Chow division identity'},
 {'id':'Floer','receiver':'chosen T*S1 with periodized compact cutoff agreeing on D','supplied':'exact transported branes and source-conditional wrapped fibre continuation','missing_interface':'No original native forcing/response map, global old deck seam, original metric or moment group action'}
]
out=[];source_table={}
for gid,rs in groups.items():
 first=rs[0];sourcepasses=[];seen=set()
 for r in rs:
  for s in r['source_proposals']:
   ci=s['catalog_index']
   if ci in seen:continue
   seen.add(ci);roles=s['source_native_role_tuple'];spans=[]
   for ri in s['fresh_primary_read_indices']:
    rr=reads['reads'][ri];spans.append({'read_index':ri,'source':rr['source'],'start_line':rr['start_line'],'end_line':rr['end_line'],'encoding':rr['encoding'],'mathematical_text_available':not rr['source']['path'].endswith('.pdf')})
   # The submitted receipt explicitly has no source/receiver substitution map.
   # A source operation on its named inputs is not an operation on an arbitrary
   # original target. Rejecting the absent input-binding preserves its theorem
   # hypotheses without turning that rejection into an impossibility theorem.
   assert s['actual_supplied_source_transport_map']is False
   source_table[str(ci)]={'catalog_index':ci,'mechanism_id':s['mechanism_id'],'exact_source_inputs':roles['inputs'],'source_operation':roles['operation'],'source_outputs':roles['outputs'],'source_guards':roles['guards'],'source_residual':roles['residual'],'source_cheapest_required_probe':roles['cheap_test'],'primary_spans':spans,'raw_PDF_anchor_qualification':'For read367/368 consume independently decoded native pages and the PDF scope corrections; raw Latin1 line numbers are not decoded text anchors.'if ci in [17890,17892]else None,'authority':'source-role/interface investigation; source whole theorem not independently certified'}
   sourcepasses.append({'source_role_table_ref':str(ci),'actual_receiver_substitution_map_supplied':False,'guard_rejection':'No receiver-local substitution/identification is supplied from these exact source inputs to this literal target operand. The source operation therefore remains conditional on this receiver; its outputs are not admitted as the requested map/cycle/field/chain/metric. This rejects only the submitted composition under the frozen evidence.','missing_producer_obligations':sorted({r['parent']for r in rs}),'precise_missing_input':operand(first['literal_current_operand']),'automatic_promotions':0})
 aliases=[]
 for r in rs:
  aliases.append({'binding_index':r['binding_index'],'parent':r['parent'],'facet_id':r['facet_id'],'full_original_binding_hash':r['full_original_binding_hash'],'full_literal_question_ref':{'manifest':pin(G/'complete-receiver-passes-v1.json.gz'),'json_pointer':'/passes/'+str(r['binding_index'])+'/literal_current_operand','canonical_sha256':dh(r['literal_current_operand'])},'literal_original_guards':r['literal_guards'],'complete_context_refs':r['complete_context_refs'],'current_context_hash':r['current_context_hash'],'original_completion_tests_preserved':True,'remaining_operand_after':'Unchanged exact original operand at the pinned full_literal_question_ref'})
 # Role-correct original source action is additional evidence, not an assertion
 # that an unrelated source has the same role because it shares vocabulary.
 applicable=[{'action_index':a['action_index'],'parent':a['parent'],'manual_source_pass_ref':{'manifest':pin(P/'literal-action-corrections-v1.json'),'json_pointer':'/rows/'+str(a['action_index'])}}for a in actions if a['parent']in{r['parent']for r in rs}]
 out.append({'group_id':gid,'grouping_rule':'identical complete literal question plus identical literal guards only','literal_question_ref':aliases[0]['full_literal_question_ref'],'literal_guards':first['literal_guards'],'exact_receiver_demand':operand(first['literal_current_operand']),'bindings':aliases,'source_role_passes':sourcepasses,'actual_new_output_comparison_ref':'top-level actual_new_outputs','original_role_manual_action_passes':applicable,'bounded_conclusion':'Six newly checked outputs have exactly the declared receivers/interfaces above. No source transport map is supplied by the frozen proposal packet for the literal target demand. Retain its exact missing producer input and all guards; this packet-relative rejection is not a theorem of nonexistence. Root decides whether a scoped output addresses a local subquestion.','all_native_producers_pending':True,'full_parent_closed':False,'source_claims_promoted':False,'root_adjudication_required':True,'automatic_promotions':0})
assert sum(len(r['bindings'])for r in out)==496
raw=can({'schema':'Theory373GeometryAppendOnlyExactOperandRolePasses-v1','append_only_to':pin(G/'supplement-seal-v1.json'),'bindings':496,'literal_groups':len(out),'actual_new_outputs':actual_outputs,'source_role_table':source_table,'source_role_rejection_rule':'An operation with named source inputs needs an actual receiver-local substitution/map retaining guards; all frozen source proposals explicitly declare actual_supplied_source_transport_map=false. New scoped outputs do not supply undeclared interfaces.','groups':out,'authority':'independent exact-operand and source-role interface investigation; manual source passes stay source-scoped; root adjudication required','full_parent_closures':0,'automatic_promotions':0,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
(P/'binding-role-corrections-v1.json.gz').write_bytes(gzip.compress(raw,mtime=0))
print('PASS',len(out),'exact literal groups covering496 bindings; no keyword grouping')
