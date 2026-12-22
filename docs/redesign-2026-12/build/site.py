"""Builds the live pages at the repo root (2026-12 redesign, concept 3).

Each page keeps its own <head> (title, description, canonical, structured data, analytics, pixel,
ad click capture) from the pre-redesign commit in BASE, and gets a new body. FAQ questions and
the "services we offer" text are read out of the old page too, so they keep matching the
structured data. Run: python3 site.py [page ...]

After launch the HTML at the repo root is the source of truth: edit that, not this. This stays
as the record of how the pages were made, and is handy for changing the header or footer everywhere."""
import sys,re,json,subprocess,html,os,time
from bs4 import BeautifulSoup
from common import mark,word,TW,chart as _chart
from house import svg,PIN
from content import *
HERE=os.path.dirname(os.path.abspath(__file__));ROOT=os.path.join(HERE,'../../../');BASE='75dc278'
V=dict(css='30',site='30',form='25',gp='10');STAMP=time.strftime('%Y%m%d%H%M%S')
PH=json.load(open(HERE+'/photos.json'))
TEL='978-351-2195';TELH='tel:978-351-2195';MAIL='info@kaimcontracting.com'
def old(p): return subprocess.run(['git','-C',ROOT,'show',f'{BASE}:{p}.html'],capture_output=True,text=True,check=True).stdout
def A(s): return html.escape(s,quote=True)

def chart(): return _chart().replace('viewBox="-20 10 960 800"','viewBox="-20 10 960 905"')
# ---------- pictures ----------
def ph(n,alt,sizes='100vw',eager=False,cls=''):
  if n.startswith('draw-'): w,h,ws=1200,800,[560,1200]
  else: w,h,ws=PH[n]
  # phones: a sharp screen does not need every pixel of a photo, so ask for a smaller file
  if not n.startswith('draw-'): sizes=re.sub(r'\(max-width:(\d+)px\) 100vw',r'(max-width:\1px) and (min-resolution:2.5dppx) 48vw, (max-width:\1px) 80vw',sizes)
  mid=[x for x in ws if x<=800][-1] if ws[0]<=800 else ws[0]
  ss=f' srcset="{", ".join(f"/images/k/{n}-{x}.webp {x}w" for x in ws)}" sizes="{sizes}"' if len(ws)>1 else ''
  return f'<img src="/images/k/{n}-{mid}.webp"{ss} alt="{A(alt)}" width="{w}" height="{h}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" fetchpriority=\"high\"" if eager else " loading=\"lazy\""} decoding="async">'
HALF='(max-width:860px) 100vw, 52vw'
def cmp(k,p=50,cls='',sizes=HALF,eager=False):
  b,a,ab,aa,lab=PAIRS[k]
  return f'<div class="cmp {cls}" style="--p:{p}%">{ph(b,ab,sizes,eager)}{ph(a,aa,sizes,eager,"aft")}<span class="tag tb">Before</span><span class="tag ta">After</span><span class="bar" aria-hidden="true"><i></i></span><input type="range" min="0" max="100" value="{p}" aria-label="{A(lab)}: drag to compare before and after"></div>'

def head_meta(p,pat):
  return re.search(pat,old(p))[1]
QUOTEHEAD=[(head_meta('quote',r'<meta name="description" content="([^"]*)'),'Tap what you want cleaned and send it once. Free written estimate for pressure washing and paver sealing in Methuen, the Merrimack Valley and Southern NH.')]

# ---------- header and footer: identical on every page ----------
KEYS=[s['key'] for s in SV]
BY={s['slug']:s for s in SV};BK={s['key']:s for s in SV}
def logo(): return f'<a class="logo" href="/" aria-label="Kaim Contracting home">{mark()}{word()}</a>'
G=[('Washing',['siding','roof','deck','oxide']),('Stone and concrete',['drive','patio','seal']),('Gutters',['gclean','gutter'])]
def groups():
  o=''
  for t,l in G:
    li=''.join(f'<li><a href="/{BK[k]["slug"]}">{BK[k]["name"]}<span>{BK[k]["price"]}</span></a></li>' for k in l)
    if t=='Gutters': li+='<li><a href="/tools">Price calculators<span>Free</span></a></li>'
    o+=f'<div><h3>{t}</h3><ul>{li}</ul></div>'
  return o
NAV=[('/projects','Projects'),('/service-areas','Service areas'),('/about','About'),('/blog','Blog'),('/contact','Contact')]
ON={'pressure-washing':'/pressure-washing','projects':'/projects','service-areas':'/service-areas','about':'/about','blog-index-template':'/blog','blog-template':'/blog','blog-paver-sealing':'/blog','blog-fall-house-washing':'/blog','contact':'/contact'}
HEADER=f'''<a class="skip" href="#main">Skip to content</a>
<div class="top" role="region" aria-label="Hours and phone"><div class="w"><span>Licensed and insured in Massachusetts and New Hampshire</span><span>Mon to Fri, 8am to 6pm. Sat, 8am to 12pm.</span><a href="{TELH}">Call or text {TEL}</a></div></div>
<header class="nav"><div class="w">{logo()}<nav class="nl" aria-label="Main"><div><a href="/pressure-washing">Services</a><div class="mega"><div class="w">{groups()}<div class="aside"><b>Three or more washing services in one visit takes 10% off.</b><p class="mid">Tick them off and send the list once.</p><a class="ln" href="/pressure-washing#package">Build my list</a></div></div></div></div>{"".join(f'<a href="{u}">{n}</a>' for u,n in NAV)}</nav><a class="btn" href="/quote">Free estimate</a><button class="mb" type="button" data-menu aria-expanded="false" aria-controls="menu"><i aria-hidden="true"></i><span>Menu</span></button></div></header>
<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu"><div class="hd2">{logo()}<button class="mb" type="button" data-menu><i aria-hidden="true"></i><span>Close</span></button></div><ul><li><a href="/pressure-washing">All services and prices</a></li></ul>{groups()}<h3>Company</h3><ul>{"".join(f'<li><a href="{u}">{n}</a></li>' for u,n in NAV)}<li><a href="/faq">Questions</a></li></ul></div>'''
SOC=[('https://instagram.com/kaimcontracting','Instagram'),('https://facebook.com/kaimcontracting','Facebook')]
def socials():
  b=BeautifulSoup(old('about'),'lxml').select_one('.footer-social');return [(a['href'],a['aria-label']) for a in b.select('a')]
