"""Auditoria completa do B&M Online num comando: python3 site/build/audit/run_all.py
Sobe o servidor local (brotli/gzip como o Firebase), roda varredura (console, overflow, axe, idioma, alvos),
fluxos com asserções, teclado, Lighthouse (3 execuções) e recalcula o placar."""
import subprocess,os,sys,time,glob
H=os.path.dirname(os.path.abspath(__file__));W=os.path.join(H,'..','..','www')
srv=subprocess.Popen(['node',os.path.join(H,'serve.js'),W,'8790'],stdout=subprocess.DEVNULL);time.sleep(1.5)
try:
  for s in ['crawl.py site','crawl.py ficha','flows.py','kbd.py','matriz.py']:
    print('==',s,flush=True);subprocess.run([sys.executable,os.path.join(H,s.split()[0])]+s.split()[1:],cwd=H)
  env=dict(os.environ,CHROME_PATH=subprocess.run(['node','-e',"console.log(require('playwright').chromium.executablePath())"],capture_output=True,text=True,cwd='/').stdout.strip())
  os.makedirs(os.path.join(H,'lh'),exist_ok=True)
  for pg in ['index','ficha']:
    for i in (1,2,3):
      subprocess.run([os.path.join(H,'node_modules/.bin/lighthouse'),f'http://127.0.0.1:8790/{pg}.html','--quiet','--chrome-flags=--headless=new --no-sandbox','--output=json',f'--output-path={H}/lh/{pg}_{i}.json','--only-categories=performance,accessibility,best-practices,seo'],env=env,cwd=H)
  subprocess.run([sys.executable,os.path.join(H,'score.py')],cwd=H)
finally: srv.terminate()
