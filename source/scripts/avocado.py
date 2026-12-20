"""Optional six-second beach example. Run only inside a fresh background Blender process."""
from pathlib import Path
import sys
HELPER = Path(__file__).resolve().with_name('studio.py')
exec(compile(HELPER.read_text(encoding='utf-8'), str(HELPER), 'exec'))
import numpy as np

ARGS = sys.argv[sys.argv.index('--') + 1:]
FPS, END = 24, 144
setup(6, width=1080, fps=FPS, sky='#7CCBF2')
cam.data.clip_end = 1000
S.view_settings.exposure = .28
S.display.shading.show_shadows = True
S.display.shading.shadow_intensity = .35
S.display.light_direction = (.45, .4, .8)

# ---------- audio ----------
TMP = Path(tempfile.mkdtemp(prefix='avocado-'))


def save(name, x, sr):
    p = TMP / name
    with wave.open(str(p), 'wb') as f:
        f.setparams((1, 2, sr, 0, 'NONE', 'none'))
        f.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())
    return p


# Source audio is always local. This script never requests online generation.
from argparse import ArgumentParser
parser=ArgumentParser()
parser.add_argument('output',type=Path)
mode=parser.add_mutually_exclusive_group()
mode.add_argument('--lines',nargs=2,type=Path)
mode.add_argument('--dialogue',type=Path)
mode.add_argument('--effects-only',action='store_true')
parser.add_argument('--reveal',type=float,help='Seconds after the trimmed second line starts')
opts=parser.parse_args(ARGS)
if opts.output.exists() or opts.output.suffix!='.mp4':raise ValueError('Choose an unused MP4 filename')
reveal=opts.reveal
if opts.dialogue:
    lines,alignment=read_dialogue(opts.dialogue)
    if len(lines)!=2:raise ValueError('The sample needs exactly two spoken lines')
    (p1,env1,_),(p2,env2,offset)=lines
    letters=''.join(alignment.get('characters',[])).lower()
    times=alignment.get('character_start_times_seconds',[])
    index=letters.rfind('toast')
    if reveal is None and 0<=index<len(times):
        reveal=float(times[index])-offset
    source='timed recording'
elif opts.effects_only:
    source='effects and captions only'
    p1=p2=None
    env1=np.zeros(29);env2=np.zeros(30)
else:
    if opts.lines:
        one,two=opts.lines
        source='two supplied recordings'
    else:
        one=local_voice("I'm on vacation.",0,150)
        two=local_voice("You're on toast.",1,150)
        source='computer voices'
    p1,env1,_=prepare_voice(one)
    p2,env2,_=prepare_voice(two)
print('Audio source:',source)
L1=24
L1E=L1+len(env1)
C2=L1E+5
L2=C2+5
L2E=L2+len(env2)
C3=L2+max(2,min(len(env2)-1,round(FPS*reveal if reveal is not None else .45*len(env2))))
BITE=max(118,C3+29,L2E+17)
END=BITE+26
S.frame_end=END
print('Frames: Will',L1,'Laura',L2,'reveal',C3,'bite',BITE,'end',END)
if p1:
    sound(p1,L1,1.42)
    sound(p2,L2,1.42)
# surf: low-passed noise with a slow swell
rng = np.random.default_rng(4)
n = round(48000 * END/FPS) - 4000
k = np.exp(-np.arange(400) / 70)
surf = np.convolve(rng.normal(size=n), k / k.sum(), 'same')
t = np.arange(n) / 48000
surf *= (.55 + .45 * np.sin(2 * np.pi * t / 3.4 - .8)) * np.minimum(1, t * 4) * np.minimum(1, (t[-1] - t) * 4)
sound(save('surf.wav', .10 * surf / np.abs(surf).max(), 48000), 1)
cue(11, 170, 60, .2, .4, .12)                 # landing
cue(C3 + 12, 900, 380, .22, .10, .05)         # glasses slide
for d, g in ((0, .5), (2, .34), (4, .28)):    # crunch
    cue(BITE + d, 420, 140, .09, g, .85)
cue(BITE + 13, 260, 120, .16, .25, .02)       # gulp


