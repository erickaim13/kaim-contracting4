import json,math,os,html
from house import svg,PIN
import os;HERE=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(HERE,'..','concepts','')
LG=json.load(open(os.path.join(HERE,'logo.json')))
def mark(c=''): d,w,h=LG['mark'];return f'<svg class="mark {c}" viewBox="0 0 {w} {h}" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
def word(c=''): d,w,h=LG['word'];return f'<svg class="word {c}" viewBox="0 0 {w} {h}" role="img" aria-label="Kaim Contracting LLC"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
def kaim(c=''): d,w,h=LG['kaim'];return f'<svg class="word {c}" viewBox="0 0 {w} {h}" role="img" aria-label="Kaim Contracting LLC"><path fill="currentColor" fill-rule="evenodd" d="{d}"/></svg>'
TEL='978-351-2195';TELH='tel:+19783512195';MAIL='info@kaimcontracting.com'
def img(n,alt,c='',eager=False,w=900,h=900):
  from PIL import Image
  w,h=Image.open(OUT+'img/'+n+'.webp').size
  return f'<img src="../img/{n}.webp" alt="{alt}" width="{w}" height="{h}" class="{c}" loading="{"eager" if eager else "lazy"}"/>'
ALT=dict(patio=('Paver patio covered in moss and gray film before cleaning','The same paver patio clean, sanded and sealed'),siding=('Vinyl siding with green and gray algae','The same siding clean after a soft wash'),deck=('Back stairs covered in lichen','The same stairs clean after a deck wash'),pool=('Concrete pool deck darkened with algae','The same pool deck bright after cleaning'),front=('Front patio with moss in every joint','A front patio at the same home, clean with fresh joint sand'))
def cmp(k,p=50,c='',label=None):
  b,a=ALT[k]
  return f'''<div class="cmp {c}" style="--p: {p}%">{img(k+"-before",b)}{img(k+"-after",a,"aft")}<span class="tag tb">Before</span><span class="tag ta">After</span><span class="bar" aria-hidden="true"><i></i></span><input type="range" min="0" max="100" value="{p}" aria-label="{label or "Drag to compare before and after"}"/></div>'''
