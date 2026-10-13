"""Campaign-only field-aware ranking, with unchanged qualified return records.
No source mutation, mathematical execution, native binding or promotion.
"""
import json,math,re,unicodedata
STOP=set('a an and are as at be been being by can could did do does each every for from had has have how i if in into is it its may might of on or our should that the their them these they this those to was were what when where which while who will with would you your all same named pinned current atlas expose listed preserving satisfying hard obligation obligations client clients question receiver native s'.split())
WEIGHTS={'id':2,'title':2,'statement':3,'actual_receiver':2,'remaining_operand':0.5,'guards':0.25}
PRIMARY={'id','title','statement','actual_receiver'}
def tokens(s):
 s=''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c))
 s=re.sub(r'([a-z0-9])([A-Z])',r'\1 \2',s)
 return set(re.findall(r'[a-z0-9]+',s.lower()))-STOP
def value_text(v):
 if isinstance(v,str):return v
 if isinstance(v,list):return ' '.join(value_text(x) for x in v)
 if isinstance(v,dict):return ' '.join(value_text(x) for x in v.values())
 return ''
class FieldRanker:
 def __init__(self,qualified_records):
  self.records=qualified_records;self.index=[];counts={}
  for row in qualified_records:
   fields={k:tokens(value_text(row.get(k,''))) for k in WEIGHTS};self.index.append(fields)
   for token in set().union(*fields.values()):counts[token]=counts.get(token,0)+1
  self.idf={t:1+math.log((len(qualified_records)+1)/(n+1)) for t,n in counts.items()}
 def query(self,question,limit=4):
  if type(question)is not str or not question.strip() or len(question)>4096:raise ValueError('nonempty question, at most4096 characters')
  if type(limit)is not int or not 1<=limit<=16:raise ValueError('limit1..16')
  terms=tokens(question);matches=[]
  for row,fields in zip(self.records,self.index):
   exact=question in [row['id'],*row.get('parents',[])]
   overlap=terms & set().union(*(fields[k] for k in PRIMARY));coverage=len(overlap)/len(terms) if terms else 0
   if not exact and (len(overlap)<min(2,len(terms)) or coverage<0.34 or not terms):continue
   score=sum(WEIGHTS[k]*sum(self.idf[t] for t in terms & words) for k,words in fields.items())
   matches.append({'id':row['id'],'exact_address':exact,'score':score,'primary_query_coverage':coverage,'shared_primary_terms':sorted(overlap),'field_matches':{k:sorted(terms&w) for k,w in fields.items() if terms&w},'record':json.loads(json.dumps(row))})
  matches.sort(key=lambda m:(not m['exact_address'],-m['score'],m['id']))
  return {'schema':'Theory396FieldQueryPrototype-v2','question':question,'content_terms':sorted(terms),'eligible_records':len(matches),'matches':matches[:limit],'full_eligible_order':[r['id'] for r in matches],'automatic_promotions':0,'native_execution':False,'native_checker_calls':0,'native_input_inferred':False,'authority':'read-only ranking prototype; mathematical source authority and every qualified record field preserved','empty_result_bound':'frozen fields, literal query, thresholds and display cap only; no no-path claim'}
