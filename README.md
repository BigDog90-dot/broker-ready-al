# Broker Ready AL

A lean study guide for the Alabama real estate **broker** exam, built as a mobile-first PWA. It has static HTML, CSS and vanilla JS, with no build step and no backend.

Sections: High-yield cheat sheets, Alabama law highlights, Question bank (by official broker topic weights), Quick quiz.

## Hosting under a subpath
All URLs are relative (manifest start_url and scope are "./", the service worker uses its registration scope), so it works at the root or under a path such as /broker-ready-al/. `robots.txt` disallows all and the page has a noindex meta.

## Preview locally
    cd /workspace/broker-ready && mkdir -p /workspace/br-serve && ln -sfn /workspace/broker-ready /workspace/br-serve/broker-ready-al
    python3 -m http.server 8812 --bind 127.0.0.1 -d /workspace/br-serve
    open http://127.0.0.1:8812/broker-ready-al/
The service worker runs on localhost and https only.

## Edit content
    python3 tools/build_data.py    # topics + questions
    python3 tools/build_guide.py   # cheat sheets + law cards
After a content change, bump `VERSION` in `sw.js` so installed copies refresh.

## QA
    node tools/qa.cjs   # 390x844 + 1440x900, errors, overflow, quiz flow, offline, manifest; screenshots to /workspace/broker-ready-shots/

Palette: Evergreen #0F3D3E, Marigold #E9B44C, Paper #F7F4EE, Ink #1B1F23, Moss #2F7A55 (right), Brick #B5452B (wrong). Fonts: system UI stack, so there are no web-font downloads and it works offline.

HTML uses numeric entities only. Every question has `reviewed:false` until a licensed instructor reviews it.