SOC=socials()
FOOTER=f'''<footer class="foot"><div class="w"><div class="g"><div>{logo()}<p class="t">Pressure washing and paver sealing across the Merrimack Valley and Southern New Hampshire. Based in Methuen, Massachusetts. Licensed and insured in both states.</p><p class="soc">{"".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for u,n in SOC)}</p></div><div><h3>Services</h3><ul><li><a href="/pressure-washing">Pressure washing</a></li>{"".join(f'<li><a href="/{s["slug"]}">{s["name"]}</a></li>' for s in SV)}</ul></div><div><h3>Company</h3><ul>{"".join(f'<li><a href="{u}">{n}</a></li>' for u,n in NAV)}<li><a href="/faq">Questions</a></li><li><a href="/pressure-washing-calculator">Pressure Wash Calculator</a></li><li><a href="/paver-sealing-calculator">Sand and Seal Calculator</a></li><li><a href="/about#referral">Refer a friend, get $50</a></li></ul></div><div><h3>Reach us</h3><ul><li><a href="{TELH}">{TEL}</a></li><li><a href="mailto:{MAIL}">{MAIL}</a></li><li class="hrs">Mon to Fri, 8am to 6pm<br>Sat, 8am to 12pm</li><li><a href="/quote">Get a free estimate</a></li></ul></div></div><div class="sm"><span>© 2026 Kaim Contracting LLC</span><a href="/privacy" style="padding:0">Privacy</a></div></div></footer>
<div class="mbar" role="region" aria-label="Call or get an estimate"><a href="{TELH}">Call</a><a href="/quote">Free estimate</a></div>'''

def head(p,src=None,**kw):
  s=src or old(p);h=s[:s.index('</head>')]
  h=re.sub(r'<style\b.*?</style>\s*','',h,flags=re.S)
  h=re.sub(r'<link[^>]*rel="preload"[^>]*as="image"[^>]*>\s*','',h)
  h=re.sub(r'<noscript>\s*<link rel="stylesheet"[^>]*>\s*</noscript>\s*','',h)
  h=re.sub(r'<link[^>]*(?:fonts\.g(?:oogleapis|static)\.com|css/site\.css|unpkg|leaflet)[^>]*>\s*','',h)
  h=re.sub(r'<script[^>]*src="/?js/site\.js[^>]*></script>\s*','',h)
  if 'deploy-bust' in h: h=re.sub(r'deploy-bust:\d+',f'deploy-bust:{STAMP}',h)
  else: h=h.replace('<!DOCTYPE html>',f'<!DOCTYPE html>\n<!-- deploy-bust:{STAMP} -->',1)
  h=re.sub(r'images/(?:hero-firepit|faq-hero|ba-patio-after|tile-paver-installation|ba-gutter-after)\.(?:webp|jpg)','images/ps-hero-after.webp',h)  # share pictures: our own job, not stock
  for a,b in kw.get('fix',[]):
    assert a in h,(p,a);h=h.replace(a,b)
  h=h.rstrip()+f'\n<link rel="preload" as="font" type="font/woff2" crossorigin href="/fonts/archivo-latin.woff2">\n<link rel="stylesheet" href="/css/site.css?v={V["css"]}">\n<script src="/js/site.js?v={V["site"]}" defer></script>\n'
  assert 'fonts.googleapis' not in h,p
  return h
def write(p,main,cls='',scripts='',shell=True,**kw):
  main=re.sub(r'\s*Prefer a quick answer\?.*?often in minutes\.','',main)
  h=head(p,**kw);cur=ON.get(p);hd=HEADER
  if p in BY: cur='/pressure-washing'
  if cur: hd=hd.replace(f'<a href="{cur}">{"Services" if cur=="/pressure-washing" else dict(NAV)[cur]}</a>',f'<a href="{cur}" aria-current="page">{"Services" if cur=="/pressure-washing" else dict(NAV)[cur]}</a>',1)
  body=(hd+'\n' if shell else '')+(f'<main id="main">\n{main}\n</main>\n' if shell else main+'\n')+(FOOTER+'\n' if shell else '')+scripts
  open(ROOT+p+'.html','w').write(h+f'</head>\n<body{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>\n{body}</body>\n</html>\n')

# ---------- shared sections ----------
def end(h='Get your price in writing.',href='/quote',btn='Get my free estimate',note='Free, no obligation, and usually a quick reply.',count=True,id='get-estimate'):
  return f'<section class="end" id="{id}"><div class="w"><h2>{h}</h2><div class="act"><a class="btn" href="{href}"{" data-count" if count else ""}>{btn}</a><span class="mid">{note}</span></div></div></section>'
def add(k): return f'<button type="button" class="add" data-pick="{k}" aria-pressed="false" aria-label="{BK[k]["name"]}, on my list"></button>'
def table(ks): return '<ul class="pt">'+''.join(f'<li><b><a href="/{BK[k]["slug"]}">{BK[k]["name"]}</a></b><span class="mid">{BK[k]["line"]}</span><span class="p">{BK[k]["price"]}</span>{add(k)}</li>' for k in ks)+'</ul>'
def picks(extra=False):
  l=[(k,BK[k]['name'],BK[k]['price']) for k in KEYS]+([('other','Something else','')] if extra else [])
  b=''.join(f'<button type="button" data-pick="{k}" aria-pressed="false"{" class=\"full\"" if len(l)%2 and i==len(l)-1 else ""}><i aria-hidden="true"></i><span>{n}</span><em>{p}</em></button>' for i,(k,n,p) in enumerate(l))
  return f'<div class="pk" role="group" aria-label="Services">{b}</div>'+('<p class="pk-err" id="pick-err" aria-live="polite"></p>' if extra else '')+'<div class="bar3"><div data-meter></div><p data-deal aria-live="polite">Pick a surface to start. Three washing services in one visit takes 10% off.</p></div>'
