#!/usr/bin/env python3
"""Build llms-full.txt (plain-text version of every page) from the site HTML.

Usage:
    python3 website/tools/build_llms_full.py

Run after editing page copy. The generated file keeps the __SITE_BASE__
placeholder, which the deploy workflow stamps with the real base URL.
"""
import os
import re
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr'}
SKIP = {'head', 'script', 'style', 'svg', 'nav', 'footer', 'header'}
BLOCK_END = {'p', 'li', 'summary', 'h1', 'h2', 'h3', 'pre', 'div', 'section', 'article', 'details'}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.skip = 0
        self.skip_tags = []
        self.pre = 0
        self.code = 0
        self.lists = []

    def _should_skip(self, tag, attrs):
        if tag in SKIP:
            return True
        d = dict(attrs)
        if (d.get('aria-hidden') or '').lower() == 'true':
            return True
        cls = (d.get('class') or '').split()
        if any(c in ('sheet-preview', 'steps-preview', 'mcp-preview', 'privacy-preview', 'contact-box', 'eyebrow') for c in cls):
            return True
        return False

    def handle_starttag(self, tag, attrs):
        if self.skip:
            if tag not in VOID:
                self.skip += 1
            return
        if self._should_skip(tag, attrs):
            if tag not in VOID:
                self.skip = 1
                self.skip_tags.append(tag)
            return
        if tag in ('h1', 'h2', 'h3'):
            self.out.append('\n\n' + '#' * int(tag[1]) + ' ')
        elif tag == 'p':
            self.out.append('\n\n')
        elif tag in ('ol', 'ul'):
            self.lists.append([tag, 0])
        elif tag == 'li':
            if self.lists and self.lists[-1][0] == 'ol':
                self.lists[-1][1] += 1
                self.out.append('\n%d. ' % self.lists[-1][1])
            else:
                self.out.append('\n- ')
        elif tag == 'summary':
            self.out.append('\n\n### ')
        elif tag == 'dt':
            self.out.append('\n- **')
        elif tag == 'dd':
            self.out.append('**: ')
        elif tag == 'pre':
            self.pre += 1
            self.out.append('\n\n```\n')
        elif tag == 'br':
            self.out.append('\n')
        elif tag == 'code' and not self.pre:
            self.code += 1
            self.out.append('`')

    def handle_startendtag(self, tag, attrs):
        if self.skip:
            return
        if tag == 'br':
            self.out.append('\n')

    def handle_endtag(self, tag):
        if self.skip:
            if tag not in VOID:
                self.skip -= 1
                if self.skip == 0 and self.skip_tags:
                    self.skip_tags.pop()
            return
        if tag == 'pre':
            self.pre = max(0, self.pre - 1)
            self.out.append('\n```\n')
        elif tag == 'code' and not self.pre and self.code:
            self.code -= 1
            self.out.append('`')
        elif tag in ('h1', 'h2', 'h3'):
            self.out.append('\n')
        elif tag in ('li', 'summary'):
            self.out.append('\n')
        elif tag in ('ol', 'ul'):
            if self.lists:
                self.lists.pop()
        elif tag == 'dd':
            self.out.append('')
        elif tag in BLOCK_END:
            self.out.append('\n')

    def handle_data(self, data):
        if self.skip:
            return
        if self.pre:
            self.out.append(data)
        else:
            self.out.append(re.sub(r'\s+', ' ', data))


def extract(path):
    parser = TextExtractor()
    with open(path, encoding='utf-8') as f:
        parser.feed(f.read())
    text = ''.join(parser.out)
    cleaned = []
    blank = 0
    in_code = False
    for raw in text.split('\n'):
        if raw.strip() == '```':
            in_code = not in_code
            blank = 0
            cleaned.append('```')
            continue
        ln = raw.rstrip()
        if in_code:
            cleaned.append(ln)
            continue
        ln = ln.lstrip()
        if ln == '':
            blank += 1
            if blank > 2:
                continue
        else:
            blank = 0
            ln = re.sub(r'^(#{1,6}) +', r'\1 ', ln)
            ln = re.sub(r'^- +', '- ', ln)
            ln = re.sub(r'^(\d+\.) +', r'\1 ', ln)
        cleaned.append(ln)
    text = '\n'.join(cleaned)
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r'\n- \n', '\n', text)
    return text.strip()


SECTIONS = [
    ('en', 'index', 'Home — __SITE_BASE__/'),
    ('en', 'support', 'Support & MCP Guide — __SITE_BASE__/support.html'),
    ('en', 'privacy', 'Privacy Policy & Terms — __SITE_BASE__/privacy.html'),
    ('en', 'licenses', 'Open Source Licenses — __SITE_BASE__/licenses.html'),
    ('zh', 'index', '首页 — __SITE_BASE__/zh/'),
    ('zh', 'support', '支持与 MCP 指南 — __SITE_BASE__/zh/support.html'),
    ('zh', 'privacy', '隐私政策与使用条款 — __SITE_BASE__/zh/privacy.html'),
    ('zh', 'licenses', '开源许可 — __SITE_BASE__/zh/licenses.html'),
    ('zh-Hant', 'index', '首頁 — __SITE_BASE__/zh-Hant/'),
    ('ja', 'index', 'ホーム — __SITE_BASE__/ja/'),
    ('ko', 'index', '홈 — __SITE_BASE__/ko/'),
]

SECTION_TITLES = {
    'en': '# English',
    'zh': '# 简体中文',
    'zh-Hant': '# 繁體中文',
    'ja': '# 日本語',
    'ko': '# 한국어',
}


def main():
    parts = [
        '# InkGrid (墨格) — Full Site Text for LLMs',
        '',
        '> Plain-text copy of every page on the InkGrid website (English, Simplified Chinese, Traditional Chinese, Japanese and Korean), '
        'for retrieval and citation by AI assistants and search engines. '
        'Site: __SITE_BASE__/ · Contact: keptclip@163.com · Last updated: 2026-12-30',
    ]
    current = None
    for lang, page, title in SECTIONS:
        if lang != current:
            current = lang
            parts.append('\n---\n')
            parts.append(SECTION_TITLES[lang])
        path = os.path.join(ROOT, lang, page + '.html') if lang != 'en' else os.path.join(ROOT, page + '.html')
        parts.append('\n---\n')
        parts.append('## %s\n' % title)
        parts.append(extract(path))
    out = '\n'.join(parts).strip() + '\n'
    target = os.path.join(ROOT, 'llms-full.txt')
    with open(target, 'w', encoding='utf-8') as f:
        f.write(out)
    print('wrote', target, len(out), 'chars')


if __name__ == '__main__':
    main()