# ---------- mesh helpers ----------
def mesh(name, v, f, c, parent=None, at=(0, 0, 0), smooth=True):
    m = bpy.data.meshes.new(name)
    m.from_pydata(v, [], f)
    m.validate()
    if smooth:
        m.polygons.foreach_set('use_smooth', [True] * len(m.polygons))
    o = bpy.data.objects.new(name, m)
    S.collection.objects.link(o)
    o.parent = parent
    o.location = at
    o.color = rgb(c)
    return o


def pillow(name, pts, c, front, back, parent, at=(0, 0, 0), K=8):
    """Outline in XZ, domed toward -Y by front and +Y by back."""
    N = len(pts)
    rings = [(-pi / 2 + pi * i / (2 * K)) for i in range(2 * K + 1)]
    v, f = [], []
    for a in rings:
        s, y = max(.001, cos(a)), sin(a)
        y *= back if y > 0 else front
        v += [(x * s, y, z * s) for x, z in pts]
    for r in range(len(rings) - 1):
        for i in range(N):
            j = (i + 1) % N
            f.append((r * N + i, r * N + j, (r + 1) * N + j, (r + 1) * N + i))
    return mesh(name, v, f, c, parent, at)


def prism(name, pts, z0, z1, c, parent=None):
    N = len(pts)
    v = [(x, y, z0) for x, y in pts] + [(x, y, z1) for x, y in pts]
    f = [tuple(range(N, 2 * N)), tuple(reversed(range(N)))]
    f += [(i, (i + 1) % N, N + (i + 1) % N, N + i) for i in range(N)]
    return mesh(name, v, f, c, parent, smooth=False)


def limb(name, pts, r, c, parent=None):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = r
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new('NURBS')
    sp.points.add(len(pts) - 1)
    for q, p in zip(sp.points, pts):
        q.co = (*p, 1)
    sp.use_endpoint_u = True
    sp.order_u = 3
    o = bpy.data.objects.new(name, cu)
    S.collection.objects.link(o)
    o.parent = parent
    o.color = rgb(c)
    return o


def ball(c, at, size, parent=None, rot=(0, 0, 0)):
    o = shape('gem', c, at, size, parent, rot)
    bpy.ops.object.shade_smooth()
    return o


def visible(o, spans):
    """spans: list of (frame, shown)"""
    for fr, on in spans:
        o.hide_render = not on
        o.keyframe_insert(data_path='hide_render', frame=fr)


# ---------- beach ----------
shape('cube', '#F3D79B', (0, -10, -.5), (120, 44, 1))          # sand, top at z=0
shape('cube', '#E3C07E', (0, 11, -.49), (120, 3, 1))           # wet sand
shape('cube', '#2FA9C9', (0, 160, -.52), (600, 296, 1))        # sea
shape('cube', '#1C86B5', (0, 190, -.50), (600, 300, 1))
foam = limb('foam', [(-14 + i * 1.4, 12.3 + .35 * (-1) ** i, .03) for i in range(21)], .16, '#FFFFFF')
key(foam, 1, (0, .5, 0))
key(foam, 70, (0, -.6, 0))
key(foam, END, (0, .4, 0))
ball('#FFE27A', (9, 120, 34), 11)
for x, z, s in ((-16, 27, 1.), (-9, 25.5, .7), (15, 20, .8)):
    for dx, dz, r in ((0, 0, 6), (3.6, -.5, 4.6), (-3.8, -.7, 4.2)):
        ball('#FFFFFF', (x + dx * s, 110, z + dz * s), (r * 1.4 * s, 2, r * .7 * s))
# parasol
PX, PY = -2.0, 2.6
shape('tube', '#F7F3E8', (PX, PY, 2), (.11, .11, 4.2))
for i in range(12):
    a, b = 2 * pi * i / 12, 2 * pi * (i + 1) / 12
    R = 1.9
    mesh('canopy', [(0, 0, .85), (R * cos(a), R * sin(a), 0), (R * cos(b), R * sin(b), 0), (0, 0, .7)],
         [(0, 1, 2), (3, 2, 1)], ('#F0523D', '#FFF6E3')[i % 2], None, (PX, PY, 3.7), False)
