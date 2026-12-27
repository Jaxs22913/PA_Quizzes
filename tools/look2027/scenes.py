import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
B='#1747cf'
def palette():
    return dict(blue=mat('blue',B,.42,coat=.25),navy=mat('navy','#142247',.5,coat=.15),ivory=mat('ivory','#f6efe0',.5,coat=.15),brass=mat('brass','#d9a648',.24,1),steel=mat('steel','#dfe3ea',.2,1),rubber=mat('rubber','#1a2032',.5,coat=.2))
def steth(res,smp,dark):
    s=reset(res,smp,dark,wall=.30); m=palette(); cam(s,(.9,-11.5,-.2),(0,0,-1.12),92); tubeb=mat('tb',B,.36,coat=.5)
    turn([(0,-.32),(.3,-.32),*[(x,z) for x,z in [(.33,-.3),(.33,-.27),(.3,-.25)]],(.12,-.2),(.1,-.05),(.1,.16),*[(.1+.09*math.sin(t*math.pi/8),.2+.1*(1-math.cos(t*math.pi/8))/2) for t in range(9)],(0,.3)],(0,-.02,.0),m['brass'],rot=(math.pi/2,0,0)).name='peg'
    piv=empty((0,-.05,.1)); y=-.02
    R=.115; path=[(.66,-.10,-1.78),(.70,-.06,-1.30),(.60,-.02,-.72),(.36,y,-.16),(0,y,.115),(-.36,y,-.16),(-.58,-.02,-.62),(-.62,-.04,-1.0)]
    tube(path,R,tubeb,piv)
    # yoke and ear tubes
    tube([(-.62,-.04,-.92),(-.625,-.045,-1.1),(-.63,-.05,-1.22)],R*1.18,m['rubber'],piv); 
    for sx in (-1,1):
        tube([(-.63,-.05,-1.12),(-.63+sx*.05,-.055,-1.24),(-.63+sx*.19,-.07,-1.40)],R*.86,m['rubber'],piv)
        tube([(-.63+sx*.17,-.07,-1.37),(-.63+sx*.30,-.09,-1.56),(-.63+sx*.36,-.11,-1.92),(-.63+sx*.32,-.14,-2.22),(-.63+sx*.17,-.18,-2.40)],.044,m['steel'],piv)
        ball(.092,(-.63+sx*.13,-.19,-2.435),m['ivory'],piv,(1.05,.95,.95))
    # chestpiece: brass rim, ivory face, the mark in blue
    c=empty((.66,-.12,-2.16),piv); c.rotation_euler=(math.radians(4),0,math.radians(-8)); f=(math.pi/2,0,0)
    tube([(0,0,.46),(0,0,.30)],.062,m['brass'],c); tube([(0,.0,.52),(0,.0,.40)],.088,m['steel'],c)
    turn([(0,-.10),(.25,-.10),(.32,-.06),(.375,.0),*[(.36+.04*math.cos(t),.05+.04*math.sin(t)) for t in [-.8,-.3,.2,.7,1.2,1.57,2.0,2.5]],(.32,.062)],(0,0,0),m['brass'],c,f); turn([(0,.085),(.2,.082),(.3,.07),(.33,.05)],(0,0,0),m['ivory'],c,f)
    for o in MARK: prism(scaled(o,.36),.02,(0,-.092,0),m['blue'],.004,c)
    return s,lambda t:setattr(piv,'rotation_euler',(0,math.radians(9)*t,0))