PIN['siding']=(63.5,38);PIN['gutter']=(35.5,33)
PN=dict(roof='Roof',siding='Siding',gutter='Gutters',drive='Driveway',deck='Deck',patio='Patio')
def house(): return '<div class="hw">'+svg('h').replace('role="img"','aria-hidden="true"').replace(' aria-label="Drawing of a house with a roof, siding, gutters, driveway, front walk, deck and patio. Each surface can be picked."','')+''.join(f'<button type="button" class="pin" data-pick="{k}" aria-pressed="false" tabindex="-1" style="left:{PIN[k][0]:.1f}%;top:{PIN[k][1]:.1f}%"><span>{n}</span></button>' for k,n in PN.items())+'</div>'
def faq(items,op=None): return '<div class="faq">'+''.join(f'<details{" open" if i==op else ""}><summary><span>{q}</span><i aria-hidden="true"></i></summary>{a}</details>' for i,(q,a) in enumerate(items))+'</div>'
def finder(h='Do we come to your town?',tag='h2',link=True): return f'<div class="map"><div><{tag}>{h}</{tag}><label for="find">Type your town</label><input class="find" id="find" data-find placeholder="Haverhill" autocomplete="off"><p data-found aria-live="polite">26 towns in Massachusetts and New Hampshire.</p>{"<a class=\"ln\" href=\"/service-areas\">See every town</a>" if link else ""}</div>{chart()}</div>'
OWN=f'<div class="own">{ph("eric","Eric Kaim, owner of Kaim Contracting")}<div><p>I keep it simple. You get a straight price up front, a crew that shows up when we say we will, and work that gets checked before we leave.</p><b>Eric Kaim, owner</b></div></div>'
def ticks(l,no=False): return f'<ul class="ticks{" no" if no else ""}">'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
def inc(h,l,cls=''): return f'<section class="sec {cls}"><div class="w inc"><h2>{h}</h2><ul>{"".join(f"<li{STY if cls==chr(100)+chr(97)+chr(114)+chr(107) else str()}><h3>{a}</h3><p class={chr(34)}mid{chr(34)}>{b}</p></li>" for a,b in l)}</ul></div></section>'
STY=' style="border-color:rgba(255,255,255,.2)"'
def steps(h='How a job goes',l=None): return f'<div><h2>{h}</h2><ol>{"".join(f"<li><div><h3>{a}</h3><p class={chr(34)}mid{chr(34)}>{b}</p></div></li>" for a,b in (l or STEPS))}</ol></div>'
SMS='''<div class="sms"><h3>You always know when we are coming</h3><small>When you book</small><p>Hey Dana, it's Eric with Kaim Contracting. You're all set for your free estimate on Saturday at 12:30 PM. If anything changes just call or text me here. I'll text you when I'm on my way.</p><small>The day of</small><p>Hey Dana, it's Eric. I'm on my way.</p></div>'''

# ---------- text read out of the old pages ----------
CALL=re.compile(r'within the hour(?: during business hours)?')
def inner(el):
  for t in el.select('svg'): t.decompose()
  for a in el.select('a'):
    for k in list(a.attrs):
      if k!='href': del a[k]
  for t in el.select('[style],[class]'):
    for k in ('style','class'): 
      if k in t.attrs: del t[k]
  s=''.join(str(x) for x in el.contents).strip();return re.sub(r'\s+',' ',s)
def accs(p,sel):
  b=BeautifulSoup(old(p),'lxml');o=[]
  for it in b.select(sel+' .acc-item'):
    sp=it.select_one('.acc-head span')
    for x in sp.select('.acc-featured-badge'): x.decompose()
    o.append((html.escape(sp.get_text(' ',strip=True),quote=False),fix(inner(it.select_one('.acc-body')))))
  return o
def fix(s):
  for a,b in TEXTFIX: s=s.replace(a,b)
  return s
def faqs(p): return accs(p,'#faq') 
def offers(p):
  q={a for a,_ in faqs(p)};return [x for x in accs(p,'#good-hands') if x[0] not in q]

# ---------- pages ----------
def do_index():
  jobs=['patio','siding','deck','pool']
  tabs=''.join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" data-show="{k}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" class="{"on" if i==0 else ""}"><b>{JOBS[k][0]}</b><span>{JOBS[k][2]}</span></button>' for i,k in enumerate(jobs))
  panes=''.join(f'<div data-pane="{k}" id="p-{k}" role="tabpanel" aria-labelledby="t-{k}" class="{"on" if i==0 else ""}">{cmp(k,50,"fill","(max-width:860px) 100vw, 60vw")}</div>' for i,k in enumerate(jobs))
  write('index',f'''<section class="hero"><div class="w"><div><h1>Tap what needs cleaning. Watch it come back.</h1><p class="lead">Kaim Contracting washes homes and seals pavers across the Merrimack Valley and Southern New Hampshire. Build your list and get one written price.</p>{picks()}<div class="act"><a class="btn" href="/quote?src=home" data-count>Get my free estimate</a><a class="ln" href="{TELH}">Or call {TEL}</a></div></div>{house()}</div></section>
<section class="facts" id="why"><div class="w"><ul><li><b>Licensed and insured</b><span>Massachusetts and New Hampshire</span></li><li><b>Price in writing</b><span>Before any work starts</span></li><li><b>26 towns</b><span>All around Methuen</span></li><li><b>Quick answers</b><span>Usually a text back in minutes</span></li></ul></div></section>
<section class="sec dark" id="results"><div class="w res" data-swap><div><h2>Real jobs. Drag to compare.</h2><div class="tabs" role="tablist" aria-label="Jobs" aria-orientation="vertical">{tabs}</div><a class="ln" href="/projects" style="margin-top:14px">See all projects</a></div><div class="panes">{panes}</div></div></section>
<section class="sec" id="services"><div class="w"><div class="hd3"><h2>What it usually costs</h2><p class="mid">Most homes land in these ranges. Your exact number depends on size and condition, and you get it in writing.</p></div>{table(KEYS)}</div></section>
<section class="gut" id="gutters"><div class="w"><div><h2>Gutters full? See your price now.</h2><p class="n">Enter your address. We look up the size of your home and show you a real quote you can approve on the spot.</p></div><form data-gutter="home" action="/gutter-price"><div class="fld"><label for="g-addr">Street address</label><input id="g-addr" type="text" autocomplete="street-address" autocapitalize="words" required></div><button class="btn b2" type="submit">Price my gutters</button></form></div></section>
<section class="sec" id="how-it-works"><div class="w how">{steps()}{SMS}</div></section>
<section class="sec cool" id="serving"><div class="w">{finder()}</div></section>
<section class="sec" id="faq"><div class="w ask">{OWN}<div><h2>Common questions</h2>{faq(faqs('index'),0)}<a class="ln" href="/faq" style="margin-top:14px">See all questions</a></div></div></section>
{end(href='/quote?src=home',id='contact')}''')

