import os; from PIL import Image; from finish import fin
import numpy as np
def soft(im,f):   # the cast shadow fades out before the picture's edge; the object itself is untouched
    a=np.asarray(im).astype(float); h,w=a.shape[:2]; m=np.asarray(Image.open(f[:-4]+'.mask.png').convert('RGBA').resize((w,h)))[...,3]/255.; m=np.clip((m-.08)/.9,0,1)
    s=lambda n:(lambda d:(d*d*(3-2*d)))(np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(n*.13),0,1)); e=s(h)[:,None]*s(w)[None]; a[...,3]*=m+(1-m)*e; return Image.fromarray(a.astype('uint8'))
O='../../immutable/look/v1/'; os.makedirs(O,exist_ok=True); P=['%.3f'%(i/24-1) for i in range(49)]
def box(ims,w,h):   # one shared crop for every step, centred on the object, at the size the player expects
    m=np.max([np.asarray(i)[...,3] for i in ims[::8]],0)>150; y,x=np.where(m); cx,cy=(x.min()+x.max())//2,(y.min()+y.max())//2; k=max((x.max()-x.min())/(w*.84),(y.max()-y.min())/(h*.80)); W2,H2=int(w*k/2),int(h*k/2); return (cx-W2,cy-H2,cx+W2,cy+H2)
def edge(im):   # fade whatever shadow reaches the new edge
    a=np.asarray(im).astype(float); h,w=a.shape[:2]; s=lambda n:(lambda d:d*d*(3-2*d))(np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(n*.2),0,1)); e=s(h)[:,None]*s(w)[None]; o=np.clip((a[...,3]/255-.7)/.25,0,1); a[...,3]*=o+(1-o)*e; return Image.fromarray(a.astype('uint8'))
import sys
from PIL import ImageFilter
def parts(p,dark,b,size):   # -> the crisp object, and its shadow at a quarter of the size
    f=np.asarray(Image.open(p).convert('RGBA')).astype(float)/255; m=np.asarray(Image.open(p[:-4]+'.mask.png').convert('RGBA')).astype(float)[...,3]/255; m=np.clip((m-.08)/.9,0,1); a=f[...,3]
    s=np.clip((a-m)/np.maximum(1-m,1e-3),0,1); k=1-m; B=lambda q:np.asarray(Image.fromarray((q*255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(float)/255; s=np.clip(B(s*k)/np.maximum(B(k),.02),0,1)*(.8 if dark else .5)
    o=np.concatenate([f[...,:3],m[...,None]],-1); o=Image.fromarray((o*255).round().astype('uint8'),'RGBA').crop(b).resize(size,Image.LANCZOS)
    w,h=size[0]//4,size[1]//4; s=np.asarray(Image.fromarray((s*255).astype('uint8')).crop(b).resize((w,h),Image.LANCZOS)).astype(float); e=lambda n:(lambda d:d*d*(3-2*d))(np.clip((np.minimum(np.arange(n),np.arange(n)[::-1]))/(n*.2),0,1)); s=s*e(h)[:,None]*e(w)[None]
    q=np.zeros((h,w,4)); q[...,:3]=[4,8,28] if dark else [58,38,14]; q[...,3]=s; return o,Image.fromarray(q.round().astype('uint8'),'RGBA')
for n,fr,size,c in (('logo',P,(480,480),7),('books',P,(540,440),7),('cabinet',[str(i) for i in range(16)],(520,640),5)):
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    for t in ('light','dark'):
        fs=[f'out/{n}-{t}-{f}.png' for f in fr]; miss=[f for f in fs if not os.path.exists(f[:-4]+'.mask.png')]
        if miss: print('waiting',n,t,len(miss)); continue
        ms=[Image.merge('RGBA',[Image.open(f[:-4]+'.mask.png').convert('RGBA').getchannel('A')]*4) for f in fs[::8]]; b=(0,0,520,640) if n=='cabinet' else None
        if b is None:
            M=np.max([np.asarray(i)[...,3] for i in ms],0)>150; y,x=np.where(M); cx,cy=(x.min()+x.max())//2,(y.min()+y.max())//2; k=max((x.max()-x.min())/(size[0]*.84),(y.max()-y.min())/(size[1]*.80)); W2,H2=int(size[0]*k/2),int(size[1]*k/2); b=(cx-W2,cy-H2,cx+W2,cy+H2)
        L=[parts(f,t=='dark',b,size) for f in fs]
        for j,suf,kw in ((0,'',dict(quality=80,alpha_quality=95)),(1,'-shadow',dict(quality=20,alpha_quality=100))):
            im=[l[j] for l in L]
            if n=='logo' and t=='dark' and j==0:
                for i,x in enumerate(im): q=np.asarray(x).astype(float); m=q[...,:3].max(-1)>90; q[m,:3]=np.minimum(q[m,:3]*np.array([1.27,1.22,1.14]),[250,243,255]); im[i]=Image.fromarray(q.astype('uint8'))
            w,h=im[0].size; a=Image.new('RGBA',(w*c,h*-(-len(im)//c)))
            for i,x in enumerate(im): a.paste(x,(i%c*w,i//c*h))
            a.save(f'{O}{n}{suf}-{t}.webp',method=4,**kw); print(n+suf,t,os.path.getsize(f'{O}{n}{suf}-{t}.webp')//1024,'KB')
if not sys.argv[1:] or 'steth' in sys.argv:
    for t in ('light','dark'):
        for n,o in (('stethbody','steth'),('stethpeg','peg')):
            f=f'out/{n}-{t}-0.png'; soft(fin(f,t=='dark'),f).save(f'{O}{o}-{t}.webp',quality=86,method=6)
def W(t):   # keep the light, lift the dingy shadow side, and add a fine plaster grain so the slow fade never bands
    import numpy as np
    a=np.asarray(Image.open(f'out/wall-light-{t}.png').convert('RGB')).astype(float); b=np.array([246,237,219] if t=='light' else [30,44,90.]); k=.42 if t=='light' else .72
    a=b+(a-b)*k; g=np.random.default_rng(2).normal(0,1.5 if t=='light' else 1.2,a.shape[:2])[...,None]; return Image.fromarray(np.clip(a+g,0,255).astype('uint8'))
for t in ('light','dark'):
    W(t).save(f'{O}wall-{t}.webp',quality=92,method=6); Image.open(f'out/wall-frame-{t}.png').save(f'{O}frame-{t}.webp',quality=88); print('wall',t,os.path.getsize(f'{O}wall-{t}.webp')//1024,os.path.getsize(f'{O}frame-{t}.webp')//1024)
