# Volume III → catálogo de Artefatos Selados do compêndio (www/data/art-{en,pt}.json).
# Entrada: v3en.md e v3pt.md, o texto dos Google Docs do Volume III (EN 1vqGnaEATSQWO87CbbDbVJqR6RaEl6PMUvlmvkUeB8Zk,
# PT 11xNNshIkA4tSwwjSwdVbXDGK61iWAsqLZPDF4-L1am4) exportado em Markdown, na pasta de trabalho. Gera art.json; o passo final
# (Caminhos de cada entrada, contagem de [Adaptação] e de informação insuficiente) está no fim deste arquivo.
import re,json
def clean(t):
  t=t.replace('\\*','*').replace('\\[','[').replace('\\]',']').replace('\\\\','').replace('\\-','-')
  t=re.sub(r'\*\*(.+?)\*\*',r'\1',t);t=re.sub(r'(?<!\*)\*(?!\*)([^*\n]+)\*(?!\*)',r'\1',t)
  return re.sub(r'[ \t]+',' ',t).strip()
L={'en':dict(ch8='CHAPTER 8',items='Notable mystical items',app='APPENDICES',grade='Grade',origin='Origin',mode='Origin mode',guard='Guardian',tier='Usage tier',main='Main Effect.',flaw='Flaw.',prot='Sealing Protocol.',rules='Rules of use',hooks='Adventure hooks',src='Source:',notes='Notes:',img='Image:',cat='CHAPTER 4'),
   'pt':dict(ch8='CAPÍTULO 8',items='Itens místicos notáveis',app='APÊNDICES',grade='Grau',origin='Origem',mode='Modo de origem',guard='Guardião',tier='Patamar de uso',main='Efeito Principal.',flaw='Defeito.',prot='Protocolo de Selagem.',rules='Regras de uso',hooks='Ganchos de aventura',src='Fonte:',notes='Notas:',img='Imagem:',cat='CAPÍTULO 4')}
def parse(lang):
  K=L[lang];s=open(f'v3{lang}.md').read()
  a=s.index('# **'+K['cat']);z=s.index('# **'+K['app'])
  body=s[a:z];ii=body.find('## **'+K['items'])
  out=[]
  for part,kind in ((body[:ii],'art'),(body[ii:],'item')):
    for blk in re.split(r'\n### \*\*',part)[1:]:
      head,rest=blk.split('**',1);head=head.strip()
      m=re.match(r'^([0-9]-[0-9]+) · (.+)$',head);cid,name=(m.group(1),m.group(2)) if m else ('',head)
      lines=rest.split('\n')
      sub=next((l for l in lines if l.strip().startswith('*') and '·' in l),'')
      alt=re.match(r'\s*\*(.+?)\*\s*·\s*(\w+)\s*·?\s*(.*)$',sub)
      other,work,gr=(alt.group(1),alt.group(2),alt.group(3).strip()) if alt else ('','','')
      gm=re.search(r'(\d)',gr) if gr else None
      box={}
      for l in lines:
        mm=re.match(r'\|\s*\\\*\\\*(.+?)\\\*\\\*\s*\|\s*(.+?)\s*\|\s*$',l)
        if mm:box[mm.group(1)]=clean(mm.group(2))
      txt='\n'.join(lines)
      def sec(lbl,stops):
        i=txt.find('**'+lbl+'**');
        if i<0:return ''
        j=len(txt)
        for st in stops:
          k=txt.find(st,i+len(lbl)+4)
          if k>=0:j=min(j,k)
        return clean(txt[i+len(lbl)+4:j])
      stops=['**'+K['main']+'**','**'+K['flaw']+'**','**'+K['prot']+'**','**'+K['rules']+'**','**'+K['hooks']+'**','**'+K['src']+'**','**'+K['notes']+'**']
      def lst(lbl):
        i=txt.find('**'+lbl+'**')
        if i<0:return []
        seg=txt[i:].split('\n')[1:];r=[]
        for l in seg:
          if l.strip().startswith('- '):r.append(clean(l.strip()[2:]))
          elif l.strip().startswith('**') or l.startswith('#'):break
        return r
      # descrição: primeiro parágrafo depois da linha da imagem
      desc=''
      ip=txt.find(K['img'])
      if ip>=0:
        after=txt[ip:].split('\n')[1:]
        for l in after:
          if l.strip() and not l.strip().startswith('**'):desc=clean(l);break
          if l.strip().startswith('**'):break
      img=''
      if ip>=0:img=clean(txt[ip+len(K['img']):].split('\n')[0])
      e=dict(id=cid,name=clean(name),alt=clean(other),work=work,kind=kind,grade=int(gm.group(1)) if gm else None,
        origin=box.get(K['origin'],''),mode=box.get(K['mode'],''),guard=box.get(K['guard'],''),tier=box.get(K['tier'],''),
        desc=desc,main=sec(K['main'],stops),flaw=sec(K['flaw'],stops),prot=sec(K['prot'],stops),rules=lst(K['rules']),hooks=lst(K['hooks']),
        src=sec(K['src'],stops+['\n\n']),notes=sec(K['notes'],stops+['\n\n']),img=img)
      out.append(e)
  return out
R={l:parse(l) for l in ('en','pt')}
print(len(R['en']),len(R['pt']))
for e in R['en'][:2]+[x for x in R['en'] if x['id']=='2-049']:print(json.dumps(e,ensure_ascii=False)[:1500]);print()
json.dump(R,open('art.json','w'),ensure_ascii=False)

# ---- passo final: www/data/art-{en,pt}.json ----
import os
W=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','www','data') if '__file__' in dir() else 'www/data'
P=[x[0] for x in json.load(open(os.path.join(W,'sheet.json')))['P']]
out={'en':[],'pt':[]}
for i,(e,p) in enumerate(zip(R['en'],R['pt'])):
  paths=[x for x in P if re.search(r'\b'+re.escape(x)+r'\b',e['origin'])]
  for lang,x in (('en',e),('pt',p)):
    J=json.dumps(x,ensure_ascii=False)
    out[lang].append({'k':i,'id':x['id'],'n':x['name'],'o':x['alt'],'w':x['work'],'t':x['kind'],'g':e['grade'],'p':paths,'or':x['origin'],'md':x['mode'],'gd':x['guard'],'ti':x['tier'],'d':x['desc'],'m':x['main'],'f':x['flaw'],'pr':x['prot'],'ru':x['rules'],'h':x['hooks'],'s':x['src'],'no':x['notes'],
     'ra':J.count('[Adaptation]')+J.count('[Adaptação]'),'ri':J.count('INSUFFICIENT INFORMATION')+J.count('INFORMAÇÃO INSUFICIENTE')})
for l in out:json.dump(out[l],open(os.path.join(W,f'art-{l}.json'),'w'),ensure_ascii=False,separators=(',',':'))
