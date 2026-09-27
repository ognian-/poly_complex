"""Certify a constructed noise model; never certify arbitrary unseen callbacks."""
import sympy as s
from theory288_spectral import ball,mul,inv
from theory291_spectral import sample_oracle
from theory292_spectral import recover_noisy
from theory257_adjudication import install,json_data

def exact_matrix(A):
    if not isinstance(A,s.MatrixBase) or A.shape!=(2,2) or A.free_symbols or A.atoms(s.Float):raise ValueError('exact numeric2x2 matrix')
    return A

def reduced(w):
    if type(w)not in(tuple,list) or any(type(x)is not int or x not in(-2,-1,1,2) for x in w):raise ValueError('literal free-group word')
    w=tuple(w)
    if any(a==-b for a,b in zip(w,w[1:])):raise ValueError('reduced word required')
    return w

def construct(w,c,alpha,V,noise):
    w=reduced(w);c=s.sympify(c);alpha=s.sympify(alpha);V=exact_matrix(V)
    if not 2<=len(w)<=6 or c.is_Rational is not True or c<=0:raise ValueError('native long-word and positive rational scale')
    if alpha.free_symbols or alpha.atoms(s.Float) or s.simplify(alpha*s.conjugate(alpha))!=1 or s.simplify(V.conjugate().T*V)!=s.eye(2):
        raise ValueError('exact unit phase and unitary frame')
    if type(noise)is not dict or len(noise)>256:raise ValueError('finite exact noise support')
    clean={};bounds=[]
    for v,A in noise.items():
        v=reduced(v);A=exact_matrix(A);mass=s.simplify(s.trace(A.conjugate().T*A))
        if mass.is_Rational is not True or mass<0:raise ValueError('exact rational squared Frobenius norm')
        clean[v]=s.ImmutableMatrix(A);bounds.append(mass)
    bound2=max(bounds,default=s.Integer(0))
    if bound2>=c*c/4:raise ValueError('global noise bound must be strictly below c/2')
    native=sample_oracle(w,c,alpha,V);P=s.simplify(V.conjugate().T*s.diag(0,1)*V)
    def callback(v):return native(v)+clean.get(tuple(v),s.zeros(2))
    # Rational margin: use c/2 minus half the certified squared gap converted
    # by sqrt(B)<=c/2 - (c²/4-B)/c (squaring proves the inequality).
    delta=c/2-(c*c/4-bound2)/c
    assert delta>=0 and delta<c/2 and delta*delta>=bound2
    receipt={'scope':'constructed callback only; no arbitrary callback certification',
      'noise_support':[list(v) for v in sorted(clean)],'global_squared_Frobenius_bound':str(bound2),
      'decoder_delta':str(delta),'frame_alignment':'one exact fixed supplied unitary',
      'word_length':len(w),'constructor_knows_word':True,'decoder_receives_word':False,
      'upstream_matrix_checks':len(clean)+1,'automatic_promotions':0}
    return callback,P,delta,receipt

def build():
    rows=[];V=s.Matrix([[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])
    for w in ball(3):
        if len(w)<2:continue
        c=s.Rational(2,3);N={(1,):s.Matrix([[0,c/5],[0,0]]),w:s.Matrix([[c/7,0],[0,0]])}
        cb,P,delta,cert=construct(w,c,s.I,V,N)
        out=recover_noisy(cb,len(w),2*3**(len(w)-1)+1,c,P,delta)
        assert out['word']==list(w)
        rows.append({'word':list(w),'constructor_certificate':cert,'decoder':out})
    # One actual arbitrary-oracle hostile: agrees on every acquired address,
    # violates any finite-support native family at an unqueried long address.
    w=(1,2);cb,P,delta,cert=construct(w,s.Integer(1),1,s.eye(2),{})
    out=recover_noisy(cb,2,7,s.Integer(1),P,delta)
    address=(1,)*10;assert list(address) not in out['queries']
    def fake(v):return cb(v)+(s.eye(2)*100 if tuple(v)==address else s.zeros(2))
    hostile=recover_noisy(fake,2,7,s.Integer(1),P,delta)
    assert hostile==out and fake(address)!=cb(address)
    install('theory293-spectral.json',json_data({'schema':'Theory293Spectral-v1','certified_models':rows,
      'finite_observation_separator':{'unseen_address':list(address),'same_transcript':True,'decoder':hostile},
      'automatic_promotions':0}));print('PASS48 certified constructed models and finite-observation hostile')
if __name__=='__main__':build()
