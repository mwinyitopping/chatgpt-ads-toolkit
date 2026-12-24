#!/bin/sh
# Copies the shared files into each skill, so every skill works on its own.
set -e
cd "$(dirname "$0")"
for skill in skills/*/; do
  [ "$skill" = skills/business-setup/ ] && continue  # it needs no shared files
  mkdir -p "${skill}references"
  cp shared/chatgpt-ads-facts.md "${skill}references/"
done
for name in chatgpt-ad-copy chatgpt-context-hints chatgpt-policy-check; do
  mkdir -p "skills/$name/scripts"
  cp shared/chatgpt_text.py "skills/$name/scripts/"
done
for name in chatgpt-ads-strategy chatgpt-budget-and-bidding chatgpt-results-check; do
  mkdir -p "skills/$name/scripts"
  cp shared/chatgpt_math.py "skills/$name/scripts/"
done
cp shared/campaign-id.md skills/chatgpt-conversion-tracking/references/
