# Genera, a partir de precios.json (única fuente de precios):
#   · los 3 menús del día, La sobremesa y La carta de index.html (entre los comentarios <!-- precios:... -->)
#   · los datos de precios que lee el JavaScript (comanda, test): <script type="application/json" id="precios-data">
#   · el JSON-LD de index.html: Service + Offer de los 3 menús y FAQPage con las preguntas visibles de #faq
import json, re, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from ilustraciones import ILUS
ROOT = str(__import__('pathlib').Path(__file__).resolve().parents[2]) + '/'
D = json.load(open(os.path.join(HERE, 'precios.json')))
IVA = D['iva']

def num(x):
    """1140 -> 1.140 · 423.5 -> 423,50"""
    entero = int(round(x * 100)) // 100; cent = int(round(x * 100)) % 100
    s = f'{entero:,}'.replace(',', '.')
    return s + (f',{cent:02d}' if cent else '')
def eur(x): return f'{num(x)} €'
def con_iva(x): return x * (100 + IVA) / 100
esc = html.escape

def plato(nombre, precio=None, nota=None, desde=False, mensual=False, iva=True, slug=None):
    if isinstance(precio, str): p = f'<span class="menu__precio menu__precio--txt">{esc(precio)}</span>'
    elif precio is None: p = ''
    else:
        unidad = '€/mes' if mensual else '€'
        pre = '<small>desde</small> ' if desde else ''
        tot = f'<small class="menu__iva">{num(con_iva(precio))} {unidad} IVA incl.</small>' if iva and not desde else ''
        p = f'<span class="menu__precio">{pre}{num(precio)} {unidad} <small>+ IVA</small>{tot}</span>'
    n = f'<em class="menu__nota">{esc(nota)}</em>' if nota else ''
    if slug:
        return (f'<li class="menu__plato menu__plato--check"><label class="menu__check"><input type="checkbox" data-add-check="{slug}">'
                f'<span class="menu__caja" aria-hidden="true"></span><span class="menu__linea"><span class="menu__nombre">{esc(nombre)}</span>'
                f'<span class="menu__puntos" aria-hidden="true"></span>{p}</span></label>{n}</li>')
    incl = ' menu__plato--incl' if precio == 'incluido' else ''
    return (f'<li class="menu__plato{incl}"><span class="menu__linea"><span class="menu__nombre">{esc(nombre)}</span>'
            f'<span class="menu__puntos" aria-hidden="true"></span>{p}</span>{n}</li>')

def foto(clave, alt, cls=''):
    return f'<figure class="foto {cls}" role="img" aria-label="{esc(alt)}">{ILUS[clave]}</figure>'

def bloque_precio(precio, iva=True):
    return (f'<p class="menu__total">{num(precio)} €<small> + IVA</small></p>'
            f'<p class="menu__iva-total">{num(con_iva(precio))} € IVA incl.</p>')

