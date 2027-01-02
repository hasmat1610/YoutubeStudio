# One cat, seven 3D styles, pure code (Blender/Cycles). Run it through make-style.js, or by hand:
# STYLE=clay blender -b -P cat3d.py -- <outdir> <w> <h> <0,9,36 | all>   (all resumes: it skips frames that exist)
import bpy, math, sys, random
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; OUT,W,H,FR=a[0],int(a[1]),int(a[2]),a[3]
N=48
import os, numpy as np
ST=os.environ.get('STYLE','clay'); KN=ST=='knit'
# Subject colours, used by clay, wool, origami and bricks. None keeps the cat's own colours. Metal, marble and chocolate keep their material.
MAIN,PALE,ACCENT,STRIPES=None,None,None,True   # RGB from 0 to 1. STRIPES=False for a subject with no stripes
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene
def mat(name,col,rough=.62,bump=.35,coat=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat
    b.inputs['Subsurface Weight'].default_value=.12; b.inputs['Subsurface Radius'].default_value=(.1,.05,.03)
    if bump:
        tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.name='boil'
        n1=nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=3.2; n1.inputs['Detail'].default_value=3
        w=nt.nodes.new('ShaderNodeTexWave'); w.inputs['Scale'].default_value=9; w.inputs['Distortion'].default_value=22; w.inputs['Detail Scale'].default_value=.6
        mx=nt.nodes.new('ShaderNodeMath'); mx.operation='MULTIPLY_ADD'; mx.inputs[1].default_value=.05
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.06
        L=nt.links.new; L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],n1.inputs['Vector']); L(mp.outputs[0],w.inputs['Vector'])
        L(w.outputs['Fac'],mx.inputs[0]); L(n1.outputs[0],mx.inputs[2]); L(mx.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal'])
    return m
ORA=mat('ginger',MAIN or (.84,.20,.025)); CRM=mat('cream',PALE or (.95,.80,.60)); STR=mat('stripe',(.55,.13,.03)); PNK=mat('pink',ACCENT or (.9,.33,.33))
EYE=mat('eye',(.012,.01,.01),.08,0,1); WHT=mat('white',(1,1,1),.3,0); TEAL=mat('teal',(.03,.42,.45)); WALL=mat('wall',(.10,.40,.47),.9,.12); FLR=mat('floor',(.86,.50,.22),.8,.2)
def knit(name,col,su=1,sv=1,fz=1):
    if 'knit' not in bpy.data.images:
        n=128; y,x=np.mgrid[0:n,0:n]/n; h=np.zeros((n,n))
        for side in(-1,1):
            cx=(x-.5)*side
            for off in(-1,0,1):
                yy=y+off; d=(yy-.5)-(cx-.25)*1.5; e=np.clip(1-(d/.47)**2-((cx-.25)/.27)**2,0,1); h=np.maximum(h,np.sqrt(e)*(.88+.12*np.sin((cx*1.3+yy)*44)))
        im=bpy.data.images.new('knit',n,n,float_buffer=True); im.colorspace_settings.name='Non-Color'; p=np.ones((n,n,4),dtype=np.float32); p[...,0]=p[...,1]=p[...,2]=h; im.pixels.foreach_set(p.ravel()); im.pack()
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.95; b.inputs['Sheen Weight'].default_value=.45; b.inputs['Sheen Roughness'].default_value=.5
    b.inputs['Specular IOR Level'].default_value=.1
    tc=nt.nodes.new('ShaderNodeTexCoord'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(su,sv,1); im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images['knit']
    rmp=nt.nodes.new('ShaderNodeValToRGB'); rmp.color_ramp.elements[0].color=(col[0]*.16,col[1]*.12,col[2]*.12,1); rmp.color_ramp.elements[1].color=(*col,1); rmp.color_ramp.elements[1].position=.72
    bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=1; bp.inputs['Distance'].default_value=.05; L=nt.links.new
    L(tc.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],im.inputs[0]); L(im.outputs[0],rmp.inputs[0]); L(rmp.outputs[0],b.inputs['Base Color']); L(im.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); return m
def clip(m):
    nt=m.node_tree; L=nt.links.new; geo=nt.nodes.new('ShaderNodeNewGeometry'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); lt=nt.nodes.new('ShaderNodeMath'); lt.operation='LESS_THAN'; lt.name='rev'; lt.inputs[1].default_value=9
    L(geo.outputs['Position'],sp.inputs[0]); L(sp.outputs[2],lt.inputs[0]); L(lt.outputs[0],nt.nodes['Principled BSDF'].inputs['Alpha'])
if KN:
    ORA=knit('ginger',MAIN or (.86,.24,.035),44,26); CRM=knit('cream',PALE or (.95,.82,.62),30,16); STR=mat('stripe',(.42,.09,.02),.95,.6); PNK=mat('pink',ACCENT or (.9,.28,.3),.95,.5)
    TAILM=knit('tailm',MAIN or (.86,.24,.035),26,8); SMALL=knit('small',PALE or (.95,.82,.62),16,9); TEAL=mat('teal',(.03,.36,.42),.95,.6)
    WALL=mat('wall',(.17,.06,.13),.95,.1); FLR=mat('floor',(.20,.07,.035),.45,.15)
    EYE=mat('eye',(.012,.01,.012),.12,0,1); WHT=mat('white',(1,.95,.88),.8,0)
    for m in(ORA,CRM,STR,PNK,TAILM,SMALL,EYE,WHT): clip(m)
else: TAILM=ORA; SMALL=CRM
def pbr(name,col,rough=.3,metal=0,coat=0,vein=None,wr=0,ior=1.5):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; L=nt.links.new; b=nt.nodes['Principled BSDF']; I=b.inputs
    I['Base Color'].default_value=(*col,1); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.08
    tc=nt.nodes.new('ShaderNodeTexCoord')
    if vein:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1.3; n.inputs['Detail'].default_value=9; n.inputs['Distortion'].default_value=1.7; L(tc.outputs['Object'],n.inputs['Vector'])
        c=nt.nodes.new('ShaderNodeValToRGB'); e=c.color_ramp.elements; e[0].position=.455; e[0].color=(*col,1); e[1].position=.545; e[1].color=(*col,1); k=e.new(.5); k.color=(*vein,1); L(n.outputs[0],c.inputs[0]); L(c.outputs[0],I['Base Color']); I['Subsurface Weight'].default_value=.2; I['Subsurface Radius'].default_value=(.1,.09,.08)
    if wr:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=2; n.inputs['Distortion'].default_value=.8; L(tc.outputs['Object'],n.inputs['Vector']); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=wr; bp.inputs['Distance'].default_value=.12; L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],I['Normal'])
    return m
