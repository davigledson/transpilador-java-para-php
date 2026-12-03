#!/usr/bin/env bash
# Demonstração da apresentação: executa o mesmo programa em Java e no PHP gerado.
#
# Uso:
#   ./apresentacao/demo.sh            # com pausa entre as demos
#   PAUSA=0 ./apresentacao/demo.sh    # ensaio sem pausa
#
# O teste diferencial compara a saída do Java com a do PHP e imprime "OK".

set -u

cd "$(dirname "$0")/.." || exit 1

if [ ! -x .venv/bin/python ]; then
    echo "Ambiente virtual não encontrado. Rode: make install" >&2
    exit 1
fi

FALHAS=0

secao() {
    printf '\n\033[1;34m============================================================\033[0m\n'
    printf '\033[1;34m  %s\033[0m\n' "$1"
    printf '\033[1;34m============================================================\033[0m\n\n'
}

pausa() {
    if [ "${PAUSA:-1}" != "0" ]; then
        printf '\n\033[2m[Enter para continuar]\033[0m'
        read -r _
        printf '\n'
    fi
}

rodar() {
    "$@" || {
        printf '\n\033[1;31m[falhou] %s\033[0m\n' "$*"
        FALHAS=$((FALHAS + 1))
    }
}

secao "0/5  Ambiente"
java -version 2>&1 | head -n 1
php -v | head -n 1

secao "1/5  Hello World — Java e PHP"
rodar java examples/Hello.java
rodar make demo FILE=examples/Hello.java
pausa

secao "2/5  Controle de fluxo — Escolhas.java"
rodar java examples/Escolhas.java
rodar make demo FILE=examples/Escolhas.java
pausa

secao "3/5  OOP e coleções — BancoLista.java"
rodar java examples/BancoLista.java
rodar make demo FILE=examples/BancoLista.java
pausa

secao "4/5  Java 21 — SwitchPatterns.java"
rodar java examples/SwitchPatterns.java
rodar make demo FILE=examples/SwitchPatterns.java
pausa

secao "5/5  Projeto multi-arquivo"
rodar make project
rodar php build/project/php/run.php
pausa

secao "Pronto"
if [ "$FALHAS" -gt 0 ]; then
    printf '\033[1;31m%d etapa(s) falharam.\033[0m Use o plano B:\n' "$FALHAS"
else
    printf '\033[1;32mTodas as demos passaram.\033[0m\n'
fi
printf '  less apresentacao/saidas-demo.txt\n\n'
printf 'Suíte completa (não rode durante a fala):\n'
printf '  make check\n'
