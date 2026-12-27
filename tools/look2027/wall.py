import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def plaster(dark):
    m=mat('pl','#1b2b58' if dark else '#f3ead8',.82); n=m.node_tree; b=n.nodes['Principled BSDF']; t=n.nodes.new('ShaderNodeTexCoord'); prev=None
    for sc,st,di in ((1.1,.35,.10),(9,.16,.03),(70,.10,.006)):
        z=n.nodes.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value=sc; z.inputs['Detail'].default_value=6; bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=st; bp.inputs['Distance'].default_value=di; n.links.new(t.outputs['Object'],z.inputs['Vector']); n.links.new(z.outputs['Fac'],bp.inputs['Height'])
        if prev: n.links.new(prev.outputs['Normal'],bp.inputs['Normal'])
        prev=bp
    n.links.new(prev.outputs['Normal'],b.inputs['Normal']); return m
def go(kind,theme,w,h,smp):
    dark=theme=='dark'; bpy.ops.wm.read_factory_settings(use_empty=True); s=reset((w,h),smp,dark)
    for o in list(s.objects): bpy.data.objects.remove(o)
    s.render.film_transparent=False; s.view_settings.look='None'; s.view_settings.view_transform='Standard'; s.view_settings.exposure=0
    pm=plaster(dark); bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(pm)
    c=bpy.data.cameras.new('c'); c.type='ORTHO'; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=(0,0,20); s.camera=o
    def area(loc,at,size,power,col):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; q=bpy.data.objects.new('a',l); s.collection.objects.link(q); q.location=loc; q.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    bg=s.world.node_tree.nodes['Background']
    if kind=='light':                       # the open wall: one broad, warm wash from the upper left
        c.ortho_scale=16; bg.inputs[1].default_value=.30 if dark else .74; bg.inputs[0].default_value=(.75,.82,1,1) if dark else (.97,.97,1,1)
        area((-9,7,7),(-1,1,0),3.5,1300 if dark else 430,(.72,.82,1) if dark else (1,.90,.72))
    else:                                   # the molding, square, to be stretched around any window
        c.ortho_scale=6; bg.inputs[1].default_value=.42 if dark else .62; s.render.film_transparent=True; bpy.context.object.is_shadow_catcher=True
        area((-14,16,13),(0,0,0),4,5200 if dark else 5200,(.8,.88,1) if dark else (1,.93,.82))
        pr=bpy.data.curves.new('pr','CURVE'); pr.dimensions='2D'; sp=pr.splines.new('POLY')
        P=[(-.17,0),(-.17,.05),(-.13,.05),*[(-.13+.06*math.sin(t*math.pi/12),.05+.055*(1-math.cos(t*math.pi/12))) for t in range(1,7)],(-.03,.13),*[(.035+.045*math.cos(t),.125+.045*math.sin(t)) for t in [math.pi-i*math.pi/10 for i in range(11)]],(.10,.07),(.13,.05),(.17,.04),(.17,0)]
        sp.points.add(len(P)-1)
        for a,(x,y) in zip(sp.points,P): a.co=(x,y,0,1)
        po=bpy.data.objects.new('pr',pr); s.collection.objects.link(po); cu=bpy.data.curves.new('f','CURVE'); cu.dimensions='3D'; cu.bevel_mode='OBJECT'; cu.bevel_object=po; cu.twist_mode='Z_UP'; q=cu.splines.new('POLY'); q.points.add(3); q.use_cyclic_u=True; k=2.72
        for a,(x,y) in zip(q.points,((-k,-k),(k,-k),(k,k),(-k,k))): a.co=(x,y,0,1)
        fo=bpy.data.objects.new('f',cu); s.collection.objects.link(fo); cu.materials.append(mat('mo','#1f3164' if dark else '#f6eddc',.6))
    shoot(s,'wall-%s-%s.png'%(kind,theme))
a=sys.argv[sys.argv.index('--')+1:]
for j in a: k,t,w,h,n=j.split(':'); go(k,t,int(w),int(h),int(n))
