import wave,numpy as np;sr=48000;rng=np.random.default_rng(1);
def emit(s,d,kind,v,p=0,h=1):
 n=int(sr*d);t=np.arange(n)/sr;u=t/d
 noise=rng.normal(size=n)
 def low(k):return np.convolve(noise,np.ones(k)/np.sqrt(k),'same')
 def sine(f):return np.sin(2*np.pi*f*t)
 if kind=='pop':y=np.sin(2*np.pi*h*(510*t-.011*375*(1-np.exp(-t/.011))))*np.exp(-t*26)+.17*noise*np.exp(-90*t)
 if kind=='pen':y=(low(6)-low(15))*(.38+.62*np.sin(185*t)**2)*np.sin(np.pi*u)**.7
 if kind=='swish':y=(low(59)+.3*low(13))*np.exp(-((u-.58)/.23)**2)
 if kind=='click':y=(sine(h*1320)+.45*sine(h*2260)+.48*noise)*np.exp(-96*t)+.8*sine(243)*np.exp(-34*t)
 if kind=='drop':y=(sine(95*h)+.45*sine(152*h)+.2*low(24))*np.exp(-10*t)
 if kind=='glass':y=sum(k*sine(h*freq)*np.exp(-t*dec) for k,freq,dec in [(1,952,4),(.47,2317,7),(.22,4163,12)])+.38*noise*np.exp(-100*t)
 if kind=='flow':y=(low(100)+.26*low(17))*np.sin(np.pi*u)**2;p=.65*np.sin(2*np.pi*u)
 if kind=='drain':y=np.sin(2*np.pi*(480*t-186*t*u)+.3*np.sin(46*t))*np.sin(np.pi*u)**1.3+.26*low(30)*np.sin(np.pi*u)
 y*=v*np.minimum(1,t*650)*np.minimum(1,(d-t)*80)
 F[round(s*sr):round(s*sr)+n]+=np.stack([y*np.sqrt(1-p),y*np.sqrt(1+p)],1)
