"""Limpa o markdown de uma página da wiki (Fandom) raspada pelo Firecrawl: tira links, imagens e navegação; corta em seções."""
import re,sys,json
def clean(md):
  md=re.sub(r'!\[[^\]]*\]\([^)]*\)','',md)
  md=re.sub(r'\[([^\]]*)\]\((?:https?://|/)[^)]*\)',r'\1',md)
  md=re.sub(r'\\\[ ?Sign in to edit ?\\\]','',md)
  md=re.sub(r'\[\s*Sign in to edit\s*\]','',md)
  md=re.sub(r'\\\[\d+\\\]','',md)
  md=re.sub(r'\n{3,}','\n\n',md)
  cut=[md.find(k) for k in ('## Site Navigation','## References','### Join the conversation') if md.find(k)>0]
  if cut: md=md[:min(cut)]
  return md
if __name__=='__main__':
  src,dst=sys.argv[1],sys.argv[2]
  s=open(src).read()
  try: s=json.loads(s)['markdown']
  except Exception: pass
  c=clean(s);open(dst,'w').write(c);print(dst,len(c))
