"""Draws the service pictures (images/k/draw-*.webp) from the house drawing, for services with no job photo.
Run: python3 draw.py  (needs Playwright's Chromium). Each picture is a crop of the same house, one surface clean."""
import os,re,subprocess,json,random
from house import svg,x0,y0
from PIL import Image
HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'../../../images/k/');TMP=os.environ.get('DRAW_TMP','/tmp/draw');os.makedirs(TMP,exist_ok=True)
S=svg('h')
def leaves():
  from house import P,DP,O,ez,W
  random.seed(3);s='<g>'
  for k in range(74):
    a=random.uniform(-.4,W+.3);x,y=P(a,DP+O+.1,ez+.12+random.uniform(0,.3));c=random.choice(['#a5682a','#c08a35','#7b4d22','#8d7a35','#b5552b'])
    s+=f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{random.uniform(3.2,6):.1f}" ry="{random.uniform(1.6,2.8):.1f}" fill="{c}" transform="rotate({random.randint(-60,60)} {x:.1f} {y:.1f})"/>'
  return s+'</g>'
def view(box,clean=(),sealed=False,extra='',sub=None):
  s=re.sub(r'viewBox="[^"]*"','viewBox="%d %d %d %d"'%box,S,1)
  if sub:
    for a,b in sub: s=s.replace(a,b)
  s=s.replace('</svg>',extra+'</svg>')
  css=''.join(f'.surf[data-s={c}] .dirt{{opacity:0}}' for c in clean)+('.pv{filter:saturate(1.6) brightness(.88)}' if sealed else '')
  return css,s
ALL=['roof','siding','gutter','drive','deck','patio']
BLUE=[('#f3f4f2','#6d8ca6'),('#d6dad9','#5b7a94'),('#dfe3e4','#5d7b95'),('#c1c8cb','#4d6a83')]
CHALK=[('#f3f4f2','#b9c5ce'),('#d6dad9','#a9b6c0'),('#dfe3e4','#aebbc5'),('#c1c8cb','#9dabb6')]
# box = x,y,w,h in drawing units, 3:2
J={
 'house':((-150,-60,330,220),['siding'],0,'',None),
 'roof':((-200,-150,330,220),['roof'],0,'',None),
 'drive':((-160,130,300,200),['drive'],0,'',None),
 'patio':((165,120,270,180),['patio'],0,'',None),
 'deck':((60,70,240,160),['deck'],0,'',None),
 'seal':((165,120,270,180),ALL,1,'',None),
 'gutter-before':((-170,-60,210,140),['siding','roof'],0,'',None),
 'gutter-after':((-170,-60,210,140),['siding','roof','gutter'],0,'',None),
 'gclean-before':((-170,-60,210,140),['siding','roof','gutter'],0,leaves(),None),
 'gclean-after':((-170,-60,210,140),['siding','roof','gutter'],0,'',None),
 'oxide-before':((-30,-120,330,220),ALL,0,'',CHALK),
 'oxide-after':((-30,-120,330,220),ALL,0,'',BLUE),
}
if __name__=='__main__':
  js=[]
  for k,(b,c,se,ex,sub) in J.items():
    css,s=view(b,c,se,ex,sub);p=f'{TMP}/{k}.html'
    open(p,'w').write(f'<!doctype html><meta charset=utf-8><style>body{{margin:0;background:#e3e9ee}}svg{{display:block;width:1200px;height:800px;overflow:hidden}}{css}</style>{s}');js.append(k)
  open(TMP+'/r.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:800}});for(const k of "+json.dumps(js)+"){await p.goto('file://"+TMP+"/'+k+'.html');await p.screenshot({path:'"+TMP+"/'+k+'.png'})}await b.close()})()")
  subprocess.run(['node',TMP+'/r.js'],check=True)
  for k in js:
    im=Image.open(f'{TMP}/{k}.png').convert('RGB')
    for w in (560,1200): im.resize((w,w*2//3),Image.LANCZOS).save(f'{OUT}draw-{k}-{w}.webp',quality=80,method=6)
  sh=Image.new('RGB',(4*400,3*270),'white')
  for i,k in enumerate(js): sh.paste(Image.open(f'{TMP}/{k}.png').convert('RGB').resize((396,264)),(i%4*400,i//4*270))
  sh.save(TMP+'/sheet.png')
