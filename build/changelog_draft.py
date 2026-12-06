"""Rascunho do CHANGELOG a partir dos commits (item 987): lista os commits desde a última versão registrada no CHANGELOG.md,
para revisar e reescrever à mão antes de publicar. Uso: python3 build/changelog_draft.py"""
import re,subprocess,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
top=re.search(r'^## (bm-v\d+)',open(os.path.join(R,'CHANGELOG.md'),encoding='utf8').read(),re.M).group(1)
log=subprocess.run(['git','log','--pretty=%H\t%s'],cwd=R,capture_output=True,text=True).stdout.splitlines()
out=[]
for l in log:
  h,s=l.split('\t',1)
  if s.startswith(top+':'):break
  out.append(s)
print(f'# Desde {top} ({len(out)} commits)')
for s in out:print('- '+s)
