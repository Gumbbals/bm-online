"""Gera os 8 spreads de amostra da identidade 2.0 (GUIA, seção 8).

Uso: python3 motor/amostras.py   (a partir de docs/v2)
Saída: amostras/amostras.html, amostras/amostras.pdf, amostras/spread_N.png, amostras/medidas.json
As artes vêm de /mnt/user-data/uploads/Downloads (computador do autor) e da pasta do projeto.
"""
import html, json, math, os, random, re, sys
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
import pyphen

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))     # docs/v2
MOTOR = os.path.join(BASE, 'motor')
OUT = os.path.join(BASE, 'amostras')
IMG = os.path.join(OUT, 'img')
DL = '/mnt/user-data/uploads/Downloads'
os.makedirs(IMG, exist_ok=True)
HY = pyphen.Pyphen(lang='pt_BR', left=2, right=3)

# ------------------------------------------------------------------ texto
SELO = '\x01'
def hy(t):
    return re.sub(r"[A-Za-zÀ-ÖØ-öø-ÿ]{7,}", lambda m: HY.inserted(m.group(0), hyphen='\u00ad'), t)

def fmt(s, hyph=True):
    s = re.sub(r'\\([\[\]*_&#+-])', r'\1', s)                       # escapes do Markdown exportado
    s = re.sub(r'\[Adaptação(?::[^\]]*)?\]', SELO, s)                  # a explicação vai para Notas de Adaptação
    s = re.sub(r'(?<![\w\d])-(\d)', '−\\1', s)                            # sinal de menos tipográfico
    s = re.sub(r'(^|[\s(\[—–])"', '\\1“', s); s = s.replace('"', '”')    # aspas tipográficas
    s = html.escape(s, quote=False)
    s = re.sub(r'\b(Seq\.|Cap\.|p\.|pp\.|Sequência|Sequências|Grau|Tabela|Volume|dificuldade)\s(\d)', '\\1\u00a0\\2', s)
    s = re.sub(r'(\d)\s(metros|m|km|kg|t|pontos?|dados?|sucessos?|minutos?|horas?)\b', '\\1\u00a0\\2', s)
    s = re.sub(r'\s([+−-])\s(\d)', ' \\1\u202f\\2', s)
    if hyph:
        parts = re.split(r'(\*\*.+?\*\*)', s)
        s = ''.join(p if p.startswith('**') else hy(p) for p in parts)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'([^\s<>]*)\s*' + SELO, lambda m: f'<span class="preso">{m.group(1)}<span class="selo-adapt">adaptado</span></span>', s)
    return s

def esc(t):
    return html.escape(t, quote=False)

def P(t, cls=''):
    if t.rstrip().endswith(':') and len(t) < 420:
        cls = (cls + ' introduz').strip()   # anda junto com a tabela ou lista que apresenta
    c = f' class="{cls}"' if cls else ''
    return f'<p{c}>{fmt(t)}</p>'