def menu_dia(m, modo=None):
    destacado = ' menu--destacado' if m['num'] == 2 else ''
    etiqueta = f' · {esc(m["etiqueta"])}' if m.get('etiqueta') else ''
    platos = ''.join(plato(n, (f'{num(p)} € a la carta' if isinstance(p, (int, float)) else p)) for n, p in m['platos'])
    tachado_txt = esc(m.get('tachadoTexto', '')) + ' ' if m.get('tachadoTexto') else ''
    ahorro = m['tachado'] - m['precio']
    fundador = ('<div class="sx-fundador">' + f'<span class="sx-burst sx-burst--fundador" aria-hidden="true"><b>−{num(ahorro)} €</b><span>Fundador</span></span>'
                + f'<p class="menu__tachado">{tachado_txt}<s>{eur(m["tachado"])}</s></p>'
                + (f'<p class="menu__en">En menú:</p>' if m.get('tachadoTexto') else '')
                + bloque_precio(m['precio'])
                + '<p class="menu__sello" data-founder>Precio fundador</p></div>')
    if m.get('precioSinFundador'):
        cuenta = f'<div data-founder>{fundador}</div><div data-web-price hidden>{bloque_precio(m["precioSinFundador"])}</div>'
    else:
        cuenta = fundador
    sup = ''
    dist = next((x for x in D['menus'] if x.get('suplementoWeb')), None)
    if m['num'] == 2 and dist:
        tot = dist['precio'] + dist['suplementoWeb']
        sup = (f'<p class="menu__distancia" data-solo-dist><strong>¿Fuera de Barcelona?</strong> <span>A distancia y con web:</span> '
               f'<b>{num(tot)} €<small> + IVA</small></b></p>')
    if m.get('suplementoWeb'):
        tot = m['precio'] + m['suplementoWeb']
        sup = (f'<p class="menu__suplemento"><strong>Suplemento web:</strong> +{num(m["suplementoWeb"])} € + IVA '
               f'<span>({num(tot)} € + IVA en total, {num(con_iva(tot))} € IVA incl.)</span></p>')
    return f'''
            <article class="menu menu--dia{destacado}" id="menu-{m["slug"]}" data-menu="{m["num"]}"{f' data-modo="{modo}"' if modo else ''} aria-labelledby="menu-{m["slug"]}-t">
              <header class="menu__head">
                <p class="menu__kicker">Menú {1 if modo == "dist" else m["num"]}{etiqueta}</p>
                <h3 class="menu__title" id="menu-{m["slug"]}-t">{esc(m["nombre"])}</h3>
                <p class="menu__para">{esc(m["para"])}</p>
              </header>
              <div class="menu__body">
                <ul class="menu__platos">{platos}</ul>
                {foto(m["ilustracion"], m["alt"], "menu__foto")}
              </div>
              <div class="menu__cuenta">{cuenta}{'<p class="menu__upgrade" data-upgrade hidden></p>' if m.get('incluye') else ''}<p class="menu__plazo"><svg class="icon icon--sm" aria-hidden="true"><use href="#i-clock"/></svg>{esc(m["plazo"])}</p></div>
              {sup}
              <div class="menu__acciones">
                <a class="btn btn--crimson" href="contratar.html?servicio={m["slug"]}" data-track="menu-{m["num"]}">{esc(m["cta"])}</a>
                <label class="menu__check menu__check--pack"><input type="checkbox" data-add-check="{m["slug"]}"><span class="menu__caja" aria-hidden="true"></span><span class="menu__check-t">Añadir a mi propuesta</span></label>
              </div>
            </article>'''

def sobremesa():
    platos = ''.join(plato(p['nombre'], p['precio'], p['nota'], mensual=True, slug=p['slug']) for p in D['planes'])
    return f'''
          <article class="menu menu--sobremesa" id="sobremesa" aria-labelledby="sobremesa-t">
            <header class="menu__head">
              <p class="menu__kicker">Cada mes · Para clientas de la casa</p>
              <h3 class="menu__title" id="sobremesa-t">La sobremesa</h3>
              <p class="menu__para">Cuando tu escaparate ya esté a punto, podemos seguir cuidándolo cada mes. Sin permanencia.</p>
            </header>
            <ul class="menu__platos">{platos}</ul>
            <div class="menu__acciones"><a class="btn btn--yellow" href="#contacto" data-interes="diagnostico" data-track="sobremesa">Lo hablamos en la sobremesa</a></div>
          </article>'''

def carta():
    grupos = ''
    for g in D['carta']:
        platos = ''.join(plato(p['nombre'], p['precio'], p['nota'], desde=p.get('desde'), slug=p['slug']) for p in g['platos'])
        grupos += f'''
              <section class="menu__grupo">
                <h4 class="menu__grupo-t">{esc(g["grupo"])}</h4>
                <div class="menu__body"><ul class="menu__platos">{platos}</ul>{foto(g["ilustracion"], ALT_CARTA[g["ilustracion"]], "menu__foto menu__foto--sm")}</div>
              </section>'''
    return f'''
          <article class="menu menu--carta" id="carta" aria-labelledby="carta-t">
            <header class="menu__head">
              <p class="menu__kicker">A la carta</p>
              <h3 class="menu__title" id="carta-t">La carta de la casa</h3>
            </header>{grupos}
              <section class="menu__grupo menu__grupo--fuera">
                <h4 class="menu__grupo-t">Fuera de carta</h4>
                <p class="menu__fuera"><strong>¿Buscas otra cosa?</strong> Redes, rebranding o visibilidad en IA: pregúntanos y te respondemos en 48 h laborables.</p>
                <a class="btn btn--crimson" href="#contacto" data-interes="otra" data-track="cta-preguntanos">Pregúntanos</a>
              </section>
          </article>'''
