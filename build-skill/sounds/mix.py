"""Mixes the Photo Grab sounds from VCSL recordings (CC0 1.0, github.com/sgossner/VCSL)."""
import numpy as np,glob,os,subprocess,base64
SR=44100; rng=np.random.default_rng(7)
S={os.path.basename(f)[:-4]:np.load(f) for f in glob.glob('npy/*.npy')}
def f0(x,lo=60,hi=3000):
    y=x[1500:1500+8192]; y=y-y.mean(); a=np.fft.irfft(np.abs(np.fft.rfft(y,32768))**2)[:4000]; a/=a[0]; L=np.arange(int(SR/hi),int(SR/lo)); v=a[L]; m=v.max(); 
    for i in range(1,len(L)-1):
        if v[i]>m*.9 and v[i]>=v[i-1] and v[i]>=v[i+1]: return SR/L[i]
    return SR/L[v.argmax()]
B={'mar':[k for k in S if k.startswith('Marimba') and '_med_' in k],'marL':[k for k in S if k.startswith('Marimba') and '_loud_' in k],'glo':[k for k in S if k.startswith('glock')],'xyl':[k for k in S if k.startswith('Xylo')],'hrp':[k for k in S if k.startswith('KSHarp') and '_mf' in k],'sax':[k for k in S if 'Staccato' in k],'vib':[k for k in S if '_Vib_' in k]}
NM={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def named(k):
    for t in k.split('_'):
        if 2<=len(t)<=3 and t[0] in NM and t[-1].isdigit(): return 440*2**((NM[t[0]]+('#' in t)+12*(int(t[-1])+1)-69)/12)
BASE={}
for b,ks in B.items():
    for k in ks:
        n=named(k); pk=S[k]; 
        if b in('mar','marL','glo','xyl','sax','vib'): n*=2   # these are named an octave below what sounds
        BASE[k]=n
if __name__=='__main__':
    for b in('sax','vib','hrp','mar'): print(b,[(k.split('_')[-3 if b=='sax' else -2],round(named(k)),round(f0(S[k]))) for k in B[b]])
def rs(x,r):
    n=int(len(x)/r); return np.interp(np.arange(n)*r,np.arange(len(x)),x)
M=lambda m:440*2**((m-69)/12)
def note(b,midi,vel=1,dur=None,rel=.12):
    f=M(midi); k=min(B[b],key=lambda k:abs(np.log2(BASE[k]/f))); x=rs(S[k],f/BASE[k])*vel
    if dur: n=int(dur*SR); x=x[:n+int(rel*SR)].copy(); e=min(int(rel*SR),len(x)); x[-e:]*=np.linspace(1,0,e)**1.5
    return x
def raw(k,vel=1,r=1,dur=None,rel=.15,st=0):
    x=rs(S[k],r)[int(st*SR):]*vel
    if dur: x=x[:int((dur+rel)*SR)].copy(); e=min(int(rel*SR),len(x)); x[-e:]*=np.linspace(1,0,e)**1.5
    return x
def filt(x,lo=0,hi=20000):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/np.sqrt(1+(f/hi)**6); 
    if lo: X*=1/np.sqrt(1+(lo/np.maximum(f,1))**6)
    return np.fft.irfft(X,len(x))
class Mix:
    def __init__(s,d): s.x=np.zeros(int((d+.01)*SR))
    def add(s,t,y): i=int(t*SR); y=y[:max(0,len(s.x)-i)]; s.x[i:i+len(y)]+=y; return s
def rev(x,wet=.18,t=.9,hi=5500):
    n=int(t*1.3*SR); ir=rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/(t*SR)); ir[:int(.012*SR)]=0; ir=filt(ir,250,hi); ir/=np.sqrt((ir**2).sum())
    N=len(x)+n; w=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(ir,N),N)[:len(x)]; return x+wet*w
def done(m,name,peak=.85,wet=.18,t=.9,br='72k',fade=.25):
    x=filt(rev(m.x,wet,t),35,15000); e=int(fade*SR); x[-e:]*=np.linspace(1,0,e)**1.3; x=np.tanh(x/np.abs(x).max()*1.25)/np.tanh(1.25)*peak
    os.makedirs('out',exist_ok=True); p=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-codec:a','libmp3lame','-b:a',br,'-write_xing','0',f'out/{name}.mp3'],input=x.astype(np.float32).tobytes()); print(name,round(len(x)/SR,2),os.path.getsize(f'out/{name}.mp3'),'rms',round(float(np.sqrt((x**2).mean())),3)); np.save(f'out_{name}.npy',x)
