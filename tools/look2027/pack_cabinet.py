"""out/cabinet-<theme>-<0..15>.png (cabinet.sh) -> immutable/look/v1/cabinet-big*.webp: 640x900 frames, 4 across, and the shadow at a quarter size."""
import numpy as np, os; from PIL import Image, ImageFilter
O='../../immutable/look/v1/'; S=(640,900)
B=lambda q,r:np.asarray(Image.fromarray((q*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
def load(t,i):
    p=f'out/cabinet-{t}-{i}.png'; f=np.asarray(Image.open(p).convert('RGBA')).astype(float)/255; m=np.asarray(Image.open(p[:-4]+'.mask.png').convert('RGBA')).astype(float)[...,3]/255; return f,np.clip((m-.08)/.9,0,1)
_,m=load('light',0); y,x=np.where(m>.6); cx,cy=(x.min()+x.max())/2,(y.min()+y.max())/2; k=max((x.max()-x.min())/(S[0]*.86),(y.max()-y.min())/(S[1]*.90)); b=tuple(int(v) for v in (cx-S[0]*k/2,cy-S[1]*k/2,cx+S[0]*k/2,cy+S[1]*k/2)); print('crop',b,'scale',round(1/k,2))
e=lambda n:(lambda d:d*d*(3-2*d))(np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(n*.07),0,1))
for t in ('light','dark'):
    A=Image.new('RGBA',(S[0]*4,S[1]*4)); C=Image.new('RGBA',(S[0],S[1]))
    for i in range(16):
        f,m=load(t,i); k=1-m; s=np.clip((f[...,3]-m)/np.maximum(k,1e-3),0,1); wide=np.clip(B(s*k,24)/np.maximum(B(k,24),.02),0,1); s=np.clip(B(s*k+wide*m,7),0,1)*(.85 if t=='dark' else .55)
        o=Image.fromarray((np.concatenate([f[...,:3],m[...,None]],-1)*255).round().astype('uint8'),'RGBA').crop(b).resize(S,Image.LANCZOS); w,h=S[0]//4,S[1]//4
        q=np.zeros((h,w,4)); q[...,:3]=[4,8,28] if t=='dark' else [58,38,14]; q[...,3]=np.asarray(Image.fromarray((s*255).astype('uint8')).crop(b).resize((w,h),Image.LANCZOS))*e(h)[:,None]*e(w)[None]; q=Image.fromarray(q.astype('uint8'),'RGBA')
        A.paste(o,(i%4*S[0],i//4*S[1])); C.paste(q,(i%4*w,i//4*h))
        if i==0: z=q.resize(S,Image.BICUBIC); z.alpha_composite(o); z.save(f'{O}cabinet-big-still-{t}.webp',quality=84,method=6)
    A.save(f'{O}cabinet-big-{t}.webp',quality=78,alpha_quality=95,method=4); C.save(f'{O}cabinet-big-shadow-{t}.webp',quality=20,method=6); print(t,[os.path.getsize(f'{O}cabinet-big{x}-{t}.webp')//1024 for x in ('','-shadow','-still')],'KB')
