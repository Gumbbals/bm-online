"""Todos os testes com asserções do B&M Online num comando: python3 site/build/audit/run_tests.py
Sobe o servidor local (se não houver um na porta 8790), roda cada suíte, junta os PASS/FAIL e sai com código 1 se algo falhar.
Suítes: nuvem (Firebase falso), fluxos ponta a ponta, ganhos de atributo, desempenho/carregamento, acessibilidade/rolagens rápidas,
Firebase sob demanda, troca de caminho. As regras do Firestore têm suíte própria (build/rules_test, roda no emulador)."""
import subprocess,os,sys,socket,time,re,json
H=os.path.dirname(os.path.abspath(__file__));B=os.path.dirname(H);W=os.path.join(B,'..','www')
SUITES=[('nuvem',H,'cloud.py'),('fluxos',H,'flows.py'),('ganhos de atributo',H,'efx.py'),('carregamento',B,'t_c3.py'),
        ('acessibilidade',B,'t_c4.py'),('Firebase sob demanda',B,'t_lazyfb.py'),('offline e atualização',B,'t_c8.py'),('estático e SEO',B,'t_seo.py'),('distribuição sugerida',B,'t_c6.py'),('criação com vários caminhos',B,'t_c6b.py'),('campanha',B,'t_c7.py'),('busca de tarefas',B,'t_c8b.py'),('personagens prontos',B,'t_c6c.py'),('tabelas do livro',B,'t_tables.py'),('início, glossário e erratas',B,'t_more.py'),('FAQ, exportar e Grande Antigo',B,'t_v24.py'),('poção, busca e cópia de segurança',B,'t_v25.py'),('arquivar, tabelas e relatório',B,'t_v26.py'),('dados do site',B,'t_data.py'),('diário, conta e Perda de Controle',B,'t_v27.py'),('guias e continuar lendo',B,'t_v28.py'),('sessão, rodadas e ordem',B,'t_v29.py'),('busca no inventário',B,'t_v30.py'),('desfazer e leitura',B,'t_v31.py'),('aviso e Discord da campanha',B,'t_v32.py'),('usos e cargas',B,'t_v33.py'),('registro para o Discord',B,'t_v35.py'),('imprimir Caminho',B,'t_v38.py'),('Caminhos por grupo',B,'t_v39.py'),('wiki da mesa',B,'t_v40.py'),('marcos do personagem',B,'t_v41.py'),('ajuda contextual',B,'t_v42.py'),('rolagens fixas',B,'t_v44.py'),('pessoas e organizações',B,'t_v45.py'),('itens guardados',B,'t_v46.py'),('ameaça do Caminho',B,'t_v48.py'),('nota do Mestre',B,'t_v49.py'),('busca e modo compacto do Mestre',B,'t_v50.py'),('próxima sessão no início',B,'t_v51.py'),('arquivar campanha',B,'t_v52.py'),('dica da ficha nova',B,'t_v53.py'),('lembrete de pausa',B,'t_v54.py'),('nome repetido',B,'t_v55.py'),('modo leitura',B,'t_v56.py'),('etiquetas',B,'t_v57.py'),('blocos recolhíveis',B,'t_v58.py'),('não regredir',B,'t_v59.py'),('trilha do compêndio',B,'t_v60.py'),('Integridade acessível',B,'t_v61.py'),('números vitais fixos',B,'t_v62.py'),('registro de Atuações',B,'t_v63.py'),('mapa sem JavaScript',B,'t_v64.py'),('apagar campanha',B,'t_v65.py'),('resumo e Linhas e Véus',B,'t_v66.py'),('Digestão no painel',B,'t_v67.py'),('hora nas notas',B,'t_v68.py'),('presença',B,'t_v69.py'),('origem da Transgressão',B,'t_v70.py'),('motivo da descida',B,'t_v71.py'),('impressão 9 pt',B,'t_v72.py'),('origem dos itens',B,'t_v73.py'),('livro-caixa',B,'t_v74.py'),('arma e item guardado',B,'t_v75.py'),('nomes de NPC',B,'t_v76.py'),('equipar',B,'t_v77.py'),('treino de regras',B,'t_v78.py'),('apresentação e leitura',B,'t_v79.py'),('acessibilidade e roteiro',B,'t_v81.py'),('números grandes e avanço',B,'t_v83.py'),('desligar dicas',B,'t_v84.py'),('lembrete de Atuação',B,'t_v85.py'),('menu e dicas de ícone',B,'t_v86.py'),('contagem de palavras',B,'t_v87.py'),('crédito do retrato',B,'t_v88.py'),('fé do personagem',B,'t_v89.py'),('títulos e origem',B,'t_v90.py'),('desde a última visita',B,'t_v91.py'),('cor por jogador',B,'t_v92.py'),('estatística e vibração',B,'t_v94.py'),('conta dos pontos',B,'t_v95.py'),('Sequências fixas',B,'t_v96.py'),('Visão Espiritual',B,'t_v97.py'),('rolador e armazenamento',B,'t_v98.py'),('cabeçalho, papel e CLS',B,'t_v99.py'),('habilidades agrupadas',B,'t_v100.py'),('munição e ficha nova',B,'t_v101.py'),('dados Míticos e nome em inglês',B,'t_v102.py'),('Novidades, faixa e traduções',B,'t_v103.py'),('redes sociais',B,'t_v104.py'),('mesa ao vivo',B,'t_v105.py'),('sessão, pausa e vez',B,'t_v106.py'),('planejamento do Mestre',B,'t_v107.py'),('rastreador do Mestre',B,'t_v108.py'),('ficha segura',B,'t_v109.py'),('contraste e fonte',B,'t_v110.py'),('Diário automático',B,'t_v111.py'),('cartões de habilidade',B,'t_v112.py'),('enquetes da mesa',B,'t_v113.py'),('pedido de rolagem',B,'t_v114.py'),('atributos com dez pontos',B,'t_v115.py'),('dados de bônus por situação',B,'t_v116.py'),('modos de cena',B,'t_v117.py'),('última sincronização',B,'t_v118.py'),('cobertura, mira e ações',B,'t_v119.py'),('condições e digestão',B,'t_v120.py'),('selos de Vantagens',B,'t_v121.py'),('criação guiada: passos',B,'t_v122.py'),('Caminhos de 9 a 0',B,'t_v123.py'),('rolar de novo e regra do 1',B,'t_v124.py'),('trava do Mestre',B,'t_v125.py'),('entregas do Mestre',B,'t_v126.py'),('abas em 360 e 1280 px',B,'t_v127.py'),('tema Papel e Termos',B,'t_v128.py'),('segredo, Cartão X e perguntas',B,'t_v129.py'),('ficha em branco',B,'t_v130.py'),('lápide e leitura',B,'t_v131.py'),('Artefatos Selados',B,'t_v132.py'),('Volume IV',B,'t_v133.py'),('Dádiva Não Padrão',B,'t_v134.py'),('dicas da criação',B,'t_v135.py'),('conjunções, olhar e vantagem',B,'t_v136.py'),('Forma Mítica e fabricação',B,'t_v137.py'),('abas da conta e livros',B,'t_v138.py'),('marca d’água e retrato',B,'t_v139.py'),('ajuste manual',B,'t_v140.py'),('Livro de Regras',B,'t_v141.py'),('barra inferior',B,'t_v142.py'),('campanhas recrutando',B,'t_v143.py'),('notificações',B,'t_v144.py'),('desfazer, revisão e sem conexão',B,'t_v145.py'),('anular rolagem e registro paginado',B,'t_v146.py'),('resultado em destaque',B,'t_v147.py'),('wiki oculta e diário da mesa',B,'t_v148.py'),('convites com validade e aprovação',B,'t_v149.py'),('Mestre definiu na criação',B,'t_v150.py'),('campanha de exemplo e one-shot',B,'t_v151.py'),('retrato da forma e fórmulas',B,'t_v152.py'),('inventário: arrastar e dar',B,'t_v153.py'),('cânone e adaptação',B,'t_v154.py'),('descrição das artes',B,'t_v155.py'),('excluir a conta',B,'t_v156.py'),('custo da troca e glossário',B,'t_v157.py'),('nuvem fora do ar',B,'t_v158.py'),('preferências da conta',B,'t_v159.py'),('tutorial de um teste',B,'t_v160.py'),('imagem de cena',B,'t_v161.py'),('offline, OBS e endereços',B,'t_v162.py'),('peso, tempo e capturas',B,'t_v163.py'),('abas no rodapé e filtro de Caminhos',B,'t_v164.py'),('excluir campanha e tablet',B,'t_v165.py'),('registro e diagnóstico',B,'t_v166.py'),('orçamento e ações declaradas',B,'t_v167.py'),('exportar campanha e pedido a um jogador',B,'t_v168.py'),('sessão zero',B,'t_v169.py'),('notas e destaques',B,'t_v170.py'),('perfil público',B,'t_v171.py'),('galeria, mapa e revelados',B,'t_v172.py'),('entrar sem falso aviso',B,'t_v173.py'),('cópias, blocos, histórico',B,'t_v174.py'),('satisfação, glossário e resposta',B,'t_v175.py'),('campanha numa tela, QR, forma e Dádiva',B,'t_v176.py'),('Caminhos não padrão e Quimera',B,'t_v177.py'),('pontos de criação de atributo',B,'t_v178.py'),('Dom Sobrenatural',B,'t_v179.py')]
