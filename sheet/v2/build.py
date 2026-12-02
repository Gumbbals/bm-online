import re,json
src=open('../ficha.html',encoding='utf8').read()
a=src.index('<style>\n/* VOICE'); b=src.index('</style>',a)+len('</style>')
css=open('../../www/css/tokens.css').read()+'\n'+open('theme.css').read()  # tokens únicos com o site
src=src[:a]+'<meta name="claude:viewport-fit-sides" content="cover">\n<style>\n'+css+'</style>'+src[b:]
h0=src.index('<header class="wrap">'); h1=src.index('</header>',h0)+len('</header>')
hdr=open('header.html').read()
src=src[:h0]+hdr+src[h1:]
o0=src.index('`<svg width="78" height="78" viewBox="0 0 78 78" aria-hidden="true">'); o1=src.index('</svg>`}`}',o0)+len('</svg>`')
src=src[:o0]+open('seal.txt').read()+src[o1:]
src=src.replace('<main class="wrap">','<script>window.BM_SYM='+open('sym.json').read()+';window.BM_PT='+open('../i18n/pt_min.json').read()+';</script>\n<main class="wrap">',1)
foot='<div class="foot wrap"><span>Beyonders &amp; Mysteries TTRPG</span><span>✦</span><span>Lord of the Mysteries is the work of Cuttlefish That Loves Diving</span></div>'
src=src.replace('</body>',foot+'\n<script>\n'+open('deco.js').read()+'\n</script>\n<script>\n'+open('i18n.js').read()+'\n</script>\n</body>',1)
open('../ficha_v3.html','w',encoding='utf8').write(src); print(len(src))
