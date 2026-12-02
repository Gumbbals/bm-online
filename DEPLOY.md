# Como publicar o B&M Online

O site é estático (`www/`) e fica no Firebase Hosting do projeto `bm-online-cbd97`, que atende **beyonders-mysteries.web.app** (canonical) e **bm-online-cbd97.web.app**.

## Publicação automática (padrão)

1. Prepare a versão: `bash build/release.sh bm-vNN` (reconstrói a ficha a partir de `sheet/`, as páginas estáticas, o herói e o service worker; roda os testes).
2. Registre a versão em `CHANGELOG.md` e em `NEWS` (`www/js/eng.js`).
3. Faça commit e push na `main`. O workflow **Publicar site** (`.github/workflows/deploy.yml`) roda a suíte de testes e, se ela passar, publica `www/` no canal live.
   - Pull requests também rodam a suíte, sem publicar.
   - Também pode ser disparado à mão em Actions → Publicar site → Run workflow.
   - A credencial é o segredo `FIREBASE_SERVICE_ACCOUNT_BM_ONLINE_CBD97` (conta de serviço `github-deploy`, só Hosting).

## Conferir

1. Nos dois domínios, `/sw.js` deve mostrar a versão nova.
2. `/caminhos/fool/` deve responder 200.
3. Na página inicial, não pode haver violação de CSP.

## Plano B (Cloud Shell)

Se o Actions falhar: `release.sh` gera partes em `dep_bm-vNN/`; envie-as ao Drive, baixe no Cloud Shell, junte com `cat`, extraia e rode `firebase deploy --only hosting --project bm-online-cbd97`.
