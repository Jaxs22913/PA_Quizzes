"""The blind-embossed seal for the first week of a term: the class mark in a ring, pressed into the wall.
Writes immutable/look/v1/seal-<light|dark>.webp: only the lights and shadows of the pressing, so it sits on any wall."""
import math, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
S=2400; C=S/2
def stroke(pts,w):   # same outline as MARK in lib.py: level cuts at the ends, mitred corners
    P=[complex(x-197.5,123.5-y)/100 for x,y in pts]; h=w/200; u=lambda z:z/abs(z); dot=lambda a,b:a.real*b.real+a.imag*b.imag
    def side(s):
        o=[]
        for i,p in enumerate(P):
            a=u(p-P[i-1]) if i else None; b=u(P[i+1]-p) if i<len(P)-1 else None
            if a is None or b is None: d=a or b; o.append(complex(p.real-h*s/d.imag,p.imag)); continue
            n1,n2=a*1j,b*1j; m=u(n1+n2); o.append(p+m*(h*s/max(.42,dot(m,n1))))
        return o
    return side(1)+side(-1)[::-1]
arc=[(213+28*math.cos(math.pi/2-i/40*math.pi),101-29*math.sin(math.pi/2-i/40*math.pi)) for i in range(41)]
MARK=[stroke([(152.8,172),(198,97),(210.6,118)],11.5),stroke([(225.1,142),(243.2,172)],11.5),stroke([(173.4,101),(156,72),*arc,(201,130),(175.7,172)],13)]
m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m)
for o in MARK: d.polygon([(C+(z.real+.02)*880,C-6-z.imag*880) for z in o],fill=255)
def ring(r,w): d.ellipse((C-r,C-r,C+r,C+r),outline=255,width=w)
ring(1130,26); ring(1085,8); ring(800,10)
f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Baskerville.ttc',178,index=1) if True else None
def text(t,r,mid,top):   # letters set around the ring
    ws=[f.getlength(c)+26 for c in t]; a=-sum(ws)/2
    for c,w in zip(t,ws):
        th=(a+w/2)/r; a+=w; g=Image.new('L',(400,400),0); ImageDraw.Draw(g).text((200,200),c,font=f,fill=255,anchor='mm')
        ang=th if top else -th; g=g.rotate(-math.degrees(ang),Image.BICUBIC); x=C+r*math.sin(th); y=C-r*math.cos(th) if top else C+r*math.cos(th); m.paste(255,(int(x-200),int(y-200)),g)
text('PA QUIZZES',940,0,True); text('CLASS OF 2028',945,0,False)
for s in (-1,1): d.ellipse((C+s*942-20,C-20,C+s*942+20,C+20),fill=255)
# height -> light from the upper left
a=np.asarray(m).astype(float)/255; bl=lambda q,r:np.asarray(Image.fromarray((q*255).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
h=bl(a,7)*.7+bl(a,16)*.3; gy,gx=np.gradient(h); l=(-(gx+gy*1.15))*26        # raised: the side facing the light is bright
ao=np.clip(bl(a,22)-a,0,1)*.45
for t in ('light','dark'):
    hi=np.clip(l,0,1)*(.95 if t=='light' else .34); lo=np.clip(-l,0,1)*(.42 if t=='light' else .62)+ao*(.35 if t=='light' else .5); A=np.clip(hi+lo,0,1); W=(hi/np.maximum(hi+lo,1e-4))[...,None]
    c=np.array([255,253,246.] if t=='light' else [150,172,240.])*W+np.array([86,62,26.] if t=='light' else [4,8,26.])*(1-W); im=Image.fromarray(np.concatenate([c,A[...,None]*255],-1).astype('uint8'),'RGBA').resize((720,720),Image.LANCZOS); im.save(f'../../immutable/look/v1/seal-{t}.webp',quality=60,method=6)
o=Image.new('RGB',(1440,720))
for i,(t,b) in enumerate((('light','#efe5d2'),('dark','#20305f'))): x=Image.new('RGBA',(720,720),b); x.alpha_composite(Image.open(f'../../immutable/look/v1/seal-{t}.webp').convert('RGBA')); o.paste(x.convert('RGB'),(i*720,0))
o.save('out/seal-sheet.png')
