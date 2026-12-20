"""Run on first use inside Blender, with a new folder for the short offline proof."""
from pathlib import Path
import sys, tempfile
folder=Path(tempfile.mkdtemp(prefix='reel-test-'))
exec(Path(__file__).with_name('studio.py').read_text(encoding='utf-8'))
setup(4,360)
a=shape('cube','#FC712C',(0,0,1),1,bevel=.12)
key(a,1,(-.55,0,1),(0,0,0));key(a,96,(.55,0,1),(15,0,110))
shot(1,(0,-6,1),(0,0,1))
if "--no-speech" not in sys.argv:
    for i,line in enumerate(('Sound check.','Ready for take two.')):
        try:
            speak(line,i,2+43*i)
            print('Voice',i+1,'available')
        except Exception as err:
            print('Voice',i+1,'unavailable',str(err)[:100])
cue(84,620,390)
render(folder/'proof.mp4')
