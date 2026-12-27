"""out/welcome1|welcome2|piece-<theme>-0.png -> immutable/look/v1/: the crisp object, plus its soft shadow at a quarter of the size."""
import numpy as np, os; from PIL import Image, ImageFilter
O='../../immutable/look/v1/'
def blur(q,r): return np.asarray(Image.fromarray((q*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
for n in ('welcome1','welcome2','piece'):
    for t in ('light','dark'):
        p=f'out/{n}-{t}-0.png'; f=np.asarray(Image.open(p).convert('RGBA')).astype(float)/255; m=np.asarray(Image.open(p[:-4]+'.mask.png').convert('RGBA')).astype(float)[...,3]/255; m=np.clip((m-.08)/.9,0,1)
        o=Image.fromarray((np.concatenate([f[...,:3],m[...,None]],-1)*255).round().astype('uint8'),'RGBA'); o.save(f'{O}{n}-{t}.webp',quality=84,method=6)
        if n=='piece': s=blur(m,9)*(.55 if t=='dark' else .34)     # the player offsets this one itself, because the chestpiece turns
        else: s=np.clip((f[...,3]-m)/np.maximum(1-m,1e-3),0,1); k=1-m; wide=np.clip(blur(s*k,20)/np.maximum(blur(k,20),.02),0,1); s=np.clip(blur(s*k+wide*(1-k),4),0,1)*(.8 if t=='dark' else .55)
        h,w=s.shape; e=lambda n,q:(lambda d:d*d*(3-2*d))(np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/q,0,1)); s=s*e(h,h*.09)[:,None]*e(w,h*.09)[None]; q=np.zeros((h//4,w//4,4)); q[...,:3]=[4,8,28] if t=='dark' else [58,38,14]; q[...,3]=np.asarray(Image.fromarray((s*255).astype('uint8')).resize((w//4,h//4),Image.LANCZOS)); Image.fromarray(q.astype('uint8'),'RGBA').save(f'{O}{n}-shadow-{t}.webp',quality=20,alpha_quality=100,method=6)
        print(n,t,o.size,os.path.getsize(f'{O}{n}-{t}.webp')//1024,'KB +',os.path.getsize(f'{O}{n}-shadow-{t}.webp')//1024)
