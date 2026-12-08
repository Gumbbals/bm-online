"""Gera os dados dos dez Caminhos não padrão para a ficha a partir do próprio Volume IV (www/data/np-en.json e np-pt.json).
Fonte única: se o Volume IV mudar, rode de novo (python3 build/gen_nsd.py) e depois bash sheet/build.sh.
Escreve:
- sheet/src/data/NSD.js: por Caminho, os nomes das Sequências (0 a 9), a forma, o perfil mítico e as Habilidades características
  (Tabela 4.4), a Qualidade e o Fardo (Tabela 4.5) e a condição do olhar sobre a forma (Cap. 4, "O que muda quando a forma vem de uma Dádiva").
- a Espiritualidade e a Integridade de cada Sequência da Dádiva, lidas do texto de cada Sequência ("reserve rises to N points",
  "Integrity to N boxes"); sem valor novo, vale o da Sequência anterior; a Sequência 0 fica sem valor (a ficha usa o dela).
- as Habilidades de cada Sequência dentro de sheet/src/data/ABL.js, sob o nome do Caminho (a ficha as carrega sob demanda, como as dos 22).
- as traduções PT (nomes, Habilidades, Qualidades, Fardos) na chave A de sheet/i18n/pt_min.json, pelo mesmo hash que a ficha usa.
Não mexe nos Caminhos padrão."""
import json,os,re
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
EN=json.load(open(os.path.join(R,'www/data/np-en.json'),encoding='utf8'))
PT=json.load(open(os.path.join(R,'www/data/np-pt.json'),encoding='utf8'))
ORDER=['Eternal Aeon','Chaos Primogenitor','Patriarch','Chaos Mist','Tail-Devourer','Condenser','Everlasting','Second Law','Sublunary Eye','Eternal Edict']
CH={p:5+i for i,p in enumerate(ORDER)}
SMALL_EN={'of','the','and','in','to','a','an'};SMALL_PT={'de','da','do','das','dos','e','a','o','na','no','à'}
def title(s,small):
  w=s.lower().split(' ')
  return ' '.join(x if (i and x in small) else '-'.join(y[:1].upper()+y[1:] for y in x.split('-')) for i,x in enumerate(w))
def fnv(t):
  # mesma conta da ficha (sheet/v2/i18n.js): FNV-1a sobre as unidades UTF-16 do texto com espaços normalizados
  b=re.sub(r'\s+',' ',t).strip().encode('utf-16-le');h=0x811c9dc5
  for i in range(0,len(b),2):h=((h^(b[i]|(b[i+1]<<8)))*0x01000193)&0xffffffff
  return '%08x'%h
clean=lambda s:re.sub(r'\*\*','',s).strip()
tr={}
def pair(en,pt):
  en=re.sub(r'\s+',' ',en).strip();pt=re.sub(r'\s+',' ',pt).strip()
  if en and pt and en!=pt:tr[fnv(en)]=pt
def table(ch,head,lang):
  for x in lang[ch]['b']:
    if x['k']=='table' and head in [clean(c) for c in x['r'][0]]:return x['r']
  raise SystemExit('tabela não achada: '+head)
T44e,T44p=table(4,'Form',EN),table(4,'Forma',PT)
T45e,T45p=table(4,'Quality',EN),table(4,'Qualidade',PT)
ATT={'Strength','Dexterity','Stamina','Presence','Manipulation','Appearance','Perception','Intelligence','Wisdom'}
def dice(s):
  o={}
  for n,a in re.findall(r'(\d) in ([A-Z][a-z]+)',s):
    assert a in ATT,a;o[a]=int(n)
  assert sum(o.values())==5,s;return o
