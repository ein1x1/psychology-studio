"""Render example stills from a synthetic test slate in a fresh directory."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
output = Path(sys.argv[1] if len(sys.argv)>1 else 'preview')
output.mkdir(exist_ok=False)
with tempfile.TemporaryDirectory() as tmp:
    batch = Path(tmp) / 'batch'
    batch.mkdir()
    for key, seconds in [('x','54.16'), ('b','53.16')]:
        shutil.copy(root/'references'/f'{key}.cap', batch)
        subprocess.run([
            'ffmpeg','-v','error','-f','lavfi','-i','color=c=0x17314a:s=1920x1080:r=25',
            '-f','lavfi','-i','anullsrc=r=48000:cl=mono',
            '-t',seconds,'-map','0:v','-c:v','libx264','-preset','ultrafast',
            str(batch/f'{key}.mp4'),'-t',seconds,'-map','1:a',str(batch/f'{key}.wav')
        ],check=True)
        subprocess.run([sys.executable,str(root/'scripts/example.py'),key,'--preview'],cwd=tmp,check=True)
    for image in batch.glob('*-preview-*.jpg'):
        shutil.copy(image,output)
print('Preview frames:',len(list(output.glob('*.jpg'))))
