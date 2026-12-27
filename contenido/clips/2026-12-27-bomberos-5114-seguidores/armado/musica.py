# Musica y efectos propios, generados por codigo (sin derechos de terceros). 120 bpm, 12 s.
import numpy as np,sys,wave
S=44100;D=12;out=np.zeros((S*D+S*3,2));rng=np.random.default_rng(3)
def add(t,s,g=1,pan=0):
    i=int(t*S);out[i:i+len(s),0]+=s*g*(1-max(0,pan));out[i:i+len(s),1]+=s*g*(1+min(0,pan))
T=lambda d:np.arange(int(d*S))/S
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):
    t=T(d);return sum(np.sin(2*np.pi*hz(m)*k*t)*np.exp(-t*(5+3*k))/k for k in(1,2,3,4))*np.minimum(1,t*400)
def pad(m,d):
    t=T(d);e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.12);return sum(np.sin(2*np.pi*hz(m)*q*k*t)/k**1.6 for q in(.997,1.003)for k in(1,2,3,4,5))*e
def kick():
    t=T(.3);return np.sin(2*np.pi*(48*t+90*(1-np.exp(-t*28))/28))*np.exp(-t*11)
def noise(d,k):
    t=T(d);n=rng.standard_normal(len(t));return np.diff(n,prepend=0)*np.exp(-t*k)
def crash():return noise(2,2.4)
C=[[60,64,67],[55,59,62],[57,60,64],[53,57,60]];B=[36,43,45,41]
bars=[(0,0,1),(1,0,1),(2,2,1),(3,3,1),(4,1,1),(5,0,1.5),(6.5,3,1),(7.5,1,.75),(8.25,2,1.25),(9.5,3,1),(10.5,0,1.5)]
for t,c,d in bars:
    for m in C[c]:add(t,pad(m,d+.1),.045)
    add(t,pad(B[c],d),.13)
    for j in range(int(d*4)):add(t+j*.25,pluck(C[c][j%3]+12*(1+(j%4==3))),.11,(-.4,.4)[j%2])
for b in np.arange(1,11,.5):
    add(b,kick(),.55)
    if round(b*2)%2==0 and b>=2:add(b,noise(.16,28),.13)
    if b>=2:add(b+.25,noise(.05,70),.07,.3)
for i in range(114): # un toque por cada seguidor que se suma, igual que en index.html
    add(2+3*((i+1)/114)**.72,pluck([72,74,76,79,81][i%5]+(12 if i>56 else 0),.12),.07,rng.uniform(-.6,.6))
t=T(1);add(4,np.diff(rng.standard_normal(S),prepend=0)*t**2.5,.12)
for h in(0,1,5,6.5,8.5):add(h,kick(),.6);add(h,crash(),.13)
for m in(60,64,67,72,76):add(10.5,pluck(m+12,1.5),.12)
out=out[:S*D];out[-S:]*=np.linspace(1,0,S)[:,None]**1.3
out=np.tanh(out*1.3/np.percentile(abs(out),99.5)*.6);out*=.7/abs(out).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(S);w.writeframes((out*32767).astype('<i2').tobytes())
