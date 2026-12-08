import re,json,os,sys
src=open('src/index.src.html').read()
names=set(re.findall(r"ic\('([a-z0-9-]+)'",src))|set(re.findall(r"\['[a-z]+','[^']+','([a-z0-9-]+)'\]",src))|set(re.findall(r"ic:'([a-z0-9-]+)'",src))
names|={'smile','meh','frown','cloud','cloud-off','smartphone','circle-user'}
icons={}
for n in sorted(names):
    f=f'/tmp/luc/package/icons/{n}.svg'
    if not os.path.exists(f): print('MISSING',n); continue
    b=open(f).read(); b=b[b.index('>',b.index('<svg'))+1:b.rindex('</svg>')]
    icons[n]=re.sub(r'\s+',' ',b).strip()
out=src.replace('/*ICONS*/{}',json.dumps(icons,separators=(',',':')))
os.makedirs('dist',exist_ok=True)
open('dist/index.html','w').write(out)
print(len(icons),'icons',len(out),'bytes')
