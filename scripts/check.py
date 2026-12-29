"""python check.py master.mp4 premix.wav [review.jpg]"""
import sys,subprocess as sp,json,numpy as np,wave
f,w=sys.argv[1:3]
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',f]))['streams']
v,a=[next(z for z in info if z['codec_type']==k) for k in ['video','audio']]
assert v['codec_name']=='h264' and v['r_frame_rate']=='25/1' and (v['width'],v['height']) in [(1080,1920),(1920,1080)]
assert abs(float(a['duration'])-float(v['duration']))<=.04
sp.run(['ffmpeg','-v','error','-xerror','-i',f,'-f','null','-'],check=True)
ref=wave.open(w);assert ref.getframerate()==48000 and ref.getsampwidth()==2
x=np.frombuffer(ref.readframes(ref.getnframes()),'<i2').reshape(-1,ref.getnchannels())[:,0].astype(float)
y=np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ar','48000','-ac','2','-f','s16le','-']),'<i2')[::2].astype(float)
assert abs(len(x)-len(y))<2048
lags=[]
for i in [48000,len(x)//2,len(x)-96000]:
 u=x[i:i+24000:8];r=y[i-4800:i+28800:8]
 if u.std()<40:lags.append('silent');continue
 lags.append(float((np.correlate(r,u,'valid').argmax()-600)/6))
print(f,v['width'],v['height'],v['duration'],a['duration'],lags,flush=True)
assert all(l=='silent' or abs(l)<40 for l in lags)
if len(sys.argv)>3:
 sp.run(['ffmpeg','-v','error','-n','-i',f,'-vf',f"fps=12/{v['duration']},scale=240:-2,tile=4x3",'-frames:v','1',sys.argv[3]],check=True)
