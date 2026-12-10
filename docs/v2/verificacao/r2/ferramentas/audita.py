"""Auditoria automática por item (rodada 3). Para cada item:
 - frases atuais (“...” depois de trocar/apagar/replace/delete/depois de/after...) procuradas nas fontes do lado certo (PT/EN);
 - textos novos (“...” depois de por/with/→/acrescentar/add/insert/o item/the item/a caixa/the box/a linha/the row/nota/note)
   varridos para: pronome he/his/him no EN, termos proibidos (Maldição/curse p/ Defeito, Willpower, selamento, Larceny,
   foco de conjuração, Atuação/Preparo como redutor), reticências, 'same/idem/equivalentes';
 - número de trocas no PT e no EN.
Uso: python3 audita.py ARQ.jsonl [IDs] """
import json, re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from q import find, ALL, norm
PT = [f for f in ALL if f.endswith('pt')]; EN = [f for f in ALL if f.endswith('en')]
def split_lang(s):
    m = re.search(r'(?:^|[\s/|·;.])EN\s*:', s)
    return (s, '') if not m else (s[:m.start()], s[m.start():])
ATUAL = re.compile(r'(trocar|apagar|depois de|antes de|substituir|replace|delete|after|before|remove|remover|cortar|a frase|the sentence|a linha|the row|o item|the item|célula|cell|header|cabeçalho|o trecho|the passage)\s*(\[[^\]]*\]\s*)?(“|")?$', re.I)
NOVO = re.compile(r'(por|with|→|->|acrescentar|add|inserir|insert|vira|becomes|passa a|reads in full|o item|the item|a caixa|the box|a nota|the note|o parágrafo|the paragraph|o box|a linha nova|the new row|a frase|the sentence|item:|box:|nota:|note:|texto novo|new text)\s*:?\s*$', re.I)
PRON = re.compile(r"\b(he|him|his|himself)\b", re.I)
PROIB = [(r'\bMaldição\b|\bmaldição\b', 'Maldição'), (r'\b[Cc]urse[sd]?\b', 'curse'), (r'Willpower|willpower', 'Willpower'),
         (r'[Ss]elamento', 'selamento'), (r'Larceny', 'Larceny'), (r'\bfoco[s]? de conjura|\bfocos?\b|\bFocos?\b|\bfocus\b|\bfoci\b|Focus', 'foco'),
         (r'\.\.\.|…', 'reticências'), (r'\b(same|idem|equivalentes?|equivalent ones)\b', 'same/idem'), (r'lomworld', 'lomworld')]
def quotes(txt):
    txt = re.sub(r'"([^"]{20,}?)"', lambda m: '“' + m.group(1) + '”', txt)
    out = []
    for m in re.finditer(r'“(.+?)”', txt, flags=re.S):
        pre = txt[max(0, m.start() - 60):m.start()].rstrip()
        pre = re.sub(r'\[[^\]]*\]\s*$', '', pre).rstrip()
        role = 'atual' if ATUAL.search(pre + ' ') or re.search(r'(trocar|replace|apagar|delete|depois de|after|antes de|before)[^“]{0,40}$', pre, re.I) else ('novo' if NOVO.search(pre) or re.search(r'(por|with|→)\s*$', pre, re.I) else '?')
        out.append((role, m.group(1)))
    return out
def audita(r, texto=None):
    s = texto if texto is not None else (r.get('sugestao') or r.get('correcao') or '')
    pt, en = split_lang(s)
    linhas = []
    nt = {'PT': 0, 'EN': 0}
    for lado, t, arqs in (('PT', pt, PT), ('EN', en, EN)):
        for role, q in quotes(t):
            if role == 'atual' and len(q) > 8:
                nt[lado] += 1
                if not find(','.join(arqs), q):
                    alt = find('all', q)
                    linhas.append(f'  NAO ACHADA {lado} atual{" (achada no outro idioma)" if alt else ""}: “{q[:140]}”')
            elif role in ('novo', '?'):
                if role == '?' and len(q) > 25 and find(','.join(arqs), q):
                    continue  # é texto que já existe (âncora/rótulo)
                if lado == 'EN':
                    ps = sorted(set(p.lower() for p in PRON.findall(q)))
                    if ps: linhas.append(f'  EN novo com {ps}: “{q[:160]}”')
                for pat, nome in PROIB:
                    if re.search(pat, q):
                        linhas.append(f'  {lado} novo com {nome}: “{q[:140]}”')
    fora = re.sub(r'“.+?”', '“”', s, flags=re.S)
    for pat, nome in ((r'\.\.\.|…', 'reticências'), (r'\b(same|idem|ditto|equivalentes?|e assim por diante|etc\.)\b', 'same/idem/etc.')):
        for m in re.finditer(pat, fora, flags=re.I):
            linhas.append(f'  instrução com {nome}: …{fora[max(0,m.start()-60):m.end()+30]}…')
    cab = f"trocas PT {nt['PT']} / EN {nt['EN']}"
    return cab, linhas
if __name__ == '__main__':
    rows = [json.loads(l) for l in open(sys.argv[1], encoding='utf-8')]
    sel = sys.argv[2].split(',') if len(sys.argv) > 2 else None
    for r in rows:
        if sel and r['id'] not in sel: continue
        cab, ls = audita(r)
        print(f"### {r['id']} [{r.get('decisao')}] {cab}")
        for l in ls: print(l)
