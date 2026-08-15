#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/outputs/citara_sessao_paulo"
IMAGE_GEN="${CODEX_HOME:-$HOME/.codex}/skills/.system/imagegen/scripts/image_gen.py"

[[ -n "${OPENAI_API_KEY:-}" ]] || { echo "Erro: defina OPENAI_API_KEY no ambiente (nunca no repositório)." >&2; exit 2; }
[[ -f "$IMAGE_GEN" ]] || { echo "Erro: CLI oficial não encontrado em $IMAGE_GEN" >&2; exit 2; }
python "$ROOT/scripts/prepare_session.py"

shopt -s nullglob
refs=("$ROOT"/assets/paulo/*.{jpg,jpeg,png,webp})
(( ${#refs[@]} >= 2 )) || { echo "Erro: copie pelo menos duas fotos de referência para assets/paulo/." >&2; exit 2; }
image_args=()
for ref in "${refs[@]}"; do image_args+=(--image "$ref"); done

# Cada cena é uma edição multi-imagem: as fotos são referências de identidade,
# não meras descrições textuais. Isso privilegia continuidade facial e corporal.
while IFS=$'\t' read -r filename size prompt_b64; do
  prompt="$(printf '%s' "$prompt_b64" | base64 --decode)"
  python "$IMAGE_GEN" edit \
    "${image_args[@]}" \
    --prompt "$prompt" \
    --size "$size" \
    --quality high \
    --out "$OUT/bases_sem_logo/$filename"
done < <(python - "$OUT/manifest.json" "$OUT/prompts.json" <<'PY'
import base64, json, sys
manifest = json.load(open(sys.argv[1]))
prompts = json.load(open(sys.argv[2]))
for item in manifest:
    prompt = prompts[f"{item['scene']:02d}"]["prompt"].encode()
    print(item["filename"], item["size"], base64.b64encode(prompt).decode(), sep="\t")
PY
)

echo "Bases geradas. A composição da marca e a avaliação visual exigem o arquivo oficial da logo e revisão humana; consulte o README."
