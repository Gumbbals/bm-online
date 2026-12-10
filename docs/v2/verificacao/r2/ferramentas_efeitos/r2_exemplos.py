"""Refaz os 15 exemplos da §6 de efeitos-v2.md (versão de 10/12), dado a dado, com o motor r2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_motor import faces_res, p_ge, p_fc, media_piso0, ritual, ritual_mc, valor

# (id, parada, dif, faces, resultado escrito, P escrito (%), k para P)
EX = [
 ('1',   3, 4, [7,4,1], 1, 88, 1),
 ('1b',  3, 4, None, None, 69, 2),
 ('2',   4, 5, [9,6,3,2], 2, 72, 2),
 ('3',   4, 4, [10,6,2,5], 4, 35, 4),
 ('4',   6, 4, [8,7,3,5,6,10], 6, 26, 6),
 ('5',   6, 6, [9,8,6,4,10,2], 5, 22, 5),
 ('6',   5, 7, [4,1,3,2,6], 'FC', 4.7, None),
 ('6b',  5, 7, None, None, 80, 1),
 ('6pdc',4, 6, [5,6,2,9], 2, None, None),
 ('7',   7, 5, [8,6,7,3,10,6,2], 6, 27, 6),
 ('8',   7, 6, [7,9,2,6,4,8,3], 4, 50, 4),
 ('9',   9, 4, [6,9,10,4,7,5,1,8,10], 9, 17, 9),
 ('10',  9, 5, [7,5,9,2,6,8,1,4,10], 6, 49, 6),
 ('10b', 9, 5, None, None, 89, 3),
 ('11', 10, 6, [9,3,8,10,2,5,8,6,1,7], 6, 42, 6),
 ('12a',10, 8, [8,3,9,10,2,5,7,8,1,6], 4, None, None),
 ('12b',10, 8, [4,2,7,3,6,5,2,7,2,3], 0, None, None),
 ('12c',10, 9, [9,8,10,4,8,2,5,6,9,3], 4, None, None),
 ('13a',10, 8, [8,9,3,2,10,5,4,7,6,1], 3, None, None),
 ('13b',10, 8, [5,3,7,2,6,4,2,7,3,5], 0, None, None),
 ('13c',10, 9, [9,4,10,2,3,5,9,6,1,7], 3, None, None),
 ('13d',10, 9, [3,1,5,2,6,4,7,8,2,5], 'FC', None, None),
 ('14', 12, 3, [6,4,9,2,5,7,10,4,1,8,5,3], 10, 54, 10),
 ('15', 10, 8, [8,2,9,5,10,7,4,9,1,3], 4, 41, 4),
]
div = 0
for i, n, d, faces, res, P, k in EX:
    out = f'Ex {i:>4}: parada {n:>2}, dif {d}'
    if faces is not None:
        assert len(faces) == n, (i, len(faces), n)
        r = faces_res(faces, d)
        ok = r == res
        div += not ok
        out += f' | faces -> {r} (escrito {res}) {"OK" if ok else "DIVERGE"}'
    if P is not None:
        p = 100 * (p_fc(n, d) if res == 'FC' and k is None else p_ge(n, d, k))
        casas = 1 if P != int(P) else 0
        ok = abs(round(p, casas) - P) < 0.51
        div += not ok
        out += f' | P {p:.2f}% (escrito {P}%) {"OK" if ok else "DIVERGE"}'
    print(out)

print('\n-- alocações (soma = sucessos)')
aloc = {'1': [1], '2': [1,1], '3': [1,2,1], '4': [1,1,2,1,1], '5': [1,2,2], '7': [1,3,2], '8': [1,3],
        '9': [1,1,3,2,2], '11': [1,2,1,2], '14': [1,3,4,2], '15': [1,2,1]}
tot = {'1':1,'2':2,'3':4,'4':6,'5':5,'7':6,'8':4,'9':9,'11':6,'14':10,'15':4}
for k_, v in aloc.items():
    print(f'Ex {k_}: soma {sum(v)} = {tot[k_]} {"OK" if sum(v)==tot[k_] else "DIVERGE"}')

print('\n-- resistências')
print('Ex 4: líder Det. 3 contra 3: P(>=1) =', f'{100*p_ge(3,3,1):.1f}%', '(1 sucesso: Amedrontado 2 -> 1 = Leve -> Atordoado pela tabela)')
print('Ex 7: vigia Det. 3 contra 4: 1 sucesso -> 3-1 = 2 -> Moderada -> Adormecido rebaixa a Confuso')
print('Ex 14: morador 3 dados contra 7: P(>=2) =', f'{100*p_ge(3,7,2):.1f}%', '| P(>=3) =', f'{100*p_ge(3,7,3):.1f}%', '(3 sucessos deixam 1: Atordoado, não Confuso)', '| 2 dados P(>=2) =', f'{100*p_ge(2,7,2):.1f}%')

print('\n-- rituais')
print('Ex 12: meta 8, 10d dif 8, até 9 rolagens:', f'{100*ritual(10,8,8,9):.1f}%', '(MC', f'{100*ritual_mc(10,8,8,9,N=60000):.1f}%)')
print('Ex 12: se o custo escrito da Convocação (1 por sucesso além do 5º = 3) sair da mesma reserva 9: 6 rolagens ->', f'{100*ritual(10,8,8,6):.1f}%')
print('Ex 13: meta 12, 10d dif 8, 12 rolagens:', f'{100*ritual(10,8,12,12):.1f}%')
print('Ex 13: dif 10, 10d: média piso0', round(media_piso0(10,10),2), '| FC', f'{100*p_fc(10,10):.1f}%')
print('Ex 13 lição: dif 6, meta 12, 11 rolagens (1 ponto de foco sai da reserva 12):', f'{100*ritual(10,6,12,11):.2f}%', '| 12 rolagens:', f'{100*ritual(10,6,12,12):.2f}%')

print('\n-- alternativas usadas nas correções')
print('Ex 5 com a Piroquinesia corrigida (RB-0046: sala = 1): mesmos 5 sucessos; P(>=5) 6d dif 6 =', f'{100*p_ge(6,6,5):.1f}%')
print('Ex 9 a partir de Sequência já passada (dif 4 -1 conj = 3): faces ->', faces_res([6,9,10,4,7,5,1,8,10], 3), '| P(>=9) 9d dif 3 =', f'{100*p_ge(9,3,9):.1f}%')
print('Ex 11 como improviso (dif 6 -1 atuação = 5): faces ->', faces_res([9,3,8,10,2,5,8,6,1,7], 5), '| P(>=7) 10d dif 5 =', f'{100*p_ge(10,5,7):.1f}%', '| P(>=6) =', f'{100*p_ge(10,5,6):.1f}%')
print('Ex 5 se o ponto escrito baixasse a dificuldade (dif 5): faces ->', faces_res([9,8,6,4,10,2], 5))
print('Ex 15 se os 2 pontos escritos baixassem a dificuldade (dif 6): faces ->', faces_res([8,2,9,5,10,7,4,9,1,3], 6))
print('\nDIVERGÊNCIAS nos exemplos:', div)
