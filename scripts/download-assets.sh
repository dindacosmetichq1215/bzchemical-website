#!/usr/bin/env bash
# Downloads every image listed in assets/asset-manifest.csv from the current
# bzchemical.com site into the right folder of this repository.
# Usage (from the repository root):   bash scripts/download-assets.sh
set -u
cd "$(dirname "$0")/.." || exit 1
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
ok=0; miss=0
tail -n +2 assets/asset-manifest.csv | while IFS=, read -r path url used purpose required; do
  [ -z "$path" ] && continue
  mkdir -p "$(dirname "$path")"
  if curl -fsSL -A "$UA" -o "$path.tmp" "$url"; then
    mv "$path.tmp" "$path"; echo "OK      $path"
  else
    rm -f "$path.tmp"
    if [ "$required" = "yes" ]; then echo "FAILED  $path  <- $url"; else echo "skipped $path (optional, not found)"; fi
  fi
done
echo "Done. Required files that FAILED can be saved manually from the URL shown (right-click → Save image as)."