# palm
limb('trunk', [(4.4, 9, -.2), (4.2, 9, 2), (3.7, 9, 4), (3.0, 9, 5.6)], .2, '#9A6A3C')
for i in range(8):
    a = 2 * pi * i / 8 + .2
    limb('frond', [(3, 9, 5.6), (3 + 1.1 * cos(a), 9 + 1.1 * sin(a), 6.2),
                   (3 + 2.1 * cos(a), 9 + 2.1 * sin(a), 5.0)], .17, ('#2F8F4E', '#3DA85C')[i % 2])
# pebbles and shell specks for scale
r = random.Random(8)
for i in range(34):
    x, y = r.uniform(-6, 6), r.uniform(-5, 8)
    if abs(x) < 3.2 and -2.6 < y < 2.4:
        continue
    ball(r.choice(('#D9B877', '#FFF3DA', '#E9A98C')), (x, y, .03), (r.uniform(.08, .2), r.uniform(.08, .2), .08))
star = group((-2.5, -1.9, .06), name='starfish')
star.rotation_euler = (0, 0, .3)
for i in range(5):
    a = 2 * pi * i / 5
    ball('#F2784B', (.2 * cos(a), .2 * sin(a), 0), (.46, .17, .12), star, (0, 0, math.degrees(a)))
# near dune hides the punchline in the opening shot
dune = [ball('#EBCB8A', (-.2, -4.4, 0), (6.6, 2.2, 2.66)), ball('#F0D295', (2.6, -5.2, -.2), (4.2, 2, 1.9))]
for o in dune:
    visible(o, [(1, True), (20, False)])


# ---------- toast ----------
def slice_outline(scale, bite, N=220):
    def inside(x, y):
        if bite:
            for bx, by, br in ((1.42, -1.46, .40), (1.40, -1.02, .27), (.98, -1.46, .27)):
                if (x - bx) ** 2 + (y - by) ** 2 < (br + (1 - scale) * .5) ** 2:
                    return False
        x, y = abs(x / scale), y / scale
        if x < 1.3 and -1.4 < y < 1.0:
            cx, cy = max(0, x - 1.05), max(0, -1.15 - y)
            return cx * cx + cy * cy < .0625
        return (x - .88) ** 2 + (y - .95) ** 2 < .62 ** 2 or (x < .88 and 0 < y < 1.46)
    out = []
    for i in range(N):
        a = 2 * pi * i / N
        q = 0
        while inside((q + .01) * cos(a), (q + .01) * sin(a)):
            q += .01
        out.append((q * cos(a), q * sin(a)))
    return out


for bite in (False, True):
    parts = [prism('crust', slice_outline(1, bite), .01, .30, '#A8622B'),
             prism('crumb', slice_outline(.89, bite), .05, .325, '#EDBE74')]
    for o in parts:
        visible(o, [(1, not bite), (BITE, bite)])
r = random.Random(3)
for i in range(46):
    x, y = r.uniform(-1.1, 1.1), r.uniform(-1.2, 1.2)
    if x > .6 and y < -.7:
        continue
    ball(r.choice(('#D69A4E', '#DDA75D')), (x, y, .325), (r.uniform(.05, .13), r.uniform(.04, .1), .02))

# ---------- avocado ----------
A = group((0, .25, 1.36), name='Avocado')
TILT = -14


def pear(s):
    return [(s * .78 * sin(a) * (1 - .30 * cos(a)), s * 1.1 * cos(a)) for a in
            (2 * pi * i / 64 for i in range(64))]


pillow('skin', pear(1), '#2F5A2C', .16, .62, A)
pillow('rim', pear(.92), '#8FBF45', .14, .05, A, (0, -.07, -.01))
pillow('flesh', pear(.82), '#E6E88F', .12, .05, A, (0, -.12, -.02))
limb('stem', [(0, .1, 1.02), (.02, .1, 1.18), (.08, .1, 1.28)], .06, '#6B4A2B', A)
ball('#7A4622', (0, -.2, -.46), (.66, .46, .66), A)
ball('#A8673A', (-.12, -.405, -.33), (.13, .05, .1), A)

