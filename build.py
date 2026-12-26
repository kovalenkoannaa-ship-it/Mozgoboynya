#!/usr/bin/env python3
"""Собирает игру «Мозгобойня» в один файл dist/Мозгобойня.html.

Берёт src/game.html и вшивает в него шрифты, картинки, аудио и видео из assets/,
чтобы файл открывался на любом компьютере без интернета.

Запуск:  python3 build.py
"""
import base64
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(ROOT, 'assets')
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120 Safari/537.36')

IMAGES = ['kot-kazan', 'kot-blokada', 'merkuriy', 'syrok', 'dushnila', 'lukomorie', 'chizhik']
AUDIO = ['reverse', 'answer']
VIDEO = ['multik']


def b64(path, mime):
    with open(path, 'rb') as f:
        return 'data:%s;base64,%s' % (mime, base64.b64encode(f.read()).decode())


def fonts():
    """Встраивает шрифты Unbounded и Manrope (кириллица и латиница).

    Файлы .woff2 лежат в assets/fonts. Если какого-то нет, он один раз скачивается.
    """
    css = open(os.path.join(A, 'fonts', 'fonts.css')).read()
    blocks = re.findall(r'/\* ([\w-]+) \*/\s*(@font-face\s*\{.*?\})', css, re.S)
    out = []
    for subset, block in blocks:
        if subset not in ('cyrillic', 'latin'):
            continue
        url = re.search(r'url\((https://[^)]+)\)', block).group(1)
        family = re.search(r"font-family:\s*'([^']+)'", block).group(1).lower()
        local = os.path.join(A, 'fonts', '%s-%s-%s' % (family, subset, os.path.basename(url)))
        if not os.path.exists(local):
            subprocess.run(['curl', '-sf', '-A', UA, '-o', local, url], check=True)
        out.append(block.replace(url, b64(local, 'font/woff2')))
    return '\n'.join(out)


def main():
    assets = {}
    for n in IMAGES:
        assets[n] = b64(os.path.join(A, 'images', n + '.jpg'), 'image/jpeg')
    for n in AUDIO:
        assets[n] = b64(os.path.join(A, 'audio', n + '.mp3'), 'audio/mpeg')
    for n in VIDEO:
        assets[n] = b64(os.path.join(A, 'video', n + '.mp4'), 'video/mp4')

    src = open(os.path.join(ROOT, 'src', 'game.html')).read()
    src = src.replace('/*FONTS*/', fonts())
    src = src.replace('/*ASSETS*/', ','.join(
        '%s:%s' % (json.dumps(k), json.dumps(v)) for k, v in assets.items()))

    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    dst = os.path.join(ROOT, 'dist', 'Мозгобойня.html')
    with open(dst, 'w') as f:
        f.write(src)
    print('Готово: %s (%d КБ)' % (os.path.relpath(dst, ROOT), len(src.encode()) // 1024))


if __name__ == '__main__':
    main()