def books(res,smp,dark):
    s=reset(res,smp,dark,ground=0); m=palette(); cam(s,(-3.2,-10.2,5.4),(.02,0,.60),88); foil=mat('foil','#e2b559',.3,1); page=mat('page','#f4ead4',.85)
    n=page.node_tree; w=n.nodes.new('ShaderNodeTexWave'); w.bands_direction='Z'; w.inputs['Scale'].default_value=22; w.inputs['Distortion'].default_value=.6; t=n.nodes.new('ShaderNodeTexCoord'); n.links.new(t.outputs['Object'],w.inputs['Vector']); bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.01; n.links.new(w.outputs['Fac'],bp.inputs['Height']); n.links.new(bp.outputs['Normal'],n.nodes['Principled BSDF'].inputs['Normal'])
    out=[]; z=0
    for i,(W,D,T,col,rot,x) in enumerate(((2.5,1.8,.46,'#c07a1c',5,0),(2.32,1.68,.40,'#17664a',-7,.04),(2.16,1.58,.44,B,9,-.03))):
        b=empty((x,0,z)); cl=mat('cloth%d'%i,col,.78,sheen=.35,bump=.5,scale=42); c=.055
        box((W,D,c),(0,0,c/2),cl,.022,b); box((W,D,c),(0,0,T-c/2),cl,.022,b); box((W-.13,D-.16,T-c*2+.01),(.0,.045,T/2),page,.02,b)
        # spine faces the front: a gently rounded back
        k=8; prof=[(-D/2+.05-.085*math.sin(math.pi*j/k),T*j/k) for j in range(k+1)]; pts=[(-D/2+.09,0),*prof,(-D/2+.09,T)]
        e=prism([(a,h) for a,h in pts],W,(0,0,0),cl,.016,b,rot=(0,0,math.pi/2)); 
        for q in (-W/2+.26,-W/2+.33,W/2-.26,W/2-.33):
            prism([(-D/2+.05-.0885*math.sin(math.pi*j/k)-.004,T*j/k) for j in range(1,k)]+[(-D/2+.05-.06*math.sin(math.pi*j/k),T*j/k) for j in range(k-1,0,-1)],.022,(q,0,0),foil,.0015,b,rot=(0,0,math.pi/2))
        b.rotation_euler=(0,0,math.radians(rot)); out.append((b,rot,z)); z+=T+.004
        if i==2:
            for o in MARK:
                e=prism(scaled(o,.62),.012,(.0,.02,T+.002),foil,.003,b,rot=(-math.pi/2,0,0))
            rib=mat('rib','#b8323f',.6,sheen=.3); tube([(.72,-D/2+.35,T*.5),(.74,-D/2-.02,T*.52),(.76,-D/2-.12,T*.2),(.78,-D/2-.15,-.10),(.80,-D/2-.17,-.32)],.012,rib,b).scale=(1,1,1)
    def pose(t):
        for i,(b,r,z) in enumerate(out): b.rotation_euler=(0,0,math.radians(r+(-5,2,11)[i]*t))
    return s,pose
