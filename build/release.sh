#!/usr/bin/env bash
# Prepara uma versão do B&M Online para publicar: ./release.sh bm-v19
# 1) reconstrói a ficha  2) gera páginas estáticas, herói e service worker  3) testa  4) empacota em partes de 2,9 MB
# A publicação em si (enviar as partes ao Drive e rodar `firebase deploy` no Cloud Shell) segue em DEPLOY.md.
set -euo pipefail
V=${1:?uso: release.sh bm-vNN}
H=$(cd "$(dirname "$0")" && pwd); S=$(cd "$H/../.." && pwd)
bash "$H/../sheet/build.sh"
python3 "$H/split_caminhos.py"
python3 "$H/make_search.py"
python3 "$H/make_roadmap.py"
python3 "$H/make_static.py"
python3 "$H/prerender_hero.py"
python3 "$H/make_sw.py" "$V"
# Testes: FAST=1 roda os dados, as suítes passadas em ONLY (ex.: ONLY="t_v86.py t_v87.py") e um núcleo fixo de ~40 s
# (acessibilidade, ordem de títulos, impressão e não regredir), que pegou as quebras que o CI achava; a suíte completa roda no CI
# antes de publicar, então a qualidade continua garantida pelo mesmo portão. Sem FAST, roda tudo aqui também.
if [ "${SKIP_TESTS:-0}" != 1 ]; then
  if [ "${FAST:-0}" = 1 ]; then _td=$(python3 "$H/t_data.py");echo "$_td";if echo "$_td" | grep -q '^FAIL'; then echo 'release: t_data falhou'; exit 1; fi; BM_ONLY="${ONLY:-} t_c4.py t_v90.py t_v72.py t_v59.py" python3 "$H/audit/run_tests.py"
  else python3 "$H/audit/run_tests.py"; fi
fi
# Pacote para o plano B (Cloud Shell) só quando pedido: PACK=1.
if [ "${PACK:-0}" = 1 ]; then
  D="$S/site/dep_$V"; rm -rf "$D"; mkdir -p "$D"
  tar -cJf "$D/v.txz" -C "$S/site/www" .
  (cd "$D" && split -b 2900000 -d v.txz p_ && sha256sum v.txz p_*)
fi
