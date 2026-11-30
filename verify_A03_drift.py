"""B038 numerical checks of A03. Requires scipy. Not formal or exact certification."""
import math
from scipy.integrate import quad
from scipy.special import ndtr
D=1.; beta=1.
for v in [-2.,-1.,-.5,0.,.5,1.,2.]:
 h=v/D
 for x in [.2,1.,2.]:
  for t in [.3,1.5]:
   def p(y):
    return ndtr((v*t-y)/math.sqrt(2*D*t))+math.exp(h*y)*ndtr((-v*t-y)/math.sqrt(2*D*t))
   def F(s):
    if s==0: return 0.
    return ndtr((v*s-x)/math.sqrt(2*D*s))+math.exp(h*x)*ndtr((-v*s-x)/math.sqrt(2*D*s))
   def K(y):
    z=min(x,y)
    return math.expm1(h*z)/(D*h) if h else z/D
   b=quad(lambda s:1-F(s),0,t,epsabs=1e-11)[0]
   kb=quad(lambda y:K(y)*p(y)*math.exp(-h*y),0,x,epsabs=1e-11)[0]+quad(lambda y:K(y)*p(y)*math.exp(-h*y),x,50,epsabs=1e-11)[0]
   assert abs(b-kb)<2e-9,(v,x,t,b,kb)
print('finite-horizon kernel: 42/42 pass (truncation y=50, numerical only)')
for v in [-.8,-.5,0.,.5,.8]:
 r=(1-v*v)/4
 k=(math.sqrt(v*v+4*r)-v)/2
 J=quad(lambda x:math.exp(-(1-k)*x)*(-math.expm1(-k*x))/r,0,math.inf)[0]
 def mix(x):
  rs=[r/2,2*r]; weights=[.55,.45]; ks=[(math.sqrt(v*v+4*z)-v)/2 for z in rs]
  l=[-a*x for a in ks]; m=max(l); denom=sum(w*math.exp(z-m) for w,z in zip(weights,l))
  b=sum(w*(-math.expm1(z))/rr for w,z,rr in zip(weights,l,rs))
  return math.exp(-x-m)*b/denom
 Jmix=quad(mix,0,math.inf)[0]
 assert abs(J-4/(1+v)**2)<1e-8 and Jmix>J
 print(v, r,J,Jmix)
