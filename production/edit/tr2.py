import sherpa_onnx, numpy as np, scipy.io.wavfile as w
d="sherpa-onnx-whisper-base.en/base.en-"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="en",task="transcribe",num_threads=4)
def t(i,a,b):
    sr,x=w.read(f"clips/sc{i}.wav"); x=x.astype(np.float32)/32768
    s=rec.create_stream(); s.accept_waveform(sr,x[int(a*sr):int(b*sr)]); rec.decode_stream(s); print(i,a,b,"|",s.result.text)
for a,b in [(8.1,9.0),(8.1,9.4),(9.0,10.08),(9.4,10.08)]: t(3,a,b)
for a,b in [(4.7,5.2),(5.15,6.75)]: t(2,a,b)
for a,b in [(3.6,6.1),(6.2,7.3),(7.8,8.5),(8.5,10.08)]: t(6,a,b)
for a,b in [(5.9,10.08),(0,5.9)]: t(1,a,b)
