#!/usr/bin/env python3
"""downloads/office-monster-game.html -> PWA index.html (manifest head + SW 등록)"""
import io, os, sys

SRC = os.path.join(os.path.dirname(__file__), '..', '..', 'downloads', 'office-monster-game.html')
OUT = os.path.join(os.path.dirname(__file__), 'index.html')

HEAD_LINKS = (
    '<link rel="manifest" href="./manifest.json">\n'
    '<link rel="apple-touch-icon" href="./icon-180.png">\n'
    '<link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png">\n'
    '<meta name="apple-mobile-web-app-title" content="열일러">\n'
)

SW_SCRIPT = (
    '<script>\n'
    "if ('serviceWorker' in navigator) {\n"
    "  window.addEventListener('load', function () {\n"
    "    navigator.serviceWorker.register('./sw.js').catch(function (e) {\n"
    "      console.warn('SW register failed', e);\n"
    "    });\n"
    "  });\n"
    "}\n"
    '</script>\n'
)

with io.open(SRC, encoding='utf-8') as f:
    html = f.read()

anchor = '<meta name="description" content="열일러의 회사 탈출 — 직장인 스트레스 해소 몬스터 퇴치 게임">\n'
assert html.count(anchor) == 1, 'head anchor not unique'
html = html.replace(anchor, anchor + HEAD_LINKS, 1)

assert html.count('</body>') == 1, 'body close not unique'
html = html.replace('</body>', SW_SCRIPT + '</body>', 1)

with io.open(OUT, 'w', encoding='utf-8') as f:
    f.write(html)

print('wrote', OUT, len(html), 'chars')
