#!/usr/bin/env bash
# Build the Mosta WordPress theme zip and the page content for upload.
set -euo pipefail
cd "$(dirname "$0")/../.."
WP=1 python3 site/src/build.py
T=site/wp/build/theme/mosta
cp site/wp/theme-src/*.php site/wp/theme-src/style.css "$T"/
mkdir -p "$T/assets/img"
cp site/src/assets/site.css site/src/assets/site.js "$T/assets/"
cp site/src/assets/img/* "$T/assets/img/"
cp brand/logo/png/mosta-icon-white-512.png "$T/screenshot.png" 2>/dev/null || true
for f in "$T"/*.php; do php -l "$f" >/dev/null 2>&1 || { command -v php >/dev/null && php -l "$f"; }; done
rm -f site/wp/mosta-theme.zip
(cd site/wp/build/theme && zip -qr ../../mosta-theme.zip mosta)
echo "Theme: site/wp/mosta-theme.zip  Pages: $(ls site/wp/build/pages | wc -l)"
