"""Resumo de leitura: para cada seção da página limpa, o título e os primeiros N caracteres de texto corrido."""
import re,sys
f,N=sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 700
s=open(f).read()
i=s.find('\n# ');s=s[i:] if i>0 else s
s=re.sub(r'\\\[ ?Show Spoilers ?\\\]|\\\[ ?Hide Spoilers ?\\\]|\\ \[Sign in to edit\\\]|CommentsSign In to SaveSave Edit|- History\n- Purge\n- Talk \(\d+\)','',s)
s=re.sub(r'\[\]\(https?://[^)]*\)','',s)
parts=re.split(r'\n(?=#{1,4} )',s)
for p in parts:
  h,_,body=p.partition('\n')
  if h.strip() in('## Contents',) :continue
  body=re.sub(r'\n- \d[^\n]*','',body)
  body=re.sub(r'\n\s*\n','\n',body).strip()
  print(h.strip()[:80]);print('  '+body[:N].replace('\n','\n  '));print()
