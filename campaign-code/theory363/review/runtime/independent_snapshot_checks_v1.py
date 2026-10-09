"""Independent finite operational controls. No author fixtures or current activation."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import json, os, stat, sys
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from verified_pin_snapshot import VerifiedPinSnapshot as Snapshot, FilesystemThreatGuard, SnapshotRejected
GUARD=FilesystemThreatGuard('independent ordinary Linux fixture; conditional local metadata profile',True,True,True,True)
checks=[]
def sha(p): return sha256(p.read_bytes()).hexdigest()
def record(name,**facts): checks.append(dict(name=name,status='PASS',**facts))
def new(d,name,payload=b'abcdefgh'*17000,cls=Snapshot, runtime=lambda:None):
    p=d/name; p.mkdir(); f=p/'pinned'; f.write_bytes(payload)
    pins={str(f):sha(f)}; calls=[]
    def auth(): calls.append(True)
    s=cls(pins,authorization=auth,runtime_invariants=runtime,filesystem_guard=GUARD)
    return f,pins,s,calls

def rejection(name,s,pins,phrase=None,repair=None):
    try: s.check(expected_pin_map=pins)
    except SnapshotRejected as e:
        assert phrase is None or phrase in str(e),(name,str(e))
        first=str(e)
    else: raise AssertionError(name+' accepted')
    if repair: repair()
    try:s.check(expected_pin_map=pins)
    except SnapshotRejected as e: assert 'complete reinitialization' in str(e)
    else:raise AssertionError(name+' recovered silently')
    record(name,rejection=first,poison_after_repair=True)

with TemporaryDirectory(prefix='independent-',dir=BASE) as temporary:
    d=Path(temporary)
    f,pins,s,calls=new(d,'baseline')
    assert len(calls)==2 and s.statistics['initial_sha_reads']==1
    for _ in range(4): s.check(expected_pin_map=pins)
    assert len(calls)==2 and s.statistics['changed_signature_sha_reads']==0
    record('mandatory initial stable hash; repeated unchanged reuse',statistics=dict(s.statistics),authorization_calls=2)
    # Constructor cannot treat authorization success as substitute for exact every-pin SHA.
    try:Snapshot({str(f):'0'*64},authorization=lambda:None,runtime_invariants=lambda:None,filesystem_guard=GUARD)
    except SnapshotRejected as e:assert 'expected source bytes' in str(e)
    else:raise AssertionError('wrong initial digest accepted')
    record('wrong initial digest independently rejected')
    for label,guard in [('false',FilesystemThreatGuard('x',True,False,True,True)),('nonliteral',FilesystemThreatGuard('x',True,True,1,True)),('missingidentity',FilesystemThreatGuard('',True,True,True,True))]:
        try:Snapshot(pins,authorization=lambda:None,runtime_invariants=lambda:None,filesystem_guard=guard)
        except SnapshotRejected:pass
        else:raise AssertionError('weak guard accepted '+label)
    record('guard booleans must be literal True and identity explicit')
    f,pins,s,_=new(d,'touch')
    os.utime(f,ns=(f.stat().st_atime_ns,f.stat().st_mtime_ns+1000000))
    s.check(expected_pin_map=pins); assert s.statistics['changed_signature_sha_reads']==1
    record('benign timestamp change requires stable SHA')
    f,pins,s,_=new(d,'linkcount')
    link=f.parent/'hardlink';os.link(f,link)
    s.check(expected_pin_map=pins);assert s.statistics['changed_signature_sha_reads']==1
    link.write_bytes(b'Q'*f.stat().st_size)
    rejection('hardlink alias byte modification fails expected SHA',s,pins,'expected source bytes')
    f,pins,s,_=new(d,'restoredmtime')
    prior=f.stat();old=f.read_bytes();f.write_bytes(b'R'*len(old));os.utime(f,ns=(prior.st_atime_ns,prior.st_mtime_ns))
    assert f.stat().st_ctime_ns!=prior.st_ctime_ns
    rejection('equal size restored mtime uses ctime then exact SHA',s,pins,'expected source bytes',lambda:f.write_bytes(old))
    f,pins,s,_=new(d,'sameinode')
    replacement=f.parent/'replacement';replacement.write_bytes(f.read_bytes());os.replace(replacement,f)
    s.check(expected_pin_map=pins);assert s.statistics['changed_signature_sha_reads']==1
    record('same bytes replacement requires SHA; fixed physical path allowed')
    f,pins,s,_=new(d,'fifo')
    f.unlink();os.mkfifo(f)
    rejection('regular to FIFO fails before blocking',s,pins,'regular physical pin')
    f,pins,s,_=new(d,'symlinkroute')
    direct=f.parent/'route';direct.symlink_to(f.name)
    pins={str(direct):sha(f)}
    s=Snapshot(pins,authorization=lambda:None,runtime_invariants=lambda:None,filesystem_guard=GUARD)
    equal=f.parent/'samebytes';equal.write_bytes(f.read_bytes());direct.unlink();direct.symlink_to(equal.name)
    rejection('same bytes distinct symlink physical target rejected',s,pins,'physical target changed')
    f,pins,s,_=new(d,'lexical')
    route=f.parent/'route';route.symlink_to(f.name)
    pins={str(route):sha(f)}
    s=Snapshot(pins,authorization=lambda:None,runtime_invariants=lambda:None,filesystem_guard=GUARD)
    route.unlink();route.symlink_to('./'+f.name)
    s.check(expected_pin_map=pins);assert s.statistics['changed_signature_sha_reads']==1
    record('lexical symlink rewrite to same physical target is rehashed')
    p=d/'intermediate';p.mkdir();left=p/'left';right=p/'right';left.mkdir();right.mkdir()
    (left/'leaf').write_bytes(b'fixed');(right/'leaf').write_bytes(b'fixed');route=p/'route';route.symlink_to('left',target_is_directory=True)
    pins={str(route/'leaf'):sha(left/'leaf')};s=Snapshot(pins,authorization=lambda:None,runtime_invariants=lambda:None,filesystem_guard=GUARD)
    route.unlink();route.symlink_to('right',target_is_directory=True)
    rejection('intermediate directory symlink retarget covered',s,pins,'physical target changed')
    f,pins,s,_=new(d,'pinmap')
    changed={str(f):'1'*64};rejection('same paths rewritten expected digests rejected',s,changed,'pin set changed')
    f,pins,s,_=new(d,'aliasadded')
    rejection('additional lexical pin occurrence rejects without auto reseal',s,{**pins,str(f.parent/'../aliasadded/pinned'):sha(f)},'pin set changed')
    owner={'reject':False}
    def runtime():return not owner['reject']
    f,pins,s,_=new(d,'runtime',runtime=runtime);owner['reject']=True
    rejection('explicit False runtime invariant fails and poisons',s,pins,'explicitly rejected')
    class ThreeBatchRace(Snapshot):
        armed=False;counter=0
        def _batch(self):
            result=super()._batch()
            if self.armed:
                self.counter+=1
                if self.counter==2:
                    p=Path(next(iter(self.expected)));p.write_bytes(b'S'*p.stat().st_size)
            return result
    f,pins,s,_=new(d,'lastbatch',cls=ThreeBatchRace);s.armed=True
    rejection('mutation after agreeing two batches caught by final batch',s,pins,'before snapshot refresh')
    class DuringHash(Snapshot):
        armed=False
        def _after_chunk(self,path,index):
            if self.armed and index==1:
                self.armed=False;p=Path(path);replacement=p.parent/'swap';replacement.write_bytes(p.read_bytes());os.replace(replacement,p)
    f,pins,s,_=new(d,'readswap',cls=DuringHash);os.chmod(f,stat.S_IMODE(f.stat().st_mode)^stat.S_IXUSR);s.armed=True
    rejection('equal bytes path replacement during stable descriptor hash rejected',s,pins,'during stable SHA')
    f,pins,s,_=new(d,'runtimepinmap')
    mutable=dict(pins);active={'yes':False}
    def runtime():
        if active['yes']:mutable[str(f)]='2'*64
    s=Snapshot(pins,authorization=lambda:None,runtime_invariants=runtime,filesystem_guard=GUARD);active['yes']=True
    rejection('runtime callback pin-map write caught by final exact equality',s,mutable,'pin set changed during')
    # Initial authorization itself is bracketed; late changes cannot become new accepted bytes.
    f=d/'initlate';f.write_bytes(b'original');pin={str(f):sha(f)};called=[]
    def lateauth():
        called.append(True)
        if len(called)==2:f.write_bytes(b'changed!')
    try:Snapshot(pin,authorization=lateauth,runtime_invariants=lambda:None,filesystem_guard=GUARD)
    except SnapshotRejected as e:assert 'across full initial' in str(e)
    else:raise AssertionError('late initial authorization race accepted')
    record('initial full authorization late mutation caught by closing batch')
receipt={'schema':'Theory363IndependentSnapshotControls-v1','status':'PASS','authority':'independent finite software controls under explicit filesystem guard; no activation or mathematical proof','automatic_promotions':0,'checks':checks,'code_pin':{'path':'apoly/verified_pin_snapshot.py','sha256':sha(ROOT/'apoly/verified_pin_snapshot.py')},'author_fixture_executed':False,'current_backend_instantiated':False,'guard':GUARD.__dict__,'limits':['No universal cryptographic guarantee from unchanged metadata.','No lease protects an unleased consumer against arbitrary concurrent path swaps.','Trusted process/kernel and truthful non-restorable change metadata are premises.']}
(BASE/'independent-snapshot-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','checks':len(checks)}))