def paperm(name,col):
    m=pbr(name,col,.85); nt=m.node_tree; a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='f'; x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[6].default_value=(*col,1); nt.links.new(a.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],nt.nodes['Principled BSDF'].inputs['Base Color']); return m
WHTK=(1,.95,.9)
if ST=='balloon':
    ORA=pbr('ginger',(1,.22,.02),.13,1,0,None,.5); CRM=pbr('cream',(1,.72,.62),.12,1,0,None,.45); STR=pbr('stripe',(.75,.05,.02),.15,1); PNK=pbr('pink',(1,.2,.4),.12,1); TEAL=pbr('teal',(.05,.5,.95),.12,1,0,None,.3)
    WALL=mat('wall',(.93,.42,.55),.9,0); FLR=mat('floor',(.90,.36,.50),.5,0); TAILM=ORA; SMALL=CRM
elif ST=='choc':
    ORA=pbr('ginger',(.105,.033,.012),.24,0,.6,None,.10); CRM=pbr('cream',(.86,.66,.42),.3,0,.5,None,.08); STR=pbr('stripe',(.32,.125,.04),.28,0,.5); PNK=pbr('pink',(.85,.25,.3),.3,0,.5); TEAL=pbr('teal',(.95,.58,.14),.2,1,0,None,.8)
    WHT=pbr('white',(.95,.82,.62),.4); WALL=mat('wall',(.80,.40,.30),.9,0); FLR=mat('floor',(.92,.72,.55),.45,0); TAILM=ORA; SMALL=CRM
