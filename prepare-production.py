"""Create an indexable *local* deployment bundle. Does not change DNS or publish.
Use only after go-live approval, URL migration review, and email delivery setup.
"""
from pathlib import Path
import argparse, shutil, json
from xml.sax.saxutils import escape
from urllib.parse import urlsplit

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('output',type=Path,help='New, nonexistent output directory')
parser.add_argument('--domain',default='https://workcorpnicaragua.com')
args=parser.parse_args()
domain=args.domain.rstrip('/')
u=urlsplit(domain)
if u.scheme!='https' or not u.hostname or not u.netloc or u.path or u.query or u.fragment or u.username or u.password:
    parser.error('Use an HTTPS origin without path, credentials, query or fragment.')
if args.output.exists():
    parser.error('Output directory must not exist.')
root=Path(__file__).resolve().parent
out=args.output.resolve()
out.mkdir(parents=True)
pages=sorted(p for p in root.glob('*.html') if p.name!='qa-responsive.html')
for page in pages:
    url=domain+('/' if page.name=='index.html' else '/'+page.name)
    html=page.read_text()
    html=html.replace('<meta name="robots" content="noindex, nofollow">','<meta name="robots" content="index, follow"><link rel="canonical" href="'+escape(url, {'"':'&quot;'})+'"><meta property="og:url" content="'+escape(url, {'"':'&quot;'})+'">')
    html=html.replace('https://workcorp-nicaragua-v3.vercel.app',domain).replace('https://workcorpnicaragua.com/',domain+'/')
    html=html.replace('<span>Vista previa de diseño</span>','')
    (out/page.name).write_text(html)
for f in ('styles.css','app.js'):
    shutil.copy2(root/f,out/f)
for d in ('assets','api'):
    shutil.copytree(root/d,out/d)
urls=[domain+('/' if p.name=='index.html' else '/'+p.name) for p in pages]
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+escape(url)+'</loc></url>\n' for url in urls)+'</urlset>\n')
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: '+domain+'/sitemap.xml\n')
# Known legacy page mappings only; validate other original URLs before migration.
redirects=[{'source':path,'destination':dest,'permanent':True} for path,dest in [('/sobre-nosotros/','/nosotros.html'),('/servicios/','/servicios.html'),('/blog/','/blog.html'),('/contacto/','/contacto.html'),('/index.html','/')]]
(out/'vercel.json').write_text(json.dumps({'redirects':redirects,'headers':[{'source':'/(.*)','headers':[{'key':'X-Content-Type-Options','value':'nosniff'},{'key':'Referrer-Policy','value':'strict-origin-when-cross-origin'},{'key':'X-Frame-Options','value':'SAMEORIGIN'},{'key':'Permissions-Policy','value':'camera=(), microphone=(), geolocation=()'}]}]},indent=2)+'\n')
print(f'Created {len(pages)} indexable pages, sitemap, robots and known redirects in {out}. No deployment performed.')