ALT_CARTA = {'cafe': 'Ilustración: taza de café humeante', 'camara': 'Ilustración: cámara de fuelle antigua', 'plano': 'Ilustración: plano dibujado a lápiz'}

def datos_js():
    """Lo que necesita el JavaScript (comanda y test): una sola tabla de productos"""
    prod = {}
    for m in D['menus']:
        prod[m['slug']] = dict(nombre=m['nombre'], tipo='menu', num=m['num'], precio=m['precio'], sinFundador=m.get('precioSinFundador'),
                               incluye=m.get('incluye', []), suplementoWeb=m.get('suplementoWeb'))
    for p in D['planes']:
        prod[p['slug']] = dict(nombre=p['nombre'], tipo='plan', precio=p['precio'], mensual=True)
    for g in D['carta']:
        for p in g['platos']:
            prod[p['slug']] = dict(nombre=p['nombre'], tipo='carta', precio=p['precio'], desde=bool(p.get('desde')))
    return json.dumps({'iva': IVA, 'productos': prod}, ensure_ascii=False, separators=(',', ':'))

def jsonld(s):
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
    data = json.loads(m.group(2))
    org = next(x for x in data['@graph'] if 'Organization' in (x['@type'] if isinstance(x['@type'], list) else [x['@type']]))
    org.pop('hasOfferCatalog', None); org.pop('makesOffer', None)
    org['knowsAbout'] = ['Diseño web', 'Fotografía comercial', 'Google Business Profile', 'Google Maps', 'SEO local', 'Pequeños negocios', 'Oficios', 'Pastelerías', 'Peluquerías y estética']
    org['slogan'] = 'Web y fotos para pequeños negocios'
    org['description'] = ('Agencia de Barcelona que hace la web y las fotos de pequeños y medianos negocios (oficios, pastelerías, belleza y comercio de barrio) '
                          'y pone a punto su ficha de Google para que les encuentren y les elijan. Precios cerrados y sin permanencia. '
                          'Fotos en Barcelona y área metropolitana; web y ficha a distancia en toda España.')
    keep = [x for x in data['@graph'] if x.get('@type') not in ('FAQPage', 'Service', 'OfferCatalog')]
    services = []
    for mm in D['menus']:
        services.append({'@type': 'Service', '@id': f'https://agenciasingular.es/#menu-{mm["slug"]}',
            'name': f'Menú {mm["num"]} · {mm["nombre"]}', 'description': f'{mm["para"]}. ' + '. '.join(p[0] for p in mm['platos']) + '.',
            'provider': {'@id': 'https://agenciasingular.es/#agencia'}, 'areaServed': 'ES',
            'offers': {'@type': 'Offer', 'price': f'{mm["precio"]:.2f}', 'priceCurrency': 'EUR',
                       'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': f'{mm["precio"]:.2f}', 'priceCurrency': 'EUR', 'valueAddedTaxIncluded': False},
                       'url': f'https://agenciasingular.es/#menu-{mm["slug"]}'}})
    # FAQPage: solo las preguntas visibles de #faq
    faq = re.search(r'<section[^>]*id="faq".*?</section>', s, re.S).group(0)
    qa = []
    for q, a in re.findall(r'<summary>(.*?)</summary>\s*<div class="answer">(.*?)</div>', faq, re.S):
        txt = lambda h: html.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', h))).strip()
        qa.append({'@type': 'Question', 'name': txt(q), 'acceptedAnswer': {'@type': 'Answer', 'text': txt(a)}})
    faqpage = {'@type': 'FAQPage', '@id': 'https://agenciasingular.es/#faq', 'mainEntity': qa}
    data['@graph'] = keep + services + [faqpage]
    out = json.dumps(data, ensure_ascii=False, indent=2)
    out = '\n'.join('  ' + l for l in out.split('\n'))
    return s[:m.start()] + m.group(1) + '\n' + out + '\n  ' + m.group(3) + s[m.end():]

def put(s, key, content):
    a, b = f'<!-- precios:{key} -->', f'<!-- /precios:{key} -->'
    assert a in s and b in s, key
    i, j = s.index(a) + len(a), s.index(b)
    return s[:i] + content + '\n          ' + s[j:]


