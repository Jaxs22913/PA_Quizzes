import bpy, math, sys, os
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__)); TAU=math.tau
def reset(res, samples, dark, ground=None, wall=None):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; c=s.cycles; c.samples=samples; c.use_denoising=True; c.max_bounces=8
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use = d.type=='METAL'
    c.device='GPU'; s.render.use_persistent_data=True; s.render.film_transparent=True; s.render.resolution_x,s.render.resolution_y=res
    s.view_settings.view_transform='Khronos PBR Neutral'; s.view_settings.exposure=-.42
    s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(.62,.72,1,1) if dark else (.95,.97,1,1); b.inputs[1].default_value=.34 if dark else .8
    def area(loc,size,power,col,at=(0,0,0)):
        l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=col; o=bpy.data.objects.new('a',l); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
    k=.95 if dark else 1
    area((-4.2,-4.6,6.6),3.4,560*k,(1,.93,.82) if not dark else (.78,.86,1)); area((5,-4,2.5),3.5,130*k,(.8,.88,1)); area((1,4.5,4.5),2.5,240*k,(1,.96,.9))
    if ground is not None:
        bpy.ops.mesh.primitive_plane_add(size=40,location=(0,0,ground)); bpy.context.object.is_shadow_catcher=True; bpy.context.object.name='catch'
    if wall is not None:
        bpy.ops.mesh.primitive_plane_add(size=40,location=(0,wall,0),rotation=(math.pi/2,0,0)); bpy.context.object.is_shadow_catcher=True; bpy.context.object.name='catch'
    return s
def cam(s,loc,at,lens=85):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); s.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); s.camera=o; return o
def lin(h):
    v=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1,)