def service(p):
  s=BY[p];c=PAGES[p];q=f'/quote?service={s["param"].replace(" ","%20")}&amp;src={p}'
  btn=c.get('btn',('Get my price',q))
  hero=c['hero']
  pic=cmp(hero,50,'',HALF,True) if hero in PAIRS else f'<div class="r">{ph(hero[0],hero[1],HALF,True)}</div>'
  price=s['price'];m=re.match(r'From (.*)',price)
  pr=f'<p class="pr">From <b>{m[1]}</b></p>' if m else (f'<p class="pr"><b>{price.split(" to ")[0]}</b> to <b>{price.split(" to ")[1]}</b> for most homes</p>' if ' to ' in price else f'<p class="pr">{c["pr"]}</p>')
  if len(price)>14: pr=pr.replace('<p class="pr">','<p class="pr sm">')
  o=f'''<section class="sh" id="top-form"><div class="l"><div><p class="crumb" style="margin:0"><a href="/pressure-washing">Services</a> / {s["name"]}</p><h1>{c["h1"]}</h1><p class="lead">{c["lead"]}</p>{pr}<div class="act"><a class="btn" href="{btn[1]}">{btn[0]}</a>{add(s["key"])}</div></div></div>{pic}</section>
'''
  o+=c['body'](globals())
  of=offers(p)
  g=GOOD[p]
  o+=f'''<section class="sec dark" id="good-hands"><div class="w hands"><div><h2>{g[0]}</h2><p class="lead">{g[1]}</p>{ticks(g[2])}</div>{faq(of,0)}</div></section>
<section class="sec" id="package"><span class="anchor" id="offers"></span><div class="w"><div class="hd3"><h2>{c["also"]}</h2><p class="mid">Three washing services in one visit takes 10% off.</p></div>{table(c["rel"])}</div></section>
<section class="sec cool" id="faq"><div class="w ask"><div><h2>{c["fh"]}</h2><p class="mid">Something else? <a href="{TELH}">Call or text {TEL}</a>, or see <a href="/faq">all questions</a>.</p></div>{faq(faqs(p),0)}</div></section>
{end(c["end"],btn[1] if p=="gutter-cleaning" else q,btn[0] if p=="gutter-cleaning" else "Get my free estimate",count=p!="gutter-cleaning",note="No visit, no deposit." if p=="gutter-cleaning" else "Free, no obligation, and usually a quick reply.")}'''
  write(p,o)

def do_hub():
  p='pressure-washing';c=PAGES[p]
  cards=''.join(f'<li data-cat="{s["cat"]}"><a href="/{s["slug"]}" tabindex="-1" aria-hidden="true">{ph(s["img"],"","(max-width:640px) 100vw, (max-width:1120px) 50vw, 33vw",i<1)}</a><div class="r"><h3><a href="/{s["slug"]}">{s["name"]}</a></h3><span>{s["price"]}</span></div><p class="mid">{s["line"]}</p>{add(s["key"])}</li>' for i,s in enumerate(SV))
  g=GOOD[p]
  write(p,f'''<section class="phd" id="top-form"><div class="w"><h1>{c["h1"]}</h1><p class="lead">{c["lead"]}</p></div></section>
<section class="sec" id="all-services" style="padding-top:44px"><span class="anchor" id="package"></span><div class="w"><div class="fl" role="group" aria-label="Filter services"><button type="button" data-filter="all" aria-pressed="true">All services</button><button type="button" data-filter="wash" aria-pressed="false">Washing</button><button type="button" data-filter="stone" aria-pressed="false">Stone and concrete</button><button type="button" data-filter="gut" aria-pressed="false">Gutters</button></div><ul class="tg">{cards}</ul></div></section>
<section class="gut" id="offers"><div class="w"><div><h2>Pick any three, save 10%.</h2><p class="n">Three or more washing services in the same visit takes 10% off the whole job. Every house wash includes your front walkway, a $125 value.</p></div><div class="bar3" style="margin:0"><div data-meter></div><p data-deal aria-live="polite">Pick a surface to start. Three washing services in one visit takes 10% off.</p><div class="go2" style="height:auto;background:none"><a class="btn b2" href="/quote?src=pressure-washing" data-count>Get my free estimate</a></div></div></div></section>
{c["body"](globals())}
<section class="sec dark" id="good-hands"><div class="w hands"><div><h2>{g[0]}</h2><p class="lead">{g[1]}</p>{ticks(g[2])}</div>{faq(offers(p),0)}</div></section>
<section class="sec" id="how-it-works"><div class="w how">{steps()}{SMS}</div></section>
<section class="sec cool" id="faq"><div class="w ask"><div><h2>Pressure washing questions</h2><p class="mid">Something else? <a href="{TELH}">Call or text {TEL}</a>, or see <a href="/faq">all questions</a>.</p></div>{faq(faqs(p),0)}</div></section>
{end(href='/quote?src=pressure-washing')}''')

def do_water():
  p='water-treatment';c=PAGES[p];g=GOOD[p];q='/quote?service=Water%20Treatment&amp;src=water-treatment'
  write(p,f'''<section class="phd" id="top-form"><div class="w"><h1>{c["h1"]}</h1><p class="lead">{c["lead"]}</p><div class="act" style="margin-top:26px"><a class="btn" href="{q}">Book a free water check</a><a class="ln" href="{TELH}">Or call {TEL}</a></div></div></section>
{c["body"](globals())}
<section class="sec dark" id="good-hands"><div class="w hands"><div><h2>{g[0]}</h2><p class="lead">{g[1]}</p>{ticks(g[2])}</div>{faq(offers(p),0)}</div></section>
<section class="sec cool" id="faq"><div class="w ask"><div><h2>Water questions</h2><p class="mid">Something else? <a href="{TELH}">Call or text {TEL}</a>.</p></div>{faq(faqs(p),0)}</div></section>
{end("Find out what is in your water.",q,"Book a free water check","Free water check, written price, no obligation.",False)}''')

