"""Quanto o Ricochete 'pela dificuldade escrita' (§3.11) cobra de quem usa a própria habilidade escrita.
Régua dos Volumes: dificuldade escrita 8 nas Sequências 4 a 1 e 10 na Sequência 0 (V4, Referência rápida; V1/V2)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2_motor import p_fc
casos = [('Seq. 4, assinatura 4, habilidade própria escrita dif 8', 10, 8, 'Teste de Estabilidade 8'),
         ('Seq. 2, assinatura 5, habilidade própria escrita dif 8', 13, 8, 'Teste de Estabilidade 8'),
         ('Seq. 0, assinatura 5, habilidade própria escrita dif 10', 15, 10, 'gatilho estrutural'),
         ('Seq. 0, sem assinatura, dif 10 (Morte Conceitual, v1pt:1254)', 10, 10, 'gatilho estrutural')]
for nome, n, d, peso in casos:
    print(f'{nome}: {n} dados -> Falha Catastrófica {100*p_fc(n,d):.1f}% por uso, cada uma com {peso}')
