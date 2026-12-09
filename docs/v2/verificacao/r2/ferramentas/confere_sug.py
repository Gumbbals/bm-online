"""Conferência automática de sugestões/erratas (verificador r2).
Para cada item:
  1. separa o texto PT e o EN da 'sugestao' (marca 'EN:');
  2. extrai as frases ATUAIS (depois de trocar/apagar/depois de/antes de/replace/delete/after/before)
     e as NOVAS (depois de por/with/acrescentar/add/inserir/insert);
  3. procura cada frase atual nos manuscritos (PT no lado PT, EN no lado EN) e diz em que linhas está,
     se essas linhas aparecem no item (local/sugestao) e quantas vezes a frase ocorre nos 10 arquivos;
  4. confere as citações entre aspas simples da 'evidencia';
  5. procura padrões proibidos no texto novo: reticências, same/idem, Maldição, selamento, Willpower,
     lomworld, pronomes he/him/his/himself/she/her no EN novo (errata E05), 'Tabela 8.x' etc.
Uso: python3 confere_sug.py ARQ.jsonl [ID,ID...] > saida.txt
"""
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import find, ALL, norm

LIV = {'RB': ['rb_pt', 'rb_en'], 'V1': ['v1pt', 'v1en'], 'V2': ['v2pt', 'v2en'], 'V3': ['v3pt', 'v3en'],
       'V4': ['v4pt', 'v4en'], 'X': ALL}
PT = [f for f in ALL if f.endswith('pt')]
EN = [f for f in ALL if f.endswith('en')]

ATUAL = r'(trocar|apagar|depois de|antes de|substituir|replace|delete|after|before|remove|remover|cortar|em)\s*$'
NOVO = r'(por|with|acrescentar|add|inserir|insert|by|para|to|texto novo|new text|fica)\s*:?\s*$'


def split_lang(s):
    m = re.search(r'(?:^|[\s/|·;.])EN\s*:', s)
    if not m:
        return s, ''
    return s[:m.start()], s[m.start():]


def quotes_with_role(s):
    out = []
    for m in re.finditer(r'“(.+?)”', s, flags=re.S):
        pre = s[max(0, m.start() - 40):m.start()]
        pre_l = pre.lower().rstrip()
        role = '?'
        if re.search(ATUAL, pre_l):
            role = 'atual'
        elif re.search(NOVO, pre_l):
            role = 'novo'
        out.append((role, m.group(1), m.start()))
    return out


def nums_item(r):
    txt = ' '.join(str(r.get(k, '')) for k in ('local', 'sugestao', 'evidencia', 'problema'))
    ns = set()
    for m in re.finditer(r'(\d{1,5})(?:\s*[–-]\s*(\d{1,5}))?', txt):
        a = int(m.group(1))
        b = int(m.group(2)) if m.group(2) else a
        if b - a < 400 and b >= a:
            ns.update(range(a, b + 1))
        else:
            ns.add(a)
    return ns


PROIB = [
    (r'\.\.\.|…', 'reticências'),
    (r'\b(idem|ditto|igual ao PT|as above|como acima)\b', 'idem'),
    (r'Maldi[çc][ãa]o', 'Maldição'),
    (r'[Ss]elamento', 'selamento'),
    (r'Willpower', 'Willpower'),
    (r'lomworld', 'lomworld'),
    (r'Tabela \d+\.x|Table \d+\.x', 'tabela sem número'),
    (r'\bVigor roll', 'Vigor roll (EN usa Stamina?)'),
    (r'\bCurse\b', 'Curse (EN usa Flaw?)'),
    (r'\bsealing\b', None),
]
PRON = r"\b(he|him|his|himself|she|her|hers|herself)\b"


