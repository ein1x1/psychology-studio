"""python assemble.py source.mp4 cuts.txt output_prefix. Each line: source in/out seconds."""
import subprocess as sp,sys,wave
from pathlib import Path
src,edl,p=sys.argv[1:]
cuts=[tuple(round(float(t)*25) for t in l.split()) for l in Path(edl).read_text().splitlines() if l.strip()]
args=['ffmpeg','-loglevel','error','-n'];filters=[];seq='';n=0
for i,(a,b) in enumerate(cuts):
 assert b>a>=0
 print(round(n/25,2),a/25,b/25,flush=True);n+=b-a
 args+=['-ss',str(a/25),'-t',str((b-a)/25),'-threads','2','-i',src]
 filters+=[f'[{i}:v]fps=25,scale=1920:1080,setsar=1,setpts=PTS-STARTPTS[v{i}]',f'[{i}:a]aresample=48000,apad,atrim=end_sample={(b-a)*1920},asetpts=PTS-STARTPTS,afade=in:d=0.005,afade=out:st={(b-a)/25-.009:.4f}:d=0.009[a{i}]']
 seq+=f'[v{i}][a{i}]'
print(n,n/25,flush=True)
sp.run(args+['-filter_complex',';'.join(filters+[seq+f'concat=n={len(cuts)}:v=1:a=1[v][a]']),'-map','[v]','-c:v','libx264','-preset','veryfast','-crf','14',p+'.mp4','-map','[a]','-ac','1',p+'.wav'],check=True)
assert wave.open(p+'.wav').getnframes()==1920*n
