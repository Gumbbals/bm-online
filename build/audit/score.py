import json
C=[
('C1','Desempenho e carregamento',[
 ('LCP mobile ≤2,5 s',25,2,'Lighthouse mobile, mediana de 3: início 5,5 s; ficha 5,9 s'),
 ('INP ≤200 ms (TBT como proxy)',20,18,'TBT início 84 ms; ficha 0 ms (sem dados de campo)'),
 ('CLS ≤0,1',15,15,'início 0,006; ficha 0,072'),
 ('Peso 1ª visita (início ≤500 KB; ficha ≤900 KB)',20,10,'início 1,49 MB (caminhos.json 593 KB + fontes .woff); ficha 769 KB'),
 ('Ficha interativa ≤4 s (4× CPU, Fast 3G)',20,9.5,'TTI ficha 5,9 s; fontes em base64 (344 KB) bloqueiam a renderização')]),
('C2','Acessibilidade (WCAG 2.2 AA)',[
 ('Zero violações sérias/críticas do axe',30,20,'Site: 0 em 18 rotas × 2 idiomas × 2 telas; ficha: falha nas 6 abas (select-name ×24, label ×2, contraste, alvo)'),
 ('Contraste ≥4,5:1 / ≥3:1',20,15,'Lighthouse a11y início 100; ficha .nmlab e rodapé 3,71:1'),
 ('Teclado completo com foco visível',20,18,'Tab ×40 em 5 telas: foco sempre visível; armadilha de foco nos diálogos não verificada'),
 ('Leitor de tela: nomes, aria-live, títulos',15,6,'Sem aria-live no resultado das rolagens da ficha; 24 selects sem nome'),
 ('Movimento reduzido e alvos ≥24 px',15,10,'prefers-reduced-motion presente; 54 de 215 controles da aba Jogo <24 px em 360 px')]),
('C3','Responsividade e mobile',[
 ('Zero rolagem horizontal (320–1440)',25,20,'Site 0 px em todas as rotas; ficha#build +13 px em 360 px (selo SVG)'),
 ('Ficha jogável com uma mão',25,15,'Rolagem é o 4º card da aba Jogo; exige rolar a página e escolher a parada'),
 ('Tabelas e grades com overflow próprio',15,13,'Sem estouro detectado; tabelas longas do compêndio legíveis'),
 ('Safe areas, teclado virtual, orientação',15,10,'viewport-fit=cover presente; teclado virtual não testado em aparelho'),
 ('Impressão/PDF da ficha em A4',20,15,'Aba Imprimir com @media print; layout A4 não validado página a página')]),
('C4','Fidelidade às regras',[
 ('Matriz de conformidade (≥60 regras)',50,45,'62 regras: 56 corretas, 3 ambíguas, 2 não automatizadas, 1 divergente do livro (90%)'),
 ('Cálculos batem com os exemplos do livro',20,16,'Tabelas Spi./Int. dos 3 perfis idênticas; exemplo Seq. 6 (4 dados, dif. 6/8) confere'),
 ('Cada mecânica cita capítulo e seção',15,9,'Maioria dos cards cita o capítulo; várias mecânicas sem fonte visível'),
 ('Casos-limite',15,12,'Colapso, Seq. 0, Grande Antigo, múltiplos caminhos e Corporal OK; troca do Senhor dos Mistérios corrigida hoje')]),
('C5','Correção funcional e estabilidade',[
 ('Zero erros de console/página',30,30,'0 pageerror em 96 visitas (site + ficha, PT/EN, 2 telas); só bloqueio de rede do ambiente de teste'),
 ('Fluxos críticos ponta a ponta',40,33,'9 de 11 com evidência: criação, poção, rolagem, export/import, troca, Interlúdio, XSS ×2, idioma; login e campanha sem como testar aqui'),
 ('Confirmação e desfazer nas ações destrutivas',15,10,'Desfazer poção/troca/ascensão; apagar ficha só confirma, sem desfazer'),
 ('Estados vazios, de erro e de carregamento',15,10,'Iframe da criação fica vazio por segundos; listas vazias explicam o que fazer')]),
('C6','Criação de personagem',[
 ('Novato cria ficha Baixa e Alta com múltiplos caminhos',30,20,'Criação guiada conclui (8 passos); múltiplos caminhos só na ficha, não na criação guiada'),
 ('Tempo até a 1ª ficha válida ≤10 min',20,16,'Roteiro automatizado: 25 s; passos 5–7 esperam o iframe'),
 ('Nunca salva estado inválido sem avisar',20,8,'Criação mostra “Tudo certo” com 0 de 15 pontos de atributo distribuídos'),
 ('Explicações em linguagem de jogador',15,12,'Textos claros, com capítulo; termos de sistema em alguns passos'),
 ('Exemplo do livro e prontos por Caminho',15,8,'Exemplo do livro (Elowen) carrega; sem personagens prontos por Caminho')]),
('C7','Uso em mesa e campanhas',[
 ('Rolagens comuns em ≤2 toques',25,15,'Rolagem exige escolher atributo e habilidade e depois Rolar (3+ toques)'),
 ('Registro copiável para o Discord',20,18,'“Copiar última rolagem para o Discord” existe; só a última'),
 ('Campanhas: Mestre vê fichas, sessões e convites',25,12,'Código e regras do Firestore conferidos; login indisponível no ambiente de teste'),
 ('Interlúdio em um passo',15,15,'Fluxo testado: digestão, XP, Convergência e diário num botão'),
 ('Funciona offline na sessão',15,9,'Ficha abre offline; site (#/fichas) não')]),
('C8','Arquitetura da informação e navegação',[
 ('Teste de árvore (10 tarefas, ≥80%)',35,24,'Avaliação heurística: 7 de 10 tarefas na 1ª tentativa (troca de caminho, prontos e campanha difíceis de achar)'),
 ('Rotas com URL, voltar e compartilhar',20,18,'Todas as rotas e abas têm hash próprio'),
 ('Nomenclatura consistente com os livros',20,16,'Glossário PT consistente; “Distúrbios” × “desarranjo” e outros pares divergentes'),
 ('No máximo 3 cliques até qualquer função',25,22,'Funções da ficha a 1–2 cliques; compêndio 2')]),
('C9','Identidade visual',[
 ('Sistema de tokens único site + ficha',30,12,'Dois sistemas: site 23 variáveis/49 cores; ficha 9 variáveis/22 cores e 164 estilos inline'),
 ('Fidelidade à identidade dos livros',25,18,'Ficha usa papel lavanda/azul-marinho/dourado; site em tema escuro com dourado'),
 ('Escala tipográfica e medida ≤80 car.',20,15,'Cinzel + EB Garamond; escala existe, versaletes em excesso'),
 ('Componentes consistentes',15,10,'Botões, cards e diálogos diferem entre site e ficha'),
 ('Arte creditada, sem IA',10,10,'Página de créditos; sem imagens geradas')]),
('C10','Internacionalização PT/EN',[
 ('Zero vazamento de inglês no modo PT',40,30,'Varredura automática limpa; inspeção manual achou a janela da poção (corrigida) e a criação no idioma do navegador (aberto)'),
 ('Qualidade do PT',25,21,'Amostra boa e com glossário do livro; artigos com nomes próprios às vezes faltam'),
 ('Trocar idioma sem perder dados',15,15,'Teste: nome e Determinação preservados'),
 ('Datas, números e plurais',20,16,'Plurais dado/dados tratados; moedas e datas pontuais sem formatação local')]),
('C11','Integridade e portabilidade dos dados',[
 ('Esquema versionado e migrações testadas',30,12,'Sem campo de versão; mescla tolerante (Object.assign); migração do domínio antigo testada'),
 ('Exportar/importar sem perda',25,25,'Ida e volta do código da ficha: 0 campos diferentes'),
 ('Nuvem sem conflito silencioso',25,5,'saveSheet grava por cima (sem checar updated); última gravação vence'),
 ('Backup local e lixeira',20,6,'Apagar é definitivo; o código exportado é o único backup')]),
('C12','Segurança e privacidade',[
 ('Regras do Firestore testadas no emulador',30,15,'Regras revisadas (dono, Mestre, membros, curtidas restritas); sem suíte no emulador'),
 ('Escape em toda interpolação HTML',25,22,'Payload XSS em 15 campos da ficha e na lista do site: 0 execuções'),
 ('Cabeçalhos de segurança',20,3,'firebase.json sem CSP, X-Content-Type-Options, Referrer-Policy e Permissions-Policy'),
 ('Sem segredos no cliente; Worker com CORS restrito',15,15,'Só a chave pública do Firebase; Worker limitado às 2 origens'),
 ('Aviso de privacidade claro',10,9,'#/privacidade explica local × nuvem')]),
('C13','SEO e compartilhamento',[
 ('Lighthouse SEO ≥95',25,22,'Início 100; ficha 91 (sem meta description)'),
 ('Páginas indexáveis com conteúdo real',30,5,'Tudo em rotas #/ de SPA; compêndio e Caminhos sem URL indexável'),
 ('Sitemap, canonical e hreflang',20,8,'Sitemap com 2 URLs; canonical OK; sem hreflang'),
 ('Cartões OG e Twitter',15,10,'Início e /discord OK; ficha compartilhada sem cartão próprio'),
 ('Search Console e Bing sem erros',10,5,'Enviados; pedido de indexação bateu na cota; cobertura não confirmada')]),
('C14','PWA, offline e confiabilidade',[
 ('Instalável',15,13,'Manifest com ícones 192/512 maskable'),
 ('Offline depois da 1ª visita',30,15,'Ficha abre offline; site não'),
 ('Cache explícito e aviso de versão nova',30,20,'Rede primeiro, sem versão velha; sem pré-cache nem aviso'),
 ('Falhas de rede degradam com elegância',25,15,'Firestore com cache local persistente; sem fila visível de sincronização')]),
('C15','Qualidade de código, testes e manutenção',[
 ('Suíte automatizada num comando',30,8,'34 scripts avulsos, a maioria sem asserções; fluxos com asserções criados nesta auditoria'),
 ('Build reprodutível e documentado',20,12,'rebuild_sheet.sh num comando; deploy manual (Drive + Cloud Shell)'),
 ('Modularidade',20,8,'ficha.html monolítico com 2 MB de dados inline; JS do site modular'),
 ('Código morto e pendências',15,8,'Backups e scripts de sondagem misturados à fonte'),
 ('CHANGELOG e NEWS a cada deploy',15,8,'NEWS atualizado hoje; sem CHANGELOG')]),
]
# Medições depois de cada ciclo: (critério, nº do indicador) -> (pontos, evidência)
MED={
'c2':{
 ('C4',0):(46,'62 regras: 57 corretas, 3 ambíguas, 1 não automatizada, 1 divergente do livro (92%)'),
 ('C4',1):(18,'Tabelas Spi./Int. idênticas; ganhos de atributo das habilidades conferidos com o texto (efx.py 12/12)'),
 ('C4',3):(14,'Troca do grupo Senhor dos Mistérios só da Seq. 3; troca ao beber poção de caminho vizinho (t_nxp, t_s3)'),
 ('C5',1):(36,'11 de 12 fluxos + 15 de nuvem (Firebase falso); falta o site offline'),
 ('C5',2):(14,'Lixeira de 30 dias com restaurar; desfazer poção/troca/ascensão'),
 ('C6',2):(16,'Criação avisa pontos livres antes de criar; ficha já validava'),
 ('C6',3):(13,'Criação passa a abrir a ficha no idioma do site'),
 ('C10',0):(34,'Varredura limpa; criação no idioma do site corrigida; card de ganhos em PT sem inglês'),
 ('C11',0):(28,'Campo v + rev; migração de fichas antigas testada (10 fichas, sem perda de campos)'),
 ('C11',2):(23,'Gravação com rev em transação; 2ª aba avisa e oferece cópia ou gravar por cima (local e nuvem)'),
 ('C11',3):(18,'Lixeira de 30 dias (local e nuvem) com restaurar e excluir de vez; exportar continua'),
 ('C12',0):(28,'41 testes de regras no emulador do Firestore, 41 passam'),
 ('C12',2):(18,'CSP, nosniff, Referrer-Policy, Permissions-Policy, X-Frame-Options e COOP no ar; CSP ainda com unsafe-inline'),
 ('C15',0):(12,'cloud.py, efx.py, flows.py e rules_test com asserções; ainda sem um comando único'),
},
'c3':{
 ('C1',0):(25,'Lighthouse mobile, mediana de 3: início 1,7 s; ficha 1,7 s (herói pré-renderizado, fontes pré-carregadas)'),
 ('C1',1):(18,'TBT início 74–140 ms; ficha 0–10 ms (sem dados de campo)'),
 ('C1',2):(15,'início 0,006; ficha 0,000'),
 ('C1',3):(20,'início 447 KB (era 1,49 MB): Caminhos por arquivo, woff2 latino, Firebase só quando precisa; ficha 281 KB'),
 ('C1',4):(20,'Ficha interativa em 1,7 s (TTI); habilidades por Caminho e desenhos assíncronos'),
 ('C5',3):(13,'Ficha embutida travada até os dados chegarem (bug 24); compêndio mostra carregamento na busca'),
},
'c4':{
 ('C2',0):(30,'axe: 0 violações sérias/críticas no site (18 rotas × 2 idiomas × 2 telas) e na ficha (6 abas × 2 × 2)'),
 ('C2',1):(20,'Rótulos pequenos da ficha passaram de 3,71:1 para 5,67:1 (mesmo tom do site)'),
 ('C2',2):(20,'Tab ×40 em 5 telas com foco visível; diálogos da ficha prendem o foco, fecham com Esc e devolvem o foco'),
 ('C2',3):(14,'Todos os campos da ficha com nome (aria-labelledby automático); resultados das rolagens com aria-live; sem teste com leitor de tela real'),
 ('C2',4):(13,'prefers-reduced-motion; axe target-size 0; seções que abrem com 24 px; caixas de seleção 18 px com espaçamento'),
 ('C3',0):(25,'Sem rolagem horizontal visível em 320–1440 (site e ficha); métrica corrigida para ignorar decoração recortada'),
 ('C3',1):(23,'Rolagens rápidas são o 1º card da aba Jogo: 1 toque rola, resultado no próprio card, botões de 44 px'),
 ('C7',0):(23,'1 toque para as últimas 4 paradas e o teste de Sequência; parada nova ainda pede escolher atributo e habilidade'),
},
'c8':{
 ('C3',4):(20,'A4 validado em PDF (PT e EN): 1 página, tinta escura em papel branco, sem corte'),
 ('C13',1):(27,'46 páginas estáticas com conteúdo real (22 Caminhos × PT/EN + índices); o app continua em rotas #/'),
 ('C13',2):(19,'Sitemap com 48 URLs e hreflang; canonical e hreflang em todas as páginas estáticas'),
 ('C13',3):(13,'Páginas estáticas com OG próprio e arte do Caminho; ficha compartilhada ainda sem cartão'),
 ('C14',1):(28,'Site e ficha abrem sem rede depois da 1ª visita (t_c8: lista de fichas, compêndio, ficha)'),
 ('C14',2):(27,'Rede primeiro + pré-cache de 33 arquivos; aviso de versão nova com recarregar'),
 ('C14',3):(18,'Sem rede: fichas locais, compêndio e rolagens funcionam; nuvem sem fila visível de sincronização'),
 ('C15',0):(24,'run_tests.py: 8 suítes, 95 asserções, código de saída; regras do Firestore em suíte separada'),
 ('C15',1):(16,'release.sh reconstrói, gera, testa e empacota; DEPLOY.md documenta a publicação (ainda manual)'),
 ('C15',3):(12,'Backups e sondagens movidos para arquivo/; scripts de teste antigos ainda soltos'),
 ('C15',4):(13,'CHANGELOG.md por versão + NEWS no site'),
},
'c5':{
 ('C10',0):(38,'Varredura do estado inteiro da ficha em PT (3 fichas × 6 abas + janelas): 30+ textos corrigidos (Forma Mítica, exaustão, avisos, seletor de caminhos); restam falsos positivos'),
 ('C6',0):(28,'Criação guiada de Alta Sequência registra trocas de caminho na etapa da Sequência e leva para a ficha (t_c6b)'),
 ('C6',1):(18,'Criação até a ficha em ~25 s no roteiro; ficha embutida abre em 1,7 s'),
 ('C6',4):(12,'Distribuição sugerida por Caminho nos 22 Caminhos (atributos, habilidades, antecedentes); exemplo do livro; sem fichas prontas com nome e história'),
 ('C15',0):(26,'run_tests.py: 10 suítes, 105 asserções'),
},
'c7':{
 ('C9',0):(24,'tokens.css único para site, ficha e páginas estáticas; cores literais do tema da ficha 58→15; estilos inline da ficha 172→88'),
 ('C9',1):(19,'Mesma paleta noturna/dourada em todas as superfícies; impressão em papel branco'),
 ('C9',2):(16,'Escala tipográfica nos tokens; o site ainda usa 27 tamanhos'),
 ('C9',3):(11,'Botões e cards ainda diferem entre site e ficha'),
 ('C7',1):(20,'Cada linha do registro copia formatada para o Discord'),
 ('C7',2):(22,'Campanha ponta a ponta testada (Mestre cria, jogadora entra pelo código, vincula ficha, Mestre vê ficha, membro e rolagem); regras do Firestore no emulador'),
 ('C7',4):(13,'Ficha e site abrem offline; rolagens da mesa precisam de rede'),
 ('C8',0):(30,'Busca responde às 8 tarefas que antes eram difíceis de achar (troca de caminho, personagem rápido, campanha, lixeira…), PT e EN'),
 ('C15',0):(27,'run_tests.py: 13 suítes, 121 asserções'),
},
'c9':{
 ('C4',2):(14,'19 cards de regra da ficha citam capítulo e seção do livro (PT e EN); 236 tabelas do livro no compêndio, cada uma com capítulo e seção'),
 ('C6',4):(15,'22 personagens prontos (1 por Caminho) com nome, conceito, arquétipo e pontos distribuídos, em Minhas fichas e na criação guiada (t_c6c)'),
 ('C8',0):(31,'Personagens prontos e tabelas do livro achados por Minhas fichas, criação guiada, compêndio e busca (Ctrl K)'),
 ('C8',2):(19,'“Narrador/Narrator” unificado no site, como nos livros; Sequência Alta/Baixa consistente'),
 ('C9',0):(28,'tokens.css: escala tipográfica, componentes (botão, card, linhas), cores dos Caminhos e sombras; estilos inline da ficha 88→45; página do Discord nos tokens'),
 ('C9',2):(19,'Site: 27 tamanhos de fonte → 7 tokens + títulos fluidos; ficha nos mesmos tokens'),
 ('C9',3):(14,'Botões (raio, altura 44 px, borda, hover, primário em versaletes) e cards (fundo, recorte, moldura) com os mesmos tokens no site e na ficha'),
 ('C13',0):(25,'Lighthouse SEO 100 em início, ficha e página de Caminho'),
 ('C13',3):(15,'Link de ficha compartilhada /ver/?f= com cartão OG próprio'),
 ('C14',0):(15,'Manifest com id, atalhos, capturas narrow/wide e ícones any/maskable separados'),
 ('C14',3):(23,'Fila de sincronização visível: sem rede a gravação fica no aparelho e sobe quando a conexão volta (cloud.py)'),
 ('C15',0):(29,'run_tests.py: 15 suítes, 143 asserções; roda no GitHub Actions em todo push e pull request'),
 ('C15',1):(20,'Build num comando (release.sh → sheet/build.sh); publicação automática pelo GitHub Actions só depois dos testes'),
 ('C15',2):(15,'Ficha em fonte modular no repositório (lógica + 12 arquivos de dados + tema/i18n); site em 14 módulos ES'),
 ('C15',3):(14,'Sondagens arquivadas; saídas de auditoria fora do repositório (.gitignore)'),
 ('C15',4):(14,'CHANGELOG por versão (v16–v22) + NEWS no site a cada publicação'),
}}
import copy,sys
def score(C):
  out=[]
  for cid,name,subs in C:
    assert sum(s[1] for s in subs)==100,(cid,sum(s[1] for s in subs))
    sc=round(sum(s[2] for s in subs))
    out.append({'id':cid,'nome':name,'nota':sc,'faixa':'aprovado' if sc>=90 else 'atenção' if sc>=75 else 'fraco' if sc>=50 else 'crítico','sub':[{'indicador':s[0],'max':s[1],'pontos':s[2],'evidencia':s[3]} for s in subs]})
  return out