def do_about():
  write('about',f'''<section class="sh"><div class="l"><div><h1>About Kaim Contracting</h1><p class="lead">We are a local crew out of Methuen, MA. We do pressure washing and paver sealing for homeowners across the Merrimack Valley and Southern New Hampshire.</p><div class="ow">{ph("eric","Eric Kaim, owner of Kaim Contracting")}<b>Eric Kaim<br>Owner</b></div></div></div><div class="r">{ph("sanding","Fresh joint sand being swept into a circle patio, with the plate compactor ready",HALF,True)}<span class="cap">Sanding a patio before sealing</span></div></section>
<section class="sec"><div class="w col2"><h2>I keep it simple.</h2><div class="prose"><p class="lead">You get a straight price up front, a crew that shows up when we say we will, and work that gets checked before we leave. No call center, no salesman, no runaround.</p><p class="lead">If something isn’t right, tell me and we’ll make it right.</p><p><b>Eric Kaim</b></p></div></div></section>
{inc("What you can hold us to",[("A price in writing","You have the number before any work starts."),("We show up","A confirmation text, a reminder the day before and a text when we are on the way."),("Covered in both states","Licensed and insured in Massachusetts and New Hampshire. Ask and we send the certificate."),("We make it right","100% satisfaction guaranteed on every job. Work is checked before we leave.")],"dark")}
<section class="gut" id="referral"><div class="w"><div><h2>Give $50, get $50.</h2><p class="n">Send a friend our way. They get $50 off their first job and you get a $50 reward once it is done. No limit on how many friends you refer.</p></div><div><button class="btn b2" type="button" data-refer>Share with a friend</button><p class="n" style="font-size:15px">Reward paid after your referral’s first job is completed and paid. New customers only. One reward per referred job.</p></div></div></section>
<section class="sec cool"><div class="w">{finder()}</div></section>
{end(href='/quote?src=about')}''')

def do_areas():
  li=lambda st:''.join(f'<li data-t="{t[0]}">{t[0]}, {st}</li>' for t in TW if t[3]==st)
  write('service-areas',f'''<section class="sec cool" style="padding-top:52px"><div class="w">{finder("Service areas in MA and Southern NH","h1",False)}</div></section>
<section class="sec"><div class="w"><p class="lead" style="max-width:62ch;margin-bottom:44px">Kaim Contracting is based in Methuen, MA. We do pressure washing, soft washing, gutter work and paver sealing for homeowners across the Merrimack Valley and Southern New Hampshire.</p><h2>Massachusetts</h2><ul class="tl2">{li("MA")}</ul><h2>Southern New Hampshire</h2><ul class="tl2">{li("NH")}</ul></div></section>
<section class="gut"><div class="w"><div><h2>Not on the list?</h2><p class="n">Ask anyway. We often take on projects just outside our usual radius, and we will tell you straight either way.</p></div><div class="go2"><a class="btn b2" href="/quote?src=service-areas">Ask about my town</a></div></div></section>
<section class="sec"><div class="w"><div class="hd3"><h2>What we do in every one of them</h2><p class="mid">Same prices, same crew.</p></div>{table(KEYS)}</div></section>
{end(href='/quote?src=service-areas')}''')

def do_faq():
  b=BeautifulSoup(old('faq'),'lxml');o='';n=0
  for h in b.select('h3'):
    items=[]
    for x in h.find_all_next():
      if x.name=='h3': break
      if x.name=='div' and 'acc-item' in (x.get('class') or []):
        sp=x.select_one('.acc-head span');items.append((html.escape(sp.get_text(' ',strip=True),quote=False),fix(inner(x.select_one('.acc-body')))))
    if not items: continue
    n+=len(items);o+=f'<section class="sec{" cool" if o.count("<section")%2 else ""}" id="q{o.count("<section")+1}"><div class="w ask"><h2>{h.get_text(" ",strip=True)}</h2>{faq(items,0 if not o else None)}</div></section>\n'
  write('faq',f'<section class="phd"><div class="w"><h1>Frequently asked questions</h1><p class="lead">Straight answers about pressure washing, paver sealing, pricing and scheduling. Do not see yours? <a href="{TELH}">Call or text {TEL}</a>.</p></div></section>\n{o}{end(href="/quote?src=faq")}',fix=FAQHEAD)

def do_tools():
  write('tools',f'''<section class="phd"><div class="w"><h1>Free project calculators</h1><p class="lead">Two quick calculators so you can size your next project in seconds. They use typical Massachusetts and New Hampshire rates, so the numbers reflect what most homeowners here actually pay.</p></div></section>
<section class="sec cool" style="padding-top:0"><div class="w cc"><a href="/pressure-washing-calculator">{ph("draw-house","","(max-width:640px) 100vw, 50vw",True)}<div><h2>Pressure Wash Calculator</h2><p class="mid">Siding, roof, deck and fence. Honest project ranges by surface and size. House washing starts at $450 with your front walkway included.</p><span class="ln">Open calculator</span></div></a><a href="/paver-sealing-calculator">{ph("draw-seal","","(max-width:640px) 100vw, 50vw",True)}<div><h2>Sand and Seal Calculator</h2><p class="mid">Driveways, patios, walkways and pool decks. Bags of polymeric sand and a price range for cleaning, sanding and sealing your pavers.</p><span class="ln">Open calculator</span></div></a></div></section>
<section class="gut"><div class="w"><div><h2>Gutters? Skip the calculator.</h2><p class="n">Enter your address and see a real quote for your house in seconds.</p></div><div class="go2"><a class="btn b2" href="/gutter-price?src=tools">Price my gutters</a></div></div></section>
{end("Want an exact number?",href="/quote?src=tools")}''')

def script_with(p,needle):
  for m in re.findall(r'<script>(.*?)</script>',old(p),re.S):
    if needle in m: return m
  raise SystemExit((p,needle))