elif ST=='marble':
    ORA=CRM=TAILM=SMALL=pbr('ginger',(.88,.87,.84),.2,0,.3,(.30,.31,.34)); STR=PNK=pbr('stripe',(1,.60,.16),.2,1); WHT=pbr('white',(1,.66,.25),.25,1); TEAL=pbr('teal',(.02,.12,.09),.15,0,.5,(.5,.6,.5))
    WALL=mat('wall',(.035,.085,.075),.9,0); FLR=pbr('floor',(.02,.04,.034),.16)
elif ST=='origami':
    ORA=paperm('ginger',MAIN or (.95,.30,.05)); CRM=paperm('cream',PALE or (1,.90,.74)); STR=pbr('stripe',(.62,.10,.04),.85); PNK=paperm('pink',ACCENT or (1,.42,.48)); TEAL=pbr('teal',(.05,.50,.60),.85); EYE=pbr('eye',(.02,.015,.03),.5); WALL=mat('wall',(.72,.80,.62),.9,.05); FLR=mat('floor',(.80,.62,.40),.8,.1); TAILM=pbr('tailm',MAIN or (.80,.24,.04),.85); SMALL=CRM
elif ST=='brick':
    ORA=pbr('ginger',MAIN or (.95,.20,.01),.18,0,.3); CRM=pbr('cream',PALE or (.95,.82,.55),.18,0,.3); STR=pbr('stripe',(.50,.06,.01),.18,0,.3); PNK=pbr('pink',ACCENT or (1,.30,.40),.18,0,.3); TEAL=pbr('teal',(.0,.30,.62),.18,0,.3); WHT=pbr('white',(1,1,1),.2); WALL=mat('wall',(.95,.70,.10),.9,0); FLR=pbr('floor',(.05,.42,.13),.25); TAILM=ORA; SMALL=CRM
BALLS=[]; EARS=[]
def empty(n,loc,par=None):
    e=bpy.data.objects.new(n,None); S.collection.objects.link(e); e.location=loc; e.parent=par; return e
def tint(o):
    a=o.data.color_attributes.new('f','FLOAT_COLOR','CORNER'); q=random.Random(o.name)
    for p in o.data.polygons:
        k=.72+.33*q.random()
        for i in p.loop_indices: a.data[i].color=(k,k,k*.98+.02,1)
def ball(loc,sc,m,par=None,rot=(0,0,0),lump=.03):
    if ST=='origami' and max(sc)>.1:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if max(sc)>.35 else 1,radius=1.06,location=loc,rotation=rot); o=bpy.context.object; o.scale=sc; o.parent=par; o.data.materials.append(m); q=random.Random(len(BALLS))
        for v in o.data.vertices: v.co*=1+(q.random()-.5)*.12
        tint(o); lump=0
    else:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,location=loc,rotation=rot); o=bpy.context.object; o.scale=sc; o.parent=par; bpy.ops.object.shade_smooth(); o.data.materials.append(m)
    BALLS.append((o,m.name.split('.')[0]))
    if lump and ST not in('balloon','brick'):
        t=bpy.data.textures.new('c','CLOUDS'); t.noise_scale=.55; d=o.modifiers.new('l','DISPLACE'); d.texture=t; d.strength=lump*2; d.texture_coords='OBJECT'
        r=empty('tx',(random.uniform(-9,9),)*3); d.texture_coords_object=r
    if KN and m.name in('ginger','cream','small'):
        bpy.context.view_layer.objects.active=o; o.modifiers.new('fz','PARTICLE_SYSTEM'); ps=o.particle_systems[-1].settings; ps.type='HAIR'; ps.count=int(9000*max(sc)); ps.hair_length=.045; ps.brownian_factor=.03; ps.root_radius=.12; ps.tip_radius=.02; ps.radius_scale=.014; ps.hair_step=3; ps.material=1
    return o
