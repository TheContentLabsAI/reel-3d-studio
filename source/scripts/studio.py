"""Blender native scene helpers. Load only in a fresh background Blender process."""
import bpy, math, os, wave, random, array, tempfile, subprocess, shutil, sys
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi,radians
S=bpy.context.scene
def rgb(h):
    def linear(x): return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return tuple(linear(n/255) for n in bytes.fromhex(h.lstrip('#')))+(1.,)
def setup(seconds,width=720,fps=24,sky='#8DC5F4'):
    global cam
    if bpy.data.filepath: raise RuntimeError('Use a fresh --factory-startup scene')
    for o in list(S.objects): bpy.data.objects.remove(o,do_unlink=True)
    S.render.engine='BLENDER_WORKBENCH'
    S.display.render_aa='8'
    st=S.display.shading
    st.light='STUDIO';st.studio_light='paint.sl';st.color_type='OBJECT'
    st.show_cavity=True;st.cavity_type='WORLD';st.curvature_ridge_factor=.5
    st.show_specular_highlight=True;st.show_object_outline=False
    S.world.color=rgb(sky)[:3]
    st.background_type='WORLD'
    S.view_settings.view_transform='Standard'
    S.render.resolution_x=width;S.render.resolution_y=round(width*16/9)
    S.render.resolution_percentage=100;S.render.fps=fps
    S.frame_start=1;S.frame_end=round(seconds*fps)
    bpy.ops.object.camera_add()
    cam=bpy.context.object;S.camera=cam;cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
    S.render.film_transparent=False;S.render.use_sequencer=True
    return cam
def shape(kind,c,at,size,parent=None,rot=(0,0,0),bevel=0,name=None):
    if kind=='empty': bpy.ops.object.empty_add()
    elif kind=='cube': bpy.ops.mesh.primitive_cube_add(size=1)
    elif kind=='ball': bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.5)
    elif kind=='gem': bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.5)
    elif kind=='cone': bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=.5,depth=1)
    elif kind=='tube': bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=.5,depth=1)
    elif kind=='ring': bpy.ops.mesh.primitive_torus_add(major_radius=.41,minor_radius=.09,major_segments=28,minor_segments=8)
    else: raise ValueError(kind)
    o=bpy.context.object;o.parent=parent;o.location=at
    o.scale=(size,)*3 if isinstance(size,(int,float)) else size
    if bevel:
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        m=o.modifiers.new('Edge','BEVEL');m.width=bevel;m.segments=2
    o.color=rgb(c);o.rotation_euler=tuple(map(radians,rot))
    if name:o.name=name
    return o
def group(at=(0,0,0),parent=None,name='Rig'):return shape('empty','ffffff',at,1,parent,name=name)
def key(o,frame,loc=None,rot=None,scale=None):
    for k,v in [('location',loc),('rotation_euler',tuple(map(radians,rot)) if rot is not None else None),('scale',scale)]:
        if v is not None:
            setattr(o,k,v);o.keyframe_insert(data_path=k,frame=frame)
    return o
def shot(frame,at,look,lens=54):
    cam.location=at;cam.rotation_euler=(Vector(look)-Vector(at)).to_track_quat('-Z','Y').to_euler()
    for k in ['location','rotation_euler']:cam.keyframe_insert(data_path=k,frame=frame)
    cam.data.lens=lens;cam.data.keyframe_insert(data_path='lens',frame=frame)
def safe_box(x0,y0,x1,y1):
    return 120<=x0<x1<=(880 if y1>720 else 960) and 250<=y0<y1<=1540

