import sys, numpy as np; from PIL import Image, ImageFilter
def fin(p,dark,k=None):
    f=np.asarray(Image.open(p).convert('RGBA')).astype(float)/255; m=np.asarray(Image.open(p[:-4]+'.mask.png').convert('RGBA')).astype(float)[...,3:]/255; m=np.clip((m-.08)/.9,0,1)   # drop the faint haze round the mask
    c,a=f[...,:3],f[...,3:]; s=np.clip((a-m)/np.maximum(1-m,1e-3),0,1)
    B=lambda q:np.asarray(Image.fromarray((q*255).astype('uint8')).filter(ImageFilter.GaussianBlur(5))).astype(float)/255; k=(1-m)[...,0]; s=(B(s[...,0]*k)/np.maximum(B(k),.02)).clip(0,1)[...,None]   # smooth the render's grain out of the shadow (it is what made the files heavy)
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; e=np.minimum.reduce([x,y,w-1-x,h-1-y])/(.12*min(w,h)); e=np.clip(e,0,1); e=(e*e*(3-2*e))[...,None]
    s=s*e*(.8 if dark else .5); t=np.array([4,8,28] if dark else [58,38,14])/255; A=m+(1-m)*s; P=c*a*np.clip(m*1.0+0,0,1)+t*(1-m)*s; o=np.concatenate([np.clip(P/np.maximum(A,1e-4),0,1),A],-1); return Image.fromarray((o*255).round().astype('uint8'),'RGBA')