if __name__=='__main__':
    # climb: one warm marimba note with a touch of wood; the app plays it higher as the score rises
    m=Mix(.5); m.add(0,note('mar',72,1)); m.add(0,note('xyl',84,.16)); done(m,'step',.7,.12,.5,'64k',.2)
    # near: two soft timpani beats, like a heart
    m=Mix(.75); T=filt(S['Timpani1_Hit_v4_rr1_Sum'][:SR],30,320); m.add(0,T*.95); m.add(.17,rs(T,.89)*.6); m.add(0,filt(S['BDrumNew_hit_v5_rr1_Sum'][:SR],30,200)*.5); done(m,'heart',.9,.1,.5,'64k',.3)
    # near: a long drum roll that grows under the last steps, stopped by the app
    r=S['Timpani2_Roll_v5_rr1_Sum'][int(1*SR):int(8*SR)]; r=rs(r,.94); n=len(r); c=rs(S['susCymb1_cresc_1.5s'][:int(1.9*SR)],.28)[:n]; m=Mix(6.5); m.add(0,filt(r,40,900)*np.linspace(.12,1,n)**1.4*.9); m.add(0,c*np.linspace(.0,.5,len(c))**1.5); done(m,'roll',.6,.12,.8,'56k',.3)
    # past your score: low stab, two falling notes
    m=Mix(1.1)
    for t,ns in((0,(55,58,61)),(.2,(51,54,57))):
        for q in ns: m.add(t,note('sax',q,.34,.16 if t==0 else .5,.15)); m.add(t,note('marL',q-12+12,.4))
    m.add(0,raw('Timpani2_Hit_v4_rr1_Sum',.55,1)); m.add(.2,raw('Timpani2_Hit_v4_rr1_Sum',.8,.84)); done(m,'over',.85,.2,.8)
    # the lock holds: ratchet rattle, dull metal, thud
    m=Mix(.95); ra=S['Ratchet2_Crank_v1_rr1_Mid']
    m.add(0,ra[:int(.3*SR)]*np.linspace(1,.5,int(.3*SR))*.35)
    for i,t in enumerate((.02,.15,.28)): m.add(t,filt(raw('Anvil_Hit2_v2_rr1_Mid',.5-.1*i,.62,.09,.1),200,5000)); m.add(t,raw('wood_click_f_rr1',.5,.6,.15,.1))
    m.add(.42,raw('Timpani1_Hit_v4_rr1_Sum',.9,.9,.3,.25)); done(m,'hold',.8,.14,.5)
    # the lock opens: click, clack, then a bright harp run
    m=Mix(1.9); m.add(0,ra[:int(.16*SR)]*.35); m.add(0,raw('wood_click_mp',.6,1.3)); m.add(.13,filt(raw('Anvil_Hit1_v2_rr1_Mid',.5,1.1,.05,.35),500,9000)); m.add(.13,raw('wood_click_f_rr1',.7,.75,.2,.1))
    for i,q in enumerate((67,72,76,79,84,88)): m.add(.22+i*.06,note('hrp',q,.6)); 
    m.add(.56,note('glo',96,.34)); m.add(.62,note('glo',91,.26)); done(m,'open',.8,.26,1.2,'72k',.5)
    # the photo flies over: chimes sweeping up
    w=S['windchimes_fastAsc1'][:int(2.3*SR)]; m=Mix(1.9); m.add(0,w*.8); 
    nz=filt(rng.standard_normal(int(1.1*SR)),500,2600)*np.sin(np.pi*np.linspace(0,1,int(1.1*SR)))**2*.35; m.add(0,nz); done(m,'glide',.5,.2,1,'72k',.6)
    # the win: a band hit, da-da-da-daaa, with harp, bells, drums and a cymbal
    m=Mix(3.3); ch=((0,(60,64,67),.1),(.14,(60,64,67),.1),(.28,(60,64,67),.1),(.42,(65,69,72),.24),(.72,(67,71,74),.2),(.98,(72,76,79,84),.95))
    for t,ns,d in ch:
        big=t>.9
        for q in ns: m.add(t,note('sax',q,.5 if big else .4,d,.18)); m.add(t,note('marL',q+12,.3)); m.add(t,note('xyl',q+12,.16))
        m.add(t,note('marL',ns[0]-12,.5))
        m.add(t,raw('Timpani3_Hit_v4_rr1_Sum',.55 if big else .28,M(ns[0]-24)/106.6))
    for t in(.98,1.2,1.42):
        for q in(60,64,67): m.add(t,note('sax',q,.16,.5 if t>1.3 else .1,.3))
    m.add(.98,filt(S['cymbal_crash1_ff2'][:int(2.4*SR)],300)*.34)
    for i,q in enumerate((72,76,79,84,88,91,96,100)): m.add(1.02+i*.055,note('hrp',q,.42))
    for i,q in enumerate((96,100,103,108)): m.add(1.46+i*.09,note('glo',q,.24))
    done(m,'win',.88,.26,1.3,'80k',.8)
    # the loss: four falling notes, the last one sags
    m=Mix(2.5)
    for t,q,d in((0,63,.2),(.3,62,.2),(.6,61,.2)): m.add(t,note('sax',q,.6,d,.12)); m.add(t,note('mar',q-12,.5))
    x=note('vib',60,.75,1.25,.35); n=len(x); k=np.arange(n)/n; rate=2**(-(np.clip((k-.35)/.65,0,1)**1.6*2.2+.22*np.sin(2*np.pi*5.2*np.arange(n)/SR)*np.clip(k*3,0,1))/12); x=np.interp(np.cumsum(rate),np.arange(n),x,right=0); m.add(.9,x); m.add(.9,note('mar',48,.7)); m.add(.9,raw('Timpani1_Hit_v4_rr1_Sum',.35,.8)); done(m,'sad',.72,.22,1,'72k',.5)
    # coins: small bells tumbling upwards
    m=Mix(1.7); P=[84,86,88,91,93,96,98,100,103,105,108]
    for i in range(20): m.add(.02+i*.055+rng.uniform(0,.018),note('glo',P[min(10,int(i/20*8)+int(rng.integers(0,4)))],.22+.12*rng.random())); 
    for i in range(7): m.add(.04+i*.16,raw('triangle1_hit_mp_muted1',.16,1.5+.15*i,.08,.08))
    done(m,'coin',.6,.2,.8,'72k',.5)
    # shared with the duels, pops and coins
    m=Mix(.6); n=int(.5*SR); m.add(0,filt(rng.standard_normal(n),600,3200)*np.sin(np.pi*np.linspace(0,1,n)**.8)**2*.5); m.add(.05,raw('windchimes_fastAsc1',.35,1.1,.3,.2)); done(m,'swish',.42,.12,.5,'64k',.25)
    m=Mix(.95); [m.add(d,note('mar',q,.7)) for d,q in((0,67),(.07,72),(.14,76))]; m.add(0,filt(S['BDrumNew_hit_v5_rr1_Sum'][:SR],30,220)*.5); m.add(.14,note('glo',91,.2)); done(m,'land',.75,.16,.6,'64k',.3)
    m=Mix(.9); m.add(0,note('mar',79,.8)); m.add(.09,note('mar',84,.9)); m.add(.09,note('glo',96,.22)); done(m,'good',.7,.16,.6,'64k',.3)
    m=Mix(.9); [m.add(d,note('mar',72,.8)) for d in(0,.2)]; [m.add(d,note('sax',60,.3,.12)) for d in(0,.2)]; done(m,'draw',.7,.16,.6,'64k',.3)
    m=Mix(.8); m.add(0,note('mar',63,.8)); m.add(.15,note('mar',58,.9)); m.add(.15,filt(S['BDrumNew_hit_v5_rr1_Sum'][:SR],30,200)*.35); done(m,'miss',.65,.14,.5,'64k',.3)
    m=Mix(1.5); [m.add(i*.055,note('hrp',q,.6)) for i,q in enumerate((72,76,79,84,88))]; m.add(.3,note('glo',96,.3)); m.add(.38,note('glo',100,.22)); done(m,'shine',.7,.24,1,'72k',.5)
    # taps
    m=Mix(.16); m.add(0,raw('wood_click_mp',.8,1.15)); m.add(0,note('mar',84,.35)); done(m,'tap',.5,.06,.2,'64k',.06)
