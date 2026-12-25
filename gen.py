import os, html, json
SITE="Salud y Familia"; URL="https://salud.skynetgenesis.com"
CSS="""*{box-sizing:border-box}body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#1d2a33;background:#f7f5f0;line-height:1.7}
a{color:#0b6e5f}header{background:#0b3d2e;color:#fff}header .w{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px}
.w{max-width:760px;margin:0 auto;padding:18px 20px}.logo{font:700 1.5rem system-ui,sans-serif;color:#fff;text-decoration:none}.logo span{color:#ffe066}
nav a{color:#e8f3ef;font:500 .95rem system-ui,sans-serif;margin-left:16px;text-decoration:none}
h1{font:700 2rem/1.25 system-ui,sans-serif;margin:.4em 0}h2{font:700 1.35rem system-ui,sans-serif;margin-top:1.6em}
.meta{font:.9rem system-ui,sans-serif;color:#5b6b73}.card{background:#fff;border-radius:12px;padding:20px 22px;margin:18px 0;box-shadow:0 1px 4px #0001}
.card h2{margin:.2em 0}.tag{display:inline-block;font:600 .75rem system-ui,sans-serif;background:#e3f1ec;color:#0b3d2e;padding:3px 10px;border-radius:20px}
.aviso{background:#fff8e1;border-left:4px solid #f2b705;padding:12px 16px;font-size:.95rem;margin:24px 0}
.fuentes{font-size:.9rem}footer{background:#1d2a33;color:#c9d3d8;font:.85rem system-ui,sans-serif;margin-top:40px}footer a{color:#c9d3d8}"""
def page(title,desc,body,path):
    h=f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{URL}/{path}">
<link rel="stylesheet" href="/estilo.css"><script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-6072433622844471" crossorigin="anonymous"></script></head><body><header><div class="w"><a class="logo" href="/">Salud <span>y</span> Familia</a>
<nav><a href="/">Inicio</a><a href="/quienes-somos.html">Quiénes somos</a><a href="/contacto.html">Contacto</a></nav></div></header>
<main class="w">{body}</main><footer><div class="w">© 2026 Salud y Familia · Un proyecto de SkyNet Genesis · <a href="/politica-de-privacidad.html">Política de privacidad</a> · <a href="/quienes-somos.html">Quiénes somos</a> · <a href="/contacto.html">Contacto</a><br>
La información de este sitio es educativa y no reemplaza la consulta con un profesional de la salud.</div></footer></body></html>"""
    p=path or 'index.html'; os.makedirs(os.path.dirname(p) or '.',exist_ok=True); open(p,'w',encoding='utf-8').write(h)
A=json.load(open('articulos.json',encoding='utf-8'))
cards=''
for a in A:
    body=f"<article><span class='tag'>{a['cat']}</span><h1>{a['titulo']}</h1><p class='meta'>Publicado el {a['fecha']} · Lectura de {a['min']} minutos</p>{a['html']}"
    body+=f"<div class='aviso'>Este artículo es informativo y no reemplaza la valoración médica. Ante cualquier duda, consulte a su médico o profesional de la salud.</div>"
    body+="<div class='fuentes'><h2>Fuentes</h2><ul>"+''.join(f"<li><a href='{u}' rel='nofollow noopener' target='_blank'>{t}</a></li>" for t,u in a['fuentes'])+"</ul>"
    if a.get('video'): body+=f"<p>Vea el resumen en video: <a href='{a['video']}' target='_blank' rel='noopener'>{a['video']}</a></p>"
    body+="</div></article>"
    page(a['titulo']+' | '+SITE,a['desc'],body,a['slug']+'.html')
    cards=f"<div class='card'><span class='tag'>{a['cat']}</span><h2><a href='/{a['slug']}.html'>{a['titulo']}</a></h2><p class='meta'>{a['fecha']}</p><p>{a['desc']}</p></div>"+cards
page(SITE+': guías prácticas de salud para la familia','Guías claras y verificadas sobre prevención, autismo y neurodesarrollo, y cuidado de la familia, con fuentes de la OMS, los CDC y MinSalud.',
 "<h1>Guías prácticas de salud para la familia</h1><p>Artículos claros, cortos y con fuentes verificables sobre prevención, señales de alarma, autismo y neurodesarrollo, y cuidado de niños y adultos mayores.</p>"+cards,'')
for slug,t,b in json.load(open('paginas.json',encoding='utf-8')): page(t+' | '+SITE,t,b,slug+'.html')
open('estilo.css','w').write(CSS); open('CNAME','w').write('salud.skynetgenesis.com\n')
open('ads.txt','w').write('google.com, pub-6072433622844471, DIRECT, f08c47fec0942fa0\n')
open('robots.txt','w').write(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n")
urls=['']+[a['slug']+'.html' for a in A]+[p[0]+'.html' for p in json.load(open('paginas.json',encoding='utf-8'))]
open('sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}/{u}</loc></url>' for u in urls)+'</urlset>')
print(len(A),'articulos')
