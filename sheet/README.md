# Ficha do B&M: código-fonte

A ficha publicada (`www/ficha.html`) é gerada em três passos, todos rodados por `sheet/build.sh` (que o `build/release.sh` chama):

1. `assemble.py` monta `ficha.html` a partir de:
   - `src/ficha.shell.html`: lógica e telas da ficha (≈170 KB). **Edite aqui.**
   - `src/data/*.js`: dados do jogo, um bloco por arquivo:
     - `ABL`: habilidades;
     - `FD`: fórmulas de poção;
     - `ADV`: vantagens;
     - `ACEIL`: tetos de atributo;
     - `SEQ`: nomes das Sequências;
     - `EFX`/`EFXR`: ganhos de atributo;
     - `ARCH`, `MYTH`, `AUTH`, `SOCV`, `P`.
   - `src/fonts.html`: fontes embutidas da versão de arquivo único.

   Se `ficha.html` tiver sido editado à mão depois da última montagem, o script para e avisa, em vez de apagar a mudança.

2. `v2/build.py` aplica o tema. Ele junta:
   - `www/css/tokens.css` com `v2/theme.css`;
   - o cabeçalho (`v2/header.html`);
   - as decorações e a acessibilidade (`v2/deco.js`);
   - o português (`v2/i18n.js` + `i18n/pt_min.json`).

   O resultado sai em `ficha_v3.html`, a versão de arquivo único.

3. `build/make_ficha.py` prepara a versão do site:
   - separa as fontes (woff2 compartilhadas com o site), os dados (`js/ficha-data.js`) e as habilidades por Caminho (`data/abl/`);
   - injeta a ponte com o site (`build/bridge.js`).

## Traduções

Os textos novos em inglês ganham tradução em `i18n/pt_min.json`, na chave `T`. Termos do dicionário `N` (atributos, Caminhos) viram `{s}`, e números viram `{n}`.

## Testes

`python3 build/audit/run_tests.py` roda todas as suítes. No GitHub, o workflow **Publicar site** roda a suíte em todo push e pull request e só publica se ela passar.
