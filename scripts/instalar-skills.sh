#!/usr/bin/env bash
# Instala as 3 skills de design em .claude/skills. Pula as que já existirem.
# As pastas estão no .gitignore: não vão para o GitHub (a Taste tem mais de 100 MB).
# Uso: bash scripts/instalar-skills.sh
set -u
cd "$(dirname "$0")/.." || exit 1
DEST=.claude/skills
mkdir -p "$DEST"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
falhas=0

instalar() { # nome, repositório, pasta dentro do repositório
  if [ -e "$DEST/$1" ]; then
    if [ -f "$DEST/$1/SKILL.md" ]; then echo "já existe: $1"
    else echo "ATENÇÃO: $DEST/$1 existe, mas sem SKILL.md. Confira a pasta."; falhas=1; fi
    return
  fi
  if git clone -q --depth 1 "$2" "$TMP/$1" && [ -f "$TMP/$1/$3/SKILL.md" ] \
     && cp -rL "$TMP/$1/$3" "$TMP/$1.pronta" && mv "$TMP/$1.pronta" "$DEST/$1"; then
    echo "instalada: $1"
  else
    echo "FALHOU: $1 ($2)"; falhas=1
  fi
}

instalar design-taste-frontend https://github.com/Leonxlnx/taste-skill skills/taste-skill
instalar ui-ux-pro-max https://github.com/nextlevelbuilder/ui-ux-pro-max-skill .claude/skills/ui-ux-pro-max
instalar impeccable https://github.com/pbakaus/impeccable .claude/skills/impeccable

echo "Ao usar a impeccable: export IMPECCABLE_OFFLINE=1 e recuse a telemetria."
echo "Se as skills não aparecerem na lista, leia cada $DEST/<nome>/SKILL.md direto."
exit $falhas