def up():
  s=socket.socket();s.settimeout(.5)
  try:s.connect(('127.0.0.1',8790));return True
  except Exception:return False
  finally:s.close()
srv=None
if not up():srv=subprocess.Popen(['node',os.path.join(H,'serve.js'),W,'8790'],stdout=subprocess.DEVNULL);time.sleep(1.5)
tot={'pass':0,'fail':0};fails=[];rep=[]
# Suítes em paralelo (BM_JOBS, padrão 3): cada uma usa navegador e localStorage próprios; o servidor só serve arquivos.
import concurrent.futures as _cf,threading
_lk=threading.Lock()
def _run(item):
  name,cwd,f=item;t0=time.time();retry='';ps=fs=[]
  for tent in (1,2):
    r=subprocess.run([sys.executable,f],cwd=cwd,capture_output=True,text=True,timeout=900)
    ps=[l for l in r.stdout.splitlines() if l.startswith('PASS')];fs=[l for l in r.stdout.splitlines() if l.startswith('FAIL')]
    if r.returncode and not fs:fs=['FAIL '+f+' terminou com erro: '+(r.stderr.strip().splitlines() or ['?'])[-1][:200]]
    if not fs:break
    # Uma 2ª tentativa só para suítes com falha: separa lentidão da máquina (passa na 2ª) de defeito real (falha nas duas).
    if tent==1:
      retry=' (passou na 2ª tentativa)'
      with _lk:print(f'{name:24} falhou, tentando de novo: '+fs[0][:120],flush=True)
  if fs:retry=''
  with _lk:
    tot['pass']+=len(ps);tot['fail']+=len(fs);fails.extend(f'[{name}] {x}' for x in fs)
    rep.append({'suite':name,'pass':len(ps),'fail':len(fs),'s':round(time.time()-t0)})
    print(f'{name:24} {len(ps):3} ok  {len(fs):2} falhas  ({round(time.time()-t0)} s){retry}',flush=True)
try:
  todo=[x for x in SUITES if os.path.exists(os.path.join(x[1],x[2]))]
  _only=os.environ.get('BM_ONLY','').split()
  if _only:todo=[x for x in todo if x[2] in _only]
  # BM_SHARD="i/n": esta máquina roda só a fatia i de n (o CI divide a suíte entre várias máquinas, sem disputa de CPU).
  _sh=os.environ.get('BM_SHARD','')
  if _sh:
    _i,_n=(int(v) for v in _sh.split('/'));todo=[x for k,x in enumerate(todo) if k%_n==_i-1]
  with _cf.ThreadPoolExecutor(max_workers=max(1,int(os.environ.get('BM_JOBS',str(min(4,os.cpu_count() or 2)))))) as ex:list(ex.map(_run,todo))
finally:
  if srv:srv.terminate()
json.dump({'total':tot,'suites':rep,'falhas':fails},open(os.path.join(H,'tests'+(('-'+os.environ['BM_SHARD'].replace('/','de')) if os.environ.get('BM_SHARD') else '')+'.json'),'w'),ensure_ascii=False,indent=1)
print(f"\nTOTAL {tot['pass']} ok, {tot['fail']} falhas")
for x in fails:print(x)
sys.exit(1 if tot['fail'] else 0)
