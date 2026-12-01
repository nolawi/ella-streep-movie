import sherpa_onnx, numpy as np, scipy.io.wavfile as w, re, sys
d="sherpa-onnx-whisper-base.en/base.en-"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="en",task="transcribe",num_threads=4)
out=open("seg_out.txt").read()
cur=None
for line in out.splitlines():
    m=re.match(r"== scene (\d)",line)
    if m: cur=int(m.group(1)); sr,x=w.read(f"clips/sc{cur}.wav"); x=x.astype(np.float32)/32768; print(line); continue
    m=re.match(r"\s+([\d.]+)-\s*([\d.]+)",line)
    if m:
        a,b=float(m.group(1)),float(m.group(2))
        seg=x[max(0,int((a-0.1)*sr)):int((b+0.1)*sr)]
        s=rec.create_stream(); s.accept_waveform(sr,seg); rec.decode_stream(s)
        print(line.rstrip(),"|",s.result.text.strip())
# whole clip too
for i in range(1,7):
    sr,x=w.read(f"clips/sc{i}.wav"); x=x.astype(np.float32)/32768
    s=rec.create_stream(); s.accept_waveform(sr,x); rec.decode_stream(s); print(i,"FULL:",s.result.text)
