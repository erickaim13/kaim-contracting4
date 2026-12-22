import random
U=20
def P(x,y,z=0): return ((x-y)*.866*U,(x+y)*.5*U-z*U)
def pts(l): return ' '.join('%.1f,%.1f'%P(*p) for p in l)
def poly(l,f,ex=''): return f'<polygon points="{pts(l)}" fill="{f}" {ex}/>'
def line(a,b,s,w=1,ex=''):
  (x1,y1),(x2,y2)=P(*a),P(*b); return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{s}" stroke-width="{w}" fill="none" {ex}/>'
def lines(ls,s,w=1,ex=''):
  d=''.join('M%.1f %.1fL%.1f %.1f'%(*P(*a),*P(*b)) for a,b in ls); return f'<path d="{d}" stroke="{s}" stroke-width="{w}" fill="none" {ex}/>'
def front(x0,x1,z0,z1,y): return [(x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1)]
def side(y0,y1,z0,z1,x): return [(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)]
def flat(x0,x1,y0,y1,z=0): return [(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]
def clip(i,l): return f'<clipPath id="{i}"><polygon points="{pts(l)}"/></clipPath>'
random.seed(7)
W,DP,H=11,7,6.6; RZ=H+DP/2; O=.45
o=[];defs=['<filter id="cblur"><feGaussianBlur stdDeviation="3.5"/></filter><filter id="cb2"><feGaussianBlur stdDeviation="1.3"/></filter>']
# lawn slab
L=(-2.2,21.6,-2.2,15.4)
o.append(poly([(L[0],L[3],0),(L[1],L[3],0),(L[1],L[3],-.7),(L[0],L[3],-.7)],'#7d8f78'))
o.append(poly([(L[1],L[2],0),(L[1],L[3],0),(L[1],L[3],-.7),(L[1],L[2],-.7)],'#697c66'))
o.append(poly(flat(*L),'#a9baa0'))
o.append(poly(flat(L[0],L[1],11.2,13.0),'#b3c3aa'));o.append(poly(flat(L[0],L[1],-2.2,-.4),'#b3c3aa'))
def tree(x,y,s=1,c=('#5f7a5e','#4c664d')):
  cx,cy=P(x,y);h=3.4*U*s;r=1.25*U*s
  return (f'<ellipse cx="{cx+8*s:.0f}" cy="{cy+3:.0f}" rx="{r:.0f}" ry="{r*.42:.0f}" fill="#0d1e35" opacity=".13"/><path d="M{cx:.0f} {cy:.0f}V{cy-h*.45:.0f}" stroke="#6b5a45" stroke-width="{4*s:.0f}"/>'
   f'<path d="M{cx-r:.0f} {cy-h*.35:.0f}Q{cx-r*1.05:.0f} {cy-h*1.1:.0f} {cx:.0f} {cy-h*1.35:.0f}Q{cx+r*1.05:.0f} {cy-h*1.1:.0f} {cx+r:.0f} {cy-h*.35:.0f}Q{cx:.0f} {cy-h*.12:.0f} {cx-r:.0f} {cy-h*.35:.0f}Z" fill="{c[0]}"/>'
   f'<path d="M{cx+r*.1:.0f} {cy-h*1.32:.0f}Q{cx+r*1.05:.0f} {cy-h*1.08:.0f} {cx+r:.0f} {cy-h*.35:.0f}Q{cx+r*.5:.0f} {cy-h*.2:.0f} {cx+r*.05:.0f} {cy-h*.235:.0f}Q{cx+r*.55:.0f} {cy-h*.75:.0f} {cx+r*.1:.0f} {cy-h*1.32:.0f}Z" fill="{c[1]}"/>')
def shrub(x,y,s=.6):
  cx,cy=P(x,y);r=U*s
  return f'<ellipse cx="{cx+3:.1f}" cy="{cy+2:.1f}" rx="{r:.1f}" ry="{r*.45:.1f}" fill="#0d1e35" opacity=".14"/><path d="M{cx-r:.1f} {cy:.1f}Q{cx-r:.1f} {cy-r*1.5:.1f} {cx:.1f} {cy-r*1.5:.1f}Q{cx+r:.1f} {cy-r*1.5:.1f} {cx+r:.1f} {cy:.1f}Q{cx:.1f} {cy+r*.5:.1f} {cx-r:.1f} {cy:.1f}Z" fill="#587357"/><path d="M{cx+r*.15:.1f} {cy-r*1.48:.1f}Q{cx+r:.1f} {cy-r*1.45:.1f} {cx+r:.1f} {cy:.1f}Q{cx+r*.5:.1f} {cy+r*.26:.1f} {cx+r*.2:.1f} {cy+r*.24:.1f}Z" fill="#4a6349"/>'
o+= [tree(14.5,-1.3,1.05),tree(18.6,-1.2,.85),tree(20.6,1.2,.7)]
def surf(key,body,dirt,cl):
  i='c'+str(len(defs));defs.append(clip(i,cl))
  return f'<g class="surf" data-s="{key}">{body}<g class="dirt" clip-path="url(#{i})">{dirt}</g><polygon class="ring" points="{pts(cl)}" fill="none"/></g>'
def blot(n,f,x,y,rx,ry,op):  # random blotches in screen space inside bbox (x0,x1),(y0,y1)
  s='<g filter="url(#cblur)">'
  for _ in range(n):
    s+=f'<ellipse cx="{random.uniform(*x):.0f}" cy="{random.uniform(*y):.0f}" rx="{random.uniform(*rx):.0f}" ry="{random.uniform(*ry):.0f}" fill="{f}" opacity="{random.uniform(*op)*1.25:.2f}"/>'
  return s+'</g>'
def bb(l):
  q=[P(*p) for p in l];return (min(a for a,_ in q),max(a for a,_ in q)),(min(b for _,b in q),max(b for _,b in q))
# driveway + front walk
dr=flat(6.7,10.4,7,15.4);x,y=bb(dr)
body=poly(dr,'#d5d6d4')+lines([((6.7,t,0),(10.4,t,0)) for t in (9.1,11.2,13.3)],'#bcbdbb',1.2)
dirt=poly(dr,'#6d706a','opacity=".55"')+blot(16,'#3e423c',x,y,(8,26),(5,13),(.12,.3))+blot(7,'#5d6b45',x,y,(8,20),(4,9),(.2,.4))
drive=surf('drive',body,dirt,dr)
wk=flat(2.75,4.25,7,15.4);x,y=bb(wk)
j=[((2.75,t/10,0),(4.25,t/10,0)) for t in range(74,154,5)]+[((3.5 if k%2 else (3.12),7+k*.5,0),(3.5 if k%2 else (3.12),7.5+k*.5,0)) for k in range(17)]+[((3.88,7+k*.5,0),(3.88,7.5+k*.5,0)) for k in range(0,17,2)]
body=poly(wk,'#cdb9a4')+lines(j,'#a8927c',.8)
dirt=poly(wk,'#626a55','opacity=".6"')+lines(j,'#4f6b33',1.7,'opacity=".9"')
walk=surf('drive',body,dirt,wk)
o+=[drive,walk]
# patio w/ circle
pt=flat(14.9,21,-.6,6.6);x,y=bb(pt)
j=[]
n=0
yy=-.6
while yy<6.6:
  j.append(((14.9,yy,0),(21,yy,0)));k=14.9+(.45 if n%2 else 0)
  while k<21: 
    if k>14.9:j.append(((k,yy,0),(k,min(yy+.45,6.6),0)))
    k+=.9
  yy+=.45;n+=1
cx,cy=P(18,3.2)
circ=lambda c,s,w,ex='':''.join(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r*U*1.2247:.1f}" ry="{r*U*.7071:.1f}" fill="{c if r==2.1 else "none"}" stroke="{s}" stroke-width="{w}" {ex}/>' for r in (2.1,1.6,1.1,.6))
import math
rad=lambda s,w:'<path d="'+''.join('M%.1f %.1fL%.1f %.1f'%(cx+.6*U*1.2247*math.cos(a),cy+.6*U*.7071*math.sin(a),cx+2.1*U*1.2247*math.cos(a),cy+2.1*U*.7071*math.sin(a)) for a in [k*math.pi/9 for k in range(18)])+f'" stroke="{s}" stroke-width="{w}"/>'
body=poly(pt,'#d3b69d','class="pv"')+lines(j,'#ab8f78',.8)+circ('#dcc3ac','#ab8f78',.9)+rad('#ab8f78',.8)
dirt=poly(pt,'#5c6350','opacity=".62"')+lines(j,'#4c6a2f',1.6,'opacity=".85"')+circ('none','#4c6a2f',1.7)+blot(12,'#48602f',x,y,(10,26),(5,13),(.18,.4))
o.append(surf('patio',body,dirt,pt))
# house walls
fr=front(0,W,0,H,DP); gb=[(W,0,0),(W,DP,0),(W,DP,H),(W,DP/2,RZ),(W,0,H)]
sl=[((0,DP,z*.33),(W,DP,z*.33)) for z in range(1,20)]
gl=[]
for z in range(1,31):
  h=z*.33
  if h<H: gl.append(((W,0,h),(W,DP,h)))
  elif h<RZ: t=h-H; gl.append(((W,t,h),(W,DP-t,h)))
def win(f,a,b,z0,z1,c,shut=True):
  s=''
  if shut:s+=poly(f(a-.36,a-.06,z0-.05,z1+.05,c),'#16305a')+poly(f(b+.06,b+.36,z0-.05,z1+.05,c),'#16305a')
  s+=poly(f(a-.08,b+.08,z0-.1,z1+.1,c),'#ffffff')+poly(f(a,b,z0,z1,c),'#6f8aa6')+poly(f(a,b,(z0+z1)/2,z1,c),'#8aa3bc')
  m=(a+b)/2; mk=(lambda t,z:(t,c,z)) if f is front else (lambda t,z:(c,t,z))
  return s+lines([(mk(m,z0),mk(m,z1)),(mk(a,(z0+z1)/2),mk(b,(z0+z1)/2))],'#fff',1.3)
def wd(l,fill,op=.42):
  x,y=bb(l);s=poly(l,fill,f'opacity="{op}"')
  return s+blot(20,'#4f6a38',x,(y[0]+(y[1]-y[0])*.35,y[1]),(10,32),(8,24),(.14,.34))+blot(10,'#30363a',x,y,(6,20),(10,26),(.08,.18))
wall1=surf('siding',poly(fr,'#f3f4f2')+lines(sl,'#d6dad9',.9),wd(fr,'#77836a'),fr)
wall2=surf('siding',poly(gb,'#dfe3e4')+lines(gl,'#c1c8cb',.9),wd(gb,'#5f6d57',.45),gb)
o+=[wall1,wall2]
o.append(poly(front(0,W,0,.35,DP),'#9aa0a3')+poly(side(0,DP,0,.35,W),'#83898d'))
o.append(poly([(0,DP,0),(.22,DP,0),(.22,DP,H),(0,DP,H)],'#fff')+poly([(W-.22,DP,0),(W,DP,0),(W,DP,H),(W-.22,DP,H)],'#fff')+poly(side(DP-.22,DP,0,H,W),'#eef0f0'))
for a in (.95,4.9): o.append(win(front,a,a+1.15,1.25,2.95,DP))
for a in (.95,2.95,4.9,7.9): o.append(win(front,a,a+1.15,3.85,5.2,DP))
# door
o.append(poly(front(2.7,4.3,0,3.15,DP),'#fff')+poly(front(2.95,4.05,.18,2.75,DP),'#c9a84c')+poly(front(3.1,3.9,1.6,2.5,DP),'#dcbf6c')+poly(front(3.1,3.9,.4,1.35,DP),'#b8973d')+poly([(2.6,DP,.18),(4.4,DP,.18),(4.4,DP+.7,.18),(2.6,DP+.7,.18)],'#c9ccca')+poly(front(2.6,4.4,0,.18,DP+.7),'#a7abaa')+poly(side(DP,DP+.7,0,.18,4.4),'#90959a'))
# garage
o.append(poly(front(6.75,10.35,0,2.95,DP),'#fff')+poly(front(6.95,10.15,.02,2.7,DP),'#e8ebec')+lines([((6.95,DP,z),(10.15,DP,z)) for z in (.7,1.37,2.04)],'#c0c7cb',1.1)+''.join(poly(front(7.1+k*.78,7.72+k*.78,2.15,2.55,DP),'#6f8aa6') for k in range(4)))
# gable windows + slider to deck
o.append(win(side,1.0,2.0,4.15,5.75,W)+win(side,5.0,6.0,4.15,5.75,W)+win(side,3.05,3.95,7.1,8.3,W,False))
o.append(poly(side(2.2,4.8,1.2,3.7,W),'#fff')+poly(side(2.35,3.45,1.25,3.55,W),'#6f8aa6')+poly(side(3.55,4.65,1.25,3.55,W),'#829cb6'))
# deck
dz=1.2
dk=flat(W,14.4,.6,6.2,dz)
bl=[((W,t,dz),(14.4,t,dz)) for t in [.6+.35*k for k in range(1,16)]]
db=poly([(W,6.2,0),(14.4,6.2,0),(14.4,6.2,dz),(W,6.2,dz)],'#b99a77')+poly([(14.4,.6,0),(14.4,6.2,0),(14.4,6.2,dz),(14.4,.6,dz)],'#a08360')+poly(dk,'#d2b48f')+lines(bl,'#b39470',.8)
# steps to patio
st=''
for k in range(3):
  zz=dz-(k+1)*.3;xx=14.4+k*.35
  st+=poly(flat(xx,xx+.35,2.2,4.6,zz),'#dcc09c')+poly(side(2.2,4.6,zz-.3,zz,xx+.35),'#a08360')+poly(front(xx,xx+.35,0,zz,4.6),'#b99a77')
sil=[(W,6.2,dz),(W,.6,dz),(14.4,.6,dz),(14.4,2.2,dz),(15.45,2.2,.3),(15.45,4.6,0),(14.4,4.6,0),(14.4,6.2,0),(W,6.2,0)]
x,y=bb(sil)
dd=poly(sil,'#5e6459','opacity=".6"')+blot(14,'#4f6a38',x,y,(6,20),(4,12),(.2,.4))
o.append(surf('deck',db+st,dd,sil))
rail=[]
for t in [.6+.35*k for k in range(17)]:
  if not 2.1<t<4.7: rail.append(((14.35,t,dz),(14.35,t,dz+1)))
for t in [W+.35*k for k in range(10)]: rail.append(((t,6.15,dz),(t,6.15,dz+1)))
o.append(lines(rail,'#fff',1.4)+lines([((14.35,.6,dz+1),(14.35,2.1,dz+1)),((14.35,4.7,dz+1),(14.35,6.15,dz+1)),((W,6.15,dz+1),(14.35,6.15,dz+1))],'#fff',3))
# roof
ez=H-O; rf=[(-O,DP+O,ez),(W+O,DP+O,ez),(W+O,DP/2,RZ),(-O,DP/2,RZ)]
def rp(x,t): # t 0 eave ->1 ridge
  return (x,DP+O-(DP/2+O)*t,ez+(RZ-ez)*t)
rows=14;sh=[(rp(-O,k/rows),rp(W+O,k/rows)) for k in range(1,rows)]
for k in range(rows):
  xx=-O+(.35 if k%2 else .7)
  while xx<W+O: sh.append((rp(xx,k/rows),rp(xx,(k+1)/rows)));xx+=.75
ds=poly(rf,'#1d2126','opacity=".34"')+'<g filter="url(#cb2)">'
for _ in range(26):
  a=random.uniform(-O,W);w=random.uniform(.15,.7);t0=random.uniform(0,.45);t1=random.uniform(.7,1)
  ds+=poly([rp(a,t0),rp(a+w*.7,t0+.03),rp(a+w,t1),rp(a,t1)],'#0c0f12',f'opacity="{random.uniform(.2,.48):.2f}"')
ds+='</g>'
x,y=bb(rf);ds+=blot(9,'#5a7038',x,((y[0]+y[1])/2,y[1]),(12,30),(6,14),(.25,.5))
roof=surf('roof',poly(rf,'#7f8b98')+lines(sh,'#6b7683',.8),ds,rf)
rake=poly([(W+O,DP+O,ez),(W+O,DP/2,RZ),(W+O,DP/2,RZ-.4),(W+O,DP+O,ez-.4)],'#fff')+poly([(W+O,DP/2,RZ),(W+O,-O,ez),(W+O,-O,ez-.4),(W+O,DP/2,RZ-.4)],'#eef0f0')
o+=[rake,roof]
# chimney
def box(x0,x1,y0,y1,z0,z1,a,b,c): return poly(front(x0,x1,z0,z1,y1),a)+poly(side(y0,y1,z0,z1,x1),b)+poly(flat(x0,x1,y0,y1,z1),c)
o.append(box(2.2,3.3,2.7,3.6,RZ-.3,RZ+1.7,'#a86f58','#8d5a46','#c9ccca')+box(2.1,3.4,2.6,3.7,RZ+1.7,RZ+1.95,'#d8dad8','#bfc3c2','#e6e8e6'))
# gutter
g0=ez-.35;gt=front(-O,W+O,g0,ez+.06,DP+O+.16)
x,y=bb(gt)
gd=poly(gt,'#8b8f8a','opacity=".45"')+lines([((a,DP+O+.16,g0),(a,DP+O+.16,g0+random.uniform(.25,.41))) for a in [-O+.17*k for k in range(70)]],'#22272b',1.9,'opacity=".8"')
o.append(surf('gutter',poly(gt,'#fcfdfd')+line((-O,DP+O+.16,ez+.06),(W+O,DP+O+.16,ez+.06),'#c5cccf',1.2)+line((-O,DP+O+.16,g0),(W+O,DP+O+.16,g0),'#b9c1c5',1.2)+poly(side(DP+O,DP+O+.16,g0,ez+.06,W+O),'#d5dadd')+line((W-.12,DP+.06,g0+.1),(W-.12,DP+.06,.3),'#fff',3.4)+line((W-.05,DP+.06,g0+.1),(W-.05,DP+.06,.3),'#cbd2d5',1),gd,gt))
for x,y,s in [(.6,7.8,.55),(1.6,7.9,.62),(5.2,7.9,.58),(6.1,7.8,.5),(11.6,7.1,.55),(12.7,7.2,.5),(13.7,7.2,.55)]: o.append(shrub(x,y,s))
o+=[tree(-.6,12.4,.9),tree(14.6,13.6,.95),tree(18.6,11.4,.75),shrub(20.3,7.6,.6),shrub(19.3,7.7,.5)]
q=[P(L[0],L[3]),P(L[1],L[2]),P(L[1],L[3],-.7),P(3,3,RZ+2.2)]
x0=q[0][0]-6;x1=q[1][0]+6;y0=q[3][1]-6;y1=q[2][1]+6
def svg(prefix='h'):
  s=f'<svg class="house" viewBox="{x0:.0f} {y0:.0f} {x1-x0:.0f} {y1-y0:.0f}" role="img" aria-label="Drawing of a house with a roof, siding, gutters, driveway, front walk, deck and patio. Each surface can be picked."><defs>{"".join(defs)}</defs>{"".join(o)}</svg>'
  return s.replace('id="c','id="'+prefix+'c').replace('url(#c','url(#'+prefix+'c')
PIN={k:((P(*v)[0]-x0)/(x1-x0)*100,(P(*v)[1]-y0)/(y1-y0)*100) for k,v in dict(roof=rp(6.5,.55),siding=(6.35,7,3.5),gutter=(9.6,7.6,6.2),drive=(8.5,12.2,0),deck=(13.2,5,1.2),patio=(18,3.2,0)).items()}
if __name__=='__main__':
  h=svg();print(len(h),PIN)
  open('t.html','w').write('<style>body{margin:0;background:#eef1f4;display:flex}svg{width:700px}.on .dirt{opacity:0}</style>'+h+'<div class=on>'+svg('k')+'</div>')
