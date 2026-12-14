import os,sys
OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
T="#261f14"
STYLE=f"""<style>
.t{{stroke:{T};stroke-width:3;stroke-linejoin:round;stroke-linecap:round}}
.c{{fill:#EBE7D0}}.w{{fill:#f7f3e3}}.p{{fill:#2c4763}}.r{{fill:#bf2f5a}}.m{{fill:#fab419}}.n{{fill:none}}.k{{fill:{T}}}.o{{fill:#ed5921}}
.lbl{{font-family:"Courier New",Courier,monospace;font-weight:700;font-size:19px;letter-spacing:.04em;fill:{T};stroke:none;text-anchor:middle}}
.big{{font-size:17px}}
[class*="a-"]{{transform-box:fill-box;transform-origin:center}}
.a-pop{{animation:pop 2.4s ease-in-out infinite}}
.a-brillo{{animation:brillo 2.4s ease-in-out infinite}}
.a-pasos{{animation:pasos 1.6s steps(1) infinite}}
.a-pasos2{{animation:pasos 1.6s steps(1) infinite;animation-delay:.8s}}
.a-rayo{{animation:rayo 1.8s ease-in-out infinite}}
.a-latido{{animation:latido 1.4s ease-in-out infinite}}
.a-baja{{animation:baja 2s ease-in-out infinite}}
.a-limpia{{animation:limpia 2.2s ease-in-out infinite}}
.a-tick{{animation:tick 4.8s ease-out infinite;opacity:0}}
@keyframes pop{{0%,100%{{transform:scale(1) rotate(-6deg)}}50%{{transform:scale(1.12) rotate(6deg)}}}}
@keyframes brillo{{0%,100%{{opacity:.2;transform:scale(.6)}}50%{{opacity:1;transform:scale(1.1)}}}}
@keyframes pasos{{0%{{opacity:1}}50%{{opacity:.15}}}}
@keyframes rayo{{0%,100%{{opacity:.35}}50%{{opacity:1}}}}
@keyframes latido{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.18)}}}}
@keyframes baja{{0%,100%{{transform:translateY(-10px)}}50%{{transform:translateY(10px)}}}}
@keyframes limpia{{0%,100%{{transform:translateX(-14px) rotate(-8deg)}}50%{{transform:translateX(14px) rotate(8deg)}}}}
@keyframes tick{{0%,8%{{opacity:0;transform:scale(.3)}}16%,100%{{opacity:1;transform:scale(1)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important}}}}
</style>"""
def svg(name,w,h,body,title):
    _svg(name,w,h,body,title,STYLE,OUT)
    # Copia quieta (sin animación) para las portadas del quiosco
    quieta=STYLE.replace('</style>','*{animation:none!important;opacity:1!important}</style>')
    _svg(name,w,h,body,title,quieta,os.path.join(OUT,'quietas'))
def _svg(name,w,h,body,title,STYLE,OUT):
    os.makedirs(OUT,exist_ok=True)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>{STYLE}<g class="t">{body}</g></svg>'
    open(os.path.join(OUT,name),'w').write(s)

def panel(x,y,w,h,cls="w"):  # tarjeta con sombra dura
    return f'<rect class="k" x="{x+6}" y="{y+6}" width="{w}" height="{h}"/><rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"/>'
def ok(x,y):  # sello amarillo con visto
    return f'<g class="a-pop"><circle class="m" cx="{x}" cy="{y}" r="20"/><path class="n" d="M{x-9} {y} l6 7 l12 -14" stroke-width="4"/></g>'
def ko(x,y):
    return f'<g><circle class="r" cx="{x}" cy="{y}" r="20"/><path class="n" d="M{x-8} {y-8} l16 16 M{x+8} {y-8} l-16 16" stroke="#EBE7D0" stroke-width="4"/></g>'
