"""Rodada 3, critério (f): a oficina nas Sequências baixas sem Atuação e Preparo.
Reserva (rb_pt, Espiritualidade e Integridade por Sequência): Seq 9 = 2/1/1, Seq 8 = 4/3/2 (Místico/Misto/Corpóreo).
Investimento máximo = metade, para cima (RB-0049): Seq 9 = 1/1/1; Seq 8 = 2/2/1.
Compara: 1.2 (só pontos), 2.0 de r2 (focos: Atuação -1 e Preparo -1 livres), 2.0 atual (só Espiritualidade e Similaridade)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3_motor import p_ge, p_fc, media_piso0

def linha(rot, n, d):
    d = max(3, d)
    return (f'{rot:<46} {n:>2}d dif {d:>2}: P>=1 {100*p_ge(n,d,1):5.1f}%  P>=2 {100*p_ge(n,d,2):5.1f}%  '
            f'P>=3 {100*p_ge(n,d,3):5.1f}%  média {media_piso0(n,d):.2f}  FC {100*p_fc(n,d):4.1f}%')

for seq, pts in ((9, 1), (8, 2)):
    for ass in (1, 2, 3):
        n = pts + ass
        print(f'\n## Seq {seq}, assinatura {ass} ({n} dados)')
        for base, nome in ((6, 'própria Sequência / verbo do patamar'), (8, 'uma acima ou uso torcido'), (10, 'duas acima')):
            print(linha(f'{nome}: 1.2 (só {pts} dado(s))', pts, base))
            print(linha(f'{nome}: 2.0 atual, sem modificador', n, base))
            print(linha(f'{nome}: 2.0 atual, -1 Espiritualidade', n, base - 1))
            if seq == 8:
                print(linha(f'{nome}: 2.0 atual, -2 Espiritualidade (Místico/Misto)', n, base - 2))
            print(linha(f'{nome}: 2.0 de r2 (Atuação+Preparo, -2 sem gasto)', n, base - 2))

print('\n## §5.2: quanto a Espiritualidade investida corta a Falha Catastrófica a partir da dif 10')
for n in (3, 4, 5, 8, 12):
    base = p_fc(n, 10)
    print(f'{n:>2} dados: dif 10 {100*base:4.1f}% | -1 (dif 9) {100*p_fc(n,9):4.1f}% (x{p_fc(n,9)/base:.2f}) | '
          f'-2 (dif 8) {100*p_fc(n,8):4.1f}% (x{p_fc(n,8)/base:.2f}) | -3 (dif 7) {100*p_fc(n,7):4.1f}% (x{p_fc(n,7)/base:.2f})')
print('\nQuem alcança -3 só com Espiritualidade (investimento máx. >= 3, reserva >= 5): Místico Seq 7+, Misto Seq 7+, Corpóreo Seq 6+.')
print('Seq 9: máx. -1 (todos os perfis); Seq 8: máx. -2 (Místico e Misto), -1 (Corpóreo). Similaridade: -1 só contra alvo com imitação fiel.')