ARIA="\n(function(){function s(){document.querySelectorAll('.calc-opts button').forEach(function(b){b.setAttribute('aria-pressed',b.classList.contains('active')?'true':'false');});}document.addEventListener('click',s);s();})();"
def do_pwcalc():
  p='pressure-washing-calculator';b=BeautifulSoup(old(p),'lxml')
  js=script_with(p,'priceRange');js=js.strip()+ARIA  # pricing script, unchanged
  write(p,f'''<section class="phd"><div class="w"><p class="crumb"><a href="/tools">Calculators</a> / Pressure washing</p><h1>Pressure Washing Cost Calculator</h1><p class="lead">Pick a surface and its rough size to see our typical range. House washing starts at $450 and includes your front walkway, a $125 value.</p></div></section>
<section class="sec" style="padding-top:44px"><div class="w calc">
{CALC_PW(b,inner)}
</div></section>
<section class="sec cool"><div class="w col2"><h2>How the range works</h2><div class="prose"><p>This is a rough estimate for any outdoor surface in Methuen, the Merrimack Valley and Southern New Hampshire, based on similar jobs. Final pricing is confirmed after a quick look at your home.</p><p>Soft wash surfaces (house siding, fences, decks, wood and roofs) are cleaned with low pressure and professional detergents rather than high pressure water. That protects the material while removing dirt, mildew and algae at the root.</p><p>Restoration add-ons are available too. Wood brightening brings gray, weathered decks and fences back to their natural color, <a href="/oxidation-removal">oxidation removal</a> restores chalky, faded siding, and <a href="/gutter-brightening">gutter brightening</a> takes the black streaks off the outside of your gutters.</p><p>Doing a few surfaces? Pick any three washing services for one visit and save 10% on the entire project.</p></div></div></section>
{end("Get your exact price.",'/quote?src=pressure-washing-calculator')}''',scripts=f'<script>{js}</script>\n')
def do_pscalc():
  p='paver-sealing-calculator';b=BeautifulSoup(old(p),'lxml')
  q='/quote?service=Paver%20Sealing&amp;src=paver-sealing-calculator'
  write(p,f'''<section class="phd"><div class="w"><p class="crumb"><a href="/tools">Calculators</a> / Sand and seal</p><h1>Sand &amp; Seal Calculator</h1><p class="lead">Estimate the polymeric sand and a clean, sand and seal price range for your paver patio, walkway or driveway.</p></div></section>
<section class="sec" style="padding-top:44px"><div class="w calc" id="calcWizard">
{CALC_PS(b,inner,q)}
</div></section>
<section class="sec dark"><div class="w split"><div><h2>The full sand and seal process</h2><p class="lead">That number is not just a coat of sealer. It covers the full restoration, done in the right order so the sand locks, the sealer bonds and the results last.</p>{ticks(["<b>Deep clean.</b> We wash the entire surface, strip out failing joint sand, and treat moss, mold and stains so nothing gets sealed in.","<b>Sand.</b> Once the pavers are dry, we sweep fresh polymeric sand into every joint, compact it and top it off.","<b>Seal and protect.</b> An even coat of sealer in your finish hardens the joints and protects against water, fading, weeds and ants.","<b>Cure.</b> Stay off the surface 24 to 72 hours while everything cures. Then you are protected for the next 2 to 3 years."])}</div>{cmp("pavers",50,"tall")}</div></section>
<section class="sec"><div class="w inc"><h2>Which finish is right for you?</h2><ul><li><h3>Natural Look</h3><p class="mid">A clean matte finish. It protects everything without changing the character of your pavers. Most people pick this one.</p></li><li><h3>Wet Look</h3><p class="mid">Maximum color, like your pavers right after a rain storm. The most dramatic before and after.</p></li></ul></div></section>
{end("Get your exact price.",q)}''',scripts=f'<script>{script_with(p,"cwSqft").strip()+ARIA}</script>\n')

def do_quote():
  write('quote',f'''<section class="eg"><div class="l"><h1>What needs cleaning?</h1><p class="lead">Tap everything you want a price for.</p>{house()}{picks(True)}</div><div class="r"><div class="kc-form-slot" data-kc='{{"title":"Where do we send your price?","source":"Quote Page","submitLabel":"Get my free estimate","photos":true}}'><noscript><h2>Call or text {TEL}</h2><p>Or email {MAIL} and tell us what needs cleaning.</p></noscript></div></div></section>''',cls='p-quote no-bar',scripts=f'<script src="/js/kc-form.js?v={V["form"]}" defer></script>\n',fix=QUOTEHEAD)

def do_gp():
  s=old('gutter-price');i=s.index('<main class="gp-main"');m=s[i:s.index('</main>',i)+7]
  R=[('Your gutter cleaning price <span>in seconds</span>','Your gutter cleaning price in seconds'),
   ('    <div class="gp-eyebrow">Gutter Cleaning &middot; Merrimack Valley</div>\n',''),
   ('<div class="gp-br-k">Optional add-on</div>','<div class="gp-gd-q">Want the outside done too?</div>'),
   ('/images/ba-gutter-before.webp','/images/k/draw-gutter-before-560.webp'),('/images/ba-gutter-after.webp','/images/k/draw-gutter-after-560.webp'),
   ('alt="Gutter covered in dark streaks before brightening"','alt="Drawing of a gutter covered in dark streaks"'),('alt="The same gutter bright white after brightening"','alt="Drawing of the same gutter, clean and white"'),
   ('width="1018" height="704"','width="560" height="373"'),
   ('style="display:none;color:#ff9d8f"','style="display:none;color:var(--bad)"'),
   ('Licensed and insured &middot; Locally owned &middot; No deposit','Licensed and insured in Massachusetts and New Hampshire. No deposit.'),
   ('      <div class="gp-done-ico">&#10003;</div>\n',''),('class="gp-h1" style="font-size:24px"','class="gp-h2"'),
   (' style="text-align:center;padding:30px 20px"',''),
   ('<main class="gp-main" id="gp">','<main class="gp-main" id="gp">')]
  for a,b in R:
    assert a in m,a;m=m.replace(a,b)
  write('gutter-price',f'<header class="gp-top"><div class="w">{logo()}<a class="gp-top-call" href="{TELH}">{TEL}</a></div></header>\n{m}\n<footer class="gp-foot">© 2026 Kaim Contracting LLC, Methuen, MA. <a href="/privacy">Privacy</a></footer>',cls='page-gp',shell=False,scripts=f'<script src="/js/gutter-price.js?v={V["gp"]}" defer></script>\n')