def tube(pts,rad,m,par=None,taper=None):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=rad; c.bevel_resolution=8 if ST!='origami' else 0; c.use_fill_caps=True; c.resolution_u=20 if ST!='origami' else 2
    s=c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for i,p in enumerate(pts):
        q=s.bezier_points[i]; q.co=p; q.handle_left_type=q.handle_right_type='AUTO'; q.radius=taper[i] if taper else 1
    o=bpy.data.objects.new('t',c); S.collection.objects.link(o); o.parent=par; c.materials.append(m); return o
random.seed(4)
root=empty('root',(0,0,0)); 
body=empty('body',(0,0,0),root)
BODY=ball((0,.15,.95),(.82,.78,1.0),ORA,body); CHEST=ball((0,-.38,.92),(.52,.42,.72),CRM,body); PARTS=[]
for x in(-.62,.62): PARTS.append((ball((x,-.05,.42),(.42,.62,.42),ORA,body),.26))       # haunches
for x in(-.5,.5): PARTS.append((ball((x,-.72,.16),(.24,.34,.17),SMALL,body),.36))          # back feet
legL=empty('legL',(-.26,-.5,.95),body); legR=empty('legR',(.26,-.5,.95),body)
for l in(legL,legR):
    ball((0,-.12,-.42),(.19,.2,.52),ORA,l); ball((0,-.25,-.82),(.23,.29,.16),SMALL,l)
    for k in(-.08,.08): tube([(k,-.5,-.76),(k,-.53,-.84),(k,-.48,-.91)],.012,STR,l)
head=empty('head',(0,-.12,1.95),body)
ball((0,0,.28),(.92,.78,.76),ORA,head); 
for x in(-.2,.2): ball((x,-.66,.1),(.27,.2,.2),SMALL,head,lump=.015)
ball((0,-.66,-.06),(.2,.16,.13),SMALL,head,lump=.01)
ball((0,-.86,.22),(.095,.06,.065),PNK,head,lump=0)
tube([(0,-.87,.17),(0,-.86,.1),(-.1,-.84,.04),(-.19,-.8,.08)],.014,STR,head); tube([(0,-.86,.1),(.1,-.84,.04),(.19,-.8,.08)],.014,STR,head)
def ear(sx):
    e=empty('ear',(sx*.56,.02,.82),head); e.rotation_euler=(.08,sx*.36,0)
    for r,d,m,y,z in((.36,.64,ORA,0,.1),(.22,.42,PNK,-.13,.07)):
        bpy.ops.mesh.primitive_cone_add(vertices=4 if ST=='origami' else 48,radius1=r,radius2=.05,depth=d,location=(0,y,z)); o=bpy.context.object; o.scale=(1,.55,1); o.parent=e; o.data.materials.append(m)
        EARS.append((o,m.name.split('.')[0],r,d))
        if ST=='origami': tint(o); o.rotation_euler=(0,0,math.pi/4*0); continue
        b=o.modifiers.new('b','BEVEL'); b.width=.06; b.segments=5; b.limit_method='ANGLE'; s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=2; bpy.ops.object.shade_smooth()
    return e
eL,eR=ear(-1),ear(1)
eyes=[]
for x in(-.36,.36):
    e=empty('eye',(x,-.67-(.10 if ST=='origami' else 0),.36),head); ball((0,0,0),(.17,.09,.2),EYE,e,lump=0); ball((-.05,-.085,.075),(.05,.02,.055),WHT,e,lump=0); ball((.055,-.085,-.06),(.024,.012,.026),WHT,e,lump=0); eyes.append(e)