def pair(k,c=''): return f'<div class="pair {c}"><figure>{img(k+"-before",ALT[k][0])}<figcaption>Before</figcaption></figure><figure>{img(k+"-after",ALT[k][1])}<figcaption>After</figcaption></figure></div>'
# name, slug, short, price, image, one line
SV=[('House Washing','service','Soft wash siding','From $450','siding-after','Low pressure soft wash that kills mold and algae at the root. Vinyl, cedar, clapboard, fiber cement, aluminum and brick. Front walkway included.'),
('Roof Cleaning','service','Black streaks and moss','From $450','roof-moss','The streaks are living algae. We soft wash them off at near zero pressure so the shingles are left alone.'),
('Driveway &amp; Walkway','service','Even clean, no stripes','$200 to $550','front-after','Surface cleaned evenly from the street to the door, with oil, rust and leaf stains treated on their own.'),
('Patio &amp; Pool Deck','service','Algae gone, color back','$200 to $550','pool-after','Slick green film lifted off pavers and concrete without blasting the sand out of the joints.'),
('Deck &amp; Fence','service','Wood safe wash','$250 to $700','deck-after','Washed at a pressure the boards can take, then brightened so the wood is ready for stain.'),
('Paver Sealing','service','Clean, sand and seal','$1,200 to $3,500','patio-tall','Deep clean, fresh polymeric joint sand and a sealer in a natural or wet look. Done over several days so it lasts.'),
('Gutter Cleaning','service','Leaves out, water moving','Instant price','roof-lichen','Leaves and debris cleared, every downspout cleared and checked. Enter your address and see the price.'),
('Gutter Brightening','service','Tiger stripes gone','Free estimate','siding-before','The black stripes on gutter faces are years of shingle runoff. A house wash alone will not move them. This will.'),
('Oxidation Removal','service','Chalky siding restored','Free estimate','siding-after','If your hand comes away white, that is oxidation. We lift the dead layer and bring the color back.')]
JOBS=[('siding','House wash','Vinyl siding, shaded side','One visit. Low pressure, algae killed at the root, rinsed clean.','House Washing'),
('patio','Paver patio','Rear patio with circle inlay','Deep cleaned, fresh polymeric sand in every joint, then sealed.','Paver Sealing'),
('front','Front patio','Clean and re sand, no sealer','Moss pulled out of every joint and new sand swept in. Ready for sealer whenever the owner wants it.','Paver Sealing'),
('deck','Back stairs','Composite treads and rails','Lichen and algae removed at a pressure the boards can take.','Deck &amp; Fence'),
('pool','Pool deck','Broom finish concrete','Slick green film gone, bright concrete back, pool water untouched.','Patio &amp; Pool Deck')]
FAQ=[('Do you charge for estimates?','No. Estimates are free and there is no obligation. We come out, walk the property with you and give you a clear written price before any work begins.'),
('Is soft washing safe for siding, plants and pets?','Yes. We use low pressure and biodegradable detergents, soak your garden beds before we start and rinse them again when we finish. Pets and kids just need to stay inside while we work.'),
('How much does a house wash cost?','House washing starts at $450. Size, height and how much growth there is move the number. You get it in writing before we start.'),
('Are you licensed and insured?','Yes. Kaim Contracting LLC is licensed and insured for work in Massachusetts and New Hampshire. Proof of insurance is available on request.'),
('How soon can you start?','Most jobs are scheduled within 2 to 4 weeks of approval. Spring fills first, so book early to lock in a date.'),
('Do I need to be home?','Not for most washing. We need an outside water spigot turned on and the windows closed. We text you when we are on the way.')]
FQ=FAQ[:4]+[FAQ[5]]
def faq(l=FAQ,op=0): return '<div class="faq">'+''.join(f'<details{" open=\"open\"" if i==op else ""}><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for i,(q,a) in enumerate(l))+'</div>'
STEPS=[('Tell us what you see','Send the form or call. If it needs a look, pick a time that suits you and we come to the house.'),('Get one written price','We walk the property together. You have the price in writing before we leave, and it is the price on the invoice.'),('Pick your day','Approve it from your phone. You get a confirmation text, a reminder the day before and a text when we are on the way.'),('Walk it with us','Plants soaked and protected, work checked before we pack up. If something is not right, tell us and we make it right.')]
T=dict(l.split('|') for l in '''Methuen|42.7262,-71.1909,MA
Andover|42.6583,-71.1368,MA
North Andover|42.6987,-71.1350,MA
Lawrence|42.7070,-71.1631,MA
Haverhill|42.7762,-71.0773,MA
Dracut|42.6704,-71.3020,MA
Lowell|42.6334,-71.3162,MA
Tewksbury|42.6106,-71.2342,MA
Chelmsford|42.5998,-71.3673,MA
Groveland|42.7604,-71.0314,MA
Georgetown|42.7251,-70.9912,MA
Merrimac|42.8306,-71.0023,MA
Amesbury|42.8584,-70.9300,MA
West Newbury|42.8015,-70.9898,MA
Newbury|42.7770,-70.8770,MA
Newburyport|42.8126,-70.8773,MA
Salisbury|42.8418,-70.8606,MA
Salem|42.7885,-71.2009,NH
Windham|42.8006,-71.3042,NH
Pelham|42.7345,-71.3245,NH
Atkinson|42.8384,-71.1470,NH
Hampstead|42.8745,-71.1812,NH
Plaistow|42.8365,-71.0948,NH
Derry|42.8806,-71.3273,NH
Londonderry|42.8651,-71.3739,NH
Manchester|42.9956,-71.4548,NH'''.split('\n'))
TW=[(n,float(v.split(',')[0]),float(v.split(',')[1]),v.split(',')[2]) for n,v in T.items()]
def miles(a,b):
  la,lo=a[1]-b[1],a[2]-b[2];return math.hypot(la*69.05,lo*69.17*math.cos(math.radians(42.75)))
AND=TW[1]
NEAR=sorted([t for t in TW if t[0]!='Andover'],key=lambda t:miles(t,AND))[:6]
def chart(cls='chart',hl='Methuen',fs=15):
  X=lambda lo:60+(lo+71.4548)*.734*2060*.86;Y=lambda la:40+(42.9956-la)*2060*.86
  left={'Atkinson','Londonderry','Lawrence','Methuen','Chelmsford','Newbury','Newburyport','Salisbury','Amesbury','Dracut'} 
  hx,hy=X(-71.1909),Y(42.7262);s=''
  for r in (5,10,15): 
    R=r/69.05*2060*.86;s+=f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{R:.0f}" class="rg"/><text x="{hx+R*.7071+4:.0f}" y="{hy+R*.7071+14:.0f}" class="rl">{r} mi</text>'
  for n,la,lo,st in TW:
    x,y=X(lo),Y(la);l=n in left;dy={'Newburyport':-6,'West Newbury':16,'Plaistow':15,'North Andover':8}.get(n,5)
    s+=f'<g class="tn{" hl" if n==hl else ""}{"" if n in ("Methuen","Manchester","Derry","Haverhill","Lowell","Andover","Newburyport","Windham","Amesbury",hl) else " mi"}" data-town="{n}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{7 if n==hl else 4}"/><text x="{x+(-11 if l else 11):.0f}" y="{y+dy:.0f}" text-anchor="{"end" if l else "start"}">{n}</text></g>'
  return f'<svg class="{cls}" viewBox="-20 10 960 800" role="img" aria-label="Chart of the 26 towns served, plotted by distance from Methuen" style="font-size:{fs}px">{s}</svg>'
POSTS=[('Why I Always Clean a Pool Deck Before You Close the Pool for Winter','Closing the pool is the easy part. The deck around it is what traps algae and grime all winter if you leave it dirty.','Seasonal','Nov 8, 2026','pool-after',5),
('Getting Your Driveway Ready Before the Salt Trucks Start Running','Fall is a good time to clean a driveway before the plows and salt show up. What I would do and what I would leave alone.','Seasonal','Nov 6, 2026','front-after',5),
('Washing the North Side of Your House Before Winter Sets In','The shady north side of a house holds moisture all fall and feeds green algae. Why we soft wash before winter, and why pressure does not belong on vinyl.','House Washing','Nov 4, 2026','siding-before',4),
('Why Leaves Sitting on Your Deck All Fall Leave Stains Behind','Those brown blotches under where leaves piled up are tannin stains. Why they happen and what removes them.','Seasonal','Oct 31, 2026','deck-before',5),
('The Last Dry Window for Paver Sealing Before Winter Hits','Paver sealing has a hard weather window. Why timing matters more than most folks think.','Paver Sealing','Oct 27, 2026','sanding',4),
('Those Black Streaks on Your Roof Are Alive and Scrubbing Spreads Them','The black streaks on your roof are not dirt or soot. They are a living algae, and the way most people try to clean them does more harm than good.','Roof Cleaning','Oct 19, 2026','roof-moss',5),
('Benefits of Sealing a Paver Patio in Massachusetts','Why sealing matters in New England, when to do it, and how to know your patio is ready.','Paver Sealing','May 26, 2026','patio-tall',6)]
ART=[('It locks down the joint sand','The polymeric sand between your pavers is what keeps everything in place. Without sealer, that sand slowly washes out from rain, runoff and snowmelt. As soon as the joints loosen, weeds find a foothold and pavers start to shift. A good sealer binds the top of the joint so it resists erosion, ants, weeds and water.'),
('It protects against salt and freeze thaw','Water seeps into the small pores of unsealed pavers, freezes overnight and expands. Repeat that all winter and after a few years the surface starts to pit and crumble. Add road salt and you have a recipe for early wear. A sealer slows both down.'),
('It brings the color back','Sun slowly bleaches the color out of even good pavers. You can choose a natural look that keeps the original finish, or a wet look that deepens the color. Either way it looks close to the day it was installed.'),
('When to seal','Late spring and early fall are best, when temperatures hold between 50 and 80 degrees, no rain is due for 24 hours and the surface is fully dry. For a new patio, wait 30 to 90 days before the first coat.')]
ARTI='If you have put serious money into a paver patio, walkway or driveway, sealing it is one of the simplest ways to protect it. Long salty winters, freeze and thaw, leaves, mold and pollen all want to settle into your joint sand. Here is what sealing does, and how to know when it is time.'
SID=[('Vinyl','The most common siding we wash. Cleaned at low pressure so panels never flex, crack or take on water.'),('Cedar shingle','Very common here. Soft washed so the shakes stay tight and the wood is not damaged.'),('Wood clapboard','The detergent does the work, never the wand, so the paint stays put.'),('Fiber cement','Washed gently with the right solution so the factory finish stays as it left the factory.'),('Aluminum','Cleaned without streaking or dulling the finish.'),('Brick','Washed low and slow so older mortar stays where it belongs.')]
NAV=[('services','Services'),('projects','Projects'),('areas','Service areas'),('about','About'),('blog','Blog'),('contact','Contact')]
OPTS=['House Washing','Roof Cleaning','Driveway or Walkway','Patio or Pool Deck','Deck or Fence','Paver Sealing','Oxidation Removal','Gutter Cleaning','Gutter Brightening','Something Else']
def fld(i,l,t='text',ac='',opt=False,cls=''):
  return f'<div class="fld {cls}"><label for="{i}">{l}{" <em>Optional</em>" if opt else ""}</label><input id="{i}" name="{i}" type="{t}" autocomplete="{ac or "off"}"{"" if opt else " required=\"required\""}/><p class="err" aria-live="polite"></p></div>'
def form(btn='Get my free estimate',select=True,pre='',ph=True):
  sel='<div class="fld wide"><label for="f-svc">What needs doing?</label><select id="f-svc" name="f-svc" required="required"><option value="">Choose a service</option>'+''.join(f'<option{" selected=\"selected\"" if o==pre else ""}>{o}</option>' for o in OPTS)+'</select><p class="err" aria-live="polite"></p></div>' if select else ''
  return f'''<form class="est" novalidate="novalidate"><div class="ff">{sel}{fld("f-first","First name",ac="given-name")}{fld("f-last","Last name",ac="family-name")}{fld("f-phone","Mobile number","tel","tel")}{fld("f-email","Email","email","email",True)}{fld("f-street","Street address",ac="address-line1")}{fld("f-town","Town",ac="address-level2")}<div class="fld wide"><label for="f-note">Anything we should know? <em>Optional</em></label><textarea id="f-note" name="f-note" rows="3"></textarea></div>{'<div class="fld wide"><label class="ph" for="f-ph">Add photos of the job <em>Optional</em></label><input id="f-ph" name="f-ph" type="file" accept="image/*" multiple="multiple"/></div>' if ph else ''}</div><button class="btn go" type="submit">{btn}</button><p class="fine">We usually reply within the hour during business hours. Your number is only used for this estimate.</p></form>
<div class="sent" tabindex="-1"><h2>Got it. Now pick a time.</h2><p>We come to the house, walk it with you and leave you with a written price.</p><div class="slots"><button type="button" class="slot"><b>Saturday</b><span>12:30 PM</span></button><button type="button" class="slot"><b>Saturday</b><span>1:30 PM</span></button><button type="button" class="slot"><b>Next Saturday</b><span>12:30 PM</span></button></div><p class="pick" aria-live="polite">Prefer we text you instead? No problem, just close this page.</p><p class="fine">Prototype: nothing was sent. On the live site this step reads your real open times.</p></div>'''
SOC='<a href="https://instagram.com/kaimcontracting" rel="noopener">Instagram</a><a href="https://facebook.com/kaimcontracting" rel="noopener">Facebook</a>'
def write(c,slug,title,body,fonts,cls=''):
  os.makedirs(OUT+c,exist_ok=True)
  open(OUT+f'{c}/{slug}.html','w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<meta name="robots" content="noindex,nofollow"/>
<title>{title} | Kaim Contracting</title>
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous"/>
<link rel="stylesheet" href="{fonts}"/>
<link rel="stylesheet" href="style.css"/>
<script src="../app.js" defer="defer"></script>
</head>
<body>
<div class="site p-{slug} {cls}">
{body}
</div>
</body>
</html>
''')
BASE='''.pair{display:grid;grid-template-columns:1fr 1fr;gap:4px}.pair img{width:100%;aspect-ratio:4/5;object-fit:cover}*{box-sizing:border-box;min-width:0}html{-webkit-text-size-adjust:100%;scroll-padding-top:90px}body{margin:0}img{display:block;max-width:100%;height:auto}a{color:inherit}button,input,select,textarea{font:inherit;color:inherit}h1,h2,h3,p,ul,ol,figure,dl,dd,blockquote{margin:0;padding:0}ul,ol{list-style:none}summary{cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
.skip{position:absolute;left:-999px}.skip:focus{left:12px;top:12px;z-index:99;background:#fff;color:#000;padding:12px}
.site{overflow-x:clip}
.cmp{position:relative;overflow:hidden;touch-action:pan-y;isolation:isolate}.cmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;max-width:none}.cmp .aft{clip-path:inset(0 0 0 var(--p))}.cmp input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0;touch-action:pan-y;z-index:3}
.cmp .bar{position:absolute;top:0;bottom:0;left:var(--p);width:2px;margin-left:-1px;background:#fff;z-index:2}.cmp .bar i{position:absolute;top:50%;left:50%;width:46px;height:46px;margin:-23px;border-radius:50%;background:#fff;display:block;box-shadow:0 2px 10px rgba(8,19,33,.28)}.cmp .bar i::before,.cmp .bar i::after{content:"";position:absolute;top:18px;width:9px;height:9px;border:solid #0d1e35;border-width:0 0 2px 2px;transform:rotate(45deg);left:11px}.cmp .bar i::after{transform:rotate(225deg);left:auto;right:11px}
.cmp input:focus-visible~i,.cmp:focus-within .bar i{outline:3px solid #c9a84c;outline-offset:3px}
.tag{position:absolute;z-index:2;font-size:14px;font-weight:600;line-height:1;padding:8px 11px;background:rgba(8,19,33,.78);color:#fff;bottom:14px;pointer-events:none}.tb{left:14px}.ta{right:14px}
.est .err{color:var(--bad,#b3261e);font-size:14px;margin-top:6px}.est .err:empty{display:none}.fld label{display:block;font-weight:600;font-size:15px;margin-bottom:7px}.fld em{font-style:normal;font-weight:400;opacity:.72;margin-left:4px}.fld input,.fld select,.fld textarea{width:100%;min-height:52px;padding:13px 14px;font-size:17px;border-radius:0;appearance:none;-webkit-appearance:none}.fld select{background-image:linear-gradient(45deg,transparent 50%,currentColor 50%),linear-gradient(135deg,currentColor 50%,transparent 50%);background-size:6px 6px;background-position:calc(100% - 20px) 50%,calc(100% - 14px) 50%;background-repeat:no-repeat;padding-right:40px}.fld input[type=file]{padding:12px 14px;font-size:15px}.ff{display:grid;grid-template-columns:1fr 1fr;gap:20px 18px}.wide{grid-column:1/-1}
.sent{display:none}.did .est{display:none}.did .sent{display:block}.slots{display:grid;gap:10px;margin:24px 0}.slot{display:flex;justify-content:space-between;align-items:center;min-height:58px;padding:0 20px;cursor:pointer;background:none;text-align:left}
:focus-visible{outline:3px solid #c9a84c;outline-offset:3px}
@media(max-width:560px){.ff{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''