def do_plain():
  b=BeautifulSoup(old('privacy'),'lxml');els=[]
  for x in b.select('.page-body h2,.page-body p'):
    if x.find_parent(class_='pi-cta'): continue
    els.append(f'<h2>{x.get_text(" ",strip=True)}</h2>' if x.name=='h2' else f'<p>{inner(x)}</p>')
  write('privacy',f'<section class="phd"><div class="w"><h1>Privacy policy</h1><p class="lead">What we collect when you ask for a quote, and what we do with it.</p></div></section>\n<section class="sec" style="padding-top:44px"><div class="w"><div class="art">{"".join(els)}</div></div></section>\n'+end("Get your free estimate.",'/quote?src=privacy'))
  write('404',f'<section class="w lost"><h1>That page is not here.</h1><p class="lead">It moved, or it never existed. These will get you where you were going.</p><div class="act"><a class="btn" href="/">Go to the home page</a><a class="ln" href="/pressure-washing">Services and prices</a><a class="ln" href="/paver-sealing">Paver sealing</a><a class="ln" href="/contact">Contact</a></div></section>\n<section class="sec cool"><div class="w">{table(KEYS)}</div></section>')
  write('build',BUILD(ph),cls='no-bar',scripts='<script>'+BUILDJS+'</script>\n')
  hb=BeautifulSoup(old('help-wanted'),'lxml');secs=[]
  for s in hb.select('.hw-sec'):
    k=0
    for h in s.select('h2'):
      ul=h.find_next('ul');pp=h.find_next_sibling('p')
      secs.append((h.get_text(' ',strip=True).replace(' ,',','),f'<p class="lead">{inner(pp)}</p>' if pp else '',''.join(f'<li>{inner(li)}</li>' for li in ul.select('li'))))
  sms=hb.select_one('a[href^="sms:"]')['href']
  o=''.join(f'<section class="sec{" cool" if i%2 else ""}"><div class="w col2"><h2>{h}</h2><div>{p}<ul class="plain" style="margin-top:{18 if p else 0}px">{u}</ul></div></div></section>\n' for i,(h,p,u) in enumerate(secs))
  write('help-wanted',f'''<section class="phd"><div class="w"><h1>Looking for a hand</h1><p class="lead">I am Eric, the owner. This page is the straight version of what the work is, what it pays, and what to expect, so there are no surprises on either side.</p></div></section>
<section class="sec" style="padding-top:44px"><div class="w"><ul class="nums"><li><h3>Pay</h3><b>$25 to $30 an hour</b><p class="mid">Depends on experience. Paid weekly.</p></li><li><h3>Hours</h3><b>Not full time yet</b><p class="mid">Work comes in bursts right now. Steady in spring.</p></li><li><h3>Winter</h3><b>Snow, on call</b><p class="mid">When it snows we go. Sometimes early, sometimes overnight.</p></li></ul></div></section>
{o}<section class="end"><div class="w"><div><h2>Sound like something you want?</h2><p class="lead" style="margin-top:14px;max-width:44ch">Text me. Tell me a little about yourself and when you could start. I will get back to you the same day.</p></div><div class="act"><a class="btn" href="{A(sms)}">Text Eric</a><a class="ln" href="tel:+19783512195">Call (978) 351-2195</a></div></div></section>''',cls='no-bar')

def do_blog():
  by=f'<div class="kb-by">{ph("eric","")}<div><b>Eric Kaim</b><br><span>%s</span></div></div>'
  side='''<aside><div class="bx" style="margin-top:0"><h3>%s</h3><p>%s</p><a class="btn" href="%s">Free estimate</a></div></aside>'''
  write('blog-index-template',f'<section class="phd"><div class="w"><h1>Advice from the job</h1><p class="lead">Plain answers to the questions homeowners ask us most. What we would do, and what we would leave alone.</p></div></section>\n<section class="sec"><div class="w"><div class="kbx">{{{{POSTS}}}}</div>\n{{{{SIGNUP}}}}</div></section>\n{end(href="/quote?src=blog")}')
  write('blog-template',f'''<section class="phd"><div class="w"><p class="crumb"><a href="/blog">Blog</a> / {{{{CATEGORY}}}}</p><h1 style="max-width:22ch">{{{{TITLE}}}}</h1><p class="lead">{{{{DESC}}}}</p>{by%"{{DATE}}. {{READ}} minute read."}</div></section>
<section class="sec" style="padding-top:44px"><div class="w ag"><article class="art"><img alt="{{{{COVER_ALT}}}}" class="kb-cover" height="460" src="{{{{COVER}}}}" width="880" style="margin-top:0">
{{{{CONTENT}}}}
{{{{SIGNUP}}}}</article>{side%("Want this handled?","Tell us what you see and we will give you a written price.","/quote?src=blog")}</div></section>
<section class="sec cool"><div class="w"><h2 style="margin-bottom:32px">More from the blog</h2><div class="kb-more">{{{{MORE}}}}</div></div></section>
{end(href="/quote?src=blog")}''')
  for p,m in STATIC.items():
    b=BeautifulSoup(old(p),'lxml');o=''
    for c in b.select('.page-content'):
      for x in c.find_all(['h2','h3','p','ul','ol','img','blockquote'],recursive=True):
        if x.find_parent(['ul','ol','blockquote']) or (x.name=='p' and x.find_parent('p')) or x.find_parent(class_=re.compile('cta|rel|author|by|bx|card|sidebar')): continue
        if x.name=='img': o+=f'<!--img {x.get("src")}-->';continue
        t=x.get_text(' ',strip=True)
        if not t or t.startswith('Published ') or any(t.startswith(k) for k in m['skip']): continue
        if x.name in('ul','ol'): o+=f'<{x.name}>'+''.join(f'<li>{inner(li)}</li>' for li in x.select('li'))+f'</{x.name}>\n'
        else: o+=f'<{x.name}>{re.sub("</?span>","",inner(x))}</{x.name}>\n'
    o=re.sub('<!--img.*?-->','',fix(o)).replace('<h3>','<h2>').replace('</h3>','</h2>')
    for a,bb in m.get('sub',[]):
      assert a in o,(p,a);o=o.replace(a,bb)
    write(p,f'''<section class="phd"><div class="w"><p class="crumb"><a href="/blog">Blog</a> / {m["cat"]}</p><h1 style="max-width:22ch">{m["h1"]}</h1><p class="lead">{m["lead"]}</p>{by%m["date"]}</div></section>
<section class="sec" style="padding-top:44px"><div class="w ag"><article class="art">{ph(m["img"],m["alt"],"(max-width:860px) 100vw, 760px",True,"kb-cover").replace("<img ","<img style=\"margin-top:0\" ")}
{o}</article>{side%m["side"]}</div></section>
{end(href=m["side"][2])}''')