for x,l in((-.17,.24),(0,.32),(.17,.24)): tube([(x*1.0,-.6,.72),(x*.95,-.45,.72+l*.75),(x*.9,-.22,1.02)],.045,STR,head,[.35,1,.3])
for sx in(-1,1):
    for dz in(-.05,.05,.15): tube([(sx*.36,-.74,.1+dz*.6),(sx*.75,-.8,.1+dz*1.6),(sx*1.12,-.7,.06+dz*2.4)],.011,WHT,head)
    for dz in(.1,.27): tube([(sx*.9,-.2,dz+.08),(sx*.82,-.42,dz+.03),(sx*.7,-.55,dz)],.04,STR,head,[.4,1,.3])
tail=tube([(.4,.6,.25),(1.0,.7,.25),(1.4,.45,.7),(1.35,.3,1.3),(1.6,.2,1.7)],.17,TAILM,body,[1,1,.95,.9,.8]); tip=ball((1.6,.2,1.7),(.17,.17,.2),SMALL,body,lump=.01)
yarn=empty('yarn',(-1.25,-1.25,.42)); ball((0,0,0),(.4,.4,.4),TEAL,yarn,lump=0)
TL2=mat('teal2',(.05,.55,.56))
for k in range(26):
    ax=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); u=ax.orthogonal().normalized(); v=ax.cross(u); off=random.uniform(-.17,.17); r=math.sqrt(.405**2-off**2)
    o=tube([tuple(ax*off+(u*math.cos(t)+v*math.sin(t))*r) for t in [i*math.tau/8 for i in range(9)]],.027,TL2 if k%2 else TEAL,yarn)
bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(FLR)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,5,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(WALL)
def area(loc,size,e,col,tgt=(0,0,1.2)):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=e; l.color=col; o=bpy.data.objects.new('a',l); S.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-4,-4,5.5),2.2,620,(1,.86,.68)); area((4.5,-3,2.5),4,130,(.65,.82,1)); area((2.5,3.5,4.5),1.6,420,(1,.8,.6))
w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); S.collection.objects.link(co); S.camera=co
wide=W>H; co.location=(-.7,-9.2,2.35); cam.lens=56 if wide else 60; cam.sensor_fit='VERTICAL' if wide else 'HORIZONTAL'; cam.sensor_height=24; cam.sensor_width=24 if not wide else 36
tg=Vector((-.05,0,1.42)); co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler(); cam.dof.use_dof=True; cam.dof.focus_distance=8.5; cam.dof.aperture_fstop=1.1
CH=[]
if ST=='marble':
    q=random.Random(3); nx,ny,nz=5,3,5; BLK=ORA.copy(); g_=BLK.node_tree.nodes.new('ShaderNodeNewGeometry'); BLK.node_tree.links.new(g_.outputs['Position'],[n for n in BLK.node_tree.nodes if n.type=='TEX_NOISE'][0].inputs['Vector'])
    for i in range(nx):
        for j in range(ny):
            for k in range(nz):
                sx,sy,sz=3.3/nx,2.5/ny,3.55/nz; bpy.ops.mesh.primitive_cube_add(size=1,location=(-1.25+sx*(i+.5),-1.35+sy*(j+.5),sz*(k+.5))); o=bpy.context.object; o.scale=(sx*.995,sy*.995,sz*.995); o.data.materials.append(BLK)
                for v in o.data.vertices: v.co*=1
                b=o.modifiers.new('b','BEVEL'); b.width=.02; CH.append((o,o.location.copy(),o.scale.copy(),q.random(),Vector((q.uniform(-1,1),q.uniform(-1,1),q.uniform(-1,1)))))
