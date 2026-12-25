#!/usr/bin/env python3
"""Replace the __SITE_BASE__ placeholder with the real site base URL.

Usage:
    python3 website/tools/stamp_base_url.py https://user.github.io/InkGrid

The GitHub Actions workflow runs this automatically before publishing, using
the base URL reported by actions/configure-pages, so the committed files can
keep the placeholder and still work under any domain or sub-path.
"""
import os
import sys

TOKEN = '__SITE_BASE__'
EXTS = ('.html', '.xml', '.txt')


def main():
    if len(sys.argv) != 2 or not sys.argv[1].startswith(('http://', 'https://')):
        print('usage: stamp_base_url.py https://your.site[/path]', file=sys.stderr)
        return 2
    base = sys.argv[1].rstrip('/')
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    changed = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if not d.startswith('.') and d != 'tools']
        for name in sorted(filenames):
            if not name.endswith(EXTS):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding='utf-8') as f:
                text = f.read()
            if TOKEN not in text:
                continue
            with open(path, 'w', encoding='utf-8') as f:
                f.write(text.replace(TOKEN, base))
            changed += 1
            print('stamped', os.path.relpath(path, root))
    print('done: %d file(s), base=%s' % (changed, base))
    return 0


if __name__ == '__main__':
    sys.exit(main())
