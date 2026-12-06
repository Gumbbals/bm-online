# Gera www/data/roadmap.json a partir de docs/triagem-1000.csv: quanto foi feito e quanto falta, por área.
import csv,json,os,collections
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
r=list(csv.DictReader(open(os.path.join(H,'docs','triagem-1000.csv'),encoding='utf8')))
A=collections.OrderedDict()
for x in sorted(r,key=lambda x:int(x['Nº'])):
  a=x['Área'].split(' (')[0];st=x['Estado'].split(' (')[0]
  d=A.setdefault(a,{'done':0,'todo':0,'drop':0})
  d['done' if st in ('Feito','Já feito') else 'todo' if st=='A fazer' else 'drop']+=1
out={'areas':[{'pt':k,**v} for k,v in A.items()]}
json.dump(out,open(os.path.join(H,'www','data','roadmap.json'),'w',encoding='utf8'),ensure_ascii=False)
print('roadmap',sum(v['done'] for v in A.values()),'feitos,',sum(v['todo'] for v in A.values()),'a fazer')