# ---------- Carta de cafetería: un servicio por línea, con casilla ----------
def precio_fila(precio, tachado=None, web=None, mensual=False, desde=False):
    if precio is None:
        return '<span class="fila__precio"><b class="fila__sm">Según mercado</b></span>'
    u = ' €/mes' if mensual else ' €'
    pre = '<small>desde</small> ' if desde else ''
    if tachado:
        fund = f'<span data-founder><s>{num(tachado)} €</s> <b>{num(precio)} €</b></span>'
        sinf = f'<span data-web-price hidden><b>{num(web)} €</b></span>' if web else ''
        return f'<span class="fila__precio">{fund}{sinf}<span class="fila__final" data-upgrade-precio hidden></span><small> + IVA</small></span>'
    return f'<span class="fila__precio">{pre}<b>{num(precio)}{u}</b><small> + IVA</small></span>'

def fila(slug, nombre, precio_html, desc='', kicker='', meta='', cls='', modo=None, ident=None):
    k = f'<small class="fila__kicker">{esc(kicker)}</small>' if kicker else ''
    i = f' id="{ident}"' if ident else ''
    md = f' data-modo="{modo}"' if modo else ''
    return (f'<li class="fila{cls}"{i}{md}><label class="fila__linea"><input type="checkbox" data-add-check="{slug}">'
            f'<span class="menu__caja" aria-hidden="true"></span><span class="fila__nombre">{k}<span class="fila__n">{esc(nombre)}</span></span>'
            f'<span class="menu__puntos" aria-hidden="true"></span>{precio_html}</label>{desc}{meta}</li>')

def fila_menu(m, modo=None):
    desc = '<ul class="fila__incluye">' + ''.join(f'<li>{esc(n)}</li>' for n, _ in m['platos']) + '</ul>'
    num_menu = 1 if modo == 'dist' else m['num']
    kicker = f'Menú {num_menu} · {m["para"]}'
    meta = (f'<p class="fila__meta"><span class="fila__sello" data-founder>Precio fundador</span>'
            f'<span><svg class="icon icon--sm" aria-hidden="true"><use href="#i-clock"/></svg>{esc(m["plazo"])}</span></p>')
    dist = next((x for x in D['menus'] if x.get('suplementoWeb')), None)
    if m['num'] == 2 and dist:
        tot = dist['precio'] + dist['suplementoWeb']
        meta += (f'<p class="menu__distancia" data-solo-dist><strong>¿Fuera de Barcelona?</strong> <span>A distancia y con web:</span> '
                 f'<b>{num(tot)} €<small> + IVA</small></b></p>')
    cls = ' fila--destacada' if m['num'] == 2 else ''
    return fila(m['slug'], m['nombre'], precio_fila(m['precio'], m['tachado'], m.get('precioSinFundador')), desc, kicker, meta, cls, modo, f'menu-{m["slug"]}')

def cabecera(titulo, sub, ilus, ident=None):
    i = f' id="{ident}"' if ident else ''
    return (f'<header class="tablon__cab"{i}><figure class="tablon__ilus" aria-hidden="true">{ILUS[ilus]}</figure>'
            f'<div><h3 class="tablon__t">{esc(titulo)}</h3><p class="tablon__sub">{esc(sub)}</p></div></header>')

NOTAS = '<div class="tablon__notas"><p class="tablon__notas-t">Letra pequeña de la casa</p><p class="menus-pie__fundador" data-founder><strong>Precio fundador.</strong> A cambio, nos permites enseñar el antes y el después y compartes las estadísticas de tu ficha durante 60 días.</p><p>Precios para negocios, cerrados para el alcance descrito. IVA (21 %) no incluido; te indicamos el total. Pago 50 % al empezar y 50 % a la entrega. Sin permanencia.</p><p>Los plazos cuentan desde que tenemos lo que necesitamos de ti y dependen de cuándo encaje la sesión de fotos en tu agenda. Cuanto antes nos respondas, antes lo tienes.</p></div>'

