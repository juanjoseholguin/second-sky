# Música original del tráiler: caja de música desafinada, zumbido de tubo y percusión pesada.
import numpy as np, sys, wave
R=48000; T=922/24+.8; N=int(T*R); rng=np.random.default_rng(9); L=np.zeros((N,2)); W=np.zeros((N,2)); tt=lambda d:np.arange(int(d*R))/R; hz=lambda m:440*2**((m-69)/12)
def put(x,t,g=1,p=0,w=0):
    i=int(t*R); n=min(len(x),N-i)
    if n<=0: return
    s=np.stack([x[:n]*np.cos((p+1)*np.pi/4),x[:n]*np.sin((p+1)*np.pi/4)],1)*g; L[i:i+n]+=s; W[i:i+n]+=s*w
def flt(x,f,h=0):
    X=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/R)/f; return np.fft.irfft(X*(q**2 if h else 1)/(1+q**4)**.5,len(x))
noi=lambda d:rng.normal(size=int(d*R))
def box(m,d=1.6):
    t=tt(d); f=hz(m)*(1+.006*np.sin(2*np.pi*.7*t+m)); ph=2*np.pi*np.cumsum(f)/R; return (np.sin(ph)+.5*np.sin(2.01*ph)*np.exp(-t*5)+.25*np.sin(5.4*ph)*np.exp(-t*16))*np.exp(-t*2.8)
def drone(m,d,a=1.5,r=.6,dr=0):
    t=tt(d); o=0
    for k,de in enumerate((-.13,0,.11,12.07,7.02)):
        f=hz(m+de)*2**(dr*t/d/12); ph=np.cumsum(f)/R+k*.2; o=o+((ph%1)-.5)*(1 if k<3 else .35)
    return flt(o,420)*np.minimum(1,t/a)*np.minimum(1,(d-t)/r)
def hit(k=1,d=2.2):
    t=tt(d); f=34+110*np.exp(-t*16); return np.tanh(2.6*np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*2.4))+.5*flt(noi(d),1800)*np.exp(-t*9)*k
def brm(m,d=1.6):
    t=tt(d); o=0
    for de in (-.12,.1,-11.95):
        ph=np.cumsum(hz(m+de)*np.ones(len(t)))/R; o=o+((ph%1)-.5)
    return np.tanh(flt(o,900+0*m)*3)*np.minimum(1,t*40)*np.exp(-t*1.7)
KICK=hit(.2,.5); SN=(flt(noi(.35),1200,1)*np.exp(-tt(.35)*14)+.6*np.sin(2*np.pi*185*tt(.35))*np.exp(-tt(.35)*20)); TK=flt(noi(.05),6000,1)*np.exp(-tt(.05)*90)
rain=flt(flt(noi(T),900,1),7000); put(rain,0,.035,-.4); put(np.roll(rain,9000),0,.035,.4); t=tt(T); put(np.sin(2*np.pi*60*t)+.5*np.sin(2*np.pi*120*t)+.2*np.sign(np.sin(2*np.pi*60*t)),0,.018)
mel=[(0,76),(.75,79),(1.5,78),(2.25,71),(3,76),(3.75,74),(4.5,72),(5.25,71),(6,76),(6.75,79),(7.4,82)]
for a,m in mel[:6]: put(box(m+12,.9),.4+a,.03,.3,.5); put(box(m),.4+a,.17,-.2,.7)
put(drone(28,4.3,2),0,.32,0,.2)
def stat(t0,d,g): put(flt(noi(d),1500,1)*np.minimum(1,(d-tt(d))*20),t0,g,.1,.05)
cut=[40,100,126,210,264,286,328,382,430,460,508,568,590,650,698,758,822]
for c in cut: stat(c/24-.06,.2,.12)
put(hit(1.3,2.4),100/24,.7,0,.6); A=126/24; put(drone(28,3.6,.6,.2,3),A,.42,0,.4); put(drone(40,3.6,2,.1,5),A,.3,.2,.6)
for q in (.9,1.7,2.5): put(hit(1.4,2.6),A+q,.62,0,.5)
B=210/24; put(drone(33,2.3,.3),B,.34,0,.3)
for i,m in enumerate((88,87,83,81,80,76)): put(box(m,2.2),B+i*.36,.14,(-1)**i*.5,.9)
C=210/24; put(drone(28,2.3,.3,.05,2),C,.4,0,.2); t=tt(2.2); put(flt(noi(2.2),2500,1)*(t/2.2)**3,C,.28,0,.3)
D=264/24; E2=698/24; bt=.3125; n=int((E2-D)/bt)
for i in range(n):
    q=D+i*bt; r=[28,28,31,27][i//8%4]
    if i%4==0 or i%8==3: put(KICK,q,.75,0,.05)
    if i%4==2: put(SN,q,.42,.05,.35)
    for j in range(2): put(TK,q+j*bt/2,.16 if j else .26,.4)
    put(brm(r,.42),q,.2 if i%2 else .27,-.1,.05)
    if i%8==0: put(brm(r+12,1.9),q,.3,.1,.5); put(brm(r+19,1.9),q,.18,-.3,.5)
    k=[64,67,66,59,64,62,60,59][i%8]; put(box(k+12,.6),q,.10,(-1)**i*.6,.5)
for f in (264,286,328,430,568): put(hit(1,1.8),f/24,.55,0,.35)
for f,o,g in ((382,.5,.8),(508,.66,.95),(590,.42,.45),(590,1.06,.45),(590,1.7,.45),(650,.55,.65),(650,1.05,.65),(650,1.5,.7)): put(hit(1.6,2.2),f/24+o,g,0,.4)
put(hit(1.5,3),E2,.8,0,.6); put(drone(27,3.2,.1,.1,-1),E2,.4,0,.4)
for i,m in enumerate((76,79,78,71)): put(box(m-12,2),E2+.5+i*.6,.2,0,.9)
F=758/24; t=tt(2.66); put(drone(28,2.66,.2,.02,14),F,.45,0,.4); put(flt(noi(2.66),900,1)*(t/2.66)**2.5,F,.38,0,.2)
for i in range(11): put(KICK,F+2.66*(1-.8**i)/(1-.8**11),.45+.03*i,0,.1)
G=822/24; put(hit(1.8,3.4),G+.62,1.0,0,.8); put(drone(28,3.5,.05,1.2),G+.62,.4,0,.4)
for a,m in ((1.2,76),(1.8,79),(2.4,78),(3.0,71)): put(box(m,2.4),G+a,.2,0,1)
stat(G+3.95,.2,.3)
n=int(2.6*R); ir=rng.normal(size=(n,2))*np.exp(-np.arange(n)/R*2.9)[:,None]; m=1<<int(np.ceil(np.log2(N+n)))
for c in (0,1): L[:,c]+=np.fft.irfft(np.fft.rfft(W[:,c],m)*np.fft.rfft(flt(ir[:,c],4200),m),m)[:N]*.04
L[-int(.3*R):]*=np.linspace(1,0,int(.3*R))[:,None]; L/=np.percentile(np.abs(L),99.6); L=np.tanh(L)*.89; w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((L*32767).astype('<i2').tobytes()); w.close(); e=np.sqrt((L**2).mean(1)); print([round(float(e[i*3*R:(i+1)*3*R].mean()),2) for i in range(12)])
