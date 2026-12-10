"""Conferências de texto de efeitos-v2.md (rodada 3; cópia da r2 com a busca de foco, Atuação e Preparo acrescentada):
1) §3 PT × §3-EN: mesmos números em cada subseção (3.1 a 3.13);
2) referências internas (IDs de item, errata, '1.2', 'a lista', 'o autor') dentro do texto de livro;
3) Anexo A × tabelas Os 22 Caminhos e Distribuição dos caminhos (rb_pt/rb_en), com V1-0035 e X-0001."""
import os, re
B = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
doc = open(os.path.join(B, 'efeitos-v2.md'), encoding='utf-8').read()
pt = doc[doc.index('## 3. Regras'):doc.index('## 3-EN.')]
en = doc[doc.index('## 3-EN.'):doc.index('## 4. Vocabul')]
en = en[en.index('### 3.1'):]

def secoes(t):
    partes = re.split(r'\n### (3\.\d+)', '\n' + t)
    return {partes[i]: partes[i + 1] for i in range(1, len(partes), 2)}

def nums(t):
    t = re.sub(r'(RB|V\d|X)-\d{4}', ' ', t)
    t = re.sub(r'\bE\d\d\b', ' ', t)
    t = t.replace('.', '').replace(',', '')
    return sorted(re.findall(r'\d+', t))

sp, se = secoes(pt), secoes(en)
print('== 1) números PT × EN por subseção')
for k in sp:
    a, b = nums(sp[k]), nums(se.get(k, ''))
    print(k, 'OK' if a == b else f'DIFERE PT-EN={sorted(set(a)-set(b))} EN-PT={sorted(set(b)-set(a))}')

print('\n== 2) referências que não são texto de livro, e restos de foco/Atuação/Preparo')
pad = r'(RB|V\d|X)-\d{4}|[Ff]oco|[Ff]ocos|[Ff]ocus|[Ff]oci|Ligação mística|[Mm]ystical link|Preparo|Preparation|\bActing\b|\berrat\w+ E\d\d|\bE\d\d\b|\b1\.2\b|aceitos na lista|accepted in the list|o autor (decidiu|aprovou)|the author (decided|approved)|Anexo A|Annex A|Índice de Habilidades|Ability Index|procedimento de Autoridades|Authority procedure'
for nome, t in (('PT', pt), ('EN', en)):
    for k, s in secoes(t).items():
        achados = sorted(set(m.group(0) for m in re.finditer(pad, s)))
        if achados:
            print(nome, k, '->', ', '.join(achados))

print('\n== 3) Anexo A × Livro de Regras')
fonte = os.path.join(B, 'fontes')
rbpt = open(os.path.join(fonte, 'rb_pt.md'), encoding='utf-8').read()
rben = open(os.path.join(fonte, 'rb_en.md'), encoding='utf-8').read()
anexo = doc[doc.index('## Anexo A'):doc.index('## Anexo B')]
lin = [l for l in anexo.splitlines() if l.startswith('| Caminho ') and '| Perfil |' not in l]
def limpa(s):
    return s.replace('\\', '').replace('*', '').strip()
tab_pt = {}
for l in rbpt.splitlines():
    m = re.match(r'\|.*?\| (Caminho [^|]+?)Sequência 9: [^|]+\| ([^|]+) \|', limpa(l))
    if m:
        tab_pt[m.group(1).strip()] = m.group(2).strip()
tab_en = {}
for l in rben.splitlines():
    m = re.match(r'\|.*?\| ([^|]+? Pathway)Sequence 9: [^|]+\| ([^|]+) \|', limpa(l))
    if m:
        tab_en[m.group(1).strip()] = m.group(2).strip()
dist = {}
for l in rbpt.splitlines():
    m = re.match(r'\| (Caminho [^|]+?) \| (Místico|Misto|Corpóreo) \| [^|]+ \| [^|]+ \| ([^|]+) \|', limpa(l))
    if m:
        dist[m.group(1).strip()] = (m.group(2), m.group(3).strip())
ajuste_pt = {'Caminho da Escuridão': 'Ocultação, Sonhos, Tranquilidade, Infortúnio, Escuridão, Terror e Corpo Espiritual',
             'Caminho da Porta': 'Espaço, Selagem, Ocultação e Replicação'}
ordem_en = list(tab_en.keys())
for i, l in enumerate(lin):
    c = [x.strip() for x in l.strip('|').split('|')]
    cam, perfil, dpt, den, ass = c
    dpt_c = re.sub(r' \(V1-0035\)', '', dpt)
    esperado = ajuste_pt.get(cam, tab_pt.get(cam, '?'))
    ok1 = dpt_c == esperado
    ok2 = dist.get(cam, ('?', '?'))[0] == perfil and dist[cam][1] == ass.split(' / ')[0]
    en_esp = tab_en[ordem_en[i]] if i < len(ordem_en) else '?'
    if cam == 'Caminho da Escuridão':
        en_esp = 'Concealment, Dreams, Tranquility, Misfortune, Darkness, Horror, and Spirit Body'
    ok3 = den == en_esp
    print(f'{cam:34} domínios PT {"OK" if ok1 else "DIFERE"} | perfil+assinatura {"OK" if ok2 else "DIFERE"} | domains EN {"OK" if ok3 else "DIFERE: "+den+" x "+en_esp}')