def apply(C,upto):
  C=copy.deepcopy(C);idx={c[0]:k for k,c in enumerate(C)}
  for v in MED:
    for (cid,n),(p,ev) in MED[v].items():
      subs=C[idx[cid]][2];subs[n]=(subs[n][0],subs[n][1],p,ev)
    if v==upto:break
  return C
base=score(C)
json.dump({'data':'2026-12-01','versao_site':'bm-v14','criterios':base,'media':round(sum(o['nota'] for o in base)/15,1)},open('baseline.json','w'),ensure_ascii=False,indent=1)
hist=[{'medicao':'base','media':round(sum(o['nota'] for o in base)/15,1),'notas':{o['id']:o['nota'] for o in base}}]
for v in MED:
  cur=score(apply(C,v))
  hist.append({'medicao':v,'media':round(sum(o['nota'] for o in cur)/15,1),'notas':{o['id']:o['nota'] for o in cur}})
json.dump({'data':'2026-12-01','criterios':cur,'media':hist[-1]['media'],'historico':hist},open('current.json','w'),ensure_ascii=False,indent=1)
for b,o in zip(base,cur):print(o['id'],b['nota'],'->',o['nota'],o['faixa'],o['nome'])
print('media',hist[0]['media'],'->',hist[-1]['media'],'>=90:',sum(o['nota']>=90 for o in cur))