def lbl(x,y,t,cls="lbl"): return f'<text class="{cls}" x="{x}" y="{y}">{t}</text>'
def tarta(cx,base,s=1.0,blur=False,sil=False):
    # tarta de dos pisos con cereza, vista lateral
    f=lambda c: "k" if sil else c
    g=f'<g{" filter=\"url(#bl)\"" if blur else ""}>'
    g+=f'<ellipse class="{f("c")}" cx="{cx}" cy="{base}" rx="{70*s}" ry="{10*s}"/>'
    g+=f'<rect class="{f("r")}" x="{cx-50*s}" y="{base-48*s}" width="{100*s}" height="{44*s}"/>'
    g+=f'<path class="{f("c")}" d="M{cx-50*s} {base-48*s} h{100*s} v{10*s} q-{12*s} {10*s} -{25*s} 0 q-{12*s} {10*s} -{25*s} 0 q-{12*s} {10*s} -{25*s} 0 q-{12*s} {10*s} -{25*s} 0z"/>'
    g+=f'<rect class="{f("m")}" x="{cx-30*s}" y="{base-80*s}" width="{60*s}" height="{32*s}"/>'
    g+=f'<circle class="{f("r")}" cx="{cx}" cy="{base-89*s}" r="{8*s}"/><path class="n" d="M{cx} {base-97*s} q{4*s} -{10*s} {12*s} -{12*s}"/>'
    return g+'</g>'
def movil(x,y,w,h,rot=0,screen="p"):
    return f'<g transform="rotate({rot} {x+w/2} {y+h/2})"><rect class="k" x="{x}" y="{y}" width="{w}" height="{h}" rx="{min(w,h)*.16}"/><rect class="{screen}" x="{x+4}" y="{y+4}" width="{w-8}" height="{h-8}" rx="{min(w,h)*.12}"/></g>'
BLUR='<defs><filter id="bl" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4"/></filter></defs>'

# 1 · LENTE
b=BLUR+panel(20,20,250,230)+panel(370,20,250,230)
b+=tarta(145,200,1,blur=True)
b+='<g opacity=".55" stroke="none"><ellipse class="c" cx="110" cy="110" rx="46" ry="30"/><ellipse class="c" cx="185" cy="150" rx="40" ry="26"/></g>'
b+='<g class="n" stroke-width="2" opacity=".6"><path d="M90 160q20-18 40 0M86 168q24-22 48 0M82 176q28-26 56 0"/></g>'
b+=tarta(495,200,1)
b+='<polygon class="m a-brillo" points="560,60 564,70 575,71 567,78 569,89 560,83 551,89 553,78 545,71 556,70" stroke-width="2"/>'
b+='<polygon class="m a-brillo" points="420,90 423,97 431,98 425,103 427,111 420,107 413,111 415,103 409,98 417,97" stroke-width="2" style="animation-delay:.8s"/>'
b+=ko(250,40)+ok(600,40)
# trapo limpiando
b+='<g class="a-limpia"><path class="r" d="M292 118 q20 -14 42 -2 q8 18 -4 34 q-22 8 -40 -4 q-8 -14 2 -28z"/><path class="n" d="M300 128 q14 -6 28 2M298 140 q16 -6 30 2" stroke-width="2" stroke="#EBE7D0"/></g>'
b+='<path class="n" d="M296 180 h50 m-12 -10 l12 10 l-12 10" stroke-width="3"/>'
b+=lbl(145,278,"LENTE SUCIA")+lbl(495,278,"LENTE LIMPIA")
svg("lente.svg",640,290,b,"La misma foto con la lente sucia sale borrosa y con niebla; con la lente limpia sale nítida")

