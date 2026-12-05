#!/usr/bin/env bash
# Reconstrói a ficha: monta sheet/ficha.html a partir de src/, aplica o tema e o i18n (v2/build.py) e gera www/ficha.html + dados (build/make_ficha.py).
set -euo pipefail
H=$(cd "$(dirname "$0")" && pwd)
cd "$H" && python3 assemble.py >/dev/null
cd "$H/v2" && python3 build.py >/dev/null
python3 "$H/../build/make_ficha.py" | tail -1
cp "$H/i18n/pt_min.json" "$H/../www/data/i18n.json"
python3 "$H/../build/split_i18n.py"
python3 "$H/../build/export_fd.py"
echo ficha reconstruída