def checa(r, verbose=True):
    rid = r['id']
    s = r.get('sugestao', '') or ''
    fs = LIV.get(r['livro'], ALL)
    nums = nums_item(r)
    pt, en = split_lang(s)
    linhas = [f"### {rid} [{r['livro']}] decisao={r.get('decisao')} grav={r.get('grav')} idioma={r.get('idioma')} liga={r.get('liga')}"]
    if r.get('decisao') == 'recusada':
        linhas.append('   RECUSADA: ' + (r.get('motivo_decisao') or '')[:300])
    if not en and r.get('idioma') != 'PT':
        linhas.append('   !! sem marca EN: na sugestao')
    if re.search(r'EN\s*:\s*sem mudan', s) and r.get('idioma') == 'ambos':
        linhas.append('   !! EN: sem mudança, mas idioma=ambos')
    # instruções (fora das aspas): same/idem/reticências/equivalentes
    fora_aspas = re.sub(r'“.+?”', '“”', s, flags=re.S)
    for pat, nome in [(r'\.\.\.|…', 'reticências'), (r'\b(same|idem|ditto|as above|como acima|equivalentes?|etc\.?)\b', 'same/idem/etc.'),
                      (r'\b(conforme|segundo) (o|a) (PT|item)\b', 'remete ao PT')]:
        for m in re.finditer(pat, fora_aspas, flags=re.I):
            ctx = fora_aspas[max(0, m.start()-50):m.end()+30].replace('\n', ' ')
            linhas.append(f'   !! instrução com {nome}: ...{ctx}...')
    for lado, txt, arqs in (('PT', pt, PT), ('EN', en, EN)):
        for role, qt, pos in quotes_with_role(txt):
            if role == 'novo' or role == '?':
                for pat, nome in PROIB:
                    if nome and re.search(pat, qt):
                        linhas.append(f'   !! {lado} novo/{role} com {nome}: “{qt[:120]}”')
                if lado == 'EN':
                    ps = re.findall(PRON, qt, flags=re.I)
                    if ps:
                        linhas.append(f'   !! EN novo com pronome {sorted(set(p.lower() for p in ps))}: “{qt[:140]}”')
            if role in ('atual', '?') and len(qt) > 6:
                if '...' in qt or '…' in qt:
                    linhas.append(f'   !! {lado} atual com reticências: “{qt[:100]}”')
                hits = find(','.join(arqs), qt)
                if not hits:
                    # tenta com fragmento inicial (frase longa pode ter mudança de formatação)
                    tag = 'NAO ACHADA' if role == 'atual' else '(nova?)'
                    if role == 'atual':
                        linhas.append(f'   {tag} {lado} atual: “{qt[:160]}”')
                    continue
                ondes = sorted({(h[0], h[1]) for h in hits})
                comlinha = [o for o in ondes if any(abs(o[1] - n) <= 1 for n in nums)]
                semlinha = [o for o in ondes if o not in comlinha]
                # OK: todas as ocorrências estão em linhas citadas no item; OK+n: há n ocorrências em linhas não citadas
                tag = ('OK' if not semlinha else f'OK+{len(semlinha)} NAO CITADAS') if comlinha else 'LINHA?'
                if role == '?':
                    tag = '(existe) ' + tag
                desc = ','.join(f'{a}:{b}' for a, b in ondes[:8]) + (f' +{len(ondes)-8}' if len(ondes) > 8 else '')
                linhas.append(f'   {tag} {lado} {role} [{len(ondes)}x: {desc}] “{qt[:110]}”')
    # evidência
    ev = r.get('evidencia', '') or ''
    for qt in re.findall(r"(?<![A-Za-zÀ-ÿ])'(.+?)'(?![A-Za-zÀ-ÿ])", ev):
        if len(qt) <= 4:
            continue
        hits = find(','.join(fs), qt)
        if hits:
            desc = ','.join(sorted({f'{h[0]}:{h[1]}' for h in hits})[:5])
            semlinha = [h for h in hits if not any(abs(h[1] - n) <= 1 for n in nums)]
            tag = 'ev OK' if len(semlinha) < len(hits) else 'ev LINHA?'
            linhas.append(f'   {tag} [{desc}] \'{qt[:100]}\'')
        else:
            h2 = find('all', qt)
            if h2:
                linhas.append(f"   ev OUTRO [{','.join(sorted({f'{h[0]}:{h[1]}' for h in h2})[:4])}] '{qt[:100]}'")
            else:
                linhas.append(f"   ev NAO ACHADA '{qt[:120]}'")
    nev = len(ev.split())
    lim = 130 if r.get('cat') in ('MAT', 'EQU') else 120
    if nev > lim:
        linhas.append(f'   !! evidencia com {nev} palavras (> {lim})')
    return linhas


if __name__ == '__main__':
    rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
    sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    for r in rows:
        if sel and r['id'] not in sel:
            continue
        print('\n'.join(checa(r)))