_caption_boxes=[]
def caption(text,start,end,lower=False):
    if not text.strip() or len(text.splitlines())!=1 or start>end:
        raise ValueError('Use one short phrase per caption')
    o=bpy.data.curves.new('Caption','FONT');o.body=text;o.align_x='CENTER';o.align_y='CENTER'
    t=bpy.data.objects.new('Caption',o);S.collection.objects.link(t);t.parent=cam
    t.color=rgb('#FFFFFF');o.size=.026
    bpy.context.view_layer.update()
    limit=(660 if lower else 740)/2880
    if t.dimensions.x>limit:
        o.size*=limit/t.dimensions.x
        if o.size<.019:raise ValueError('Split this caption on a speech beat: '+text)
        bpy.context.view_layer.update()
    x,y=((-40,-420) if lower else (0,584))
    x/=2880;y/=2880
    t.location=(x,y,-1)
    plate=shape('cube','#14152a',(x,y,-1.005),(t.dimensions.x+.022,.042,.006),cam,bevel=.002)
    _caption_boxes.append((start,end,t,plate))
    for a in [t,plate]:
        for f,hidden in [(0,True),(start,False),(end+1,True)]:
            a.hide_render=hidden;a.keyframe_insert(data_path='hide_render',frame=f)

def check_captions():
    from bpy_extras.object_utils import world_to_camera_view
    initial=S.frame_current
    count=0
    try:
        for first,last,label,plate in _caption_boxes:
            for frame in range(max(first,S.frame_start),min(last,S.frame_end)+1):
                S.frame_set(frame)
                pts=[world_to_camera_view(S,cam,a.matrix_world@Vector(v))
                     for a in (label,plate) for v in a.bound_box]
                xs=[p.x*1080 for p in pts];ys=[(1-p.y)*1920 for p in pts]
                if min(p.z for p in pts)<=0 or not safe_box(min(xs),min(ys),max(xs),max(ys)):
                    raise ValueError('Caption outside social safe zone at frame '+str(frame)+'. Check camera lens and line length.')
                count+=1
    finally:S.frame_set(initial)
    print('Checked caption frames',count)

def sound(path,start,volume=1):
    seq=S.sequence_editor_create();tracks=getattr(seq,'strips',None)
    if tracks is None: tracks=seq.sequences
    a=tracks.new_sound('Audio',str(Path(path).resolve()),len(tracks)%120+1,start)
    a.volume=volume
    if a.frame_final_end>S.frame_end+1:raise ValueError('Allow more time for '+str(path))
    return a.frame_final_end
def local_voice(line,role,rate=180):
    folder=Path(tempfile.mkdtemp(prefix='voice-'));p=folder/'speech.wav'
    if sys.platform=='darwin':
        args=['say','-v',('Daniel','Samantha')[role%2],'-r',str(rate),'--file-format=WAVE','--data-format=LEI16@24000','-o',str(p)]
    elif sys.platform=='win32':
        script="""Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$v = $s.GetInstalledVoices()
$s.SelectVoice($v[[int]$env:REEL_ROLE % $v.Count].VoiceInfo.Name)
$s.SetOutputToWaveFile($env:REEL_FILE)
$s.Speak([Console]::In.ReadToEnd())
$s.Dispose()"""
        subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],input=line,text=True,check=True,env={**os.environ,'REEL_FILE':str(p),'REEL_ROLE':str(role)})
        return p
    else:
        engine=shutil.which('espeak-ng') or shutil.which('espeak')
        if not engine:raise RuntimeError('No local voice. Supply a WAV or use captions and effects.')
        args=[engine,'-v',('en-us+m3','en-us+f3')[role%2],'-s',str(rate),'-w',str(p),'--stdin']
    subprocess.run(args,input=line+'\n',text=True,check=True)
    return p

def speak(line,role,start,rate=180):
    return sound(local_voice(line,role,rate),start)

