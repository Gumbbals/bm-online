"""Refaz a §5 de efeitos-v2.md célula por célula e compara com o texto (lido do próprio arquivo)."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_motor import p_ge, p_fc, media_piso0, media_liq, ritual, ritual_mc, mc_basico

DOC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'efeitos-v2.md')
txt = open(DOC, encoding='utf-8').read()
sec5 = txt[txt.index('## 5. Probabilidades'):txt.index('## 6. Quinze exemplos')]

def num(s):
    return float(s.replace(',', '.').replace('%', '').strip())

erros = 0
# 5.1
print('## 5.1 (dif 6): P(>=1) · média com piso 0  [média líquida sem piso]')
b51 = sec5[sec5.index('**5.1'):sec5.index('**5.2')]
for linha in b51.splitlines():
    m = re.match(r'\| (\d) \| (.+) \|$', linha)
    if not m:
        continue
    seq = int(m.group(1)); n0 = 10 - seq
    cels = [c.strip() for c in m.group(2).split('|')]
    for extra, cel in zip((0, 1, 3, 5), cels):
        n = n0 + extra
        p, mu = cel.split('·')
        pc, muc = 100 * p_ge(n, 6, 1), media_piso0(n, 6)
        ok = abs(round(pc) - num(p)) < 0.5 and abs(round(muc, 1) - num(mu)) < 0.05
        if not ok:
            erros += 1
        print(f'Seq {seq} +{extra}: texto {cel:>11} | calc {pc:.1f}% · {muc:.2f} [{media_liq(n,6):.2f}] {"OK" if ok else "DIVERGE"}')
# 5.2
print('\n## 5.2 Falha Catastrófica')
for linha in sec5.splitlines():
    m = re.match(r'\| (3|5|8|12) \| ([\d,]+%) \| ([\d,]+%) \| ([\d,]+%) \| ([\d,]+%) \|$', linha)
    if not m:
        continue
    n = int(m.group(1))
    for d, cel in zip((4, 6, 8, 10), m.groups()[1:]):
        pc = 100 * p_fc(n, d)
        ok = abs(round(pc, 1) - num(cel)) < 0.051
        erros += not ok
        print(f'{n} dados dif {d}: texto {cel} calc {pc:.2f}% {"OK" if ok else "DIVERGE"}')
    print(f'   (dif 7: {100*p_fc(n,7):.2f}%  -> razão dif7/dif10 = {p_fc(n,7)/p_fc(n,10):.2f})')
# 5.3
print('\n## 5.3 P(>=N)')
for linha in sec5.splitlines():
    m = re.match(r'\| (\d+) \| (\d+) \| (\d+%) \| (\d+%) \| (\d+%) \| (\d+%) \|$', linha)
    if not m:
        continue
    n, d = int(m.group(1)), int(m.group(2))
    for k, cel in zip((2, 3, 4, 5), m.groups()[2:]):
        pc = 100 * p_ge(n, d, k)
        ok = abs(round(pc) - num(cel)) < 0.5
        erros += not ok
        print(f'{n}d dif {d} >= {k}: texto {cel} calc {pc:.1f}% {"OK" if ok else "DIVERGE"}')
# 5.4
print('\n## 5.4 Rituais (modelo §3.12; rolagens = min(Determinação + pontos de Sequência, reserva))')
casos = [('Seq.7 Místico', 3, 3, 5, 6, 6, 10, 91), ('Seq.4 Místico m12', 6, 4, 7, 12, 8, 12, 86),
         ('Seq.4 Místico m20', 6, 4, 7, 12, 8, 20, 63), ('Seq.3 Místico', 7, 5, 7, 14, 8, 30, 61),
         ('Seq.1 Místico', 9, 5, 9, 18, 8, 50, 52)]
for nome, pts, ass, det, res, d, meta, txtp in casos:
    n = pts + ass; R = min(det + pts, res)
    pc = 100 * ritual(n, d, meta, R)
    mc = 100 * ritual_mc(n, d, meta, R, N=60000)
    ok = abs(round(pc) - txtp) < 0.5
    erros += not ok
    print(f'{nome}: {n} dados, dif {d}, meta {meta}, {R} rolagens (teto {det+pts}, reserva {res}) -> {pc:.1f}% (MC {mc:.1f}%) texto {txtp}% {"OK" if ok else "DIVERGE"}')
    print(f'   sem o teto Determinação+Sequência (só a reserva): {res} rolagens -> {100*ritual(n,d,meta,res):.1f}%')
print('\nConferência Monte Carlo de três células da 5.1/5.2:')
for n, d in ((1, 6), (6, 6), (5, 7)):
    g, mu, fc = mc_basico(n, d)
    print(f'  {n}d dif {d}: MC P>=1 {100*g:.1f}% média piso0 {mu:.2f} FC {100*fc:.2f}% | exato {100*p_ge(n,d,1):.1f}% {media_piso0(n,d):.2f} {100*p_fc(n,d):.2f}%')
print('\nDIVERGÊNCIAS na §5:', erros)
