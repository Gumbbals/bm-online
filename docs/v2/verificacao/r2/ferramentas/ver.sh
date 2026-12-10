#!/bin/bash
# mostra itens com só as linhas de alerta da checagem automática
cd "$(dirname "$0")"
python3 item.py "$1" | grep -v "^   OK PT atual\|^   OK EN atual\|^   ev OK\|^   (existe) OK PT\|^   (existe) OK EN"