def prepare_voice(path, start=0.0, end=None, *, fps=None):
    """Return a trimmed mono WAV, per-frame mouth openings and leading seconds removed."""
    import aud, numpy as np
    src=Path(path).resolve(strict=True)
    if not src.is_file(): raise ValueError('Choose a local speech file')
    track=aud.Sound.file(str(src))
    sr=int(track.specs[0])
    raw=track.data()
    if raw.ndim==2: raw=raw.mean(axis=1)
    if not sr or start<0 or (end is not None and end<=start): raise ValueError('Check voice segment timing')
    x=raw[round(start*sr):None if end is None else round(end*sr)]
    if not len(x) or not np.all(np.isfinite(x)):raise ValueError('Empty or corrupt voice segment')
    peak=float(np.max(np.abs(x)))
    if peak<.002: raise ValueError('Voice segment is silent')
    active=np.flatnonzero(np.abs(x)>max(.0015,.015*peak))
    first=max(0,int(active[0]) - round(.03*sr))
    x=x[first:int(active[-1])+round(.069*sr)]*(.8/peak)
    dest=Path(tempfile.mkdtemp(prefix='reel-line-'))/'line.wav'
    with wave.open(str(dest),'wb') as w:
        w.setparams((1,2,sr,0,'NONE','none'))
        w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
    rate=fps or S.render.fps
    bounds=np.rint(np.arange(math.ceil(len(x)*rate/sr)+1)*sr/rate).astype(int)
    energy=np.array([np.sqrt(np.mean(x[a:b]**2)) for a,b in zip(bounds,bounds[1:])])
    return dest,energy/max(float(energy.max()),1e-6),first/sr

def read_dialogue(path):
    """Read a saved timed dialogue response offline. No key or network access."""
    import base64,json
    with Path(path).open('r',encoding='utf-8') as f: data=json.load(f)
    parts=data.get('voice_segments')
    if not isinstance(parts,list) or not parts:raise ValueError('Need timed voice segments')
    src=Path(tempfile.mkdtemp(prefix='reel-take-'))/'dialogue.mp3'
    src.write_bytes(base64.b64decode(data['audio_base64'],validate=True))
    result=[]
    for p in parts:
        start=float(p['start_time_seconds']);end=float(p['end_time_seconds'])
        if not (0<=start<end<86400):raise ValueError('Bad segment boundaries')
        idx=int(p['dialogue_input_index'])
        if idx!=len(result):raise ValueError('Check line order and split lines manually before importing')
        wav,env,lead=prepare_voice(src,start,end)
        result.append((wav,env,start+lead))
    return result,data.get('alignment') or {}

def cue(start,hz,endhz,seconds=.24,gain=.12,noise=.02):
    path=Path(tempfile.mkdtemp(prefix='cue-'))/'fx.wav'
    r=random.Random(start);data=array.array('h')
    for j in range(round(seconds*48000)):
        t=j/48000;u=t/seconds
        x=sin(2*pi*t*(hz+.5*(endhz-hz)*u))*(1-noise)+noise*r.uniform(-1,1)
        data.append(int(32767*gain*min(1,j/200)*(1-u)**2*x))
    with wave.open(str(path),'wb') as f:
        f.setparams((1,2,48000,0,'NONE','none'));f.writeframes(data.tobytes())
    sound(path,start)
def render(path,audio=True):
    path=Path(path).resolve()
    if path.exists() or path.suffix!='.mp4':raise ValueError('Use a new MP4 path')
    if audio and not S.sequence_editor:raise ValueError('Add audio before export')
    check_captions()
    im=S.render.image_settings
    if hasattr(im,'media_type'):im.media_type='VIDEO'
    im.file_format='FFMPEG';ff=S.render.ffmpeg;ff.format='MPEG4';ff.codec='H264'
    ff.constant_rate_factor='HIGH';ff.audio_codec='AAC' if audio else 'NONE';ff.audio_bitrate=160
    S.render.filepath=str(path);S.render.use_sequencer=True
    bpy.ops.render.render(animation=True)
    if not path.is_file():raise RuntimeError('No MP4 created')
    clip=bpy.data.movieclips.load(str(path))
    if tuple(clip.size)!=(S.render.resolution_x,S.render.resolution_y) or abs(clip.frame_duration-S.frame_end)>1:
        raise RuntimeError('Check exported dimensions and duration')
    if audio:
        import aud,numpy as np
        samples=aud.Sound.file(str(path)).data()
        peak=float(np.max(np.abs(samples)))
        if not np.isfinite(peak) or peak<.003: raise RuntimeError('Missing or silent audio mix')
        print('Decoded mix peak',round(peak,3))
    print('Checked movie',tuple(clip.size),clip.frame_duration,'frames')