if ST=='brick':
    V=.125; IN={}
    bpy.ops.mesh.primitive_cube_add(size=1); cb=bpy.context.object; cb.scale=(V*.97,V*.97,V*.97); bpy.ops.object.transform_apply(scale=True); b=cb.modifiers.new('b','BEVEL'); b.width=.008; b.segments=2; bpy.ops.object.modifier_apply(modifier='b')
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=V*.3,depth=V*.24,location=(0,0,V*.58)); cy=bpy.context.object; cb.select_set(True); bpy.context.view_layer.objects.active=cb; bpy.ops.object.join(); base=cb.data
    for n,m in dict(ginger=ORA,cream=CRM,stripe=STR,pink=PNK,eye=EYE,white=WHT,teal=TEAL).items():
        me=bpy.data.meshes.new('p'+n); pa=bpy.data.objects.new('P'+n,me); S.collection.objects.link(pa); pa.instance_type='VERTS'; pa.show_instancer_for_render=False; ch=bpy.data.objects.new('C'+n,base.copy()); ch.data.materials.clear(); ch.data.materials.append(m); S.collection.objects.link(ch); ch.parent=pa; IN[n]=pa
    bpy.data.objects.remove(cb)
    gx=np.arange(-2.6,2.1,V); gy=np.arange(-1.9,1.1,V); gz=np.arange(V/2,3.7,V); GP=np.stack(np.meshgrid(gx,gy,gz,indexing='ij'),-1); GR=np.random.RandomState(2).rand(*GP.shape[:3])
    HID=[o for o in S.objects if o.type in('MESH','CURVE') and o not in IN.values() and o.parent not in IN.values() and o.data.materials and o.data.materials[0].name.split('.')[0] not in('wall','floor')]
    for i in range(-24,25):
        pass
def bricks(t):
    bpy.context.view_layer.update(); lab=np.zeros(GP.shape[:3],dtype=int); NM=['','teal','ginger','stripe','cream','pink','eye','white']
    H=np.concatenate([GP,np.ones(GP.shape[:3]+(1,))],-1)
    def put(o,n,rad=1.0):
        q=H@np.array(o.matrix_world.inverted()).T; k=NM.index(n); lab[((q[...,:3]**2).sum(-1)<rad*rad)&(lab<k)]=k
    for o,n in BALLS:
        n={'small':'cream'}.get(n,n)
        put(o,n,{'eye':1.12,'white':0.0}.get(n,1.0))
    for o,n,rr,d in EARS:
        q=H@np.array(o.matrix_world.inverted()).T; z=(q[...,2]+d/2)/d; k=NM.index(n); lab[(z>0)&(z<1.05)&(np.hypot(q[...,0],q[...,1])<rr*(1.02-z*.8)+.03)&(lab<k)]=k
    pp=[tail.matrix_world@p.co for p in tail.data.splines[0].bezier_points]
    for i in range(len(pp)-1):
        for u in np.linspace(0,1,9): lab[(((GP-np.array(pp[i].lerp(pp[i+1],u)))**2).sum(-1)<.18**2)&(lab<2)]=2
    X_,Z_=GP[...,0],np.round(GP[...,2]/V); st=(lab==2)&((((Z_%4)<1)&(np.abs(X_)>.55))|((GP[...,2]>2.62)&(np.abs(np.round(X_/V)%3)<1)&(np.abs(X_)<.45))); lab[st]=3 if STRIPES else 2
    for o,n in BALLS:
        if n=='white' and o.scale.x>.04:
            c=o.matrix_world.translation; i=int(round((c.x-gx[0])/V)); k=int(round((c.z-gz[0])/V)); col=np.where(lab[i,:,k]==NM.index('eye'))[0]
            if len(col): lab[i,col[0],k]=NM.index('white')
    f=np.pad(lab>0,1); core=f[2:,1:-1,1:-1]&f[:-2,1:-1,1:-1]&f[1:-1,2:,1:-1]&f[1:-1,:-2,1:-1]&f[1:-1,1:-1,2:]&f[1:-1,1:-1,:-2]; P=GP.copy(); z=GP[...,2]; vis=(lab>0)&~core
    if t>=2.0:
        cat=lab!=1
        if t<2.55: p=np.clip((t-2.0-(1-z/3.6)*.25-GR*.05)/.22,0,1); P[...,2]+=np.where(cat,p*p*1.6,0); vis&=~(cat&(p>=1))
        else: p=np.clip((t-2.58-(z/3.6)*1.0-GR*.14)/.2,0,1); P[...,2]+=np.where(cat,(1-p)**2*1.7,0); vis&=~(cat&(p<=0))
    for k,n in enumerate(NM):
        if k:
            me=IN[n].data; me.clear_geometry(); q=P[vis&(lab==k)]; me.from_pydata(q.tolist(),[],[]); me.update()
    for o in HID: o.hide_render=True
