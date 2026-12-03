#!/usr/bin/env bash
# Instala a skill /design-sem-cara-de-ia no Claude Code (para todos os projetos).
# Uso: bash instalar.sh            -> ~/.claude/skills/design-sem-cara-de-ia
#      bash instalar.sh --projeto  -> ./.claude/skills/design-sem-cara-de-ia (só este projeto)
set -euo pipefail

ORIGEM="$(cd "$(dirname "$0")" && pwd)/skills/design-sem-cara-de-ia"
if [[ "${1:-}" == "--projeto" ]]; then
  DESTINO="./.claude/skills/design-sem-cara-de-ia"
else
  DESTINO="$HOME/.claude/skills/design-sem-cara-de-ia"
fi

[[ -f "$ORIGEM/SKILL.md" ]] || { echo "❌ Não achei skills/design-sem-cara-de-ia/SKILL.md. Rode a partir do repositório clonado."; exit 1; }

mkdir -p "$DESTINO"
cp "$ORIGEM/SKILL.md" "$DESTINO/SKILL.md"
echo "✅ Skill instalada em $DESTINO"
echo "   Abra o Claude Code no seu projeto e digite: /design-sem-cara-de-ia"