# 2 · LUZ (vista desde arriba)
def planta(x,ventana_lado,okk):
    g=panel(x,20,260,250,"w")
    if ventana_lado:  # ventana en la pared izquierda
        g+=f'<rect class="p" x="{x-4}" y="70" width="18" height="120"/><path class="n" d="M{x+5} 70v120M{x-4} 130h18" stroke="#EBE7D0" stroke-width="2"/>'
        g+=''.join(f'<path class="n a-rayo" d="M{x+26} {y} h70" stroke="#fab419" stroke-width="5" style="animation-delay:{i*.25}s"/>' for i,y in enumerate((90,115,140,165)))
        g+=f'<circle class="r" cx="{x+150}" cy="128" r="26"/><circle class="c" cx="{x+150}" cy="128" r="12"/>'
        g+=f'<path class="k" d="M{x+176} 128 a26 26 0 0 0 -8 -18 a26 26 0 0 1 0 36 a26 26 0 0 0 8 -18z" opacity=".35" stroke="none"/>'
        g+=movil(x+136,205,28,46,0,"p")+f'<path class="n" d="M{x+150} 200 v-38" stroke-dasharray="4 6" stroke-width="2"/>'
    else:  # ventana detrás del sujeto
        g+=f'<rect class="p" x="{x+70}" y="16" width="120" height="18"/><path class="n" d="M{x+70} 25h120M{x+130} 16v18" stroke="#EBE7D0" stroke-width="2"/>'
        g+=''.join(f'<path class="n a-rayo" d="M{xx} 44 v40" stroke="#fab419" stroke-width="5" style="animation-delay:{i*.25}s"/>' for i,xx in enumerate((x+92,x+118,x+144,x+170)))
        g+=f'<circle class="k" cx="{x+130}" cy="128" r="26"/>'
        g+=movil(x+116,205,28,46,0,"p")+f'<path class="n" d="M{x+130} 200 v-38" stroke-dasharray="4 6" stroke-width="2"/>'
    return g
b=planta(20,True,True)+planta(360,False,False)
b+=ok(270,40)+ko(610,40)
# miniatura del resultado
b+=panel(200,170,64,64,"c")+tarta(232,224,.38)
b+=panel(540,170,64,64,"c")+tarta(572,224,.38,sil=True)
b+=lbl(150,300,"VENTANA DE LADO")+lbl(490,300,"VENTANA DETRÁS")
svg("luz.svg",640,315,b,"Vista desde arriba: con la ventana a un lado, el producto sale iluminado; con la ventana detrás, sale una silueta oscura")

# 3 · ZOOM
b=BLUR+panel(20,20,250,230)+panel(370,20,250,230)
b+=movil(70,40,150,190,0,"c")
# tarta pixelada
pix=''
import random; random.seed(3)
cols=["r","m","c","r","m"]
for i in range(6):
    for j in range(5):
        pix+=f'<rect class="{cols[(i+j)%5]}" x="{100+i*15}" y="{90+j*15}" width="15" height="15" stroke-width="1.5"/>'
b+=pix
# dedos pellizcando
b+='<g><path class="c" d="M196 214 q-10 -30 -4 -50 q6 -8 12 0 l4 30" stroke-width="3"/><path class="c" d="M214 218 q4 -36 18 -54 q8 -4 10 6 l-12 44" stroke-width="3"/><path class="n" d="M186 150 l-18 -18 m0 10 v-10 h10 M244 150 l18 -18 m0 10 v-10 h-10" stroke-width="2.5"/></g>'
b+=movil(400,70,90,130,0,"c")+tarta(445,175,.6)
# huellas de pasos
def pie(x,y,cls):
    return f'<g class="{cls}"><ellipse class="p" cx="{x}" cy="{y}" rx="9" ry="15" stroke-width="2"/><ellipse class="p" cx="{x}" cy="{y-24}" rx="7" ry="6" stroke-width="2"/></g>'
b+=pie(560,215,"a-pasos")+pie(585,180,"a-pasos2")+pie(560,145,"a-pasos")+pie(585,110,"a-pasos2")
b+='<path class="n" d="M530 230 v-150 m-8 10 l8 -10 l8 10" stroke-width="2.5" stroke-dasharray="5 6"/>'
b+=ko(250,40)+ok(600,40)
b+=lbl(145,278,"ZOOM CON LOS DEDOS")+lbl(495,278,"ACÉRCATE TÚ")
svg("zoom.svg",640,290,b,"Con zoom de pellizco la foto se pixela; acercándote andando sale nítida")