def check_direction(folder, plan, save=False):
    """Compare local production notes. Return warnings, never block a deliberate callback."""
    import json
    folder = Path(folder).resolve(strict=True)
    def clean(value):
        if not isinstance(value,str) or not value.strip() or len(value)>300:
            raise ValueError('Use a short concrete direction note')
        return ' '.join(value.casefold().split())
    def normal(p):
        if not isinstance(p,dict) or not isinstance(p.get('shots'),list) or not p['shots']:
            raise ValueError('Need at least one shot')
        result={k:clean(p.get(k)) for k in ('location','prop','palette','opening')}
        result['shots']=[]
        for shot in p['shots']:
            if not isinstance(shot,(list,tuple)) or len(shot)!=3:
                raise ValueError('Each shot needs angle, motion and purpose')
            result['shots'].append([clean(x) for x in shot])
        return result
    now=normal(plan)
    history=[f for f in folder.parent.glob('*/reel-direction.json')
             if not f.is_symlink() and not f.parent.is_symlink() and f.is_file()
             and f.parent!=folder and f.stat().st_size<65536]
    issues=[]
    for f in sorted(history,key=lambda x:x.stat().st_mtime,reverse=True)[:3]:
        try:
            old=normal(json.loads(f.read_text(encoding='utf-8')))
        except (ValueError,OSError,RecursionError):
            issues.append(f.parent.name+' has unreadable notes. Compare frames.')
            continue
        same=[k for k in ('location','prop','palette','opening') if old[k]==now[k]]
        if len(same)>=2 or 'opening' in same:
            issues.append(f.parent.name+' repeats '+', '.join(same))
        a,b=([s[:2] for s in p['shots']] for p in (old,now))
        if (len(a)>=3 and len(b)>=3 and a[:3]==b[:3]) or (len(a)>1 and a==b):
            issues.append(f.parent.name+' repeats the camera sequence')
    if save:
        with (folder/'reel-direction.json').open('x',encoding='utf-8') as out:
            json.dump(now,out,ensure_ascii=False,indent=2)
    return issues

def effect(path,first,stop,db=-20,loop=False,trim=0,fade=.01):
    """Place local sound on a one-based frame interval. No provider access."""
    import aud,numpy as np
    if not (S.frame_start<=first<stop<=S.frame_end+1 and -65<=db<=0 and 0<=trim<=120 and 0<=fade<=2):
        raise ValueError('Check effect timing and level')
    src=Path(path).resolve(strict=True)
    if not src.is_file() or src.suffix.lower() not in ('.mp3','.wav'):
        raise ValueError('Use a local WAV or MP3')
    audio=aud.Sound.file(str(src))
    rate=int(audio.specs[0])
    x=audio.data()
    if x.ndim==2:x=x.mean(axis=1)
    x=x[round(rate*trim):]
    if not len(x) or not np.all(np.isfinite(x)) or np.max(np.abs(x))<.0001:
        raise ValueError('Empty or corrupt effect')
    limit=round((stop-first)*rate*S.render.fps_base/S.render.fps)
    x=np.resize(x,limit) if loop else x[:limit].copy()
    peak=float(np.max(np.abs(x)))
    if peak<.0001:raise ValueError('Silent effect after trimming')
    x*=10**(db/20)/peak
    edge=min(round(fade*rate),len(x)//2)
    if edge:
        ramp=np.linspace(0,1,edge)
        x[:edge]*=ramp
        x[-edge:]*=ramp[::-1]
    p=Path(tempfile.mkdtemp(prefix='reel-fx-'))/'effect.wav'
    with wave.open(str(p),'wb') as f:
        f.setparams((1,2,rate,0,'NONE','none'))
        f.writeframes((x*32767).astype('<i2').tobytes())
    return sound(p,first)
