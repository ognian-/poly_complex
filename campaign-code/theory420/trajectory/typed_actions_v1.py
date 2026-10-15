"""Small finite receiver-preserving DAG language; not the native atlas AST."""
ACTIONS={
 'record-to-halt':('LiteralFairTapePrefix','ActualIndexedBitStreams'),
 'pause':('LiteralFairTapePrefix','ReachableRecorderCheckpoint'),
 'resume':('ReachableRecorderCheckpoint','ActualIndexedBitStreams'),
 'Gamma-handoff':('ActualIndexedBitStreams','ConditionalOneSidedInfiniteAcceptance'),
 'conditional-entropy':('ConditionalEntropyRequest','ConditionalEntropyCertificate'),
 'selected-Laplace':('SelectedLaplaceRequest','SelectedLaplaceEnclosure'),
 'adaptive-Cech':('OriginalCechRequest','OriginalCechFVResidue')}
def validate(plan,initial_type):
 if type(plan)is not list or not 1<=len(plan)<=8:raise ValueError('finite1..8nodeplan')
 for row in plan:
  if type(row)is not dict or set(row)!={'op','input'}:raise ValueError('exact action fields')
  if type(row['op'])is not str or row['op']not in ACTIONS:raise ValueError('unknown typed action')
  if type(row['input'])is not int or not -1<=row['input']<len(plan):raise ValueError('genuine bounded input index')
 done={};active=set()
 def visit(i):
  if i==-1:return initial_type
  if i in active:raise ValueError('cyclic action dependency')
  if i in done:return done[i]
  active.add(i);row=plan[i];source=visit(row['input']);need,target=ACTIONS[row['op']]
  if source!=need:raise ValueError('receiver type mismatch: '+source+' to '+need)
  active.remove(i);done[i]=target;return target
 for i in range(len(plan)):visit(i)
 return [done[i]for i in range(len(plan))]
