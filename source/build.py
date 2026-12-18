import json,base64,sys,os,re,datetime
here=os.path.dirname(os.path.abspath(__file__))
tpl,data,css,icons=[os.path.join(here,x) for x in ('template.html','data.json','rolodex.css','icons.json')]
out_art,out_gh=sys.argv[1:3]
d=json.load(open(data))
# Rice Business networking-list emails live in private/cdo.json (git-ignored). They go into the private Claude page only.
pv=os.path.join(here,'private','cdo.json')
if os.path.exists(pv):
  P=json.load(open(pv))
  for p in d['people']:
    if p['id'] in P: p.update(P[p['id']]);p['cdo']=1
pp=os.path.join(here,'private','patterns.json')
if os.path.exists(pp):
  PT=json.load(open(pp))
  for p in d['people']:
    if p['id'] in PT: p.update(PT[p['id']])
keep=['id','name','tier','list','sector','hq','site','li','tie','door','elsewhere','syn','synsrc','facts','factsrc','sheet','dup','nxt','phone','phsrc','email','emsrc','addr','ef','phl']
sp=[{k:s.get(k,'') for k in keep} for s in d['sponsors']]
for s in sp:
  if isinstance(s['sheet'],dict): s['sheet']={k:v for k,v in s['sheet'].items()}
  else: s['sheet']={}
pe=[{k:p.get(k,'') for k in ['id','s','n','t','tie','c','li','pg','src','v','e','ph','esrc','cdo','ev','pe','pb','po','pol','nopo','dup']} for p in d['people']]
ic=json.load(open(icons))
ic={k:(v[:v.find('</svg>')+6]) for k,v in ic.items()}
D={'sponsors':sp,'people':pe,'team':[],'icons':ic}
def enc(D):return json.dumps(D,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
j=enc(D)
import copy
DP=copy.deepcopy(D)
for p in DP['people']:
  if p.get('cdo'): p['e']='';p['ph']='';p['cdo']=0
  p['pe']=[];p['pb']=''
jp=enc(DP)
def ff(fam,w,path,style='normal'):
  return "@font-face{font-family:'%s';font-style:%s;font-weight:%s;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2')}"%(fam,style,w,base64.b64encode(open(path).read() if False else open(path,'rb').read()).decode())
F=os.path.join(here,'fonts')+'/'
fonts=''.join([ff('Lato',400,F+'lato-latin-400-normal.woff2'),ff('Lato',700,F+'lato-latin-700-normal.woff2'),ff('Lato',900,F+'lato-latin-900-normal.woff2'),ff('Lato',400,F+'lato-latin-400-italic.woff2','italic'),
 ff('Cormorant Garamond',600,F+'cormorant-garamond-latin-600-normal.woff2'),ff('Cormorant Garamond',700,F+'cormorant-garamond-latin-700-normal.woff2')])
t=open(tpl).read()
if '/*ROLOFONTS*/' in t:
  t=t.replace('/*ROLOFONTS*/',open(os.path.join(os.path.dirname(os.path.abspath(css)),'rolofonts.css')).read())
t=t.replace('/*FONTS*/',fonts).replace('/*ROLOCSS*/',open(css).read()).replace('<!--I:thm-->',ic['thm'])
stamp='rrex '+datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')+' firms=%d people=%d'%(len(sp),len(pe))
t=t.replace('<!--BUILD-->',stamp)
tp=t.replace('<!--DATA-->',jp)
t=t.replace('<!--DATA-->',j)
body=t.replace(j,'')
assert '—' not in body.split('</style>')[-1], 'em dash'
open(out_art,'w').write(t.replace('<!--CSP-->\n',''))
csp='<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\'; style-src \'unsafe-inline\'; font-src data:; img-src data: https:; connect-src https://api.github.com; base-uri \'none\'; form-action \'none\'">\n'
open(out_gh,'w').write(tp.replace('<!--CSP-->\n',csp))
assert all(x not in tp for x in [p['e'] for p in D['people'] if p.get('cdo') and p.get('e')]), 'cdo email leaked to public build'
assert all(x not in tp for p in D['people'] for x in (p.get('pe') or [])), 'pattern email leaked to public build'
print(stamp,len(t)//1024,'KB')