def UL(items, cls='lista'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{fmt(i)}</li>' for i in items) + '</ul>'

def OL(items):
    return '<ol class="lista">' + ''.join(f'<li>{fmt(i)}</li>' for i in items) + '</ol>'

def H3(t):
    return f'<h3>{esc(t)}</h3>'

def tabela(num, titulo, cab, linhas, cls='', larguras=None, centro=()):
    cg = ''
    if larguras:
        cg = '<colgroup>' + ''.join(f'<col style="width:{w}">' for w in larguras) + '</colgroup>'
    th = ''.join(f'<th class="{"num" if i in centro else ""}">{esc(c)}</th>' for i, c in enumerate(cab))
    tr = ''.join('<tr>' + ''.join(f'<td class="{"num" if i in centro else ""}">{fmt(c)}</td>' for i, c in enumerate(l)) + '</tr>' for l in linhas)
    return (f'<div class="tabela {cls}"><div class="legenda"><span class="num">Tabela {num}</span> · {esc(titulo)}</div>'
            f'<table>{cg}<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>')

# ------------------------------------------------------------------ SVG
def ico(tipo, cor):
    if tipo == 'dado':
        return (f'<svg viewBox="0 0 20 20"><path d="M10 1.5 18.2 8.2 10 18.5 1.8 8.2Z" fill="none" stroke="{cor}" stroke-width="1.3"/>'
                f'<path d="M1.8 8.2 10 11 18.2 8.2M10 11V18.5M10 1.5 6 9.6M10 1.5 14 9.6" fill="none" stroke="{cor}" stroke-width=".8"/></svg>')
    if tipo == 'lanterna':
        return (f'<svg viewBox="0 0 20 20"><path d="M7 4h6M10 1.5V4M6.5 5.5h7l-1 10h-5z" fill="none" stroke="{cor}" stroke-width="1.2"/>'
                f'<path d="M6 17h8" stroke="{cor}" stroke-width="1.4"/><circle cx="10" cy="10.5" r="2" fill="{cor}"/></svg>')
    if tipo == 'alerta':
        return (f'<svg viewBox="0 0 20 20"><path d="M10 1.5 18.5 10 10 18.5 1.5 10Z" fill="none" stroke="{cor}" stroke-width="1.3"/>'
                f'<path d="M10 5.6v6" stroke="{cor}" stroke-width="1.8"/><circle cx="10" cy="14.2" r="1.1" fill="{cor}"/></svg>')
    if tipo == 'relogio':
        return (f'<svg viewBox="0 0 20 20"><circle cx="10" cy="10" r="8.3" fill="none" stroke="{cor}" stroke-width="1.2"/>'
                f'<path d="M10 4.5V10l3.6 2.4" fill="none" stroke="{cor}" stroke-width="1.3"/></svg>')
    return ''

BOX = {'na-mesa': ('Na Mesa', 'dado', '#2C2A5E'), 'nota': ('Nota do Narrador', 'lanterna', '#7A5E2A'),
       'erro': ('Erro Comum', 'alerta', '#A2122A'), 'ref': ('Referência Rápida', 'relogio', '#D9BC7C')}

def box(tipo, corpo, sub=''):
    nome, ic, cor = BOX[tipo]
    s = f' <b>· {esc(sub)}</b>' if sub else ''
    return f'<div class="box {tipo}"><div class="rotulo">{ico(ic, cor)}<span>{nome}{s}</span></div>{corpo}</div>'

ROM = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']

def mostrador(cor='#2C2A5E', numerais=True, ponteiros=True, fino=1.0, opac=1.0, fundo='none'):
    g = [f'<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" style="opacity:{opac}">',
         f'<circle cx="50" cy="50" r="47" fill="{fundo}" stroke="{cor}" stroke-width="{1.4*fino}"/>',
         f'<circle cx="50" cy="50" r="43.5" fill="none" stroke="{cor}" stroke-width="{0.5*fino}"/>']
    for i in range(60):
        a = math.radians(i * 6)
        r1 = 43.5; r2 = 40.5 if i % 5 == 0 else 42
        g.append(f'<line x1="{50+r1*math.sin(a):.2f}" y1="{50-r1*math.cos(a):.2f}" x2="{50+r2*math.sin(a):.2f}" y2="{50-r2*math.cos(a):.2f}" stroke="{cor}" stroke-width="{(0.9 if i%5==0 else 0.35)*fino}"/>')
    if numerais:
        for i, n in enumerate(ROM):
            a = math.radians(i * 30)
            x, y = 50 + 33.5 * math.sin(a), 50 - 33.5 * math.cos(a)
            g.append(f'<text x="{x:.2f}" y="{y+2.6:.2f}" font-family="Cinzel" font-size="7.2" text-anchor="middle" fill="{cor}">{n}</text>')
    if ponteiros:
        g.append(f'<path d="M50 50 L50 16" stroke="{cor}" stroke-width="{1.1*fino}"/><path d="M50 50 L71 61" stroke="{cor}" stroke-width="{1.6*fino}"/>'
                 f'<circle cx="50" cy="50" r="2.2" fill="{cor}"/>')
    g.append('</svg>')
    return ''.join(g)

def mostrador_seq(cor='#2C2A5E'):
    g = ['<svg viewBox="0 0 100 100">', f'<circle cx="50" cy="50" r="46" fill="#F6F5F9" stroke="{cor}" stroke-width="3"/>',
         f'<circle cx="50" cy="50" r="39" fill="none" stroke="#B08C4A" stroke-width="1.4"/>']
    for i in range(12):
        a = math.radians(i * 30)
        g.append(f'<line x1="{50+46*math.sin(a):.2f}" y1="{50-46*math.cos(a):.2f}" x2="{50+41*math.sin(a):.2f}" y2="{50-41*math.cos(a):.2f}" stroke="{cor}" stroke-width="2"/>')
    g.append('</svg>')
    return ''.join(g)

def filete(cor='#B08C4A', w=172):
    m = w / 2
    return (f'<svg class="filete" viewBox="0 0 {w} 3.4" preserveAspectRatio="none" style="width:{w}mm">'
            f'<line x1="0" y1="1.7" x2="{m-3.2}" y2="1.7" stroke="{cor}" stroke-width=".25"/>'
            f'<line x1="{m+3.2}" y1="1.7" x2="{w}" y2="1.7" stroke="{cor}" stroke-width=".25"/>'
            f'<path d="M{m} .2 {m+1.5} 1.7 {m} 3.2 {m-1.5} 1.7Z" fill="{cor}"/></svg>')

def ceu(w, h, n, seed, fundo='#0A090F', livre=()):
    rnd = random.Random(seed)
    g = [f'<svg class="ceu" viewBox="0 0 {w} {h}" preserveAspectRatio="none" xmlns="http://www.w3.org/2000/svg">',
         f'<rect width="{w}" height="{h}" fill="{fundo}"/>',
         f'<defs><radialGradient id="neb{seed}" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2C2A5E" stop-opacity=".55"/>'
         f'<stop offset="1" stop-color="#2C2A5E" stop-opacity="0"/></radialGradient></defs>',
         f'<ellipse cx="{w*0.7}" cy="{h*0.62}" rx="{w*0.55}" ry="{h*0.22}" fill="url(#neb{seed})"/>',
         f'<ellipse cx="{w*0.2}" cy="{h*0.85}" rx="{w*0.45}" ry="{h*0.18}" fill="url(#neb{seed})"/>']
    dentro = lambda x, y: any(a <= x <= a + c and b <= y <= b + d for a, b, c, d in livre)
    for _ in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if dentro(x, y):
            continue
        r = rnd.choice([.12, .12, .16, .2, .26, .34])
        o = rnd.uniform(.35, .95)
        g.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="#ECEAF4" opacity="{o:.2f}"/>')
    for _ in range(max(3, n // 70)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        if dentro(x, y):
            continue
        g.append(f'<path d="M{x-1.4:.2f} {y:.2f}H{x+1.4:.2f}M{x:.2f} {y-1.4:.2f}V{y+1.4:.2f}" stroke="#D9BC7C" stroke-width=".14" opacity=".8"/>'
                 f'<circle cx="{x:.2f}" cy="{y:.2f}" r=".32" fill="#F4E7C6"/>')
    g.append('</svg>')
    return ''.join(g)

def nevoa_svg(w, h, seed, cor='#B9B5C6', opac=.5, n=9):
    rnd = random.Random(seed)
    g = [f'<svg viewBox="0 0 {w} {h}" preserveAspectRatio="none" style="position:absolute;left:0;width:{w}mm;height:{h}mm;pointer-events:none"><defs>'
         f'<radialGradient id="nv{seed}"><stop offset="0" stop-color="{cor}" stop-opacity="{opac}"/><stop offset="1" stop-color="{cor}" stop-opacity="0"/></radialGradient></defs>']
    for i in range(n):
        g.append(f'<ellipse cx="{rnd.uniform(-10, w+10):.1f}" cy="{rnd.uniform(h*0.25, h*0.8):.1f}" rx="{rnd.uniform(35, 70):.1f}" ry="{rnd.uniform(7, 15):.1f}" fill="url(#nv{seed})"/>')
    g.append('</svg>')
    return ''.join(g)

def selo_lacre(txt, d=30):
    pts = []
    for i in range(181):
        a = 2 * math.pi * i / 180
        r = 46 + 2.2 * math.sin(14 * a) + 1.3 * math.sin(5 * a + 1)
        pts.append(f'{50+r*math.cos(a):.2f},{50+r*math.sin(a):.2f}')
    return (f'<svg viewBox="0 0 100 100" style="width:{d}mm;height:{d}mm"><defs><radialGradient id="lac" cx="40%" cy="35%" r="70%">'
            '<stop offset="0" stop-color="#C02A3F"/><stop offset=".7" stop-color="#A2122A"/><stop offset="1" stop-color="#6E0A1B"/></radialGradient></defs>'
            f'<polygon points="{" ".join(pts)}" fill="url(#lac)"/>'
            '<circle cx="50" cy="50" r="34" fill="none" stroke="#F2C9CF" stroke-opacity=".45" stroke-width="1.4"/>'
            '<circle cx="50" cy="50" r="30" fill="none" stroke="#5A0614" stroke-opacity=".5" stroke-width="1"/>'
            '<text x="50" y="45" text-anchor="middle" font-family="IM Fell SC" font-size="9" fill="#F7DDE1" letter-spacing=".5">Grau</text>'
            f'<text x="50" y="68" text-anchor="middle" font-family="Cinzel Decorative" font-weight="700" font-size="24" fill="#FBEFF1">{txt}</text></svg>')

def sigilo(cor, px):
    s = open(os.path.join(MOTOR, 'Tolo_branco.svg')).read().replace('#FFFFFF', cor)
    return s.replace('<svg ', f'<svg style="width:{px}mm;height:{px}mm" ', 1)

# ------------------------------------------------------------------ imagens
def prep(src, nome, crop=None, alvo_px=None, sat=.92, contraste=1.04, vinheta=0.0, fundo=None, pluma=0, sombra=None, pluma_zona=None):
    """Recorte, cor e nitidez clássicos (GUIA 7.4). crop em frações (l,t,r,b) ou em pixels (inteiros).
    fundo: cor sobre a qual se assenta uma arte recortada (PNG com transparência), como numa página.
    pluma: suaviza a borda da transparência (px). sombra: (x0, x1, y0, y1, desce, força), em px do original:
    escurece para a cor do fundo a faixa da borda: mais forte em x0, nula em x1 e 150 px à esquerda de x0, sumindo de y1 a y1+desce.
    pluma_zona: (x0, x1, y0, y1, px), pluma mais larga só nessa faixa, com transição de 80 px nas bordas da faixa."""
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA')
        if pluma:
            a0 = im.getchannel('A')
            a = a0.filter(ImageFilter.MinFilter(2 * (pluma // 2) + 1)).filter(ImageFilter.GaussianBlur(pluma))
            if pluma_zona:
                import numpy as np
                zx0, zx1, zy0, zy1, zp = pluma_zona
                forte = a0.filter(ImageFilter.MinFilter(2 * (zp // 2) + 1)).filter(ImageFilter.GaussianBlur(zp))
                Wz, Hz = a0.size
                rx = np.clip(np.minimum(np.arange(Wz) - zx0, zx1 - np.arange(Wz)) / 80, 0, 1)
                ry = np.clip(np.minimum(np.arange(Hz) - zy0, zy1 - np.arange(Hz)) / 80, 0, 1)
                w = np.outer(ry, rx)
                a = Image.fromarray((np.asarray(a, float) * (1 - w) + np.asarray(forte, float) * w).round().astype('uint8'), 'L')
            im.putalpha(a)
        base = Image.new('RGBA', im.size, fundo or (10, 9, 15))
        im = Image.alpha_composite(base, im)
    im = im.convert('RGB')
    if sombra:
        import numpy as np
        x0, x1, y0, y1, desce, forca = sombra
        W0, H0 = im.size
        xa = np.arange(W0)   # força plena de x0−150 a x0 (a névoa mais à esquerda fica) e rampa até x1
        xs = np.minimum(np.clip((xa - (x0 - 190)) / 40, 0, 1), np.clip((x1 - xa) / (x1 - x0), 0, 1))
        ys = np.where(np.arange(H0) < y0, 0, np.clip(1 - (np.arange(H0) - y1) / desce, 0, 1))
        m = (np.outer(ys, xs) * forca * 255).astype('uint8')
        escuro = Image.new('RGB', im.size, fundo or (10, 9, 15))
        im = Image.composite(escuro, im, Image.fromarray(m, 'L'))
    W, H = im.size
    if crop:
        l, t, r, b = crop
        if all(isinstance(v, int) for v in crop):
            im = im.crop((l, t, r, b))
        else:
            im = im.crop((round(l * W), round(t * H), round(r * W), round(b * H)))
    if alvo_px and max(im.size) > alvo_px:
        k = alvo_px / max(im.size)
        im = im.resize((round(im.size[0] * k), round(im.size[1] * k)), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(sat)
    im = ImageEnhance.Contrast(im).enhance(contraste)
    if vinheta:
        w, h = im.size
        m = Image.new('L', (w // 4, h // 4), 0)
        d = ImageDraw.Draw(m)
        for i in range(60):
            f = i / 60
            d.ellipse((-w//4*0.25*(1-f), -h//4*0.25*(1-f), w//4*(1+0.25*(1-f)), h//4*(1+0.25*(1-f))), fill=int(255*f))
        m = m.resize((w, h), Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(w, h) / 30))
        dark = Image.new('RGB', (w, h), (10, 9, 15))
        im = Image.composite(im, Image.blend(im, dark, vinheta), m)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=35, threshold=3))
    p = os.path.join(IMG, nome)
    im.save(p, quality=90, optimize=True)
    return p, im.size

ARTES = {}
def artes():
    A = DL + '/B&M Artes - para enviar/'
    # Clube de Adivinhação (arte promocional oficial segundo os créditos da 1.2; assinatura OSOT fica fora do recorte de capa)
    ARTES['capa'] = prep(A + 'LotM - Locais/Divination Club.jpg', 'capa.jpg', crop=(2500/7496, 0, (2500 + 3043)/7496, 1), alvo_px=3600)
    L = DL + '/LOM/'   # acervo local espelhado da LotM Wiki (mesmos nomes de arquivo da wiki)
    # Mausoléu: arte oficial de local da Yuewen (wiki, 1777×1080); o recorte deixa de fora a faixa preta, o letreiro e o logotipo
    ARTES['mausoleu'] = prep(L + 'Official/Inverted_Mausoleum_Official.jpg', 'mausoleu.jpg', crop=(0, 0, 1528, 804))
    # Abertura do Cap. 5 (plano RB-026): capa da edição taiwanesa, vol. 8 do Arco 2; recorte da frente sem título nem número
    ARTES['lanevus'] = prep(L + 'Light Novel/Taiwan_Light_Novel_LOTM_Arc_2_Faceless_-_Volume_8_Twight_Hermit_Order_-_Klein_hunting_down_Lanevus_Cover_Art.jpg',
                            'lanevus.jpg', crop=(0, 0, 2600, 1585))   # até x 2600: fora o fio diagonal e o traço do letreiro (r3)
    # Criando Efeitos: key visual oficial do ep. 3 do donghua; faixa das mãos e dos fios, sem logotipos
    ARTES['fios'] = prep(L + 'Uncategorized/Donghua_Key_Visual_Episode_3.jpg', 'fios.jpg', crop=(0, 240, 3000, 1356), sat=1.0)   # 172 × 64 mm, abaixo do logotipo
    # O Tolo no trono (plano V1-002): arte oficial de personagem, recorte publicado na wiki, assentado sobre o fundo da carta
    # a borda do recorte da wiki é serrilhada na lateral do encosto: pluma de 4 px (24 px na lateral do encosto, auditoria r5), a lateral escurecida
    # até o fundo da carta, e o recorte começa em y 350 para tirar o entalhe do topo (auditoria r4)
    ARTES['tolo'] = prep(L + 'Cropped/The_Fool_Official_Crop.png', 'tolo.jpg', crop=(1080, 350, 3600, 4414), fundo=(18, 15, 30), sat=.95, vinheta=.5,
                         pluma=4, sombra=(1965, 2170, 0, 1700, 200, .9), pluma_zona=(1850, 2350, 0, 1950, 24))
    # Pena de Alzuhod sem moldura (arte oficial OC08, já usada no Volume III 1.2, 1294×2000)
    ARTES['pena'] = prep(os.path.join(BASE, 'imagens/orig/v3_pena_alzuhod_1-2.jpg'), 'pena.jpg', sat=.95, vinheta=.45)

def src(k):
    return 'img/' + os.path.basename(ARTES[k][0])

# ------------------------------------------------------------------ moldura de página
def cabecalho(lado, esq, dir_):
    return f'<div class="cabecalho"><span class="livro">{esc(esq)}</span><span>{esc(dir_)}</span></div>'

def folio(n):
    return f'<div class="folio">{mostrador("#2C2A5E", numerais=False, ponteiros=False, fino=1.2, opac=.55)}<span>{n}</span></div>'

def pagina(lado, conteudo, folio_n=None, cab=None, classe='', nevoa=True):
    c = f'<div class="page {lado} {classe}">'
    if nevoa:
        c += '<div class="nevoa-topo"></div>'
    if cab:
        c += cabecalho(lado, *cab)
    c += conteudo
    if folio_n is not None:
        c += folio(folio_n)
    return c + '</div>'

# ------------------------------------------------------------------ conteúdo
def fonte(arq, a, b):
    L = open(os.path.join(BASE, 'fontes', arq), encoding='utf-8').read().splitlines()
    return L[a - 1:b]

def hab_linhas(linhas):
    out = []
    for l in linhas:
        m = re.match(r'\s*-\s+\*\*(.+?):\*\*\s*(.*)', l)
        if m:
            out.append((m.group(1), m.group(2)))
    return out

def hab(nome, texto, tags=None, selo=False):
    t = ''
    if tags:
        t = '<div class="tags">' + ''.join(f'<span><b>{esc(k)}</b>{fmt(v)}</span>' for k, v in tags) + '</div>'
    s = '<span class="selo-adapt">adaptado</span>' if selo else ''
    paras = ''.join(P(x) for x in texto)
    return f'<div class="hab"><h4>{esc(nome)}{s}</h4>{t}{paras}</div>'

def quebra_muro(t, limite=150):
    """Parágrafo-muro: quebra só em fim de frase, sem mudar palavras (GUIA 9.4)."""
    if len(t.split()) <= limite:
        return [t]
    frases = re.split(r'(?<=[.!?])\s+(?=[A-ZÀ-Ú"“])', t)
    out, cur = [], ''
    alvo = len(t.split()) / math.ceil(len(t.split()) / limite)
    for f in frases:
        if cur and len((cur + ' ' + f).split()) > alvo * 1.15:
            out.append(cur); cur = f
        else:
            cur = (cur + ' ' + f).strip()
    if cur: out.append(cur)
    return out

# ------------------------------------------------------------------ páginas
def p_contracapa():
    blurb = ['Beyonders são humanos capazes de canalizar a espiritualidade por meio de poções místicas. Com esse poder, enfrentam criaturas extraordinárias, espectros e as ameaças do oculto. Eles são a base de todo o universo de Lord of the Mysteries.',
             'Trilhar o caminho Beyonder é carregar um fardo permanente. A ocupação é exaustiva e, cedo ou tarde, enlouquecedora: o Beyonder vive cara a cara com o desconhecido, com resíduos de divindades e com conhecimentos proibidos que põem em risco a vida e a sanidade.',
             'Os veteranos repetem uma máxima: ser um lunático em potencial é requisito para continuar vivo como Beyonder.']
    colecao = ['Livro de Regras', 'Volume I · Caminhos do Divino', 'Volume II · Caminhos do Divino', 'Volume III · Artefatos Selados', 'Volume IV · Caminhos Não Padrão']
    c = ceu(210, 297, 420, 7, livre=[(26, 52, 158, 160), (20, 270, 170, 18)])
    c += f'<div style="position:absolute;left:35mm;top:46mm;width:140mm;height:140mm;opacity:.08">{mostrador("#D9BC7C", fino=.8)}</div>'
    c += f'<div style="position:absolute;left:0;bottom:0;height:90mm;width:210mm">{nevoa_svg(210, 90, 3, opac=.35, n=11)}</div>'
    c += ('<div style="position:absolute;left:30mm;top:60mm;width:150mm;text-align:center">'
          f'<div style="display:flex;justify-content:center;color:#D9BC7C;margin-bottom:7mm">{sigilo("#D9BC7C", 13)}</div>'
          + ''.join(f'<p style="color:#E6E3F0;font:italic 400 12.5pt/17pt \'EB Garamond\';text-align:center;text-indent:0;margin:0 0 4mm;hyphens:none">{fmt(x, False)}</p>' for x in blurb)
          + f'<div style="margin:9mm auto 0;width:110mm">{filete("#D9BC7C", 110)}</div>'
          '<div style="font:400 9pt/1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.06em;margin:3mm 0 3.5mm">A coleção</div>'
          + ''.join(f'<div style="font:600 8.6pt/14pt Cinzel;color:#ECEAF4;letter-spacing:.06em">{esc(x)}</div>' for x in colecao)
          + '</div>')
    c += ('<div style="position:absolute;left:0;right:0;bottom:18mm;text-align:center;font:400 8pt/12pt \'IM Fell SC\';color:#B9B5C6;letter-spacing:.05em">'
          'Projeto B&amp;M · gratuito, feito por fãs · Versão 2.0<br>discord.gg/bjMBe835Mh</div>')
    return f'<div class="page par escura">{c}</div>'

def p_capa():
    c = f'<img src="{src("capa")}" style="position:absolute;inset:0;width:210mm;height:297mm;object-fit:cover">'
    # a assinatura OSOT na borda da toalha fica a ~219 mm do topo e 46–57 mm da esquerda: o degradê só escurece abaixo dela
    c += ('<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,9,15,.80) 0,rgba(10,9,15,.12) 28%,rgba(10,9,15,0) 46%,'
          'rgba(10,9,15,.18) 68%,rgba(10,9,15,.28) 75%,rgba(10,9,15,.86) 84%,rgba(10,9,15,.96) 92%)"></div>')
    c += f'<div style="position:absolute;left:0;top:0;height:60mm;width:210mm">{nevoa_svg(210, 60, 11, cor="#DAD7E6", opac=.26, n=8)}</div>'
    c += f'<div style="position:absolute;left:60mm;top:202mm;width:90mm;height:90mm;opacity:.14">{mostrador("#D9BC7C", ponteiros=False, fino=.7)}</div>'
    c += ('<div style="position:absolute;left:0;right:0;top:22mm;text-align:center">'
          '<div style="font:400 10pt/1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.06em">um RPG de mesa no mundo de Lord of the Mysteries</div></div>')
    c += ('<div style="position:absolute;left:0;right:0;top:229mm;text-align:center">'
          '<div style="font:700 33pt/36pt \'Cinzel Decorative\';color:#F4F2FA;letter-spacing:.01em">Beyonders <span style="color:#D9BC7C">&amp;</span> Mysteries</div>'
          f'<div style="margin:3mm auto 2.6mm;width:96mm">{filete("#D9BC7C", 96)}</div>'
          '<div style="font:600 15pt/1 Cinzel;color:#ECEAF4;letter-spacing:.08em">Livro de Regras</div>'
          '<div style="font:400 9.5pt/1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.06em;margin-top:5mm">Versão 2.0</div></div>')
    c += '<div style="position:absolute;left:0;right:0;bottom:11mm;text-align:center;font:400 7.5pt/1 \'IM Fell SC\';color:#B9B5C6;letter-spacing:.06em">Feito por Projeto B&amp;M</div>'
    return f'<div class="page impar escura">{c}</div>'

def p_fecho_cap4():
    desloc = ['Abaixo da Sequência 7, nenhum caminho se desloca por Efeito Beyonder.',
              'A tabela governa só o deslocamento instantâneo: salto, travessia, passagem e porta. Locomoção contínua, como voar, nadar, correr ou vagar em estado espiritual, não consome escala alguma e é limitada apenas pela velocidade e pelo tempo disponível.',
              'Exceção declarada: no Caminho da Porta, todos os valores de Deslocamento são multiplicados por vinte e cinco. O Viajante de Sequência 5 cruza 500 quilômetros, porque atravessar distância não é um truque deste caminho, é o domínio dele.']
    itens = ['**Alvo marcado ou vinculado:** Quando o alvo já carrega algo do personagem, uma marca imposta, um pacto aceito, um sacrifício recebido, um fio de cabelo, um nome tomado em ritual ou um vínculo que o próprio personagem criou, a distância deixa de contar. Adivinhação sobre alvo com intermédio, entrada no sonho de quem foi marcado e comando sobre espírito já vinculado funcionam tão longe quanto o vínculo exista. O que a marca não faz é permitir agir fisicamente de longe: ela carrega informação e comando, nunca força.',
             '**Efeito conduzido por agente:** Quando o efeito viaja dentro de algo que se move por conta própria, o limite é o quanto o agente anda, não a tabela do conjurador. Um animal usado como sentido, um espírito enviado, um morto que leva recado, uma pessoa já subornada na outra ponta da cidade, um par de pergaminhos gêmeos: em todos esses casos quem venceu a distância foi o agente. É por isso que o Sentido Animal do Caminho da Lua e os Mensageiros dos Mortos cobrem quilômetros em Sequências baixas sem violar nada.',
             '**Observação astronômica:** Olhar para o céu não é alcance sobre o chão. Observar astros, ler constelações e calcular movimento celeste não consomem escala alguma, e os caminhos que fazem disso ofício, como o Paragon, operam sobre o firmamento em qualquer Sequência em que tenham o instrumento. O que eles não ganham com isso é alcance terrestre equivalente.',
             '**Comunicação sobre mar aberto:** Sobre água aberta, som e mensagem dos caminhos marítimos multiplicam o Alcance de Percepção e Comunicação por cinco. O Caminho do Tirano e as sequências de mar dos demais caminhos recebem esse multiplicador, que não vale em terra, em rio, em porto fechado nem debaixo de teto.']
    erro = P('As tabelas são teto, não promessa: nenhum caminho alcança o máximo da sua Sequência em tudo, e a maioria alcança bem menos na maior parte dos efeitos. E nada disto se confunde com a escala de Autoridade (Cap. 5), que não é alcance, e sim jurisdição: uma Autoridade não atinge longe, ela decreta dentro de um escopo.')
    corpo = (H3('Regras do deslocamento') + UL(desloc) + H3('Quando a distância não conta')
             + P('Quatro situações saem das tabelas por natureza, e não por favor. Reconhecê-las evita a leitura errada de que um caminho de Sequência baixa esteja alcançando longe demais.')
             + UL(itens) + box('erro', erro))
    arte = (f'<figure style="position:absolute;left:0;bottom:0;width:172mm">'
            f'<div class="moldura"><img src="{src("mausoleu")}" style="height:92mm;object-fit:cover"></div>'
            '<figcaption>O Mausoléu do Deus da Morte, arte oficial de local. Há lugares que nenhuma escala de alcance cobre.</figcaption></figure>')
    m = f'<div class="mancha"><div class="cols equilibrar">{corpo}</div>{arte}</div>'
    return pagina('par', m, 86, ('Livro de Regras · Cap. 4', 'Escalas de Alcance'))

def p_abertura_cap5():
    c = ceu(210, 297, 300, 21, livre=[(18, 150, 176, 112)])
    c += f'<img src="{src("lanevus")}" style="position:absolute;left:0;top:0;width:210mm;height:128mm;object-fit:cover">'
    c += '<div style="position:absolute;left:0;top:60mm;width:210mm;height:70mm;background:linear-gradient(180deg,rgba(10,9,15,0),#0A090F)"></div>'
    c += '<div style="position:absolute;left:0;top:0;width:210mm;height:26mm;background:linear-gradient(180deg,rgba(10,9,15,.55),rgba(10,9,15,0))"></div>'
    c += f'<div style="position:absolute;left:0;top:104mm;height:40mm;width:210mm">{nevoa_svg(210, 40, 5, opac=.30, n=8)}</div>'
    c += f'<div style="position:absolute;left:87mm;top:110mm;width:36mm;height:36mm">{mostrador("#D9BC7C", ponteiros=False, fino=.9, fundo="#0A090F")}</div>'
    c += '<div style="position:absolute;left:87mm;top:110mm;width:36mm;height:36mm;display:flex;align-items:center;justify-content:center;font:700 15pt/1 \'Cinzel Decorative\';color:#F4F2FA;text-shadow:0 0 2mm #0A090F">V</div>'
    lede = ('Este capítulo mostra como o poder Beyonder age no mundo: pelo Efeito, que manipula a realidade por um mecanismo, e, da Sequência 4 em diante, pela Forma de Criatura Mítica, o corpo da divindade, e pela Autoridade, que reescreve a realidade por decreto.')
    texto = ('<div class="abertura" style="position:absolute;left:21mm;top:153mm;width:172mm">'
             '<div class="rotulo-cap">Parte III · O Poder Beyonder · Capítulo 5</div>'
             '<h1>Efeitos Beyonder</h1>'
             f'<div style="margin:3mm auto 5mm;width:84mm">{filete("#D9BC7C", 84)}</div>'
             f'<div style="width:132mm;margin:0 auto"><p class="lede">{capitular_svg(lede[0])}{fmt(lede[1:])}</p>'
             + P('Criando Efeitos vale para qualquer Sequência e traz as tabelas que você vai consultar em quase toda cena. Forma de Criatura Mítica e Autoridades só entra em jogo quando um personagem chega à Sequência 4.', 'sem-recuo')
             + '</div><div class="neste"><div class="rotulo">Neste capítulo</div><ul>'
             '<li>Criando Efeitos</li><li>Tabelas de Efeitos</li><li>Forma de Criatura Mítica e Autoridades</li></ul></div></div>')
    return f'<div class="page impar escura abertura">{c}{texto}</div>'


# capitular desenhada como contorno (sem texto) + a letra real, invisível e sem largura, no fluxo:
# a extração do PDF lê "Efeito Beyonder", não "E" e "feito" separados (auditoria r2)
from fontTools.ttLib import TTFont as _TTFont
from fontTools.pens.svgPathPen import SVGPathPen as _SVGPen
_CAPFONT = None
def capitular_svg(letra, cor_var='var(--indigo)', linhas=3, corpo=12.0, entrelinha=15.5):
    """Capitular de `linhas` linhas (visual-v2 §1.2): o topo da letra na altura de maiúscula da 1ª linha
    e a base na linha de base da última. Lede em EB Garamond itálico 12/15,5 pt: a altura de maiúscula
    da fonte (650/1000) fica 4,2 pt abaixo do topo da linha, que é a margem de cima da capitular no CSS."""
    global _CAPFONT
    if _CAPFONT is None:
        _CAPFONT = _TTFont(os.path.join(MOTOR, 'fonts', 'CinzelDecorative-Bold.ttf'))
    gs = _CAPFONT.getGlyphSet(); nome = _CAPFONT.getBestCmap()[ord(letra)]
    pen = _SVGPen(gs); gs[nome].draw(pen)
    upm = _CAPFONT['head'].unitsPerEm
    from fontTools.pens.boundsPen import BoundsPen
    bp = BoundsPen(gs); gs[nome].draw(bp); x0, y0, x1, y1 = bp.bounds
    h = (linhas - 1) * entrelinha + 0.650 * corpo          # da altura de maiúscula da 1ª linha à linha de base da última
    w = h * (x1 - x0) / (y1 - y0)
    return (f'<span class="capitular-svg" aria-hidden="true" style="width:{w:.2f}pt;height:{h:.2f}pt">'
            f'<svg viewBox="{x0} {-y1} {x1 - x0} {y1 - y0}" width="{w:.2f}pt" height="{h:.2f}pt">'
            f'<path transform="scale(1,-1)" fill="{cor_var}" d="{pen.getCommands()}"/></svg></span>'
            f'<span class="cap-oculta" style="margin-left:-{_avanco_lede(letra):.4f}em">{letra}</span>')

_LEDEFONT = None
def _avanco_lede(letra):
    """Avanço da letra na fonte do lede (EB Garamond itálico), em em: a letra invisível ocupa
    exatamente o espaço à esquerda do resto da palavra, e a extração lê a palavra inteira."""
    global _LEDEFONT
    if _LEDEFONT is None:
        _LEDEFONT = _TTFont(os.path.join(MOTOR, 'fonts', 'static', 'EBGaramond-Italic-400.ttf'))
    g = _LEDEFONT.getBestCmap()[ord(letra)]
    return _LEDEFONT['hmtx'][g][0] / _LEDEFONT['head'].unitsPerEm

FONTES = []          # fluxos montados pelo paginador (motor/paginador.js)
def fluxo(nome, html_):
    FONTES.append(f'<div class="fonte" data-fluxo="{nome}">{html_}</div>')

def conteiner(nome, ordem, altura, extra='', fim=''):
    h = f'height:{altura}mm;' if altura else 'flex:1 1 0;min-height:0;height:auto;'
    f = f' data-fim="{fim}"' if fim else ''
    return f'<div class="cols" data-fluxo="{nome}" data-ordem="{ordem}"{f} style="{h}{extra}"></div>'

# composição das pp. 88–89 (busca depois do pedido de 10/12, sem focos: sem título no último quarto, vão de coluna ≤ 7,9 mm):
# Tabela 5.1 larga no pé da p. 88, Escada (5.2) larga no pé da p. 89; o Na Mesa fecha a seção, depois de Modificadores.
# Rodada 3 de efeitos (C1, C2): o texto cresceu; a seção Modificadores começa na p. 89 e continua na p. 90 (fora da amostra), com o Na Mesa
CRIANDO = {'arte': 64, 'escada': 'pe', 'ordem88': ('ref', 'nota'), 'mesa': 'fim', 'etapas_larga': True}

def p_criando():
    ref = UL(['Narre o que o personagem quer e como o poder sai dele: gesto, palavra, olhar, o papel da Sequência.',
              'O domínio trava; a habilidade escrita ou o verbo dão a Sequência do efeito: já passada, 4; a própria, 6; uma acima ou uso torcido, 8; duas ou mais acima, 10.',
              'Role 1d10 por ponto de Sequência mais a maior Habilidade-assinatura do Caminho.',
              'A Espiritualidade, a Similaridade e as reduções escritas reduzem a dificuldade até −3. Nenhuma fica abaixo de 3.',
              'O primeiro sucesso faz o efeito existir. Os demais compram linhas nas Tabelas de Efeitos.'])
    etapas = tabela('5.1', 'As cinco etapas da conjuração', ['Etapa', 'O que se faz'], [
        ['**1. Narração**', 'O jogador diz o que quer e como o poder sai do personagem: gesto, palavra, olhar, o papel da Sequência.'],
        ['**2. Classificação**', 'Domínio do Caminho, verbo e as três perguntas (Classificar em três perguntas) dão a Sequência do efeito e a dificuldade. Os modificadores ajustam (Modificadores).'],
        ['**3. Teste de Sequência**', '1d10 por ponto de Sequência, mais a Habilidade-assinatura (A parada).'],
        ['**4. Alocação**', 'O primeiro sucesso faz o efeito existir; os demais compram nas Tabelas de Efeitos.'],
        ['**5. Aplicação e repercussão**', 'O alvo se defende (Esquiva, resistência ou contra-efeito: Resistindo a um Efeito Beyonder). O Narrador marca a Exposição (Manifestação e Exposição) e os efeitos mantidos.']],
        larguras=(['22%', '78%'] if CRIANDO.get('etapas_larga') else ['30%', '70%']))
    perguntas = OL(['**O efeito está num domínio do meu Caminho?** Se não está, o efeito não existe, e nenhum modificador, objeto ou ritual muda isso. Se está, mas o domínio é usado para algo que ele não costuma fazer, é **uso torcido**: dificuldade 8, ou a das perguntas seguintes, se for maior.',
                    '**Alguma habilidade escrita do meu Caminho faz isto, ou algo do mesmo tipo?** A Sequência dessa habilidade é a Sequência do efeito. Se a habilidade aparece aprimorada em várias Sequências, conta a da versão mais antiga que já faz aquilo; o tamanho se compra nas tabelas. Uma Sequência já passada dá dificuldade 4; a própria, 6; uma acima, 8; duas ou mais acima, 10.',
                    '**Se não há habilidade escrita, qual é o verbo?** A Sequência do efeito é a primeira do patamar desse verbo na Escada dos Patamares: 9 para Perceber e Fortalecer, 7 para Manipular e Projetar, 4 para Transformar e Criar, 2 para Anular e Conceituar, 0 para Decretar.'])
    nota = P('O que o personagem pode criar, e o que pode resistir, está limitado à sua Sequência e às suas Habilidades Beyonder. Cabe ao Narrador avaliar a viabilidade de dano massivo ou de benefício permanente obtido em teste prolongado.')
    mesa = ('<p class="rodada"><b>Cena</b>' + fmt('numa barraca de feira, uma cliente pergunta pelo noivo embarcado e mostra a fotografia dele e a mecha de cabelo que guarda num medalhão. O Vidente (Tolo, Seq. 9) quer saber se o rapaz corre perigo de morte.') + '</p>'
            '<p class="rodada"><b>Classificação</b>' + fmt('domínio Destino, verbo Perceber. As Artes de Adivinhação do Vidente (Seq. 9) são do mesmo tipo, mas a leitura rápida na barraca não é a adivinhação formal do Cap. 6: própria Sequência, dificuldade 6.') + '</p>'
            '<p class="rodada"><b>Modificadores</b>' + fmt('a fotografia imita o rapaz (Similaridade, −1), e ele investe 1 de Espiritualidade (−1): dificuldade 4. A mecha de cabelo anula a distância até o navio (Contágio).') + '</p>'
            '<p class="rodada"><b>Rolagem</b>' + fmt('parada 1 + Ocultismo 2 = 3 dados. Saem 7, 4 e 1: 1 sucesso (88% de chance).') + '</p>'
            '<p class="rodada"><b>Resultado</b>' + fmt('só a existência, que dá a linha 0 de Informação: há uma sombra de morte em volta do rapaz. Com 2 sucessos (69%), ele teria um detalhe: água. Discreto, Exposição 0.') + '</p>')
    modificadores = UL(['**Espiritualidade investida:** −1 por ponto, até o investimento máximo (metade da reserva, arredondada para cima; Cap. 4). Todo ponto de Espiritualidade que uma regra obriga a gastar (dano Agravado, efeito conjuntivo, contra-efeito) é investimento: baixa 1 e conta no investimento máximo. A exceção é o ponto que paga cada rolagem do ritual de efeito (ver Ritual de efeito), que é manutenção.',
                        '**Lei da Similaridade** (Cap. 6): −1 com uma imitação fiel do alvo, como o retrato ou a boneca que o representa. Vale só contra aquele alvo.',
                        '**Reduções escritas:** a linha “reduzir a dificuldade de um teste futuro” da tabela de Bônus e as reduções dos Volumes (por exemplo, o −2 do Mágico em teste reativo). Cada redução escrita vale só onde a habilidade a põe.'])
    C = CRIANDO
    pecas = {'ref': box('ref', ref, 'Conjuração em resumo'), 'nota': box('nota', nota, 'regra de ouro'), 'etapas': etapas}
    mesa_box = box('na-mesa', mesa, 'o Vidente na feira')
    sec_class = (H3('Classificar em três perguntas')
          + P('O Narrador responde em ordem. A primeira pergunta é uma trava e vale sempre; das outras duas, vale a primeira que decidir.') + perguntas
          + P('O jogador pode perguntar antes de rolar. Na dúvida entre duas leituras, vale a mais favorável ao conjurador. A regra existe para que ninguém pare a mesa para debater plausibilidade.', 'sem-recuo')
          + P('**Na mesa, a pergunta 2 é rápida:** olhe a ficha (as habilidades que o personagem já tem) e o capítulo do Caminho no Volume. Se ninguém achar uma habilidade escrita em meio minuto, passe à pergunta 3. O construtor do site faz a busca sozinho.'))
    sec_parada = (H3('A parada')
          + P('O Teste de Sequência de um Efeito Beyonder rola 1d10 por ponto de Sequência **mais a maior das duas Habilidades-assinatura** do Caminho (Distribuição dos caminhos, Cap. 4), até +5 dados.')
          + UL(['Vale para efeito improvisado e para habilidade escrita que peça teste de Sequência.',
                'Não soma na **Autoridade**: ela não descreve meio, só o resultado.',
                'Não soma em testes que usam os pontos de Sequência como dificuldade, nem em testes que a habilidade escrita resolve com outra parada (Percepção + Ocultismo, Sabedoria + Misticismo).',
                'Os Dados de Sequência da Forma de Criatura Mítica somam por cima, como já somam.',
                'A assinatura entra só como dados. O Teste de Sequência não vira teste daquela Habilidade: o que o livro dá aos testes dela (o Incremento no modificador de testes de habilidade, Cap. 4; o desconto do Arquétipo compatível ou idêntico em testes de Atuação, Cap. 3; os dados que uma habilidade dá a testes de Atuação, Ocultismo ou outra) não entra no Teste de Sequência.'])
          + P('A Habilidade descreve o ofício humano por trás do poder: o Vidente que entende de ocultismo lê melhor o destino, o Gigante que domina armas brancas forja melhor a lâmina de luz.'))
    fluxo('efeitos',
          ('<p class="lede">' + capitular_svg('E') + fmt('feito Beyonder é a manifestação prática de uma Habilidade Beyonder. Esta seção é a oficina: como se declara, como se rola, e o que se compra com os sucessos obtidos.') + '</p>')
          + P('Habilidade descrita na Sequência já vem com uma versão pronta; esta oficina serve para quando o jogador quer fazer com ela algo que a descrição não previu.', 'sem-recuo')
          + ''.join(pecas[k] for k in C['ordem88'] if not (k == 'etapas' and C.get('etapas_larga')))
          + H3('Domínios e patamares')
          + P('O poder de um Beyonder vem do Caminho que ele trilha, pela característica que bebeu (ou, no Receptor, pela Dádiva: Combinar, e só no próprio Caminho). Cada Caminho age sobre os seus **domínios**: os temas e as Autoridades listados na tabela Os 22 Caminhos (Cap. 4) e na tabela Domínios e assinaturas dos Caminhos, no fim desta seção. Não há domínio comum a todos os Caminhos, e nenhum Beyonder age sobre domínio que o próprio Caminho não tenha; dois Caminhos podem dividir um domínio, como a Ocultação da Porta e da Escuridão. Um Vidente não “tem” a Autoridade do Destino; ele toca a beira do mesmo conceito que, na Sequência 0, será Autoridade absoluta. O domínio diz **sobre o que** o personagem age; o patamar diz **o quanto**.')
          + P('A escada é o padrão. Quando uma habilidade escrita do Caminho já faz algo antes do degrau, a habilidade manda: o Piromaníaco cria fogo na Sequência 7 porque a Piroquinesia diz isso, e o Mestre dos Truques acende chamas na 8 pelos Oito Truques.')
          + sec_class + (mesa_box if C['mesa'] == 'classificar' else '')
          + sec_parada + (mesa_box if C['mesa'] == 'parada' else '')
          + (H3('Modificadores')
          + P('Todo modificador soma no mesmo teto do livro: no máximo −3, e nenhuma dificuldade abaixo de 3 (Apêndice A). Não existe foco de conjuração: o poder sai da característica, e nenhum gesto, preparo ou objeto torna o efeito mais fácil. Entre os objetos, só contam os elos com o alvo, que não ajudam quem conjura: a imitação fiel do alvo (Lei da Similaridade, abaixo) e o intermédio do alvo quando a habilidade escrita o premia (Lei do Contágio, abaixo). As ferramentas do misticismo (cartas, pêndulo, bola de cristal, velas e componentes) servem à adivinhação e ao ritual do Cap. 6, que não são Efeito Beyonder. Quando uma habilidade escrita as pede, como os componentes dos feitiços do Bruxo, elas são requisito dessa habilidade e não baixam a dificuldade. Na conjuração, baixa a dificuldade só o que segue, e tudo cabe no mesmo teto:') + modificadores
          + P('A Lei do Contágio não baixa a dificuldade, salvo quando a habilidade escrita diz isso (como a Infusão de Sonhos): com intermédio (sangue, cabelo, objeto de uso pessoal, nome verdadeiro), a distância deixa de contar para adivinhação, sonho e comando (Quando a distância não conta, Cap. 4), com as penalidades de intermédio da Lei do Contágio (Cap. 6).')
          + P('E o que soma:', 'sem-recuo')
          + UL(['**efeito mantido:** +1 por efeito sustentado, até o teto de 10 (regra que já existe);',
                '**ritual interrompido:** +1 por rolagem perdida no ritual de efeito (ver Ritual de efeito).'])
             if C.get('modif', True) else '')
          + (mesa_box if C['mesa'] == 'fim' else ''))
    escada = tabela('5.2', 'Escada dos Patamares', ['Patamar', 'Verbos', 'O que cabe no domínio'], [
        ['Sequências Baixas (9 e 8)', '**Perceber · Fortalecer**', 'O papel desperta: sentir e saber; reforçar o próprio corpo e os sentidos; efeitos ao toque.'],
        ['Sequências Médias (7 a 5)', '**Manipular · Projetar**', 'O poder sai do corpo: mover, moldar e dirigir o que o domínio já tem no mundo; levar o domínio à distância; condições dentro da Sequência mínima.'],
        ['Semideus (4 e 3)', '**Transformar · Criar**', 'O corpo já é de Criatura Mítica: mudar a natureza de algo; fazer surgir matéria ou seres do domínio; o vislumbre e a Autoridade parcial seguem Declarando uma Autoridade.'],
        ['Anjo (2 e 1)', '**Anular · Conceituar**', 'O Anjo vive perto do conceito: negar o domínio em outro; agir sobre o próprio conceito; Autoridade plena, por Declarando uma Autoridade.'],
        ['Deus (0)', '**Decretar**', 'O trono do Caminho: Autoridade absoluta.']], larguras=['22%', '22%', '56%'])
    topo = (f'<figure style="margin:0 0 4mm"><img src="{src("fios")}" style="width:172mm;height:{C["arte"]}mm;object-fit:cover"></figure>'
            '<h2>Criando Efeitos</h2>' + filete())
    # os contêineres ocupam o que sobra da mancha depois da arte e da tabela (r3: altura fixa fazia o texto passar do pé);
    # a tabela larga vai no topo ou no pé da página (GUIA 9.3.4)
    pe88 = f'<div style="margin-top:4mm">{etapas}</div>' if C.get('etapas_larga') else ''
    e = f'<div class="mancha" style="display:flex;flex-direction:column">{topo}{conteiner("efeitos", 1, None)}{pe88}</div>'
    if C['escada'] == 'topo':
        d = f'<div class="mancha" style="display:flex;flex-direction:column">{escada}{conteiner("efeitos", 2, None)}</div>'
    else:
        d = f'<div class="mancha" style="display:flex;flex-direction:column">{conteiner("efeitos", 2, None)}<div style="margin-top:4mm">{escada}</div></div>'
    return (pagina('par', e, 88, ('Livro de Regras · Cap. 5', 'Criando Efeitos')),
            pagina('impar', d, 89, ('Livro de Regras · Cap. 5', 'Criando Efeitos')))

def cartas_rb(a, b):
    """Itens '  - Nome (N pontos): texto' do Livro de Regras viram cartões."""
    out = []
    for l in fonte('rb_pt.md', a, b):
        m = re.match(r'\s*-\s+(.+?)\s+\((\d+)(?:\s+a\s+(\d+))?\s+pontos?\):\s*(.+)', l)
        if m:
            custo = m.group(2) + (('–' + m.group(3)) if m.group(3) else '')
            out.append((m.group(1), custo, m.group(4).replace(' mais Misticismo', ' + Misticismo')))  # RB-0137
    return out

def cartao(nome, custo, texto):
    un = 'pt' if custo == '1' else 'pts'
    return (f'<div class="cartao"><div class="topo"><h4>{esc(nome)}</h4><div class="custo">{esc(custo)}<small>{un}</small></div></div>{P(texto)}</div>')

def p_vantagens():
    ini = next(i for i, l in enumerate(fonte('rb_pt.md', 1, 2100)) if 'Vantagens mentais' in l) + 1
    mentais = cartas_rb(ini + 1, ini + 12)
    sob = cartas_rb(1996, 2006)
    favor = tabela('3.21', 'Favor', ['Pontos', 'O que a dívida mobiliza'], [
        ['**1 a 2**', 'Um dia de serviços cotidianos, ou um auxílio ilegal discreto: atendimento médico clandestino, papel falsificado'],
        ['**3 a 4**', 'Segredo ou recurso valioso: uma fórmula de Sequência média, ou um crime acobertado por autoridade'],
        ['**5 a 6**', 'Alto escalão: a intervenção direta de um Semideus, ou os recursos de uma facção secreta'],
        ['**7**', 'Uma figura lendária ou uma organização inteira intercede em seu nome, arriscando tudo']], larguras=['17%', '83%'], centro=(0,))
    herd = tabela('3.22', 'Característica Herdada', ['Pontos', 'Seq.', 'O que vem com ela'], [
        ['**1 a 2**', '9 ou 8', 'Irradiação de 1 metro. Ninguém a procura'],
        ['**3 a 4**', '7 a 5', '+1 no Nível de Convergência. Uma facção pequena registrou a perda'],
        ['**5 a 6**', '4 a 2', '+1 no Nível de Convergência e caixa de contenção obrigatória. Um Semideus a procura'],
        ['**7**', '1', '+1 no Nível de Convergência, contenção obrigatória, e o Narrador nomeia quem a quer de volta na primeira sessão']],
        larguras=['17%', '14%', '69%'], centro=(0, 1))
    fluxo('vantagens', H3('Vantagens mentais') + ''.join(cartao(*v) for v in mentais)
          + H3('Vantagens sobrenaturais') + ''.join(cartao(*v) for v in sob)
          + H3('Favor') + P('Favor é uma vantagem de uso único: alguém lhe deve, e você escolhe quando cobrar. O que a dívida compra depende do investimento.') + favor
          + H3('Característica Herdada')
          + P('Você começa a campanha com uma característica Beyonder solta no bolso. Ela não é sua por direito, e a Lei da Conservação garante que alguém sabe disso. O custo paga a Sequência dela.') + herd
          + P('O uso mecânico da característica está em Leis do Divino (Cap. 6), e a irradiação está em Características Beyonder e Singularidades (Cap. 6). Esta vantagem só concede o objeto.'))
    # fecho da seção (GUIA 9.3.7): citação tirada do próprio texto da Característica Herdada, no pé da página
    pe = ('<div style="flex:1 1 0;min-height:34mm;display:flex;flex-direction:column;justify-content:center;padding:5mm 0 2mm">'
          f'<div style="width:9mm;height:9mm;margin:0 auto 2.5mm;opacity:.75">{mostrador("#B08C4A", ponteiros=False, fino=.8)}</div>'
          '<div class="citacao" style="margin:0 20mm;text-wrap:balance">“Ela não é sua por direito, e a Lei da Conservação garante que alguém sabe disso.”</div></div>')
    e = f'<div class="mancha">{conteiner("vantagens", 1, 251)}</div>'
    d = f'<div class="mancha" style="display:flex;flex-direction:column">{conteiner("vantagens", 2, None, extra="flex:1000 1 0;", fim="equilibrar")}{pe}</div>'
    return (pagina('par', e, 46, ('Livro de Regras · Cap. 3', 'Vantagens')),
            pagina('impar', d, 47, ('Livro de Regras · Cap. 3', 'Vantagens')))

def p_tolo_carta():
    c = ceu(210, 297, 380, 33)
    c += f'<div style="position:absolute;left:0;top:0;height:70mm;width:210mm">{nevoa_svg(210, 70, 8, opac=.30, n=9)}</div>'
    # carta de tarô
    x0, y0, W, Hc = 45, 36, 120, 222
    fr = [f'<svg viewBox="0 0 {W} {Hc}" style="position:absolute;left:{x0}mm;top:{y0}mm;width:{W}mm;height:{Hc}mm">',
          f'<rect x=".5" y=".5" width="{W-1}" height="{Hc-1}" rx="3" fill="#120F1E" stroke="#D9BC7C" stroke-width=".7"/>',
          f'<rect x="3" y="3" width="{W-6}" height="{Hc-6}" rx="1.6" fill="none" stroke="#D9BC7C" stroke-width=".3"/>']
    for cx, cy, sx, sy in [(3, 3, 1, 1), (W-3, 3, -1, 1), (3, Hc-3, 1, -1), (W-3, Hc-3, -1, -1)]:
        fr.append(f'<path d="M{cx} {cy+9*sy} Q{cx} {cy} {cx+9*sx} {cy}" fill="none" stroke="#D9BC7C" stroke-width=".6"/>'
                  f'<path d="M{cx+2*sx} {cy+5*sy} {cx+3.6*sx} {cy+3.6*sy} {cx+5*sx} {cy+2*sy}" fill="none" stroke="#D9BC7C" stroke-width=".4"/>'
                  f'<circle cx="{cx+3.4*sx}" cy="{cy+3.4*sy}" r=".7" fill="#D9BC7C"/>')
    fr.append(f'<circle cx="{W/2}" cy="13" r="6.4" fill="#0A090F" stroke="#D9BC7C" stroke-width=".5"/>'
              f'<text x="{W/2}" y="15.6" text-anchor="middle" font-family="Cinzel Decorative" font-weight="700" font-size="7.4" fill="#F4E7C6">0</text>')
    fr.append(f'<rect x="10" y="{Hc-32}" width="{W-20}" height="22" fill="#0A090F" stroke="#D9BC7C" stroke-width=".4"/>')
    fr.append('</svg>')
    c += ''.join(fr)
    c += f'<img src="{src("tolo")}" style="position:absolute;left:{x0+10}mm;top:{y0+24}mm;width:{W-20}mm;height:{Hc-60}mm;object-fit:cover;border:.3mm solid #D9BC7C">'
    c += (f'<div style="position:absolute;left:{x0+10}mm;top:{y0+Hc-32}mm;width:{W-20}mm;height:22mm;display:flex;align-items:center;justify-content:center;gap:4mm">'
          f'<span style="color:#D9BC7C">{sigilo("#D9BC7C", 12)}</span>'
          '<span><span style="display:block;font:400 8pt/1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.08em">Caminho do</span>'
          '<span style="display:block;font:700 17pt/1.1 \'Cinzel Decorative\';color:#F4F2FA">Tolo</span></span></div>')
    c += '<div style="position:absolute;left:0;right:0;bottom:14mm;text-align:center;font:400 7.5pt/1 \'IM Fell SC\';color:#8F8AA3;letter-spacing:.08em">Volume I · Caminhos do Divino</div>'
    return f'<div class="page par escura">{c}</div>'

ESCADA_TOLO = [('IX', 'Vidente', 2, 8, '6 · 5 · 5'), ('VIII', 'Palhaço', 4, 8, '6 · 6 · 5'), ('VII', 'Mágico', 6, 10, '7 · 6 · 5'),
               ('VI', 'Sem-Rosto', 8, 10, '7 · 7 · 5'), ('V', 'Marionetista', 10, 10, '8 · 7 · 6'), ('IV', 'Feiticeiro Bizarro', 12, 15, '8 · 8 · 6'),
               ('III', 'Erudito de Outrora', 14, 15, '9 · 8 · 6'), ('II', 'Invocador de Milagres', 16, 15, '9 · 8 · 6'),
               ('I', 'Atendente dos Mistérios', 18, 15, '10 · 8 · 6'), ('0', 'Tolo', 20, 20, '10 · 8 · 7')]

def p_tolo_escada():
    linhas = ''
    for i, (r, n, e, integ, t) in enumerate(ESCADA_TOLO):
        sem = 'Semideus' if i in (5, 6) else ('Anjo' if i in (7, 8) else ('Deus' if i == 9 else ''))
        linhas += (f'<tr><td class="num"><div style="position:relative;width:9mm;height:9mm;margin:0 auto">{mostrador_seq()}'
                   f'<span style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:700 7.6pt/1 \'Cinzel Decorative\';color:#2C2A5E">{r}</span></div></td>'
                   f'<td><span style="font:700 10.2pt/1.1 Cinzel;color:#2C2A5E">{esc(n)}</span><br><span style="font:400 7.6pt/1 \'IM Fell SC\';color:#6E6982">Sequência {10-i-1 if i<9 else 0}{" · " + sem if sem else ""}</span></td>'
                   f'<td class="num">{e}</td><td class="num">{integ}</td><td class="num">{t}</td></tr>')
    tab = ('<div class="tabela escada"><div class="legenda"><span class="num">Escada</span> · As dez Sequências do Tolo</div>'
           '<table><colgroup><col style="width:14%"><col style="width:40%"><col style="width:16%"><col style="width:14%"><col style="width:16%"></colgroup>'
           '<thead><tr><th class="num">Seq.</th><th>Nome</th><th class="num">Espiritual.</th><th class="num">Integr.</th><th class="num">Tetos P·S·D</th></tr></thead>'
           f'<tbody>{linhas}</tbody></table></div>')
    resumo = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:2.4mm 7mm;margin:0 0 5mm">'
              + ''.join(f'<div style="border-top:.6pt solid var(--ouro);padding-top:1.4mm"><div style="font:400 8pt/1 \'IM Fell SC\';color:var(--cinza);letter-spacing:.04em;margin-bottom:1mm">{k}</div>'
                        f'<div style="font:600 10.4pt/13pt \'EB Garamond\';color:var(--indigo)">{v}</div></div>'
                        for k, v in [('Grupo', 'Senhor dos Mistérios'), ('Autoridades', 'Engano, Mudança, História, Enxerto e Destino'),
                                     ('Perfil de escalonamento', 'Místico · atributo primário mental ou social'), ('Habilidades-assinatura', 'Ocultismo e Atuação')])
              + '</div>')
    nota = '<p style="font:italic 400 8.4pt/11pt \'EB Garamond\';color:var(--cinza);text-indent:0;margin-top:2mm">Dados do Livro de Regras: Cap. 4 · Os 22 Caminhos e Perfis de Escalonamento; Cap. 5 · Forma de Criatura Mítica e Autoridades. Tetos de atributo: P = primário, S = secundário, D = demais.</p>'
    titulo = ('<div style="display:flex;align-items:center;gap:5mm;margin:0 0 4mm">'
              f'<span style="color:var(--indigo)">{sigilo("#2C2A5E", 19)}</span>'
              '<div><div style="font:400 9pt/1 \'IM Fell SC\';color:var(--ouro);letter-spacing:.06em">Caminho do</div>'
              '<div style="font:700 30pt/1.05 \'Cinzel Decorative\';color:var(--indigo)">Tolo</div></div></div>' + filete())
    m = f'<div class="mancha">{titulo}{resumo}{tab}{nota}</div>'
    return pagina('impar', m, 9, ('Volume I · Caminho do Tolo', 'Escada das Sequências'))

def seq_cab(rom, sobre, nome, dados, tetos=''):
    d = ''.join(f'<div><b>{k}</b><span>{v}</span></div>' for k, v in dados)
    t = f'<div class="seq-tetos"><b>Atributos e tetos</b> {fmt(tetos)}</div>' if tetos else ''
    return (f'<div class="seq-cab"><div class="mostrador">{mostrador_seq()}<span>{rom}</span></div>'
            f'<div><div class="sobre">{esc(sobre)}</div><div class="nome">{esc(nome)}</div></div><div class="seq-dados">{d}</div>{t}</div>')

# Etiquetas: só o que o texto diz do uso principal da habilidade (GUIA 9.4)
TAGS9 = {
    'Visão Espiritual': [('Teste', 'Percepção + Ocultismo, dificuldade 4'), ('Custo', '1 ponto de Espiritualidade por cena'), ('Alcance', '20 metros (1 sucesso)')],
    'Leitura de Vestígios': [('Teste', 'Percepção + Investigação, dificuldade 4')],
    'Interpretação de Sonhos': [('Teste', 'Inteligência + Ocultismo, dificuldade 4')],
}
TAGS8 = {
    'Visão Espiritual': [('Ação', 'livre')],
    'Pressentimento de Perigo': [('Custo', 'nenhum'), ('Teste', 'nenhum'), ('Alcance', '20 metros')],
}

def p_seq():
    L = fonte('v1pt.md', 31, 50)
    s9 = hab_linhas(L[1:7])
    apr8 = hab_linhas(L[9:13])
    nov8 = hab_linhas(L[14:20])
    # Errata E01 (aprovada, GUIA 6.1.1): a Intuição de Perigo Imediato sai de Novas Habilidades e vira o
    # aprimoramento do Pressentimento de Perigo do Vidente.
    intu = [h for h in nov8 if h[0] == 'Intuição de Perigo Imediato']
    nov8 = [h for h in nov8 if h[0] != 'Intuição de Perigo Imediato']
    apr8 = apr8 + [('Pressentimento de Perigo', t.replace('A Intuição de Perigo do Vidente', 'O Pressentimento de Perigo do Vidente')) for _, t in intu]
    c9 = (seq_cab('IX', 'Tolo · Sequência 9', 'Vidente', [('Espiritualidade', '2'), ('Integridade', '8'), ('Tetos P · S · D', '6 · 5 · 5')],
                  '+1 em Percepção, teto 6')
          + '<div class="faixa-grupo"><span>Novas Habilidades</span><span>6</span></div>'
          + ''.join(hab(n, quebra_muro(t), TAGS9.get(n)) for n, t in s9))
    c8 = (seq_cab('VIII', 'Tolo · Sequência 8', 'Palhaço', [('Espiritualidade', '4'), ('Integridade', '8'), ('Tetos P · S · D', '6 · 6 · 5')],
                  '+1 em Destreza, teto 6')
          + f'<div class="faixa-grupo"><span>Aprimoramentos</span><span>{len(apr8)}</span></div>'
          + ''.join(hab(n, quebra_muro(t), TAGS8.get(n)) for n, t in apr8)
          + f'<div class="faixa-grupo"><span>Novas Habilidades</span><span>{len(nov8)}</span></div>'
          + ''.join(hab(n, quebra_muro(t), TAGS8.get(n) if n != 'Visão Espiritual' else None) for n, t in nov8))
    return c9, c8

def p_sequencia():
    c9, c8 = p_seq()
    cit = '<div class="citacao">A visão é de via dupla: toda entidade que ele consiga enxergar também o percebe.</div>'
    fluxo('seq', c9 + cit + c8)
    return (pagina('par', f'<div class="mancha">{conteiner("seq", 1, 251)}</div>', 10, ('Volume I · Caminho do Tolo', 'Sequência 9 · Vidente')),
            pagina('impar', f'<div class="mancha">{conteiner("seq", 2, 251)}</div>', 11, ('Volume I · Caminho do Tolo', 'Sequência 8 · Palhaço')))

def p_artefato():
    L = fonte('v3pt.md', 1336, 1375)
    txt = '\n'.join(L)
    def campo(nome):
        m = re.search(r'\*\*' + re.escape(nome) + r'\.\*\*\s*(.+)', txt)
        return m.group(1) if m else ''
    desc = L[13].strip()
    def itens(titulo):
        i = next(k for k, l in enumerate(L) if l.strip() == f'**{titulo}**')
        out = []
        for l in L[i + 1:]:
            if l.strip().startswith('- '):
                out.append(l.strip()[2:])
            elif out and l.strip():
                break
        return out
    regras = itens('Regras de uso')
    ganchos = itens('Ganchos de aventura')
    notas = re.search(r'\*\*Notas:\*\*\s*(.+)', txt).group(1)
    fontes_ = re.search(r'\*\*Fonte:\*\*\s*(.+)', txt).group(1)
    origem = [('Origem', 'Caminho do Visionário · Sequência 1: Autor'), ('Modo de origem', 'fusão natural, no fim da Segunda Era'),
              ('Guardião', 'Igreja da Deusa da Noite Eterna (roubada por Ince Zangwill) → Adam, que a destruiu para a própria apoteose.'),
              ('Patamar de uso', 'Sequências 1 e 0 (ninguém, oficialmente)')]
    # esquerda: o objeto (página escura, como o catálogo da 1.2)
    c = ceu(210, 297, 330, 55, '#0A090F', livre=[(14, 12, 150, 34), (14, 236, 182, 44)])
    c += f'<div style="position:absolute;left:0;top:0;height:60mm;width:210mm">{nevoa_svg(210, 60, 6, opac=.22, n=8)}</div>'
    c += ('<div style="position:absolute;left:17mm;top:16mm;width:150mm">'
          '<div style="font:400 9pt/1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.08em">Catálogo · Grau 0 · Lord of the Mysteries</div>'
          '<div style="display:flex;align-items:baseline;gap:4mm;margin-top:3mm"><span style="font:700 32pt/1 \'Cinzel Decorative\';color:#D9BC7C">0-08</span>'
          '<span style="font:700 21pt/1.1 Cinzel;color:#F4F2FA">Pena de Alzuhod</span></div>'
          '<div style="font:italic 400 11pt/1.3 \'EB Garamond\';color:#B9B5C6;margin-top:1.6mm">Quill of Alzuhod</div></div>')
    c += f'<div style="position:absolute;right:15mm;top:12mm">{selo_lacre("0", 33)}</div>'
    c += ('<div style="position:absolute;left:47mm;top:52mm;width:116mm;height:176mm;border:.7pt solid #D9BC7C;padding:2.2mm;background:#120F1E">'
          '<div style="position:absolute;inset:1.1mm;border:.3pt solid rgba(217,188,124,.6)"></div>'
          f'<img src="{src("pena")}" style="position:relative;width:100%;height:100%;object-fit:cover"></div>')
    c += '<div style="position:absolute;left:47mm;top:230mm;width:116mm;font:italic 400 8.4pt/11pt \'EB Garamond\';color:#8F8AA3;text-align:center">A Pena de Alzuhod, arte oficial da carta colecionável OC08.</div>'
    linhas = ''.join(f'<div style="padding:1.3mm 0;border-top:.4pt solid rgba(217,188,124,.45)"><div style="font:400 7.6pt/1.1 \'IM Fell SC\';color:#D9BC7C;letter-spacing:.04em">{esc(k)}</div>'
                     f'<div style="font:400 9pt/11.6pt \'EB Garamond\';color:#E6E3F0;margin-top:.6mm">{fmt(v)}</div></div>' for k, v in origem)
    c += f'<div style="position:absolute;left:17mm;top:239mm;width:176mm;display:grid;grid-template-columns:1fr 1fr;column-gap:7mm">{linhas}</div>'
    pe = (f'<div class="page par escura">{c}<div class="folio" style="color:#D9BC7C">{mostrador("#D9BC7C", numerais=False, ponteiros=False, fino=1.2, opac=.6)}'
          '<span style="color:#D9BC7C">54</span></div></div>')
    # direita: a ficha
    defeito = ('<h3 class="perigo">Defeito</h3>' + ''.join(P(x, 'perigo') for x in quebra_muro(campo('Defeito'), 100)))
    corpo = (f'<p class="lede">{fmt(desc)}</p>'
             + H3('Efeito Principal') + ''.join(P(x) for x in quebra_muro(campo('Efeito Principal'), 110))
             + defeito + H3('Protocolo de Selagem') + P(campo('Protocolo de Selagem'))
             + H3('Regras de uso') + UL(regras) + H3('Ganchos de aventura') + UL(ganchos)
             + H3('Notas') + P(notas)
             )
    # fecho da ficha (GUIA 9.3.7): selo, citação e fonte no pé, centrados no espaço que sobra abaixo das colunas
    fecho = ('<div style="flex:1 1 auto;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:6mm 0 0">'
             f'<div style="width:14mm;height:14mm;margin-bottom:3mm;opacity:.8">{mostrador("#B08C4A", ponteiros=False, fino=.8)}</div>'
             '<div class="citacao" style="width:110mm">“Quando você a conhece, ela conhece você.”</div>'
             f'<p style="font:400 8.4pt/11pt \'IM Fell SC\';color:var(--cinza);text-indent:0;margin-top:3mm;letter-spacing:.02em;text-align:center;width:150mm">Fonte · {fmt(fontes_, False)}</p></div>')
    m = f'<div class="mancha" style="display:flex;flex-direction:column"><div class="cols equilibrar" style="flex:none">{corpo}</div>{fecho}</div>'
    pd = pagina('impar', m, 55, ('Volume III · Catálogo: Grau 0', '0-08 · Pena de Alzuhod'))
    return pe, pd

def p_creditos():
    eq = [('Desenvolvimento', 'luckolucy (Discord: @luckolucy)'), ('Diagramação e Edição', 'luckolucy'), ('Criadores das Obras', 'Cuttlefish That Loves Diving'),
          ('Edição', 'luckolucy'), ('Revisão Textual', 'Sushi'), ('Pesquisas para Coerência', 'luckolucy'), ('Revisão do Conteúdo', 'luckolucy')]
    lista = ''.join(f'<div style="display:grid;grid-template-columns:52mm 1fr;padding:1.6mm 0;border-bottom:.4pt solid var(--nevoa-2)">'
                    f'<span style="font:400 8.6pt/13pt \'IM Fell SC\';color:var(--cinza);letter-spacing:.04em">{esc(k)}</span>'
                    f'<span style="font:600 10.4pt/13pt \'EB Garamond\';color:var(--indigo)">{esc(v)}</span></div>' for k, v in eq)
    aviso = ['Beyonders & Mysteries é um projeto sem fins lucrativos criado por fãs, com o intuito de oferecer a possibilidade de se aventurar no universo de Lord of the Mysteries através do RPG de mesa. Este livro de regras tem como objetivo ser completamente gratuito.',
             'Todos os direitos e créditos pela obra original (incluindo universo, história, sistema de poder, caminhos e lore) pertencem a Cuttlefish That Loves Diving e suas respectivas editoras.',
             'A porção textual de regras e mecânicas originais deste sistema é declarada como Conteúdo de RPG Aberto sob a Open RPG Creative License (ORC). Elementos de regras adaptados de outros sistemas utilizam legalmente o conteúdo disponibilizado em seus respectivos System Reference Documents (SRDs) sob licenças abertas compatíveis.']
    esquerda = ('<div class="mancha" style="padding:0 20mm;display:flex;flex-direction:column;justify-content:center">'
                f'<div style="text-align:center;margin:0 0 2mm;color:var(--indigo)">{sigilo("#2C2A5E", 16)}</div>'
                '<h2 style="text-align:center">Créditos e Considerações</h2>' + f'<div style="width:90mm;margin:0 auto">{filete("#B08C4A", 90)}</div>'
                f'<div style="margin:4mm 0 7mm">{lista}</div>'
                + ''.join(P(x, 'sem-recuo') if i == 0 else P(x) for i, x in enumerate(aviso))
                + '<div style="margin-top:7mm;padding:3mm 4mm;background:var(--papel-2);border:.5pt solid var(--nevoa-2)">'
                  '<div style="font:400 8.6pt/1 \'IM Fell SC\';color:var(--ouro);letter-spacing:.05em;margin-bottom:2mm">Versão 2.0 · onde encontrar o projeto</div>'
                  '<p style="text-indent:0;font-size:9.4pt;line-height:13pt">Discord do projeto: <a class="url" href="https://discord.gg/bjMBe835Mh" style="color:inherit">discord.gg/bjMBe835Mh</a><br>'
                  'Pasta pública do projeto no Google Drive: <a class="url" href="https://drive.google.com/drive/folders/1TSLhC0RXWtwCq3kW_er5FbFh6av1NDiZ" style="color:inherit">abrir a pasta</a></p></div></div>')
    pe = pagina('par', esquerda, 2, ('Livro de Regras', 'Créditos'))
    W_ = 'lordofthemysteries.fandom.com/wiki/File:'
    # nomes em chinês: subconjunto TrueType da Noto Serif CJK TC (motor/fonts/BMSerifCJKTC-LICENCA.txt), para o PDF não levar Type 3
    CJK = lambda t: f'<span style="font-family:\'BM Serif CJK TC\',\'Noto Serif CJK TC\',serif;font-size:.92em;white-space:nowrap">{t}</span>'
    # (página, título, descrição, URL sem https://, tipo, rótulo do link)
    artes = [('Capa', 'O Clube de Adivinhação', 'Ilustração de fã de OSOT (Osot-' + CJK('酒保') + ' no Weibo, conta verificada com cerca de 83 mil seguidores; artista citado em vários tópicos do r/LordofTheMysteries), já usada no Livro de Regras 1.2. O recorte é a faixa central, perto de 40% da largura: ficam de fora as laterais e a assinatura do canto, e a assinatura na borda da toalha continua visível. A pintura é de OSOT; o mundo e os personagens, da obra.', 'weibo.com/u/6451743068', 'artista reconhecido', 'weibo.com/u/6451743068 · @Osot-' + CJK('酒保')),
             ('p. 86', 'O Mausoléu do Deus da Morte', 'Arte oficial de local da Yuewen Group (© 2018 Shanghai Xuanting Entertainment). O recorte deixa de fora a faixa, o letreiro e o logotipo do original.', W_ + 'Inverted_Mausoleum_Official.jpg', 'oficial', None),
             ('p. 87', 'Klein caça Lanevus', 'Arte oficial: capa do vol. 8 do Arco 2 (“Faceless”), ' + CJK('黃昏隱士會') + ', da edição de Taiwan licenciada do romance (' + CJK('飛燕文創') + '), ilustração de ' + CJK('阿蟬') + '. Recorte da frente, sem título, número nem letreiro.', W_ + 'Taiwan_Light_Novel_LOTM_Arc_2_Faceless_-_Volume_8_Twight_Hermit_Order_-_Klein_hunting_down_Lanevus_Cover_Art.jpg', 'oficial', None),
             ('p. 88', 'Os fios do Marionetista', 'Arte oficial: key visual do episódio 3 do donghua (Tencent Video e B.CMAY Pictures). Faixa das mãos e dos fios, abaixo do logotipo.', W_ + 'Donghua_Key_Visual_Episode_3.jpg', 'oficial', None),
             ('V. I, p. 8', 'O Tolo no trono, sob a névoa', 'Arte oficial de personagem, da série de retratos oficiais de Klein na LotM Wiki (Official Character Images). A wiki publica este arquivo como o recorte sem fundo do retrato The_Fool.jpg e não informa a edição em que a arte saiu. Assentado sobre o fundo da carta, com a borda do recorte suavizada e a lateral do encosto escurecida.', W_ + 'The_Fool_Official_Crop.png', 'oficial', None),
             ('V. III, p. 54', 'A Pena de Alzuhod', 'Arte oficial, ilustração da carta colecionável OC08 (Cardiverse), arquivo sem moldura, já usada no Volume III 1.2.', W_ + 'Quill_of_Alzuhod.png', 'oficial', None),
             ('Todo o livro', 'Sigilos dos 22 Caminhos, mostradores, molduras e céus', 'Desenhados em código e em vetor pelo Projeto B&M para esta edição', '', 'projeto', None)]
    lin = ''.join(f'<div style="display:grid;grid-template-columns:24mm 1fr;gap:3mm;padding:1.7mm 0;border-bottom:.4pt solid var(--nevoa-2);break-inside:avoid">'
                  f'<span style="font:600 8.6pt/12pt Cinzel;color:var(--ouro)">{esc(p)}</span>'
                  f'<span><span style="display:block;font:600 10.2pt/13pt \'EB Garamond\';color:var(--indigo)">{esc(t)}</span>'
                  f'<span style="display:block;font-size:9.2pt;line-height:12pt">{fmt(d) if "<span" not in d else d}</span>'
                  + (f'<a class="url" href="https://{esc(u)}" style="display:block;font-size:8.4pt;line-height:10.6pt;color:var(--cinza);text-decoration:none">{r or esc(u.replace(W_, "LotM Wiki · File:"))}</a>' if u else '') +
                  f'<span style="display:inline-block;margin-top:1mm;font:400 7.4pt/1 \'IM Fell SC\';letter-spacing:.04em;color:{"#A2122A" if "pendente" in s else "#6E6982"};border:.5pt solid currentColor;border-radius:2mm;padding:.5mm 1.4mm">{esc(s)}</span></span></div>'
                  for p, t, d, u, s, r in artes)
    direita = ('<div class="mancha">'
               '<h2>Créditos das Artes</h2>' + filete()
               + P('Imagem por imagem, na ordem em que aparecem. Arte oficial leva a obra, a edição e o arquivo de origem; arte de fã leva o nome, o @ e o link do artista. Lord of the Mysteries © Yuewen Group e Cuttlefish That Loves Diving; o donghua é da Tencent Video e da B.CMAY Pictures.', 'sem-recuo')
               + f'<div style="margin-top:4mm">{lin}</div>'
               '<div style="margin-top:4mm;text-align:center">'
               f'<div style="width:10mm;height:10mm;margin:0 auto 2mm;opacity:.6">{mostrador("#2C2A5E", fino=.9)}</div>'
               '<p style="text-align:center;text-indent:0;font:italic 400 9pt/12pt \'EB Garamond\';color:var(--cinza)">Composto em Cinzel, Cinzel Decorative, EB Garamond e IM Fell English SC; nomes em chinês em Noto Serif CJK.<br>Beyonders &amp; Mysteries · Versão 2.0 · dezembro de 2026</p></div></div>')
    pd = pagina('impar', direita, 257, ('Livro de Regras', 'Créditos das Artes'))
    return pe, pd

# ------------------------------------------------------------------ montagem
SPREADS = ['Capa e contracapa', 'Abertura de capítulo', 'Texto + tabela + box', 'Grade de cartões',
           'Abertura de Caminho', 'Sequência', 'Ficha de artefato', 'Créditos']

def montar():
    artes()
    FONTES.clear()
    pgs = [p_contracapa(), p_capa(), p_fecho_cap4(), p_abertura_cap5()]
    pgs += list(p_criando())
    pgs += list(p_vantagens())
    pgs += [p_tolo_carta(), p_tolo_escada()]
    pgs += list(p_sequencia())
    pgs += list(p_artefato())
    pgs += list(p_creditos())
    css = open(os.path.join(MOTOR, 'estilo.css'), encoding='utf-8').read().replace('url("fonts/', 'url("../motor/fonts/')
    doc = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Amostras 2.0</title><style>{css}</style></head>'
           f'<body>{"".join(pgs)}{"".join(FONTES)}</body></html>')
    path = os.path.join(OUT, 'amostras.html')
    open(path, 'w', encoding='utf-8').write(doc)
    return path

MEDIR = r"""
() => {
  const out = [];
  document.querySelectorAll('.page').forEach((pg, i) => {
    const r = {pagina: i + 1, transborda: [], ocupacao: null};
    pg.querySelectorAll('.cols').forEach(c => {
      if (c.scrollWidth > c.clientWidth + 2) r.transborda.push('colunas');
    });
    const m = pg.querySelector('.mancha');
    if (m) {
      const mr = m.getBoundingClientRect();
      let fundo = [mr.top, mr.top];
      const meio = mr.left + mr.width / 2;
      m.querySelectorAll('p, li, td, h2, h3, h4, figure, .cartao, .box, .tags, .seq-cab, .faixa-grupo, .citacao, img').forEach(e => {
        for (const q of e.getClientRects()) {
          if (q.width < 1 || q.right < mr.left - 1 || q.left > mr.right + 1) continue;
          const col = (q.left + q.width / 2) < meio ? 0 : 1;
          if (q.bottom > fundo[col]) fundo[col] = q.bottom;
          if (q.bottom > mr.bottom + 1.5) r.transborda.push('abaixo da mancha: ' + e.tagName + ' ' + (e.textContent || '').slice(0, 40));
        }
      });
      r.ocupacao = fundo.map(b => Math.round(100 * (b - mr.top) / mr.height));
    }
    out.push(r);
  });
  return out;
}
"""

def imprimir(path):
    from playwright.sync_api import sync_playwright
    pdf = os.path.join(OUT, 'amostras.pdf')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto('file://' + path)
        pg.wait_for_timeout(600)
        pg.evaluate('document.fonts.ready')
        pg.add_script_tag(path=os.path.join(MOTOR, 'paginador.js'))
        sobra = pg.evaluate('paginarTudo()')
        print('paginador, blocos que continuam no livro:', sobra)
        pg.wait_for_timeout(200)
        med = pg.evaluate(MEDIR)
        pg.pdf(path=pdf, prefer_css_page_size=True, print_background=True)
        b.close()
    json.dump(med, open(os.path.join(OUT, 'medidas.json'), 'w'), ensure_ascii=False, indent=1)
    return pdf, med

def spreads(pdf, dpi=70, sufixo=''):
    import pymupdf
    d = pymupdf.open(pdf)
    out = []
    for s in range(d.page_count // 2):
        ims = []
        for k in (2 * s, 2 * s + 1):
            pix = d[k].get_pixmap(dpi=dpi)
            ims.append(Image.frombytes('RGB', (pix.width, pix.height), pix.samples))
        W = ims[0].width + ims[1].width + 6
        sp = Image.new('RGB', (W, ims[0].height), (40, 38, 48))
        sp.paste(ims[0], (0, 0)); sp.paste(ims[1], (ims[0].width + 6, 0))
        f = os.path.join(OUT, f'spread_{s+1}{sufixo}.png')
        sp.save(f); out.append(f)
    return out

if __name__ == '__main__':
    h = montar()
    pdf, med = imprimir(h)
    for m in med:
        print(m)
    print(spreads(pdf, int(sys.argv[1]) if len(sys.argv) > 1 else 70))
