#!/usr/bin/env python3
"""把 Noto Sans SC 裁剪成「只含站内用到的字」，每个字重一个 woff2。

为什么：Fontsource 默认把中文字体切成上百个子集，一个页面要发 30 多个请求，
在 GitHub Pages 上要十几秒才全部到位，文字会先显示系统字体再跳变。

用法：  python3 _src/subset_fonts.py [Fontsource 的 files 目录]
依赖：  pip install fonttools brotli
改过文案后（先运行 _src/build.py）再运行一次本脚本。
"""
import glob
import os
import sys

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC_DEFAULT = os.path.expanduser(
    '~/.workbuddy/binaries/node/workspace/node_modules/@fontsource/noto-sans-sc/files')
WEIGHTS = ('300', '400', '500')


def collect_text():
    chars = set(chr(c) for c in range(0x20, 0x7F))
    files = glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'works', '*.html')) \
        + glob.glob(os.path.join(ROOT, 'js', '*.js'))
    for path in files:
        with open(path, encoding='utf-8') as f:
            chars.update(f.read())
    chars.update('0123456789年月日已复制到剪贴板请手动第步共上一张下关闭放大查看')
    return ''.join(sorted(c for c in chars if c.isprintable() or c in '\t\n'))


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else SRC_DEFAULT
    text_file = os.path.join(ROOT, '_src', '.subset-chars.txt')
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write(collect_text())
    out_dir = os.path.join(ROOT, 'assets', 'fonts')
    css = ['/* Noto Sans SC（SIL OFL）按站内用字裁剪，由 _src/subset_fonts.py 生成 */']
    for w in WEIGHTS:
        src_file = os.path.join(src, f'noto-sans-sc-chinese-simplified-{w}-normal.woff2')
        if not os.path.exists(src_file):
            sys.exit(f'找不到源字体：{src_file}\n请先 npm i @fontsource/noto-sans-sc，并把 files 目录作为参数传入。')
        out_file = os.path.join(out_dir, f'noto-sans-sc-{w}.woff2')
        options = subset.Options()
        options.flavor = 'woff2'
        options.layout_features = ['*']
        options.name_IDs = ['*']
        options.notdef_outline = True
        font = subset.load_font(src_file, options)
        subsetter = subset.Subsetter(options)
        with open(text_file, encoding='utf-8') as tf:
            subsetter.populate(text=tf.read())
        subsetter.subset(font)
        subset.save_font(font, out_file, options)
        check = TTFont(out_file)
        cmap = check.getBestCmap()
        missing = sorted(c for c in open(text_file, encoding='utf-8').read() if c not in '\n\t' and ord(c) not in cmap)
        size = os.path.getsize(out_file) // 1024
        print(f'weight {w}: {size} KB, glyphs {len(cmap)}, missing {len(missing)}: {"".join(missing[:40])}')
        css.append(
            f"@font-face{{font-family:'Noto Sans SC';font-style:normal;font-weight:{w};font-display:swap;"
            f"src:url(./noto-sans-sc-{w}.woff2) format('woff2');}}")
    with open(os.path.join(out_dir, 'noto-sans-sc.css'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(css) + '\n')
    print('wrote assets/fonts/noto-sans-sc.css')


if __name__ == '__main__':
    main()
