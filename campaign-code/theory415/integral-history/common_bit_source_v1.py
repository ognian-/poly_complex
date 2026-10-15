from pathlib import Path
from itertools import product
import hashlib,json,importlib.util
D=Path(__file__).parent

def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
sampler=load('samp',Path('campaign-code/theory414/integral-history/retained_coupling_sampler_v1.py'));gem=load('gem',D/'continuous_gem_interval_v1.py')
bits=''.join(format(int(hashlib.sha256(('t415-fixed-prefix-'+str(i)).encode()).hexdigest(),16),'0256b')for i in range(16))
streams=[];addresses=[]
for j in range(6):
 ix=[2**j*(2*k+1)-1 for k in range(65536)if 2**j*(2*k+1)-1<len(bits)];addresses.append(ix);streams.append(''.join(bits[i]for i in ix))
assert len(set(i for row in addresses for i in row))==sum(map(len,addresses))
q=json.load(open('campaign-code/theory414/integral-history/sampler-request-0-v1.json'));q['fair_bit_prefix']=streams[0];sout=sampler.execute(q)
gout=gem.execute({'schema':'Theory415ContinuousGEMIntervalRequest-v1','uniform_bit_prefixes':[s[:64]for s in streams[1:]],'precision_bits':8})
assert sout['status']=='SAMPLED'and gout['status']=='PASS'
counts={b:0 for b in product('01',repeat=4)}
for x in product('01',repeat=8):counts[tuple(x[i]for i in [0,1,3,7])]+=1
assert set(counts.values())=={16}
out={'schema':'Theory415RetainedCommonBitSource-v1','status':'PASS','automatic_promotions':0,'source_definition':'Given one declared iid fair-bit sequence b_n, stream j reads b_(2^j(2k+1)-1), k>=0. These disjoint sets partition N; the streams are independent iid fair sequences.','allocation':{'stream0':'actual original rational maximal-coupling sampler','stream1':'Gamma(1)=−log(1-U)','streams2,3,4,5':'two Beta(1,1) break and exponential-coordinate uniform pairs'},'supplied_deterministic_prefix_sha256':hashlib.sha256(bits.encode()).hexdigest(),'supplied_prefix_length':len(bits),'stream_prefix_lengths':list(map(len,streams)),'actual_addresses':addresses,'actual_sampler_result':sout,'actual_GEM_interval_result':gout,'exact_finite_independence_control':{'eight_input_bits':256,'four_disjoint_output_bits':16,'each_pattern_count':16},'independence_proof':'Every finite collection of stream bits uses distinct original coordinates. Product Bernoulli cylinder probabilities therefore factor exactly; this proves independence of all streams and their binary uniform limits.','hostile_shared_prefix':'Reusing the same leading fair bit for a graph selector and the Gamma uniform makes the event bit0=0 force Gamma<log2. The product-source assumption then fails even though both unconditional marginals are individually correct.','scope_guard':'The fixed prefix is a deterministic checked instance, not a proof of randomness. The original coupling still retains its nonzero maximal mismatch, the GEM interval covers finiteZ2 only, and neither source is identified with the physical initialized process.','remaining':'Lower retained stream addressing and adaptive observation into a finite source controller; construct the original source-event-to-physical-law map before asserting a physical random realization.'}
(D/'common-bit-source-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS disjointretainedcommonbit source, actual sampler andGEM2,256exact cylinder controls')