# 4 · ÁNGULOS (vista lateral)
b=panel(20,20,600,280,"w")
b+='<path class="n" d="M60 260 h520" stroke-width="4"/><path class="n" d="M110 260 v30 M530 260 v30" stroke-width="4"/>'
b+=tarta(320,258,1)
b+=movil(290,40,60,22,0,"p")+'<path class="n" d="M320 66 v84" stroke-dasharray="4 6" stroke-width="2"/>'
b+=lbl(190,57,"DESDE ARRIBA")+ok(385,51)
b+=movil(150,108,24,52,-45,"p")+'<path class="n" d="M180 156 L255 200" stroke-dasharray="4 6" stroke-width="2"/>'
b+=lbl(108,210,"A TRES")+lbl(108,228,"CUARTOS")+ok(108,175)
b+=movil(520,176,22,52,0,"r")+'<path class="n" d="M512 202 H400" stroke-dasharray="4 6" stroke-width="2"/>'
b+=lbl(540,112,"DE FRENTE")+lbl(540,130,"QUEDA PLANA")+'<g><circle class="c" cx="540" cy="76" r="16"/><path class="n" d="M532 76h16" stroke-width="3"/></g>'
svg("angulos.svg",640,320,b,"Vista lateral: el móvil desde arriba y a tres cuartos sacan bien el producto; de frente queda plano")

# 5 · CUADRÍCULA Y ENFOQUE
b=movil(60,30,520,270,0,"c")
b+='<rect class="w" x="72" y="42" width="496" height="246" rx="22" stroke="none"/>'
b+=tarta(402,250,1.05)
b+='<g class="n" stroke="#2c4763" stroke-width="2" stroke-dasharray="6 5"><path d="M237 42v246M403 42v246M72 124h496M72 206h496"/></g>'
b+='<g class="a-latido"><circle class="n" cx="403" cy="206" r="16" stroke="#bf2f5a" stroke-width="4"/></g>'
# recuadro de enfoque + sol
b+='<rect class="n" x="370" y="160" width="66" height="66" stroke="#fab419" stroke-width="4"/>'
b+='<g class="a-baja"><circle class="m" cx="460" cy="180" r="9" stroke-width="2.5"/><path class="n" d="M460 164v-5M460 196v5M444 180h-5M476 180h5M449 169l-4-4M471 169l4-4M449 191l-4 4M471 191l4 4" stroke-width="2.5"/></g>'
b+='<path class="n" d="M460 140 v80" stroke="#fab419" stroke-width="3"/>'
# dedo tocando
b+='<path class="c" d="M330 300 v-58 a10 10 0 0 1 20 0 v34 l18 6 c8 3 10 10 8 18 l-4 14" stroke-width="3"/>'
b+=lbl(155,90,"CUADRÍCULA")+lbl(480,110,"BAJA EL SOL")+lbl(170,250,"TOCA DONDE")+lbl(170,270,"QUIERES ENFOQUE")
svg("cuadricula.svg",640,320,b,"Pantalla del móvil con la cuadrícula: el producto va en un cruce de líneas; tocas para enfocar y bajas el sol para que no se queme")

# 6 · LAS FOTOS QUE NECESITAS
def pola(x,y,inner,label,i):
    g=f'<g transform="rotate({(-3,2,-2,3,-2,2)[i]} {x+85} {y+90})">'+panel(x,y,170,170,"w")+f'<rect class="c" x="{x+12}" y="{y+12}" width="146" height="112"/>'+inner+lbl(x+85,y+152,label)
    g+=f'<g class="a-tick" style="animation-delay:{i*.5}s"><circle class="m" cx="{x+160}" cy="{y+12}" r="15"/><path class="n" d="M{x+153} {y+12} l5 5 l9 -10" stroke-width="3.5"/></g></g>'
    return g
