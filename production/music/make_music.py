# Soft playful score for "Ella & Streep: Show Day" (60 s). Pure synthesis, no samples.
import numpy as np, wave
SR=44100; BPM=96; beat=60/BPM; T=60.5
t_all=np.zeros(int(SR*T)); out=np.zeros((int(SR*T),2))
def note(f,dur,amp,kind='pluck'):
    n=int(SR*dur); t=np.arange(n)/SR
    if kind=='pluck':
        env=np.exp(-t*3.2)*(1-np.exp(-t*200))
        w=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*5)+0.15*np.sin(2*np.pi*3*f*t)*np.exp(-t*8)
    elif kind=='pad':
        env=np.minimum(1,t/0.6)*np.minimum(1,(dur-t)/0.8).clip(0)
        w=(np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*1.003*t)+0.3*np.sin(2*np.pi*2*f*t))/1.8
    elif kind=='bass':
        env=np.exp(-t*2.0)*(1-np.exp(-t*300)); w=np.sin(2*np.pi*f*t)+0.2*np.sin(2*np.pi*2*f*t)
    return amp*env*w
def add(sig,start,pan=0.0):
    i=int(start*SR)
    if i>=len(out): return
    j=min(len(out),i+len(sig)); s=sig[:j-i]
    out[i:j,0]+=s*(1-pan)/1; out[i:j,1]+=s*(1+pan)/1
hz=lambda m:440*2**((m-69)/12)
# I-vi-IV-V in C, then lift to F for the jump
prog=[[60,64,67],[57,60,64],[53,57,60],[55,59,62]]
mel=[76,74,72,74,76,76,76,None, 74,74,74,None,76,79,79,None, 76,74,72,74,76,76,76,76, 74,74,76,74,72,None,None,None]
def section(t0,t1,key,intensity):
    t=t0; bar=0
    while t<t1-0.01:
        ch=[m+key for m in prog[bar%4]]
        add(note(hz(ch[0]-12),beat*4,0.10*intensity,'bass'),t)
        for k,m in enumerate(ch): add(note(hz(m),beat*4,0.035*intensity,'pad'),t,pan=(k-1)*0.3)
        for b in range(8):  # eighth-note arpeggio
            m=ch[b%3]+(12 if b%4==3 else 0)
            add(note(hz(m),beat*1.2,0.05*intensity),t+b*beat/2,pan=0.25*np.sin(b))
        if intensity>0.8:
            for b in range(8):
                m=mel[(bar*8+b)%len(mel)]
                if m: add(note(hz(m+key),beat*0.9,0.06*intensity),t+b*beat/2,pan=-0.15)
        t+=beat*4; bar+=1
section(0,20,0,0.55)      # night stall, gentle
section(20,30,0,0.8)      # pony coach, playful melody
section(30,40,0,0.85)     # number 49
section(40,50,5,1.0)      # the jump, lift to F
section(50,60.5,0,0.75)   # best friends
# master: fades, normalize
fade=np.ones(len(out)); n=int(SR*2.5); fade[-n:]=np.linspace(1,0,n); fade[:int(SR*1)]=np.linspace(0,1,int(SR*1))
out*=fade[:,None]; out/=np.abs(out).max()*1.12
with wave.open('/mnt/project-files/ella-streep/music/score.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype(np.int16).tobytes())
print('ok')