def mat(name,col,rough=.5,metal=0,coat=0,sheen=0,bump=0,scale=60,emit=0,sss=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; b=n.nodes['Principled BSDF']; i=b.inputs
    i['Base Color'].default_value=lin(col); i['Roughness'].default_value=rough; i['Metallic'].default_value=metal; i['Coat Weight'].default_value=coat; i['Coat Roughness'].default_value=.12; i['Sheen Weight'].default_value=sheen; i['Sheen Roughness'].default_value=.4
    if sss: i['Subsurface Weight'].default_value=sss; i['Subsurface Radius'].default_value=(.05,.04,.03)
    if emit: i['Emission Color'].default_value=lin(col); i['Emission Strength'].default_value=emit
    if bump:                                   # woven cloth: two crossed fine waves
        t=n.nodes.new('ShaderNodeTexCoord'); add=n.nodes.new('ShaderNodeMath'); add.operation='ADD'
        for k,ax in enumerate(('X','Z')):
            w=n.nodes.new('ShaderNodeTexWave'); w.bands_direction=ax; w.inputs['Scale'].default_value=scale; w.inputs['Distortion'].default_value=1.2; w.inputs['Detail'].default_value=1; n.links.new(t.outputs['Object'],w.inputs['Vector']); n.links.new(w.outputs['Fac'],add.inputs[k])
        bp=n.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004; n.links.new(add.outputs[0],bp.inputs['Height']); n.links.new(bp.outputs['Normal'],i['Normal'])
    return m
def smooth(o):
    for p in o.data.polygons: p.use_smooth=True
    return o
def par(o,p):
    if p: o.parent=p
    return o
def empty(loc=(0,0,0),p=None):
    o=bpy.data.objects.new('e',None); bpy.context.scene.collection.objects.link(o); o.location=loc; return par(o,p)
def box(size,loc,m,r=.05,p=None,rot=(0,0,0),seg=6):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(scale=True); o.location=loc; o.rotation_euler=rot; o.data.materials.append(m)
    if r: b=o.modifiers.new('b','BEVEL'); b.width=min(r,min(size)*.499); b.segments=seg; b.limit_method='NONE'
    smooth(o); w=o.modifiers.new('n','WEIGHTED_NORMAL'); return par(o,p)
def prism(pts,depth,loc,m,r=.03,p=None,rot=(0,0,0),holes=(),res=12):   # flat outline (x,z) given thickness, with rounded edges
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=depth/2-r; cu.bevel_depth=r; cu.bevel_resolution=5; cu.offset=-r
    for q in (pts,*holes):
        sp=cu.splines.new('POLY'); sp.points.add(len(q)-1); sp.use_cyclic_u=True
        for a,(x,y) in zip(sp.points,q): a.co=(x,y,0,1)
    o=bpy.data.objects.new('p',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); e=empty(loc,p); e.rotation_euler=rot; o.parent=e; o.rotation_euler=(math.pi/2,0,0); return e
def tube(pts,r,m,p=None,closed=False,radii=None):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=10; cu.resolution_u=24; cu.use_fill_caps=True
    sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=closed
    for i,(b,q) in enumerate(zip(sp.bezier_points,pts)):
        b.co=q; b.handle_left_type=b.handle_right_type='AUTO'
        if radii: b.radius=radii[i]
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(m); return par(o,p)
def turn(prof,loc,m,p=None,rot=(0,0,0),seg=96):   # lathe around local Z from (radius,height) points
    v=[];f=[]
    for i in range(seg):
        a=TAU*i/seg
        for (r,z) in prof: v.append((r*math.cos(a),r*math.sin(a),z))
    n=len(prof)
    for i in range(seg):
        for j in range(n-1): a=i*n+j; b=((i+1)%seg)*n+j; f.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(v,[],f); me.materials.append(m); o=bpy.data.objects.new('l',me); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=rot; smooth(o)
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return par(o,p)
def ball(r,loc,m,p=None,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=40,radius=r); o=bpy.context.object; o.scale=sc; o.location=loc; o.data.materials.append(m); smooth(o); return par(o,p)
def arc(cx,cy,r,a,b,n=8): return [(cx+r*math.cos(a+(b-a)*i/n),cy+r*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
def rrect(w,h,r): return arc(w/2-r,h/2-r,r,0,math.pi/2)+arc(-w/2+r,h/2-r,r,math.pi/2,math.pi)+arc(-w/2+r,-h/2+r,r,math.pi,1.5*math.pi)+arc(w/2-r,-h/2+r,r,1.5*math.pi,TAU)
# the PA mark: level cuts, both slants the same angle (same outline as the site logo)
def stroke(pts,w):
    P=[Vector(((x-197.5)/100,(123.5-y)/100)) for x,y in pts]; h=w/200
    def side(s):
        out=[]
        for i,p in enumerate(P):
            a=P[i-1] if i else None; b=P[i+1] if i<len(P)-1 else None; d1=(p-a).normalized() if a else None; d2=(b-p).normalized() if b else None
            if not a or not b:
                d=d1 or d2; out.append((p.x-h*s/d.y,p.y)); continue
            n1=Vector((-d1.y,d1.x)); n2=Vector((-d2.y,d2.x)); m=(n1+n2).normalized(); q=p+m*(h*s/max(.42,m.dot(n1))); out.append((q.x,q.y))
        return out
    return side(1)+side(-1)[::-1]
_a=[(213+28*math.cos(math.pi/2-i/40*math.pi),101-29*math.sin(math.pi/2-i/40*math.pi)) for i in range(41)]
MARK=[stroke([(152.8,172),(198,97),(210.6,118)],11.5),stroke([(225.1,142),(243.2,172)],11.5),stroke([(173.4,101),(156,72),*_a,(201,130),(175.7,172)],13)]
def scaled(o,k): return [(x*k,y*k) for x,y in o]
def shoot(s,name):
    p=os.path.join(HERE,'out',name); s.render.filepath=p; bpy.ops.render.render(write_still=True); c=bpy.data.objects.get('catch')
    if c:                                      # a second, quick pass without the shadow, so the shadow can be tinted and softened on its own
        c.hide_render=True; n=s.cycles.samples; s.cycles.samples=12; s.render.filepath=p[:-4]+'.mask.png'; bpy.ops.render.render(write_still=True); s.cycles.samples=n; c.hide_render=False