FY = -.25
eyes, pupils, lids, brows = [], [], [], []
for s in (-1, 1):
    ball('#FFFFFF', (s * .21, FY, .50), (.33, .14, .33), A)
    pupils.append(ball('#1B1B1B', (s * .20, FY - .07, .49), (.14, .06, .14), A))
    lids.append(ball('#B9C65A', (s * .21, FY - .035, .60), (.36, .16, .20), A, (0, -s * 14, 0)))
    b = shape('cube', '#2A4522', (s * .21, FY - .06, .77), (.36, .09, .085), A, (0, -s * 22, 0), bevel=.03)
    brows.append(b)
frown = limb('frown', [(-.2, FY - .0, .10), (-.12, FY - .02, .2), (.12, FY - .02, .2), (.2, FY - .0, .10)],
             .028, '#3A2A16', A)
mouth = ball('#4A1A1A', (0, FY, .12), (.26, .08, .02), A)

glasses = group((0, FY - .12, .50), A, 'Shades')
for s in (-1, 1):
    shape('cube', '#16161F', (s * .23, 0, 0), (.40, .05, .30), glasses, bevel=.02)
    shape('cube', '#5B6C9C', (s * .23 - .08, -.028, .05), (.05, .01, .15), glasses, (0, 25, 0))
shape('cube', '#F0523D', (0, -.005, .13), (.90, .07, .06), glasses, bevel=.015)

# arms: one with a coconut drink, one planted on the hip
limb('armL', [(-.62, 0, .0), (-.98, -.15, -.3), (-.98, -.5, .02)], .075, '#2F5A2C', A)
cup = group((-.98, -.56, .12), A, 'Drink')
ball('#6E4526', (0, 0, 0), (.46, .46, .42), cup)
shape('tube', '#FFF8EA', (0, 0, .15), (.36, .36, .05), cup)
shape('tube', '#F05A8C', (.08, 0, .34), (.035, .035, .45), cup, (0, 14, 0))
shape('cone', '#FFC93C', (-.10, -.02, .37), (.32, .32, .12), cup, (0, -14, 0))
ball('#2F5A2C', (.02, -.2, -.03), .17, cup)
limb('armR', [(.62, 0, .0), (1.02, -.1, -.22), (.66, -.3, -.46)], .075, '#2F5A2C', A)
ball('#2F5A2C', (.64, -.3, -.46), .18, A)
# legs stay planted on the toast, and travel with the jolt
legs = group(name='Legs')
for s in (-1, 1):
    limb('leg', [(s * .28, -.05, .5), (s * .36, -.5, .62), (s * .42, -.95, .44)], .09, '#2F5A2C', legs)
    ball('#2F5A2C', (s * .43, -1.0, .50), (.2, .18, .34), legs)
key(legs, BITE, (0, 0, 0))
key(legs, BITE + 4, (-.08, .05, .36))
key(legs, BITE + 9, (-.12, .05, 0))

# performance
key(A, 1, (0, .25, 1.36), (TILT, 0, 0))
key(A, 11, rot=(TILT, 0, 0), loc=(0, .25, 1.36))
key(A, 13, (0, .25, 1.41), (TILT, 0, -2))            # shaken by the landing
key(A, 16, (0, .25, 1.36), (TILT, 0, 0))
key(A, L1 - 3, rot=(TILT, 0, 0))
key(A, L1 + 5, rot=(TILT + 5, 3, 13))                # turns to the gull
key(A, L1E, rot=(TILT + 2, 0, 13))
key(A, C2 + 2, rot=(TILT, 0, 5))
key(A, C3 + 8, (0, .25, 1.36), (TILT, 0, 5))
key(A, C3 + 14, rot=(TILT + 15, 0, 0))               # looks down
key(A, BITE, (0, .25, 1.36), (TILT + 13, 0, 0))
key(A, BITE + 4, (-.08, .35, 1.72), (TILT - 6, -7, 10))  # jolts
key(A, BITE + 9, (-.12, .3, 1.36), (TILT, -5, 14))
key(A, END, (-.12, .3, 1.36), (TILT, -6, 16))
key(mouth, L1 - 1, (0, FY, .13), scale=(.2, .04, .02))
for i, e in enumerate(env1):
    key(mouth, L1 + i, (0, FY, .13 - .06 * e), scale=(.22 + .07 * e, .08, .03 + .22 * e))
