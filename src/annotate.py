import json, math, os
from PIL import Image, ImageDraw, ImageFont
U='/mnt/user-data/uploads/reaper-test/shots/'
RED=(230,0,0)
try: FONT=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26)
except: FONT=ImageFont.load_default()
def arrow(d,p0,p1,w=6):
    d.line([p0,p1],fill=RED,width=w)
    a=math.atan2(p1[1]-p0[1],p1[0]-p0[0]); L=26
    for s in (-0.45,0.45):
        d.line([p1,(p1[0]-L*math.cos(a+s),p1[1]-L*math.sin(a+s))],fill=RED,width=w)
    pts=[p1,(p1[0]-L*math.cos(a-0.45),p1[1]-L*math.sin(a-0.45)),(p1[0]-L*math.cos(a+0.45),p1[1]-L*math.sin(a+0.45))]
    d.polygon(pts,fill=RED)
def make(fid, src, crop, boxes, scale=None, minw=1100):
    im=Image.open(U+src+'.png').convert('RGB')
    cx,cy,cw,ch=crop
    im=im.crop((cx,cy,cx+cw,cy+ch))
    if scale is None: scale=max(1.0, min(3.0, minw/cw))
    W,H=int(cw*scale),int(ch*scale)
    im=im.resize((W,H),Image.LANCZOS)
    d=ImageDraw.Draw(im)
    for i,b in enumerate(boxes):
        n=i+1
        x,y,w,h=b[:4]; dr=b[4] if len(b)>4 else 'ul'
        X0=(x-cx)*scale-4; Y0=(y-cy)*scale-4; X1=(x+w-cx)*scale+4; Y1=(y+h-cy)*scale+4
        d.rectangle([X0,Y0,X1,Y1],outline=RED,width=5)
        off=70
        dx,dy={'ul':(-1,-1),'ur':(1,-1),'dl':(-1,1),'dr':(1,1),'l':(-1,0),'r':(1,0),'u':(0,-1),'d':(0,1)}[dr]
        tx=(X0+X1)/2 + dx*((X1-X0)/2+0); ty=(Y0+Y1)/2 + dy*((Y1-Y0)/2+0)
        sx=tx+dx*off*1.4; sy=ty+dy*off
        # clamp start inside image
        sx=min(max(sx,20),W-20); sy=min(max(sy,20),H-20)
        arrow(d,(sx,sy),(tx,ty))
        # number badge at start
        r=18
        d.ellipse([sx-r,sy-r,sx+r,sy+r],fill=RED,outline=(255,255,255),width=3)
        d.text((sx,sy),str(n),fill=(255,255,255),font=FONT,anchor='mm')
    im.save(f'/home/claude/figs/{fid}.jpg',quality=88)
    return f'/home/claude/figs/{fid}.jpg'
