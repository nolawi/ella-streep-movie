import sherpa_onnx, numpy as np, scipy.io.wavfile as w, subprocess
d="sherpa-onnx-whisper-base.en/base.en-"
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+"encoder.int8.onnx",decoder=d+"decoder.int8.onnx",tokens=d+"tokens.txt",language="en",task="transcribe",num_threads=4)
subprocess.run(["ffmpeg","-v","error","-y","-i","dialogue.wav","-ac","1","-ar","16000","dlg16.wav"])
sr,x=w.read("dlg16.wav"); x=x.astype(np.float32)/32768
for i in range(6):
    s=rec.create_stream(); s.accept_waveform(sr,x[int(i*10.08*sr):int((i+1)*10.08*sr)]); rec.decode_stream(s); print(i+1,s.result.text)