PBASE=[(o,o.scale.copy(),d) for o,d in PARTS]; TP=[p.co.copy() for p in tail.data.splines[0].bezier_points]
thread=tube([(0,0,0)]*4,.026,TEAL)
def sm(x): x=max(0,min(1,x)); return x*x*(3-2*x)
def back(x):
    x=max(0,min(1,x)); c=2.1; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def made(t,d):   # 1 while acting, squashed away at 2.0s, pressed back into shape from 2.55s
    if t<2.0: return 1
    if t<2.55: return max(.001,1-sm((t-2.0-(.5-d)*.18)/.26))
    return max(.001,back((t-2.6-d*1.25)/.36))
def pose(f):
    t=f/N*4; TA=math.tau; w=TA*t/4; rnd=random.Random(f)
    for m in bpy.data.materials:
        if m.node_tree and 'boil' in m.node_tree.nodes and m.name not in('wall','floor') and not KN: m.node_tree.nodes['boil'].inputs[1].default_value=[rnd.uniform(0,.05) for _ in range(3)]
    pat=sm((t-.35)/.25)*(1-sm((t-.95)/.35)); roll=sm((t-.72)/.55)*(1-sm((t-1.7)/1.0)); look=sm((t-.05)/.3)*(1-sm((t-1.5)/.4))
    K=(lambda d:1) if KN or ST in('marble','brick') else (lambda d:made(t,d))
    legL.rotation_euler=(-.95*pat,.75*pat,0); legL.scale=legR.scale=(K(.42),)*3
    yarn.location=(-1.25-.75*roll,-1.25,.42); yarn.rotation_euler=(0,-.75*roll/.42,0)
    head.rotation_euler=(.16*look+.02*math.sin(w),.13*math.sin(w)-.10*look,-.42*look); k=K(.55); head.scale=(k,k,k*(1+.25*(1-min(1,k)))); body.scale=(1,1,1+.012*math.sin(2*w))
    for e,d in((eL,.8),(eR,.86)): e.scale=(K(d),K(d),K(d))
    eR.rotation_euler=(.08,.36+.22*max(0,math.sin(9*t))*(t>1.3 and t<2),0)
    bl=max(0,1-abs(t-.3)/.15,1-abs(t-1.75)/.15); k=K(.95)
    for e in eyes: e.scale=(k*(1+.1*look),k,k*(1+.1*look)*(1-.9*bl))
    for o,s0,d in PBASE: o.scale=s0*K(d)
    if not KN and ST not in('marble','brick'):
        b=max(0,min(1.12,made(t,.08))); q=1-min(1,b); wob=.10*math.sin(t*14)*sm((t-2.5)/.15)*(1-sm((t-3.7)/.3))
        BODY.scale=(.82+.04*q-wob*.5,.78-.02*q,(1.0-.42*q)*(1+max(0,b-1)*1.3+wob)); 
        if ST=='choc': BODY.scale=(.82+.55*q-wob*.3,.78+.25*q,max(.07,1-.94*q+wob*.6))
        if ST=='balloon': BODY.scale=(.82-.30*q-wob*.4,.78-.62*q,1-.45*q+wob)
        if ST=='origami': BODY.scale=(.82+.1*q,.78-.74*q,1-.35*q)
        BODY.location=(0,.15-.3*q,BODY.scale.z*.95); CHEST.scale=[v*K(.3) for v in(.52,.42,.72)]
    sw=math.sin(w); sw2=math.sin(w-1); p=tail.data.splines[0].bezier_points; k=K(.68)
    P=[TP[0],TP[1],TP[2]+Vector((.12*sw,0,0)),TP[3]+Vector((.28*sw,0,0)),TP[4]+Vector((.45*sw2,0,.05-.1*abs(sw2)))]
    for q,v in zip(p,P): q.co=P[0]+(v-P[0])*k
    tail.scale=(1,1,1); tail.hide_render=k<.02; tip.location=p[4].co; tip.scale=Vector((.17,.17,.2))*min(1,k)
    thread.hide_render=True
    if ST=='balloon': root.location.z=.10+.10*math.sin(2*w)*(t<2 or t>3.8) ; root.rotation_euler=(0,.035*math.sin(2*w+1),0)
    if ST=='origami':
        for e,d in((head,.55),(eL,.8),(eR,.86),(legL,.42),(legR,.42)): k=min(1,max(0,K(d))); e.scale.y*=max(.03,k**3); 
    for o,l,sc,rv,dr in CH:
        if t<1.98: p=1
        elif t<2.62: p=1-sm((t-1.98-rv*.12)/.40)
        else: p=sm((t-2.66-(1-l.z/3.55)*.75-rv*.22)/.30)
        o.hide_render=p>.985; out=Vector((l.x-.35,l.y-.4,.25+(l.z-1.8)*.3)); out=out.normalized() if out.length>.05 else Vector((0,-1,0)); o.location=l+out*2.3*p+Vector((0,-.5*p,-1.5*p*p)); o.scale=sc*(1-.75*p); o.rotation_euler=dr*2.4*p
    if ST=='brick': bricks(t)
    if KN:
        z=9 if t<1.95 else (3.45*(1-sm((t-1.95)/.65)) if t<2.6 else 3.45*sm((t-2.6)/1.3)); z=round(z/.075)*.075 if t<3.9 else 9
        for m in bpy.data.materials:
            if m.node_tree and 'rev' in m.node_tree.nodes: m.node_tree.nodes['rev'].inputs[1].default_value=z
        out=1-min(1,z/3.45); yarn.scale=(1+.5*out,)*3; yarn.location.z=.42*(1+.5*out); yarn.rotation_euler=(0,yarn.rotation_euler.y+(out*9),0)
        if z<3.4:
            th=t*15; rr=.84 if z<1.55 else .93*math.sqrt(max(.02,1-((z-2.2)/.8)**2)) if z<2.95 else .35
            e=Vector((math.cos(th)*rr,.1+math.sin(th)*rr*.85,z)); a0=yarn.location+Vector((.1,0,.4)); thread.hide_render=False
            for q,v in zip(thread.data.splines[0].bezier_points,[a0,a0.lerp(e,.35)+Vector((-.15,-.55,.35)),a0.lerp(e,.75)+Vector((0,-.6,.1)),e]): q.co=v
