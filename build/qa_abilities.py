"""Qualidade do conteúdo das habilidades (itens 585 e 586). Uso: python3 build/qa_abilities.py [--md docs/qa-habilidades.md]
- 585: habilidades ativas sem custo, teste ou dificuldade no texto (passivas e “sem teste” ficam de fora).
- 586: dificuldades fora da régua do cap. 5 (4, 6, 8, 10) que não estão na lista de exceções aprovadas (EXC abaixo).
Lê sheet/src/data/ABL.js, a mesma fonte da ficha e do compêndio."""
import json,re,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s=open(os.path.join(R,'sheet','src','data','ABL.js'),encoding='utf8').read()
ABL=json.loads(s[s.index('{'):s.rindex('}')+1])
# exceções aprovadas: dificuldade fora da régua escrita de propósito no Volume (ex.: tabela de resistência, teste oposto)
EXC=set()
PASSIVE=re.compile(r'\b(passive|permanent|constant|always active|no roll|without a roll|automatically|does not require a roll|Attributes)\b',re.I)
ACTIVE=re.compile(r'\b(difficulty|rolls?|tests?|Spirituality points?|costs?|pool)\b',re.I)
nocost=[];offscale=[];total=0
for p,Q in ABL.items():
  for q,L in Q.items():
    for a in L:
      total+=1;name,t=a[1],str(a[3] or '')
      if not PASSIVE.search(name+' '+t) and not ACTIVE.search(t):nocost.append((p,int(q),name))
      for m in re.finditer(r'difficulty (\d+)',t):
        d=int(m.group(1))
        if d not in (3,4,6,8,10) and (p,int(q),name) not in EXC:offscale.append((p,int(q),name,d))
out=[f'# Qualidade das habilidades','',f'{total} habilidades lidas de sheet/src/data/ABL.js.','',
 f'## Sem custo, teste nem dificuldade no texto ({len(nocost)})','']+[f'- {p} {q}: {n}' for p,q,n in nocost]+['',
 f'## Dificuldade fora da régua 4/6/8/10 ({len(offscale)})','',"Não é erro por si só: testes opostos e tabelas próprias podem pedir outra dificuldade. Conferir no Volume e, se estiver certo, pôr em EXC.",'']+[f'- {p} {q}: {n} (dificuldade {d})' for p,q,n,d in offscale]
txt='\n'.join(out)+'\n'
if '--md' in sys.argv:open(os.path.join(R,sys.argv[sys.argv.index('--md')+1]),'w',encoding='utf8').write(txt)
if '--full' in sys.argv:print(txt)
print(f'{total} habilidades; sem custo/teste: {len(nocost)}; fora da régua: {len(offscale)}')