key(mouth, L1E + 1, (0, FY, .13), scale=(.2, .04, .02))
key(mouth, BITE, (0, FY, .13), scale=(.2, .04, .02))
key(mouth, BITE + 4, (0, FY, .04), scale=(.25, .09, .28))
key(mouth, END, (0, FY, .05), scale=(.23, .09, .24))
key(glasses, C3 + 11, (0, FY - .12, .50), (0, 0, 0))
key(glasses, C3 + 17, (0, FY - .14, .27), (0, 6, 0))
key(glasses, BITE, (0, FY - .14, .27), (0, 6, 0))
key(glasses, BITE + 4, (0, FY - .16, .98), (0, -8, 0))   # popped up on the forehead
key(glasses, END, (0, FY - .13, .95), (0, -8, 0))
for s, p, l, b in zip((-1, 1), pupils, lids, brows):
    key(p, C3 + 8, (s * .20, FY - .07, .49))
    key(p, C3 + 15, (s * .19, FY - .065, .42))
    key(p, BITE, (s * .19, FY - .065, .42))
    key(p, BITE + 4, (s * .21 + .05, FY - .07, .46), scale=(.10, .06, .10))
    key(l, BITE, (s * .21, FY - .035, .60))
    key(l, BITE + 3, (s * .21, FY + .03, .68))
    key(b, BITE, (s * .21, FY - .06, .77), (0, -s * 22, 0))
    key(b, BITE + 3, (s * .23, FY - .03, .86), (0, s * 16, 0))

# ---------- seagull (faces -X, turned toward lens) ----------
GX, GY, GR = 2.3, -.85, 22
G = group((GX, GY, 0), name='Gull')
G.rotation_euler = (0, 0, radians(GR))
B = group((0, 0, .85), G, 'GullBody')
H = group((-.42, 0, .55), B, 'GullHead')
ball('#FFFFFF', (0, 0, 0), (1.25, .78, .76), B, (0, 12, 0))
ball('#FFFFFF', (-.36, 0, .28), (.52, .48, .78), B, (0, -18, 0))
shape('cone', '#E9EEF2', (.72, 0, -.08), (.5, .16, .6), B, (0, 100, 0))
wings = []
for s in (-1, 1):
    w = group((.1, s * .34, .18), B, 'Wing')
    ball('#93A4B5', (.05, s * .05, -.14), (1.0, .14, .5), w, (0, 14, 0))
    ball('#2B2F38', (.5, s * .06, -.25), (.46, .10, .2), w, (0, 14, 0))
    wings.append((s, w))
    limb('gleg', [(.05, s * .17, .6), (.08, s * .17, .3), (.02, s * .17, .04)], .04, '#F39A2B', G)
    for a in (-28, 0, 28):
        ball('#F39A2B', (-.1, s * .17 + .003 * a, .04), (.28, .07, .06), G, (0, 0, -a))
ball('#FFFFFF', (0, 0, .1), (.58, .54, .54), H)
for s in (-1, 1):
    ball('#FFE9A0', (-.14, s * .19, .16), (.22, .18, .22), H)
    ball('#16161F', (-.19, s * .265, .15), (.10, .07, .11), H)
    ball('#C9D3DC', (-.14, s * .20, .235), (.27, .22, .13), H, (0, -6, 0))
shape('cone', '#F7A823', (-.47, 0, .06), (.22, .22, .56), H, (0, -90, 0))
J = group((-.22, 0, .035), H, 'Jaw')
shape('cone', '#E38A16', (-.19, 0, -.02), (.18, .17, .42), J, (0, -90, 0))
chunk = shape('cube', '#EDBE74', (-.62, 0, -.02), (.26, .34, .15), H, (0, 20, 12), bevel=.04)
crustbit = shape('cube', '#A8622B', (-.75, 0, -.06), (.08, .36, .18), H, (0, 20, 12), bevel=.03)
for o in (chunk, crustbit):
    visible(o, [(1, False), (BITE + 1, True), (BITE + 13, False)])

