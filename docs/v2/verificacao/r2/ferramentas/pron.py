"""Lista he/his/him/himself nos textos novos EN (depois de with/por/add) de um item, com a linha citada antes.
Uso: python3 pron.py ARQ.jsonl ID"""
import json, re, sys
rows = {json.loads(l)['id']: json.loads(l) for l in open(sys.argv[1], encoding='utf-8')}
s = rows[sys.argv[2]]['sugestao']
m0 = re.search(r'(?:^|[\s/|·;.])EN\s*:', s); en = s[m0.start():] if m0 else ''
for m in re.finditer(r'(?:\[?(v[1-4]en|rb_en):?(\d+)\]?|l\.\s*(\d+))?[^“]{0,200}?(?:with|por|add|acrescentar|vale)\s*“(.+?)”', en, re.S):
    t = m.group(4); ln = m.group(2) or m.group(3)
    ps = [(p.group(0), t[max(0, p.start()-50):p.end()+30]) for p in re.finditer(r'\b(he|his|him|himself)\b', t, re.I)]
    for p, c in ps: print(f'l.{ln}: {p} | …{c}…')
