import numpy as np, scipy.io.wavfile as w
SR=44100; L=round(10.08*SR)
E={1:[[5.9,10.08]],2:[[5.15,6.75]],3:[[9.4,10.08]],4:[[6.2,7.0]],6:[[0,3.3],[6.2,7.3],[7.8,8.5]]}
S={2:[[2.2,4.2],[7.1,8.6]],3:[[0,4.3],[4.85,5.55],[8.1,9.4]],4:[[8.1,8.85]],5:[[2.2,2.9]],6:[[3.6,6.1]]}
_,o=w.read("orig.wav"); o=o.astype(np.float32)/32768
# orig concat may differ in per-scene length; rebuild per scene from separate decode for exact alignment
import subprocess
scenes=[]
for i in range(1,7):
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"clips/sc{i}.mp4","-ac","2","-ar","44100",f"o{i}.wav"],check=True)
    _,x=w.read(f"o{i}.wav"); x=x.astype(np.float32)/32768
    x=x[:L] if len(x)>=L else np.pad(x,((0,L-len(x)),(0,0)))
    scenes.append(x)
o=np.concatenate(scenes)
def load(n):
    _,x=w.read(f"{n}-conv.wav"); x=x.astype(np.float32)/32768; return x
ce,cs=load("ella"),load("streep")
# find lag of converted vs input by envelope xcorr against original windows
def env(x,h=441): n=len(x)//h; return np.sqrt((x[:n*h].reshape(n,h)**2).mean(1))
def mask(W):
    m=np.zeros(len(o),np.float32)
    for sc,ws in W.items():
        for a,b in ws:
            s0=(sc-1)*L+round(a*SR); s1=(sc-1)*L+min(L,round(b*SR)); f=round(0.03*SR)
            r=np.ones(s1-s0,np.float32); r[:f]=np.linspace(0,1,f); r[-f:]=np.minimum(r[-f:],np.linspace(1,0,f)); m[s0:s1]=np.maximum(m[s0:s1],r)
    return m
mE,mS=mask(E),mask(S)
om=o.mean(1)
for name,c,m in [("ella",ce,mE),("streep",cs,mS)]:
    a=env(om*m); b=env(c)
    best=max(range(-30,31),key=lambda k: np.dot(a[max(0,-k):len(a)-max(0,k)], b[max(0,k):max(0,k)+len(a)-abs(k)]) if True else 0)
    print(name,"lag(10ms units)",best)
    c=np.roll(c,-best*441) if best else c
    c=c[:len(o)] if len(c)>=len(o) else np.pad(c,(0,len(o)-len(c)))
    # gain match: rms of original speech within mask vs converted within mask
    g=np.sqrt((om[m>0.5]**2).mean())/max(1e-6,np.sqrt((c[m>0.5]**2).mean()))
    print(name,"gain",round(float(g),2))
    if name=="ella": ce2=c*g
    else: cs2=c*g
# ambience under replaced lines: keep 15% of original so room tone continues
keep=1-np.maximum(mE,mS)*0.85
out=o*keep[:,None]+(ce2*mE+cs2*mS)[:,None]
out=np.clip(out,-1,1)
w.write("dialogue.wav",SR,(out*32767).astype(np.int16))
print("len",len(out)/SR)
