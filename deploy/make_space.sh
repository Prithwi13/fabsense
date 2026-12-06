#!/usr/bin/env bash
# Stage a Hugging Face Space from this project: code + pre-built data and models (run `make all` first).
# Usage: deploy/make_space.sh [out_dir]   (default deploy/hf_space/_build). Nothing is uploaded here.
set -euo pipefail
cd "$(dirname "$0")/.."
OUT="${1:-deploy/hf_space/_build}"
rm -rf "$OUT"; mkdir -p "$OUT"
rsync -a --exclude '.venv' --exclude 'mlruns' --exclude 'mlflow.db' --exclude '__pycache__' --exclude '.pytest_cache' \
      --exclude 'deploy' --exclude 'data/raw' --exclude '*.log' --exclude '.DS_Store' --exclude '.env' \
      --exclude 'Dockerfile' --exclude 'docker-compose.yml' --exclude '.dockerignore' --exclude 'README.md' ./ "$OUT/"
cp deploy/hf_space/Dockerfile "$OUT/Dockerfile"
cat deploy/hf_space/space_header.md README.md > "$OUT/README.md"
printf '%s\n' '__pycache__' '*.pyc' > "$OUT/.dockerignore"
du -sh "$OUT"; find "$OUT" -size +10M -exec ls -lh {} \; | awk '{print "large (stored with Xet/LFS):", $5, $9}'