key(G, 1, (GX + 1.0, GY + .3, 2.3))
key(G, 6, (GX + .4, GY + .1, 1.2))
key(G, 11, (GX, GY, 0))
for s, w in wings:
    for fr, a in ((1, 120), (4, 60), (7, 115), (10, 70), (15, 0), (BITE + 2, 0), (BITE + 5, 38), (BITE + 10, 0)):
        key(w, fr, rot=(s * a, 0, 0))
key(B, 1, (0, 0, .85), (14, 0, 0))
key(B, 1, rot=(0, 14, 0))
key(B, 11, (0, 0, .85), (0, 0, 0))
key(B, 13, (0, 0, .72))
key(B, 17, (0, 0, .85), (0, 0, 0))
key(B, BITE - 9, rot=(0, 0, 0))
key(B, BITE - 5, rot=(0, 12, 0))                     # wind up
key(B, BITE, rot=(0, -52, 0))                        # strike
key(B, BITE + 2, rot=(0, -50, 0))
key(B, BITE + 8, rot=(0, 5, 0))
key(B, END, rot=(0, 0, 0))
key(H, 1, rot=(0, 0, 0))
key(H, L1, rot=(0, 0, 0))
key(H, C2 + 1, rot=(0, 0, 0))
key(H, C2 + 5, rot=(0, -7, 14))                      # a slow look at the diner
key(H, L2E, rot=(0, -4, 10))
key(H, BITE - 6, rot=(0, 0, 0))
key(H, BITE + 8, rot=(0, 0, 0))
key(H, BITE + 12, rot=(0, 22, 0))                    # swallows
key(H, BITE + 18, rot=(0, 0, 16))
key(J, 1, rot=(0, 0, 0))
key(J, L2 - 1, rot=(0, 0, 0))
for i, e in enumerate(env2):
    key(J, L2 + i, rot=(0, -30 * e, 0))
key(J, L2E + 1, rot=(0, 0, 0))
key(J, BITE - 5, rot=(0, 0, 0))
key(J, BITE - 1, rot=(0, -34, 0))
key(J, BITE + 1, rot=(0, -14, 0))
key(J, BITE + 11, rot=(0, -14, 0))
key(J, BITE + 13, rot=(0, 0, 0))

# crumbs fly on impact
r = random.Random(11)
for i in range(16):
    c = shape('cube', r.choice(('#EDBE74', '#A8622B', '#D69A4E')), (1.25, -1.25, .3), r.uniform(.05, .12))
    vx, vy, vz = r.uniform(-1.8, 1.6), r.uniform(-2.2, .8), r.uniform(2.2, 4.4)
    visible(c, [(1, False), (BITE, True)])
    for d in range(0, 21, 2):
        q = d / FPS
        key(c, BITE + d, (1.25 + vx * q, -1.25 + vy * q, max(.05, .3 + vz * q - 5.2 * q * q)),
            (d * 23 * vx, d * 19, 0))

# ---------- camera ----------
shot(1, (.98, -11.3, 2.1), (.98, 0, 2.2))
shot(19, (.98, -10.8, 2.1), (.98, 0, 2.15))
shot(20, (-.15, -5.25, 2.15), (.04, 0, 2.28))
shot(C2 - 1, (-.10, -4.98, 2.15), (.06, 0, 2.28))
shot(C2, (-.23, -4.53, 1.72), (1.93, -.95, 1.64))
shot(C3 - 1, (-.18, -4.35, 1.72), (1.93, -.95, 1.64))
shot(C3, (.96, -11.0, 8.8), (.96, -.35, 1.0))
shot(END, (.96, -10.6, 8.45), (.96, -.35, 1.0))
caption('I’m on vacation.', L1, C2 - 1)
caption('You’re on toast.', L2, L2E + 12)

render(opts.output,audio=True)
