import numpy as np, scipy.io.wavfile as w, scipy.signal as s, sys
for i in range(1,7):
    sr,x=w.read(f"sc{i}.wav"); x=x.astype(float)/32768
    b,a=s.butter(4,[250,3500],btype='band',fs=sr); y=s.filtfilt(b,a,x)
    hop=160; n=len(y)//hop
    e=np.array([np.sqrt(np.mean(y[k*hop:(k+1)*hop]**2)) for k in range(n)])
    db=20*np.log10(e+1e-9); thr=np.percentile(db,30)+12
    on=db>thr
    # merge gaps < 0.25s, drop < 0.15s
    segs=[];st=None
    for k,v in enumerate(on):
        if v and st is None: st=k
        if not v and st is not None: segs.append([st,k]); st=None
    if st is not None: segs.append([st,n])
    m=[]
    for g in segs:
        if m and g[0]-m[-1][1]<25: m[-1][1]=g[1]
        else: m.append(g)
    print(f"== scene {i} thr {thr:.1f}")
    for a0,a1 in m:
        if a1-a0<15: continue
        seg=x[a0*hop:a1*hop]
        f,t,Z=s.stft(seg,sr,nperseg=1024)
        # pitch via autocorr on frames
        ps=[]
        for k in range(0,len(seg)-640,320):
            fr=seg[k:k+640]*np.hanning(640); ac=np.correlate(fr,fr,'full')[639:]
            lo,hi=sr//500,sr//70
            if ac[0]<=0: continue
            j=np.argmax(ac[lo:hi])+lo
            if ac[j]/ac[0]>0.45: ps.append(sr/j)
        p=np.median(ps) if ps else 0
        print(f"  {a0*hop/sr:5.2f}-{a1*hop/sr:5.2f}  pitch {p:5.0f}  voiced {len(ps)}")
