import mpmath as mp
for prec in [30,60,90]:
 mp.mp.dps=prec
 def psi(t):
  z=mp.sqrt(mp.mpf(3)*mp.exp(t)/4)
  return mp.log(z)+mp.euler-mp.cos(z)*mp.ci(z)-mp.sin(z)*(mp.si(z)-mp.pi/2)
 def ker(t):
  r=mp.exp(t)
  if t<=0:return r**mp.mpf('1.5')/mp.gamma(mp.mpf('1.5'))
  return r*2/(mp.sqrt(r)+mp.sqrt(r-1))/mp.sqrt(mp.pi)
 f=lambda t:ker(t)*mp.exp(-6*psi(t))
 norm=1-mp.exp(-6*psi(0))
 for sub in [0,1]:
  split=list(range(-50,41)) if sub else [-50,-10,0,2,5,10,20,40]
  vals=[mp.quad(f,split[i:i+2]) for i in range(len(split)-1)]
  print(prec,sub,mp.fsum(vals)/norm,flush=True)