def cabinet(res,smp,dark):
    s=reset(res,smp,dark,ground=0); m=palette(); cam(s,(-4.3,-11.5,4.3),(0,0,1.62),84); W=1.62
    side=[(-.80,0),(.72,0),(.72,3.05),(.60,3.22),(-.62,3.22),(-.78,3.08),(-.70,2.70),(-.42,2.60),(-.16,1.78),(-.24,1.60),(-.88,1.42),(-.92,1.24),(-.66,1.10),(-.66,.10)]
    def rnd(p,r,n=6):
        o=[]
        for i,q in enumerate(p):
            q=Vector(q); a=Vector(p[i-1]); b=Vector(p[(i+1)%len(p)]); k=min(r,(a-q).length*.45,(b-q).length*.45); u=q+(a-q).normalized()*k; v=q+(b-q).normalized()*k
            for j in range(n+1): t=j/n; o.append(tuple((1-t)**2*u+2*t*(1-t)*q+t*t*v))
        return o
    out=rnd(side,.13)
    for sx in (-1,1):
        e=prism(out,.15,(sx*W/2,0,0),m['blue'],.03,rot=(0,0,math.pi/2)); tube([(sx*(W/2),a,h) for a,h in out[::3]],.034,m['brass'],closed=True)
    # the inside is the same outline, set back
    ins=rnd([(a*.93+(.0),max(.08,h*.985)) for a,h in side],.08); prism(ins,W-.1,(0,0,0),m['ivory'],.01,rot=(0,0,math.pi/2))
    # marquee: glowing ivory sign with lettering and bulbs
    glow=mat('glow','#ffe9b8',.5,emit=1.5 if not dark else 2.6); mq=empty((0,-.80,2.88)); mq.rotation_euler=(math.radians(-10),0,0)
    box((W-.18,.08,.40),(0,.02,0),m['navy'],.05,mq); box((W-.30,.06,.28),(0,-.03,0),glow,.03,mq)
    f=bpy.data.curves.new('f','FONT'); f.body='ARCADE'; f.align_x='CENTER'; f.align_y='CENTER'; f.size=.235; f.extrude=.006; f.space_character=1.12; f.font=bpy.data.fonts.load('/System/Library/Fonts/Avenir Next.ttc') if os.path.exists('/System/Library/Fonts/Avenir Next.ttc') else f.font; f.offset=.006; fo=bpy.data.objects.new('f',f); s.collection.objects.link(fo); f.materials.append(m['blue']); fo.parent=mq; fo.location=(0,-.068,0); fo.rotation_euler=(math.pi/2,0,0)
    # screen in a dark bezel, leaning back
    sc=empty((0,-.36,2.16)); sc.rotation_euler=(math.radians(-17),0,0); box((W-.17,.10,.92),(0,.03,0),m['navy'],.07,sc)
    sm=bpy.data.materials.new('screen'); sm.use_nodes=True; n=sm.node_tree; b=n.nodes['Principled BSDF']; im=n.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(os.path.join(HERE,'screen00.png')); im.interpolation='Closest'; b.inputs['Base Color'].default_value=(0,0,0,1); n.links.new(im.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.25; b.inputs['Roughness'].default_value=.5; b.inputs['Coat Weight'].default_value=.25
    bpy.ops.mesh.primitive_plane_add(size=1); pl=bpy.context.object; pl.scale=(1.26,.74,1); pl.rotation_euler=(math.pi/2,0,0); pl.location=(0,-.0235,0); pl.parent=sc; pl.data.materials.append(sm)
    # control panel: a stick and the four modes
    cp=empty((0,-.605,1.53)); cp.rotation_euler=(math.radians(19),0,0); box((W-.15,.56,.07),(0,0,0),m['navy'],.03,cp)
    turn([(0,.01),(.10,.01),(.115,.0),(.12,-.02)],(-.42,0,.045),m['brass'],cp); tube([(-.42,0,.03),(-.42,0,.24)],.024,m['steel'],cp); ball(.095,(-.42,0,.30),mat('red','#d8433f',.25,coat=.7),cp)
    bt=[]
    for i,c in enumerate(('#2f6bff','#22a262','#f0a72c','#e0527f')):
        x=-.06+i*.185; yy=(.02,.075,.075,.02)[i]; turn([(0,.0),(.07,.0),(.078,-.01),(.08,-.03)],(x,yy,.045),m['brass'],cp); bt.append((turn([(0,.05),(.035,.048),(.052,.036),(.058,.015),(.058,-.02)],(x,yy,.05),mat('k%d'%i,c,.3,coat=.6,emit=.12),cp),.05))
    # front: a coin door and the mark
    box((.60,.05,.52),(0,-.625,.46),m['navy'],.04); box((.52,.05,.44),(0,-.64,.46),m['ivory'],.03)
    for sx in (-.12,.12): box((.10,.04,.17),(sx,-.665,.50),m['brass'],.018); box((.018,.05,.09),(sx,-.675,.51),m['rubber'],.004)
    for o in MARK: prism(scaled(o,.0+.30),.03,(0,-.655,.90),m['blue'],.006)
    box((W+.02,1.40,.09),(0,.0,.045),m['navy'],.03)
    bulbs=[]
    for i in range(9): bm=mat('b%d'%i,'#ffd27a',.4,emit=4); bulbs.append(bm); ball(.036,(-.62+i*.155,-.83,3.16),bm)
    def pose(t):
        k=int(round(t))%16; im.image=bpy.data.images.load(os.path.join(HERE,'screen%02d.png'%k),check_existing=True)
        for i,bm in enumerate(bulbs): bm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=(6 if (i+k//2)%4<2 else 1.0)
        for i,(o,z) in enumerate(bt): o.location.z=z-(.028 if (k//2)%8==(i*2+1)%8 else 0)
    return s,pose
def logo(res,smp,dark):
    s=reset(res,smp,dark,wall=.17); m=palette(); cam(s,(0,-11.5,0),(0,0,-.03),112); g=empty(); a=mat('a','#fffaf0' if dark else '#14203f',.46,coat=.2)
    for i,o in enumerate(MARK): prism(scaled(o,1.55),.20,(0,0,0),m['blue'] if i==2 else a,.018,g)
    return s,lambda t:setattr(g,'rotation_euler',(0,0,math.radians(11)*t))
# "welcome back" for the first week of a term. 1 x-height = U; the camera is flat (orthographic), so a path point maps straight to a pixel.
U=.27; BOX=dict(one=(-3.75,13.45,2.62,-.62),two=(-1.7,8.3,2.62,-3.45),piece=(-1.15,1.15,.25,-2.75))   # left, right, top, bottom in x-heights
def flat(s,b):
    l,r,t,d=BOX[b]; c=bpy.data.cameras.new('c'); c.type='ORTHO'; c.ortho_scale=max(r-l,t-d)*U; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=((l+r)/2*U,-12,(t+d)/2*U); o.rotation_euler=(math.pi/2,0,0); s.camera=o
def welcome(res,smp,dark,which):
    import json
    s=reset(res,smp,dark,wall=.105); m=palette(); flat(s,which); tb=mat('tb',B,.36,coat=.5); P=json.load(open(os.path.join(HERE,'welcome-path.json')))[which]
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.108*U; cu.bevel_resolution=10; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for a,(x,y,z) in zip(sp.points,P): a.co=(x*U,-z*U,y*U,1)
    sp.use_smooth=True; o=bpy.data.objects.new('t',cu); s.collection.objects.link(o); cu.materials.append(tb)
    if which=='one':
        x,y,z=P[0]; h=empty((x*U,-z*U,y*U)); h.rotation_euler=(0,-math.atan2(P[4][1]-y,P[4][0]-x),0); h.scale=(U,U,U)
        tube([(.10,0,0),(-.12,0,0),(-.34,0,0)],.15,m['rubber'],h)
        for g in (1,-1):
            tube([(-.16,0,.03*g),(-.30,0,.09*g),(-.48,-.0,.17*g)],.095,m['rubber'],h); tube([(-.40,0,.13*g),(-.62,0,.25*g),(-1.05,-.02,.52*g),(-1.6,-.04,.66*g),(-2.05,-.05,.56*g),(-2.36,-.06,.33*g)],.055,m['steel'],h); ball(.135,(-2.40,-.06,.29*g),m['ivory'],h,(1.05,.95,.9))
    return s,lambda t:None
def welcome1(*a): return welcome(*a,'one')
def welcome2(*a): return welcome(*a,'two')
def piece(res,smp,dark):   # the chestpiece on a short tail, hanging from (0,0)
    s=reset(res,smp,dark,wall=.4); m=palette(); flat(s,'piece'); g=empty(); g.scale=(U,U,U); tb=mat('tb',B,.36,coat=.5); k=1.85; f=(math.pi/2,0,0)
    tube([(0,0,.06),(0,0,-.3),(0,0,-.62)],.108,tb,g); tube([(0,0,-.52),(0,0,-.70)],.14,m['steel'],g); tube([(0,0,-.66),(0,0,-1.0)],.095,m['brass'],g)
    c=empty((0,-.1,-1.70),g); c.scale=(k,k,k)
    turn([(0,-.10),(.25,-.10),(.32,-.06),(.375,.0),*[(.36+.04*math.cos(t),.05+.04*math.sin(t)) for t in [-.8,-.3,.2,.7,1.2,1.57,2.0,2.5]],(.32,.062)],(0,0,0),m['brass'],c,f); turn([(0,.085),(.2,.082),(.3,.07),(.33,.05)],(0,0,0),m['ivory'],c,f)
    for o in MARK: prism(scaled(o,.36),.02,(0,-.092,0),m['blue'],.004,c)
    return s,lambda t:None
def stethbody(*a):
    s,p=steth(*a); bpy.data.objects['peg'].hide_render=True; return s,p
def stethpeg(*a):
    s,p=steth(*a)
    for o in s.objects:
        if o.type in('MESH','CURVE') and o.name not in('peg','catch'): o.hide_render=True
    return s,p
if __name__=='__main__':
    a=sys.argv[sys.argv.index('--')+1:]; what,theme,w,h,smp,frames=a[0],a[1],int(a[2]),int(a[3]),int(a[4]),a[5]
    globals()['B']='#2f63ee' if theme=='dark' else B
    s,pose=globals()[what]((w,h),smp,theme=='dark')
    for f in frames.strip().split(','):
        pose(float(f)); shoot(s,'%s-%s-%s.png'%(what,theme,f))
