#!/bin/bash
cd "$(dirname "$0")"
export CHROME_PATH=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome
mkdir -p out
while read -r name url; do
  for form in mobile desktop; do
    extra=""
    [ "$form" = desktop ] && extra="--preset=desktop"
    ./node_modules/.bin/lighthouse "$url" $extra --only-categories=performance,seo,accessibility,best-practices \
      --chrome-flags="--headless=new --no-sandbox --disable-gpu" --output=json --output-path="out/${name}_${form}.json" --quiet >/dev/null 2>&1
    echo "$name $form $?"
  done
done < urls.txt