def at(x,y,s): return f'<g transform="translate({x} {y}) scale({s})">'
fach=at(24,26,1)+'<rect class="c" x="20" y="34" width="106" height="64"/><path class="r" d="M14 34 h118 l-8 -18 h-102z"/><path class="n" d="M30 22 l-6 12 M50 22 l-4 12 M70 22 v12 M90 22 l4 12 M110 22 l6 12" stroke-width="2"/><rect class="p" x="34" y="52" width="40" height="34"/><rect class="m" x="86" y="48" width="26" height="50"/></g>'
inte=at(24,26,1)+'<path class="n" d="M14 40 h50 M14 64 h50" stroke-width="4"/><rect class="r" x="20" y="26" width="10" height="14" stroke-width="2"/><rect class="m" x="36" y="30" width="10" height="10" stroke-width="2"/><rect class="p" x="24" y="52" width="14" height="12" stroke-width="2"/><path class="m" d="M80 60 h40 v10 h-40z"/><path class="n" d="M84 70 v28 M116 70 v28 M84 60 v-30 h12" stroke-width="3"/><path class="n" d="M8 98h132" stroke-width="3"/></g>'
tu=at(24,26,1)+'<circle class="c" cx="72" cy="36" r="18"/><path class="k" d="M54 34 q4 -22 18 -20 q16 -2 18 20 q-8 -10 -18 -8 q-10 -2 -18 8z"/><path class="r" d="M36 98 q4 -40 36 -42 q32 2 36 42z"/><path class="c" d="M58 62 h28 v36 h-28z" stroke-width="2.5"/></g>'
manos=at(24,26,1)+'<path class="c" d="M30 98 l18 -40 q6 -10 14 -4 l6 10 l20 -6 q8 -2 8 6 l-24 18 l-12 16z"/><path class="n" d="M88 52 l30 -32" stroke-width="4"/><path class="m" d="M112 26 q14 -14 20 -4 q-2 12 -18 10z" stroke-width="2.5"/></g>'
prod=at(10,8,1)+tarta(87,112,.75)+'</g>'
det=at(24,26,1)+'<circle class="c" cx="62" cy="50" r="30" stroke-width="4"/><circle class="m" cx="62" cy="50" r="12" stroke-width="2.5"/><path class="n" d="M84 72 l26 26" stroke-width="8"/></g>'
b=''
items=[(fach,"FACHADA"),(inte,"INTERIOR"),(tu,"TÚ TRABAJANDO"),(manos,"LAS MANOS"),(prod,"TU ESTRELLA"),(det,"UN DETALLE")]
for i,(inner,lab) in enumerate(items):
    x=20+(i%3)*205; y=22+(i//3)*212
    b+=pola(x,y,inner.replace(at(24,26,1),at(x+12,y+12,1)).replace(at(10,8,1),at(x,y,1)),lab,i)
svg("fotos-que-necesitas.svg",640,430,b,"Las seis fotos que necesita tu negocio: fachada, interior, tú trabajando, las manos, tu producto estrella y un detalle")

# 7 · EDITAR SIN FILTROS
def escena(x,y,filtro=False):
    g=f'<rect class="c" x="{x}" y="{y}" width="190" height="150"/>'
    g+=f'<rect class="c" x="{x+30}" y="{y+50}" width="130" height="100"/><path class="r" d="M{x+22} {y+50} h146 l-10 -22 h-126z"/><rect class="p" x="{x+44}" y="{y+72}" width="50" height="50"/><rect class="m" x="{x+108}" y="{y+70}" width="34" height="80"/>'
    if filtro: g+=f'<rect class="o" x="{x}" y="{y}" width="190" height="150" opacity=".55" stroke="none"/><rect x="{x}" y="{y}" width="190" height="150" fill="#bf2f5a" opacity=".25" stroke="none"/>'
    return g
b=panel(20,30,250,220)+f'<g transform="rotate(-8 145 135)">'+escena(50,60,True)+'<rect class="n" x="50" y="60" width="190" height="150"/></g>'
b+=panel(370,30,250,220)+escena(400,60)+'<rect class="n" x="400" y="60" width="190" height="150"/>'
b+='<path class="n" d="M290 140 h60 m-14 -12 l14 12 l-14 12" stroke-width="4"/>'
b+=ko(250,46)+ok(600,46)
b+=lbl(145,278,"TORCIDA Y CON FILTRO")+lbl(495,278,"RECTA Y TAL CUAL")
svg("editar.svg",640,290,b,"Antes: foto torcida y con un filtro naranja. Después: enderezada, recortada y con sus colores reales")
