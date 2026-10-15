"""Propose current detached views of six historical NPT rows; no atlas writes."""
from independent_probe_v1 import *
def main():
 source=read('campaign-code/theory417/root/current-qualification-proposals-v3.json');q=next(x for x in source['qualifications']if x['id']=='t417-current-NPT-exact-normalization');rows=[]
 for n,remove in [(414,2),(415,3),(416,2)]:
  path=f'atlas-deltas/theory{n}/reviewed-records-v1.json';records=read(path)['records']
  for ordinal in (9,45):
   ident=f't{n}-analytic-{ordinal}';r=next(x for x in records if x['id']==ident)
   # Exact sentence counts are receiver-specific and reviewed below. Split on
   # sentence-space, never on decimal points inside the historical quotient.
   parts=r['statement'].split('. ');old='. '.join(parts[:remove])+'.';tail='. '.join(parts[remove:])
   assert tail and all(token not in tail.lower()for token in('npt','gradient','quotient')),(ident,tail)
   current=q['completed_input']+' '+q['qualification']+' '+tail
   guard='Current NPT state claims require exact division of each retained matrix and fixed direction by trace7200061/7200000; raw historical quotient and raw-gradient labels are not normalized-objective certificates. The repair covers selected retained414–417 endpoints only.'
   rows.append(dict(record_id=ident,historical_record_sha256=hashlib.sha256(json.dumps(r,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest(),current_statement=current,current_guards=r['guards']+[guard,q['remaining_boundary']],retained_residual=q['remaining_boundary']+' Retain the unrelated original receiver residuals: '+r['remaining_operand'],native_execution=False,automatic_promotions=0,evidence=q['evidence'],qualification_id=q['id'],historical_source=pin(path),removed_historical_NPT_clause=old,unrelated_statement_suffix_retained_exactly=tail))
 out=dict(schema='Theory417HistoricalNPTQualificationProposal-v1',root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,source=pin('campaign-code/theory417/root/current-qualification-proposals-v3.json'),qualifications=rows,unchanged_historical_record_bytes=True,query_adapter=pin('apoly/reviewed_frontier_qualified.py'),adoption_instructions='Root merge these six rows by record_id into ReviewedRecordReceiverQualifications-v1, retaining other qualifications. The current qualified lookup installs current_statement/current_guards while preserving historical statement/hash. Public old-ID queries must verify actual returned current_receiver_qualification. No automatic correction of unlisted411–413 or exploratory candidates is claimed.',implementation=pin(__file__))
 print(json.dumps(put('historical-npt-qualification-proposals-v1.json',out)))
if __name__=='__main__':main()