GAZE={'Tail-Devourer':'uncontrollable hunger','Condenser':'a weight that pins to the ground','Second Law':'disease','Patriarch':'desire','Everlasting':'raving'}
NSD={};ABLN={}
for i,p in enumerate(ORDER):
  re44=next(r for r in T44e[1:] if clean(r[0])==p);rp44=T44p[T44e.index(re44)]
  re45=next(r for r in T45e[1:] if clean(r[0])==p);rp45=T45p[T45e.index(re45)]
  sig=[s.strip() for s in clean(re44[3]).split(' and ')];sigp=[s.strip() for s in clean(rp44[3]).split(' e ')]
  ch=CH[p];be,bp=EN[ch]['b'],PT[ch]['b'];names=['']*10;A={};q=None;lab=None;SP={};IN={}
  for xe,xp in zip(be,bp):
    m=re.match(r'^SEQUENCE (\d): (.+)$',xe['x']) if xe['k']=='h3' else None
    if m:
      q=int(m.group(1));lab=None;nm=title(m.group(2),SMALL_EN);names[q]=nm
      pair(nm,title(re.sub(r'^SEQUÊNCIA \d: ','',xp['x']),SMALL_PT));continue
    if xe['k'] in('h2','h4','box'):q=None;continue
    if q is None:continue
    if xe['k']=='p' and xe['x'] in('Enhancements:','New Abilities:'):lab='E' if xe['x']=='Enhancements:' else 'N';continue
    if xe['k']=='ul' and lab:
      for ie,ip in zip(xe['x'],xp['x']):
        me=re.match(r'^\*\*([^*]+):\*\* (.+)$',ie,re.S);mp=re.match(r'^\*\*([^*]+):\*\* (.+)$',ip,re.S)
        assert me and mp,(p,q,ie[:60])
        A.setdefault(str(q),[]).append([lab,me.group(1).strip(),'',clean(me.group(2))])
        a=re.search(r'(?:[Ss]tarting Spirituality of|reserve rises to|reserve of) (\d+) points?',ie);b=re.search(r'Integrity (?:of|to|rises to) (\d+) boxes',ie)
        if a and q not in SP:SP[q]=int(a.group(1))
        if b and q not in IN:IN[q]=int(b.group(1))
        pair(me.group(1),mp.group(1));pair(clean(me.group(2)),clean(mp.group(2)))
  assert all(names) and len(A)==10,(p,names,list(A))
  ABLN[p]=A
  assert all(k in SP for k in range(1,10)) and 9 in IN,(p,SP,IN)
  sp=[None]+[SP[k] for k in range(1,10)];inn=[None]*10;last=None
  for k in range(9,0,-1):last=IN.get(k,last);inn[k]=last
  NSD[p]={'s':names,'f':clean(re44[1]),'m':dice(clean(re44[2])),'g':sig,'q':clean(re45[1]),'b':clean(re45[2]),'z':GAZE.get(p,''),'sp':sp,'in':inn}
  pair(NSD[p]['f'],clean(rp44[1]));pair(NSD[p]['q'],clean(rp45[1]));pair(NSD[p]['b'],clean(rp45[2]))
# ficha: dados
open(os.path.join(R,'sheet/src/data/NSD.js'),'w',encoding='utf8').write('const NSD='+json.dumps(NSD,ensure_ascii=False,separators=(',',':'))+';')
# Habilidades dentro do ABL (substitui só as chaves dos dez)
ap=os.path.join(R,'sheet/src/data/ABL.js');s=open(ap,encoding='utf8').read();assert s.startswith('const ABL=') and s.rstrip().endswith(';')
abl=json.loads(s[len('const ABL='):s.rstrip().rindex(';')])
for p in ORDER:abl.pop(p,None)
abl.update(ABLN)
open(ap,'w',encoding='utf8').write('const ABL='+json.dumps(abl,ensure_ascii=False,separators=(',',':'))+';')
# PT
ip=os.path.join(R,'sheet/i18n/pt_min.json');d=json.load(open(ip,encoding='utf8'));n=0
for k,v in tr.items():
  if d['A'].get(k)!=v:d['A'][k]=v;n+=1
open(ip,'w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,separators=(',',':')))
print('NSD',len(NSD),'Caminhos ·',sum(len(v) for a in ABLN.values() for v in a.values()),'Habilidades · traduções novas',n)
