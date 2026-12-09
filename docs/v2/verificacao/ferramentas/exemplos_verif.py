import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from dados import pge, fcat
from efeitos_verif import faces_liq, eh_cat, ritual, media_piso0, media_liq
EX = [  # (n, parada, dif, faces, resultado declarado, P declarado, k para P)
 (1, 3, 4, [7,4,1], 1, 88, 1),
 ('1b', 3, 4, None, None, 69, 2),
 (2, 4, 5, [9,6,3,2], 2, 72, 2),
 (3, 4, 4, [10,6,2,5], 4, 35, 4),
 (4, 6, 5, [8,7,3,5,6,10], 6, 17, 6),
 (5, 6, 6, [9,8,6,4,10,2], 5, 22, 5),
 (6, 5, 7, [4,1,3,2,6], 'FC', 4.7, None),
 ('6b', 5, 7, None, None, 80, 1),
 ('6pdc', 4, 6, [5,6,2,9], 2, None, None),
 (7, 7, 5, [8,6,7,3,10,6,2], 6, 27, 6),
 (8, 7, 6, [7,9,2,6,4,8,3], 4, 50, 4),
 (9, 9, 5, [6,9,10,4,7,5,1,8,10], 8, 19, 8),
 (10, 9, 6, [7,5,9,2,6,8,1,4,10], 5, 50, 5),
 (11, 10, 6, [9,3,8,10,2,5,8,6,1,7], 6, 42, 6),
 ('12a', 10, 8, [8,3,9,10,2,5,7,8,1,6], 4, None, None),
 ('12b', 10, 8, [4,2,7,3,6,5,2,7,2,3], 0, None, None),
 ('12c', 10, 9, [9,8,10,4,8,2,5,6,9,3], 4, None, None),
 ('13a', 10, 8, [8,9,3,2,10,5,4,7,6,1], 3, None, None),
 ('13b', 10, 8, [5,3,7,2,6,4,2,7,3,5], 0, None, None),
 ('13c', 10, 9, [9,4,10,2,3,5,9,6,1,7], 3, None, None),
 ('13d', 10, 9, [3,1,5,2,6,4,7,8,2,5], 'FC', None, None),
 (14, 12, 4, [6,4,9,2,5,7,10,4,1,8,5,3], 9, 50, 9),
 (15, 10, 8, [8,2,9,5,10,7,4,9,1,3], 4, 41, 4),
]
for n, pool, d, faces, res, P, k in EX:
    out = f'Ex {n}: parada {pool}, dif {d}'
    if faces is not None:
        assert len(faces) == pool, (n, len(faces), pool)
        r = 'FC' if eh_cat(faces, d) else faces_liq(faces, d)
        out += f' | faces→{r} (declarado {res}) {"OK" if r == res else "DIVERGE"}'
    if P is not None:
        if res == 'FC' and k is None:
            p = 100 * fcat(pool, d)
        else:
            p = 100 * pge(pool, d, k)
        out += f' | P calc {p:.1f}% (declarado {P}%) {"OK" if abs(round(p, 1 if P != int(P) else 0) - P) < 0.6 else "DIVERGE"}'
    print(out)
print('Ex12 P(meta 8 em 9 rolagens, 10d dif 8):', f'{100*ritual(10,8,8,9):.1f}%')
print('Ex13 P(meta 12 em 12, 10d dif 8):', f'{100*ritual(10,8,12,12):.1f}%')
print('Ex13 dif 10, 10 dados: média piso0', round(media_piso0(10,10),2), 'média líquida', round(media_liq(10,10),2), 'FC', round(100*fcat(10,10),1))
print('Ex13 lição: dif 6, meta 12, 12 rolagens:', f'{100*ritual(10,6,12,12):.2f}%', '| 11 rolagens:', f'{100*ritual(10,6,12,11):.2f}%')
print('Ex4 resistência: 3 dados dif 3 P(>=1)', round(100*pge(3,3,1),1))