def tablon():
    por = {m['num']: m for m in D['menus']}
    carta_f = ''.join(fila(p['slug'], p['nombre'], precio_fila(p['precio'], desde=p.get('desde')),
                           f'<p class="fila__desc">{esc(p["nota"])}</p>' if p.get('nota') else '') for g in D['carta'] for p in g['platos'])
    comanda = ('<div class="fila__comanda" data-comanda hidden><label for="comanda-redes">¿Qué te apetece? Apúntanos tu comanda <small>(opcional)</small></label>'
               '<textarea id="comanda-redes" rows="2" placeholder="Ej.: dos platos a la semana en Instagram, historias los viernes y respuestas a comentarios. Sin picante."></textarea></div>')
    planes = ''.join(fila(p['slug'], p['nombre'], precio_fila(p['precio'], mensual=True),
                          f'<p class="fila__desc">{esc(p["nota"])}</p>' + (comanda if p['precio'] is None else '')) for p in D['planes'])
    izq = (cabecera('Los menús de la casa', 'Todo incluido, a precio cerrado.', 'escaparate')
           + '<ul class="tablon__lista">' + fila_menu(por[1], 'bcn') + fila_menu(por[3], 'dist') + fila_menu(por[2]) + '</ul>'
           + cabecera('La sobremesa', 'Cada mes, sin permanencia.', 'plano', 'sobremesa') + f'<ul class="tablon__lista">{planes}</ul>')
    der = cabecera('La carta de la casa', '¿Solo te apetece un plato?', 'cafe', 'carta') + f'<ul class="tablon__lista">{carta_f}</ul>'
    der += NOTAS
    pie = ('<div class="tablon__pie"><p><strong>¿Buscas otra cosa?</strong> Redes, rebranding o visibilidad en IA: pregúntanos y te respondemos en 48 h laborables.</p>'
           '<a class="btn btn--outline-ink" href="#contacto" data-interes="otra" data-track="cta-preguntanos">Pregúntanos</a>'
           '<a class="btn btn--crimson" href="contratar.html" data-track="tablon-pedir">Hacer mi pedido →</a></div>')
    return ('\n          <div class="tablon">\n            <section class="tablon__col">' + izq + '</section>\n            <section class="tablon__col">'
            + der + pie + '</section>\n          </div>')

# ---------- Portada v2: dos opciones + a distancia + extras (marcador precios:portada) ----------
def pv_precio(m):
    tach = f'<s>{num(m["tachado"])} €</s> ' if m.get('tachado') and not m.get('tachadoTexto') else ''
    fund = (f'<div data-founder><p class="pv-plan__precio">{tach}<b>{num(m["precio"])} €</b><small> + IVA</small></p>'
            f'<p class="pv-plan__total">{num(con_iva(m["precio"]))} € en total, IVA incluido</p></div>')
    if m.get('precioSinFundador'):
        w = m['precioSinFundador']
        fund += (f'<div data-web-price hidden><p class="pv-plan__precio"><b>{num(w)} €</b><small> + IVA</small></p>'
                 f'<p class="pv-plan__total">{num(con_iva(w))} € en total, IVA incluido</p></div>')
    return fund

def pv_plan(m, lista, para, cls=''):
    tag = f'<p class="pv-plan__tag">{esc(m["etiqueta"])}</p>' if m.get('etiqueta') else ''
    items = ''.join(f'<li>{esc(x)}</li>' for x in lista)
    return (f'<article class="pv-plan{cls} reveal" id="menu-{m["slug"]}">{tag}<p class="pv-plan__para">{esc(para)}</p>'
            f'<h3 class="pv-plan__n">{esc(m["nombre"])}</h3>{pv_precio(m)}'
            f'<p class="pv-plan__sello" data-founder>Precio fundador</p>'
            f'<ul class="pv-plan__lista">{items}</ul>'
            f'<p class="pv-plan__plazo"><svg class="icon icon--sm" aria-hidden="true"><use href="#i-clock"/></svg>{esc(m["plazo"])}</p>'
            f'<a class="btn btn--yellow" href="#contacto" data-interes="diagnostico" data-track="cta-diagnostico-{m["slug"]}">Empieza por el diagnóstico gratis</a></article>')