def new_head(p,title,desc,img,ld):
  h=old('about');u=f'https://kaimcontracting.com/{p}'
  h=re.sub(r'<title>.*?</title>',f'<title>{A(title)}</title>',h)
  h=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+A(desc),h)
  h=re.sub(r'(<meta (?:property="og:|name="twitter:)title" content=")[^"]*',lambda m:m[1]+A(title),h)
  h=re.sub(r'(<meta (?:property="og:|name="twitter:)description" content=")[^"]*',lambda m:m[1]+A(desc),h)
  h=re.sub(r'(<meta (?:property="og:|name="twitter:)image" content=")[^"]*',lambda m:m[1]+'https://kaimcontracting.com/images/'+img,h)
  h=h.replace('https://kaimcontracting.com/about',u)
  return re.sub(r'<script type="application/ld\+json">.*?</script>',lambda m:'<script type="application/ld+json">\n'+json.dumps(ld,ensure_ascii=False)+'\n</script>',h,count=1,flags=re.S)
def crumbld(n,p): return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":"https://kaimcontracting.com/"},{"@type":"ListItem","position":2,"name":n,"item":f"https://kaimcontracting.com/{p}"}]}
def do_new():
  j=''
  for i,k in enumerate(['patio','siding','pool','deck']):
    n,where,line,did,svc=JOBS[k];s=BY[svc]
    j+=f'<article class="job" id="{k}">{cmp(k,50,"","(max-width:860px) 100vw, 58vw",i==0)}<div><h2>{n}</h2><p>{did}</p><dl><div><dt>Surface</dt><dd>{where}</dd></div><div><dt>Work</dt><dd>{line}</dd></div></dl><div class="act"><a class="ln" href="/{svc}">{s["name"]}</a>{add(s["key"])}</div></div></article>'
  t='Projects | Before and After Photos | Kaim Contracting, Methuen MA';d='Before and after photos from our own jobs: house washing, paver sealing, deck and pool deck cleaning across the Merrimack Valley and Southern NH.'
  write('projects',f'''<section class="phd"><div class="w"><h1>Projects</h1><p class="lead">Our own jobs, photographed on site. Drag across a photo to see it before we started.</p></div></section>
<section class="sec" style="padding-top:44px"><div class="w">{j}</div></section>
<section class="sec cool"><div class="w"><div class="hd3"><h2>What we find up close</h2><p class="mid">From estimates and jobs around the Merrimack Valley.</p></div><div class="site3"><figure>{ph("roof-moss","Thick moss covering asphalt shingles on a shaded roof","(max-width:860px) 100vw, 33vw")}<figcaption><h3>Moss taking over a roof</h3><p class="mid">It holds water against the shingles and lifts the edges. <a href="/roof-cleaning">Soft washed, never blasted.</a></p></figcaption></figure><figure>{ph("roof-lichen","Lichen and moss on roof shingles beside a brick chimney","(max-width:860px) 100vw, 33vw")}<figcaption><h3>Lichen by the chimney</h3><p class="mid">Lichen anchors into the granules. Scraping it takes the shingle with it, so we treat it and let it let go.</p></figcaption></figure><figure>{ph("sanding","Fresh polymeric sand swept into a circle patio","(max-width:860px) 100vw, 33vw")}<figcaption><h3>New joint sand going in</h3><p class="mid">Swept in, compacted, topped off. This is what holds a <a href="/paver-sealing">sealed patio</a> together.</p></figcaption></figure></div></div></section>
{end("Yours could be next.","/quote?src=projects")}''',src=new_head('projects',t,d,'ba-siding-after.webp',{"@context":"https://schema.org","@graph":[{"@type":"CollectionPage","name":"Projects","url":"https://kaimcontracting.com/projects","about":"Before and after photos of pressure washing and paver sealing jobs"},crumbld('Projects','projects')]}))
  t='Contact Kaim Contracting | Methuen, MA | 978-351-2195';d='Call, text or email Kaim Contracting in Methuen, MA for pressure washing and paver sealing. Free estimates across the Merrimack Valley and Southern NH.'
  o=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',old('about'),re.S)[1])
  o.update({"@type":"ContactPage","name":"Contact Kaim Contracting LLC","url":"https://kaimcontracting.com/contact"})
  o={"@context":"https://schema.org","@graph":[{k:v for k,v in o.items() if k!='@context'},crumbld('Contact','contact')]}
  write('contact',f'''<section class="phd"><div class="w"><h1>Talk to us</h1><p class="lead">For a price, the estimate form is quickest. For anything else, any of these reach Eric.</p></div></section>
<section class="sec" style="padding-top:44px"><div class="w"><div class="ct"><a href="/quote?src=contact"><span>Free estimate</span><b>Send the form</b><span>Under a minute, then pick a time for the visit.</span></a><a href="{TELH}"><span class="mid">Call or text</span><b>{TEL}</b><span class="mid">Mon to Fri, 8am to 6pm. Sat, 8am to 12pm.</span></a><a href="mailto:{MAIL}"><span class="mid">Email</span><b>{MAIL}</b><span class="mid">Good for photos and paperwork.</span></a></div></div></section>
<section class="gut"><div class="w"><div><h2>Just need gutters cleaned?</h2><p class="n">Enter your address and see a real quote for your house in seconds. No visit needed.</p></div><div class="go2"><a class="btn b2" href="/gutter-price?src=contact">Price my gutters</a></div></div></section>
<section class="sec cool"><div class="w">{finder()}</div></section>
<section class="sec"><div class="w ask"><h2>Before you write</h2>{faq(faqs('index')[:4],0)}</div></section>''',src=new_head('contact',t,d,'ba-siding-after.webp',o))

if __name__=='__main__':
  do_index();do_hub();[service(p) for p in PAGES if p not in('pressure-washing','water-treatment')];do_water()
  do_about();do_areas();do_faq();do_tools();do_pwcalc();do_pscalc();do_quote();do_gp();do_plain();do_blog();do_new()
