#!/usr/bin/env bash
# Listening check of finished films, one command (31 Dec 2026):
#   bash scripts/listen/listen.sh showreel-131-noask,showreel-tech-night-photos      films in the store (their own sound, fetched locked)
#   bash scripts/listen/listen.sh /path/film.mp4 [/path/film2.mp4] [--script "the words"]   files on this machine
# The first run on a machine installs the free tools (about 2 GB, 3 min). A film then takes about 25 s, plus 2-5 min to fetch the sounds.
# Reports: /mnt/project-files/listening-check/reports/<film>.txt. They never go into the public repo.
set -euo pipefail
cd "$(dirname "$0")/../.."; export LISTEN_HOME="${LISTEN_HOME:-$HOME/.studio-listen}" LISTEN_MODELS="${LISTEN_MODELS:-${LISTEN_HOME:-$HOME/.studio-listen}/m}" STUDIO_REPO="$PWD" HF_HUB_DISABLE_XET=1
PY="$LISTEN_HOME/py/bin/python"; OUT="${LISTEN_OUT:-/mnt/project-files/listening-check/reports}"
if [ ! -f "$LISTEN_HOME/ready" ]; then
  mkdir -p "$LISTEN_HOME"; uv venv -q --clear -p python3.12 "$LISTEN_HOME/py"
  uv pip install -q -p "$PY" faster-whisper==1.2.1 "transformers==4.57.6" torch torchaudio librosa soundfile
  "$PY" - <<'P'
import os
from huggingface_hub import snapshot_download as s
for r, d, a in (('Systran/faster-whisper-medium.en', 'faster-whisper-medium.en', None), ('Systran/faster-whisper-small.en', 'faster-whisper-small.en', None),
                ('MIT/ast-finetuned-audioset-10-10-0.4593', 'ast-finetuned-audioset-10-10-0.4593', ['*.json', 'model.safetensors'])):
    s(r, local_dir=os.environ['LISTEN_MODELS'] + '/' + d, allow_patterns=a)
P
  touch "$LISTEN_HOME/ready"
fi
if [[ "${1:-}" == showreel-* ]]; then
  K=""; IFS=, read -ra F <<< "$1"; shift; for f in "${F[@]}"; do K+="v/$f.mp4@sound,"; done
  node scripts/private-view.mjs frames "${K%,}" > /tmp/listen-fetch.log; head -1 /tmp/listen-fetch.log
  mapfile -t FILES < <(grep -o '^out/view/[^ ]*_sound\.aac' /tmp/listen-fetch.log); [ ${#FILES[@]} -gt 0 ] || { echo "no sound came back: see /tmp/listen-fetch.log"; exit 1; }
  [ ${#FILES[@]} -eq ${#F[@]} ] || echo "WARNING: asked for ${#F[@]} films, got ${#FILES[@]}. Missing ones were NOT checked."
  "$PY" scripts/listen/listen.py "${FILES[@]}" --out "$OUT" "$@"
else "$PY" scripts/listen/listen.py "$@" --out "$OUT"; fi