def portada():
    por = {m['num']: m for m in D['menus']}
    ce, en, dist = por[1], por[2], por[3]
    ce_items = [n for n, _ in ce['platos']]
    en_items = [en['platos'][1][0]] + [n for n in ce_items if not n.startswith('Botón de reservar')]
    planes = {p['slug']: p for p in D['planes']}
    carta = {p['slug']: p for g in D['carta'] for p in g['platos']}
    def extra(nombre, precio, nota, desde=False, mensual=False):
        u = ' €/mes' if mensual else ' €'
        pre = 'desde ' if desde else ''
        tot = '' if desde else f'<small>{num(con_iva(precio))}{u} IVA incl.</small>'
        return (f'<li><span class="pv-extra__n">{esc(nombre)}</span><span class="pv-extra__d">{esc(nota)}</span>'
                f'<span class="pv-extra__p">{pre}{num(precio)}{u} + IVA{tot}</span></li>')
    con_web = dist['precio'] + (dist.get('suplementoWeb') or 0)
    f, wc, tr = carta['fotografia'], carta['web-completa'], carta['trastienda']
    pb, ps = planes['plan-basico'], planes['plan-siempre-visible']
    extras = (extra(f['nombre'], f['precio'], 'Solo la sesión: 1 h y 10-12 fotos editadas. En Barcelona y alrededores.')
              + extra(wc['nombre'], wc['precio'], wc['nota'], desde=True)
              + extra(tr['nombre'], tr['precio'], tr['nota'])
              + extra('Cuidado mensual', pb['precio'], f'{pb["nombre"]} ({num(pb["precio"])} €/mes) o {ps["nombre"]} ({num(ps["precio"])} €/mes). Sin permanencia.', mensual=True))
    return ('\n          <div class="pv-planes">'
            + pv_plan(en, en_items, 'No tengo web, o no me gusta la que tengo', ' pv-plan--dest')
            + pv_plan(ce, ce_items, 'Ya tengo web, pero mi ficha está floja')
            + '</div>'
            + f'\n          <div class="pv-dist reveal" id="menu-{dist["slug"]}"><div class="pv-dist__txt"><p class="pv-dist__k">¿Fuera de Barcelona?</p>'
            + '<h3 class="pv-dist__t">Lo hacemos a distancia</h3><p>Sin sesión de fotos: tú las haces con el móvil siguiendo nuestra guía y nosotras las editamos. El resto, igual.</p></div>'
            + f'<ul class="pv-dist__precios"><li><span>Con web nueva</span><b>{num(con_web)} €<small> + IVA</small></b><small>{num(con_iva(con_web))} € en total</small></li>'
            + f'<li><span>Ya tengo web</span><b>{num(dist["precio"])} €<small> + IVA</small></b><small>{num(con_iva(dist["precio"]))} € en total</small></li></ul></div>'
            + '\n          <div class="pv-extras reveal"><h3 class="pv-extras__t">¿Solo necesitas una cosa?</h3>'
            + f'<ul class="pv-extra">{extras}</ul>'
            + '<p class="pv-extras__pie"><a class="text-link" href="contratar.html" data-track="ver-pedido">¿Ya lo tienes claro? Haz tu pedido →</a></p></div>'
            + '\n          <div class="pv-letra"><p data-founder><strong>Precio fundador:</strong> a cambio, nos permites enseñar el antes y el después y compartes las estadísticas de tu ficha durante 60 días. Quedan <span data-founder-left>5</span> plazas.</p>'
            + '<p>Precios para negocios, cerrados para el alcance descrito. Pago 50 % al empezar y 50 % a la entrega. Sin permanencia. '
            + 'El botón de reservas o pedidos se enlaza a lo que ya usas; si tu negocio necesita una herramienta a medida, la presupuestamos aparte después de hablarlo.</p></div>')

if __name__ == '__main__':
    s = open(ROOT + 'index.html').read()
    menus = sorted(D['menus'], key=lambda m: (m['num'] != 2, m['num']))  # en móvil, el Menú 2 primero
    if '<!-- precios:portada -->' in s:
        s = put(s, 'portada', portada())
    else:
        s = put(s, 'menus', tablon())
        s = put(s, 'sobremesa', '')
        s = put(s, 'carta', '')
    s = re.sub(r'<script type="application/json" id="precios-data">.*?</script>',
               f'<script type="application/json" id="precios-data">{datos_js()}</script>', s, flags=re.S)
    s = jsonld(s)
    open(ROOT + 'index.html', 'w').write(s)
    print('ok')
