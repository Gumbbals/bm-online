"""onde.py <arquivo> <linha>...: caminho e Sequência de cada linha (cabeçalhos '# **CAMINHO' e '### **SEQUÊNCIA')."""
import sys,re
f=sys.argv[1]; lines=open(f,encoding='utf-8').read().split('\n')
for a in sys.argv[2:]:
    n=int(a); cam=seq=None
    for i in range(n-1,-1,-1):
        s=lines[i]
        if seq is None and re.match(r'^#{2,4} \*\*(SEQUÊNCIA|SEQUENCE)',s): seq=re.sub(r'[#*]','',s).strip()
        if re.match(r'^# \*\*(CAMINHO|THE |PATHWAY)',s) or re.match(r'^# \*\*.*(PATHWAY|CAMINHO)',s): cam=re.sub(r'[#*]','',s).strip(); break
    print(n,'|',cam,'|',seq)
