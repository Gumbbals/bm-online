"""Acrescenta linhas ao TSV de notas. Uso: importar e chamar grava(arquivo, linhas)."""
import os
CAB = "id\ta\tb\tc\td\te\tdefeito encontrado (com evidência)\tcorreção proposta\n"
def grava(arq, linhas):
    novo = not os.path.exists(arq)
    with open(arq, 'a', encoding='utf-8') as f:
        if novo: f.write(CAB)
        for l in linhas:
            assert len(l) == 8, l[0]
            f.write('\t'.join(str(x).replace('\t', ' ').replace('\n', ' ') for x in l) + '\n')