if ST=='balloon': area((-2,-7,6),5,500,(1,1,1)); area((5,-5,1),3,200,(1,.7,.8)); w.node_tree.nodes['Background'].inputs[1].default_value=.7
if ST=='marble': area((-3.5,2.5,4),1.5,420,(1,.78,.45))
if KN:
    for o in S.objects:
        if o.type=='LIGHT': o.data.energy*=1.15
    area((-3.5,3.2,3.2),1.4,380,(1,.45,.2)); w.node_tree.nodes['Background'].inputs[1].default_value=.18
S.render.engine='CYCLES'; pr=bpy.context.preferences.addons['cycles'].preferences; GPU=False
for ty in ('METAL','OPTIX','CUDA','HIP','ONEAPI'):
    try: pr.compute_device_type=ty
    except TypeError: continue
    pr.get_devices(); GPU=any(d.type==ty for d in pr.devices)
    if GPU: break
for d in pr.devices: d.use=True
S.cycles.transparent_max_bounces=96; S.cycles.device='GPU' if GPU else 'CPU'; S.cycles.samples=64; S.cycles.use_denoising=True; S.render.resolution_x=W; S.render.resolution_y=H; S.render.image_settings.file_format='PNG'; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.05
for f in (range(0,N) if FR=='all' else map(int,FR.split(','))):
    if os.path.exists(f'{OUT}/f{f:03d}.png') and FR=='all': continue
    pose(f); S.render.filepath=f'{OUT}/f{f:03d}.png'; bpy.ops.render.render(write_still=True)
