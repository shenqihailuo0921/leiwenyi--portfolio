#!/usr/bin/env python3
"""Build the static HTML pages for 雷文仪 · my universe.

Usage:  python3 _src/build.py
Output: index.html, works/*.html, about.html, 404.html (paths relative to repo root)
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPARK = 'M0,-13C1.2,-4.5 4.5,-1.2 13,0C4.5,1.2 1.2,4.5 0,13C-1.2,4.5 -4.5,1.2 -13,0C-4.5,-1.2 -1.2,-4.5 0,-13Z'
EMAIL = 'a13717139722@163.com'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def head(b, title, desc, depth_root='.'):
    fonts = ''.join(
        f'<link rel="stylesheet" href="{b}assets/fonts/{f}">'
        for f in ('cormorant.css', 'noto-sans-sc.css'))
    return f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{b}assets/img/palm.webp">
<meta name="theme-color" content="#F7E6D2">
<link rel="icon" href="{b}assets/favicon.svg" type="image/svg+xml">
{fonts}
<link rel="preload" as="font" type="font/woff2" href="{b}assets/fonts/noto-sans-sc-300.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="{b}assets/fonts/cormorant/cormorant-garamond-latin-500-italic.woff2" crossorigin>
<link rel="stylesheet" href="{b}css/style.css">
<script>document.documentElement.classList.add('js');</script>
</head>
'''


def header(b, cur):
    def item(href, key, label):
        on = ' aria-current="page"' if key == cur else ''
        return f'<a href="{href}"{on}>{label}</a>'
    return f'''<a class="skip" href="#main">跳到正文</a>
<header class="site-header">
  <div class="container">
    <a class="wordmark" href="{b}index.html">my universe<small>LEI Wenyi</small></a>
    <nav class="site-nav" aria-label="主导航">
      {item(b + 'index.html', 'home', '首页').replace('<a ', '<a class="nav-home" ')}
      {item(b + 'works/index.html', 'works', '作品')}
      {item(b + 'about.html', 'about', '关于我')}
      {item(b + 'index.html#contact' if cur != 'about' else '#contact', 'contact', '联系')}
    </nav>
  </div>
</header>
'''


def footer(b):
    return f'''<footer class="site-footer">
  <div class="container">
    <span>© <span data-year>2026</span> 雷文仪 LEI Wenyi</span>
    <span>指尖宇宙 · my universe</span>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
</footer>
<script src="{b}js/main.js"></script>
</body>
</html>
'''


def spark(size):
    return f'<svg class="spark" viewBox="-14 -14 28 28" width="{size}" height="{size}" aria-hidden="true"><path d="{SPARK}"/></svg>'


STARS = [
    # id, 纹路半径, 角度, 标签方向, 编号, 标签
    ('about', None, 0, 'top', '', '关于我'),
    ('universe', 462, -90, 'top', '01', '指尖宇宙'),
    ('chengfeng', 324, -150, 'top', '02', '乘风2026'),
    ('honor', 324, -42, 'right', '03', '共创之夜'),
    ('curating', 324, 118, 'left', '04', '策展协助'),
]


def star_data(b):
    return {
        'about': dict(tag='关于我', en='about me', zh='雷文仪', meta='综艺演艺执行 × 活动策划 × 艺术策展',
                      text='岭南大学艺术科技与商业硕士在读，书法学本科。参与综艺节目录制、晚会节目统筹与展览策展协助，习惯把流程和人的体验先想清楚。',
                      img=b + 'assets/img/life-720.webp', alt='雷文仪生活照', href=b + 'about.html', link='认识我 →'),
        'chengfeng': dict(tag='作品 02', en='Ride the Wind 2026', zh='《乘风2026》录制日观众流转', meta='导演组实习生 · 2026.03 – 06',
                          text='参与 15 场直播公演录制执行，负责观众招募、现场入场与流转、艺人统筹与报销统筹，累计服务观众超 1 万人次，各环节零差错。',
                          img=b + 'assets/img/chengfeng-720.webp', alt='《乘风2026》录制现场', href=b + 'works/chengfeng.html', link='查看完整作品 →'),
        'honor': dict(tag='作品 03', en='Co-Creation Night 2026', zh='王者荣耀共创之夜 · 节目统筹', meta='演艺执行 · 2026.08 – 10',
                      text='负责两个舞台节目的演员招募、筛选与现场对接，完成从报名初审、试镜评估到彩排与正式演出的全流程统筹。',
                      img=b + 'assets/img/honor-720.webp', alt='2026 王者荣耀共创之夜现场', href=b + 'works/honor.html', link='查看完整作品 →'),
        'curating': dict(tag='作品 04', en='from concept to opening', zh='从策展概念到开幕', meta='艺术助理 · 深圳两家艺术空间 · 2024.07',
                         text='协助主题展览的策展、布展与灯光调整，协调作品点位，负责开幕与日常活动的摄影记录和藏品编目。',
                         img=b + 'assets/img/art-camera-720.webp', alt='展厅内持相机的雷文仪', href=b + 'works/curating.html', link='查看完整作品 →'),
        'universe': dict(tag='作品 01', en='my universe', zh='指尖宇宙 · 交互式个人星图', meta='交互设计与实现 · 2026.12',
                         text='你正在体验的这件作品：指纹的纹路向外延伸成星轨，每段经历是一颗可以点亮的星。',
                         img=b + 'assets/img/palm.webp', alt='掌心插画与星轨', href=b + 'works/universe.html', link='查看设计过程 →'),
    }


def finger_svg():
    """指腹与指纹星轨：静态 SVG（不依赖 JavaScript）。纹路是同一族椭圆，由密到疏向外延伸。"""
    cx, cy = 470.0, 540.0
    tilt = 14.0
    ax = math.radians(28.0)
    u = (math.cos(ax), math.sin(ax))
    n = (math.sin(ax), -math.cos(ax))

    def pt(du, dn):
        return (cx + u[0] * du + n[0] * dn, cy + u[1] * du + n[1] * dn)

    def f(p):
        return f'{p[0]:.1f} {p[1]:.1f}'

    W, a, k = 150.0, 170.0, 0.5523
    A, B, apex = pt(0, W), pt(0, -W), pt(-a, 0)
    finger = (f'M{f(A)} C{f(pt(-a * k, W))} {f(pt(-a, W * k))} {f(apex)} '
              f'C{f(pt(-a, -W * k))} {f(pt(-a * k, -W))} {f(B)} '
              f'L{f(pt(1500, -W))} L{f(pt(1500, W))} Z')
    creases = ''.join(
        f'<path d="M{f(pt(d, -W + 30))} Q{f(pt(d - 34, 0))} {f(pt(d + 46, W - 30))}"/>'
        for d in (330, 410))
    rot = f'rotate({tilt:.0f} {cx:.0f} {cy:.0f})'
    rx_list = [24 * (i + 1) for i in range(12)] + [324, 364, 410, 462]

    def ellipses():
        out = ''
        for i, rx in enumerate(rx_list):
            ry = rx * (0.82 - 0.32 * i / (len(rx_list) - 1))
            out += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{rx}" ry="{ry:.1f}"/>'
        return out

    return f'''<svg class="stage-art" viewBox="0 0 1000 1100" aria-hidden="true">
<defs>
<radialGradient id="fgGlow"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".92"/><stop offset=".7" stop-color="#FFFFFF" stop-opacity=".55"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient>
<radialGradient id="fgHaze"><stop offset="0" stop-color="#C4D6F1" stop-opacity=".96"/><stop offset=".6" stop-color="#C9D9F2" stop-opacity=".92"/><stop offset=".86" stop-color="#D9E5F6" stop-opacity=".55"/><stop offset="1" stop-color="#E3ECF8" stop-opacity="0"/></radialGradient>
<radialGradient id="fgPad"><stop offset="0" stop-color="#FBE6DA" stop-opacity=".95"/><stop offset="1" stop-color="#FBE6DA" stop-opacity="0"/></radialGradient>
<clipPath id="fgClip"><path d="{finger}"/></clipPath>
</defs>
<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="470" ry="292" transform="{rot}" fill="url(#fgGlow)"/>
<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="505" ry="255" transform="{rot}" fill="url(#fgHaze)"/>
<g fill="none" stroke="#FFFFFF" stroke-opacity=".82" stroke-width="1.2" transform="{rot}">{ellipses()}</g>
<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="462" ry="231" transform="{rot}" fill="none" stroke="#C9A24A" stroke-opacity=".85" stroke-width="1.3"/>
<path d="{finger}" fill="#F2CBB4" stroke="#DBA086" stroke-opacity=".55" stroke-width="1.5"/>
<g clip-path="url(#fgClip)">
<path d="{finger}" fill="none" stroke="#E0A78D" stroke-opacity=".42" stroke-width="16"/>
<ellipse cx="{cx - 10:.0f}" cy="{cy:.0f}" rx="250" ry="160" transform="{rot}" fill="url(#fgPad)"/>
<g fill="none" stroke="#FFF7EC" stroke-opacity=".95" stroke-width="2" transform="{rot}">{ellipses()}</g>
</g>
<g fill="none" stroke="#DDA48A" stroke-opacity=".7" stroke-width="2" stroke-linecap="round">{creases}</g>
<g class="stage-dust"></g>
</svg>'''

def stage(b, compact=False):
    parts = []
    for i, ring, a, side, no, label in STARS:
        pos = '' if ring is None else f' data-ring="{ring}" data-angle="{a}"'
        cls = 'star is-center' if ring is None else 'star'
        size = 34 if ring is None else 26
        parts.append(
            f'<button class="{cls}" type="button" style="--i:{i}" data-id="{i}"{pos} data-side="{side}" '
            f'aria-haspopup="dialog" aria-label="{label}">'
            f'{spark(size)}<span class="star-label"><small>{no}</small>{label}</span></button>')
    stars = '\n      '.join(parts)
    fallback = ''.join(f'<li><a href="{d["href"]}">{d["zh"]}</a></li>' for d in star_data(b).values())
    data = json.dumps(star_data(b), ensure_ascii=False).replace('<', '\\u003c')
    cls = 'stage stage--compact' if compact else 'stage'
    return f'''<div class="stage-wrap">
  <div class="{cls}" data-universe>
    <img class="stage-palm" src="{b}assets/img/palm.webp" width="800" height="1080" alt="手掌插画" decoding="async">
{finger_svg()}
    <div class="star-list">
      {stars}
    </div>
    <ul class="stage-fallback" aria-label="星点对应的内容">
      {fallback}
    </ul>
  </div>
</div>
<dialog class="star-dialog" id="starDialog" aria-labelledby="starTitle">
  <button class="dialog-close" type="button" aria-label="关闭">×</button>
  <div class="star-dialog-inner">
    <span class="tag"></span>
    <h3 id="starTitle"></h3>
    <p class="meta"></p>
    <img alt="" width="720" height="450">
    <p class="text"></p>
    <a class="link-arrow"></a>
  </div>
</dialog>
<script type="application/json" id="starData">{data}</script>
<script src="{b}js/universe.js"></script>
'''

def contact(b):
    return f'''<section class="section" id="contact">
  <div class="container">
    <div class="contact-band reveal">
      <h2><span class="en">let&apos;s make it happen.</span>下一个现场，一起把它做出来。</h2>
      <p>邮件是最快的方式。写明项目类型、时间与你的角色，我会带着具体问题回复。<br>可合作方向：综艺与晚会现场执行 · 活动策划与流程设计 · 展览协助与导览内容</p>
      <div class="cta-row">
        <div class="cta-col">
          <button class="btn btn-primary" type="button" data-copy="{EMAIL}" data-copy-status="copyStatus">复制邮箱地址</button>
          <span class="copy-status" id="copyStatus" role="status" aria-live="polite"></span>
        </div>
        <div class="cta-col">
          <a class="btn btn-outline" href="mailto:{EMAIL}">写邮件</a>
          <span class="copy-status">{EMAIL}</span>
        </div>
      </div>
      <div class="contact-links">
        <span>现居深圳 · 香港岭南大学在读</span>
        <a href="{b}about.html#wechat">微信二维码</a>
        <a href="{b}about.html">关于我</a>
        <a href="{b}works/index.html">全部作品</a>
      </div>
    </div>
  </div>
</section>
'''


def page(b, title, desc, cur, main):
    if cur == 'home':
        fab = f'<a class="fab" href="#main" aria-label="回到顶部">{spark(14)}<span>回到顶部</span></a>'
    else:
        fab = f'<a class="fab" href="{b}index.html" aria-label="回到首页">{spark(14)}<span>回到首页</span></a>'
    return (head(b, title, desc) + '<body>\n' + header(b, cur) + '<main id="main">\n' + main
            + '\n</main>\n' + fab + '\n' + footer(b))


# ---------------------------------------------------------------- index
def index():
    b = ''
    works = [
        ('universe', 'my universe', '指尖宇宙', '交互式个人星图 · 交互设计与实现 · 2026.12', 'palm.webp', True),
        ('chengfeng', 'Ride the Wind 2026', '《乘风2026》录制日观众流转', '流程设计 · 导演组实习生 · 2026.03 – 06', 'chengfeng-720.webp', False),
        ('honor', 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹', '演艺执行 · 两个舞台节目 · 2026.08 – 10', 'honor-720.webp', False),
        ('curating', 'from concept to opening', '从策展概念到开幕', '展览协助 · 深圳两家艺术空间 · 2024.07', 'art-camera-720.webp', False),
    ]
    cards = ''
    for n, (slug, en, zh, meta, img, star) in enumerate(works, 1):
        cover = spark(44) if star else ''
        cards += f'''<a class="work-card reveal" href="works/{slug}.html">
  <figure><img src="assets/img/{img}" alt="{zh}" loading="lazy" width="800" height="1000">{cover}<span class="idx">0{n}</span></figure>
  <h3>{zh}<span class="en">{en}</span></h3>
  <p class="meta">{meta}</p>
</a>
'''
    metrics = ''.join(f'''<div class="metric"><b>{v}</b><span>{t}</span><small>{s}</small></div>''' for v, t, s in [
        ('15<small>场</small>', '直播公演录制执行', '《乘风2026》导演组'),
        ('10,000<small>+</small>', '累计服务观众人次', '全程零差错'),
        ('100<small>万+</small>', '两个舞台内容获赞', '抖音、微博、B站累计'),
        ('180<small>万+</small>', '两个舞台内容转发', '抖音、微博、B站累计'),
    ])
    main = f'''<section class="hero">
  <div class="container">
    <div class="hero-copy">
      <p class="eyebrow">LEI Wenyi · 雷文仪</p>
      <h1><span class="en">my universe</span><span class="zh">指尖宇宙</span></h1>
      <p class="lede">综艺演艺执行 × 活动策划 × 艺术策展。<br>镜头从指尖推近：每一道纹路是一段经历。参与 <b>15 场</b>直播公演录制执行，累计服务观众超 <b>1 万人次</b>；书法学本科，岭南大学艺术科技与商业硕士在读。</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#works">查看精选作品</a>
        <a class="link-arrow" href="#contact">有项目想聊？联系我 →</a>
      </div>
      <p class="hero-hint">{spark(14)} 点亮指纹上的星点，进入我的宇宙</p>
    </div>
    <div class="hero-stage">
      {stage(b)}
    </div>
  </div>
</section>

<section class="section" id="works">
  <div class="container">
    <div class="section-head reveal">
      <h2>精选作品</h2>
      <span class="en">selected works</span>
      <p class="note">每件作品都包含可在线浏览的成品、设计过程与 200 字总结。</p>
    </div>
    <div class="works-grid">
{cards}    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>关键数据</h2>
      <span class="en">by the numbers</span>
      <p class="note">数据口径与个人简历一致。</p>
    </div>
    <div class="metrics reveal">
{metrics}    </div>
  </div>
</section>

<section class="section">
  <div class="container about-teaser">
    <figure class="reveal"><img src="assets/img/life.webp" alt="雷文仪生活照" loading="lazy" width="958" height="1278"></figure>
    <div class="reveal">
      <h2><span class="en">about me</span><br>雷文仪</h2>
      <p class="lede">书法学本科，现在是岭南大学艺术科技与商业专业的硕士生。做过综艺导演组实习生、晚会演艺执行、美术馆艺术助理和中学美术老师。喜欢把现场的事想清楚，再把它们做成别人也能看见的东西。</p>
      <a class="link-arrow" href="about.html">完整的履历 →</a>
    </div>
  </div>
</section>

{contact(b)}'''
    return page(b, '雷文仪 LEI Wenyi · 指尖宇宙 my universe', '雷文仪个人作品集：综艺演艺执行 × 活动策划 × 艺术策展。指尖宇宙是一个交互式个人星图，点亮星点进入作品。', 'home', main)


# ---------------------------------------------------------------- works index
def works_index():
    b = '../'
    items = [
        ('universe', 'my universe', '指尖宇宙', '交互式个人星图', '交互设计与实现 · 2026.12', 'palm.webp', True, '个人作品集的开场交互。手掌插画上叠着六条星轨，四颗星对应四件作品，掌心的星是「关于我」。'),
        ('chengfeng', 'Ride the Wind 2026', '《乘风2026》录制日观众流转', '流程设计', '导演组实习生 · 2026.03 – 06', 'chengfeng-720.webp', False, '把观众入场与流转的工作整理成可以逐步点击的流程说明，参与 15 场直播公演录制执行。'),
        ('honor', 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹', '演艺执行', '两个舞台节目 · 2026.08 – 10', 'honor-720.webp', False, '从演员招募、试镜评估到彩排与正式演出的全流程统筹。'),
        ('curating', 'from concept to opening', '从策展概念到开幕', '展览协助', '深圳两家艺术空间 · 2024.07', 'art-vip-720.webp', False, '策展、布展与灯光调整，作品点位协调，开幕接待与导览，摄影记录与藏品编目。'),
    ]
    rows = ''
    for n, (slug, en, zh, kind, meta, img, star, text) in enumerate(items, 1):
        rows += f'''<li class="work-row reveal">
  <a class="work-card" href="{slug}.html">
    <figure><img src="../assets/img/{img}" alt="{zh}" loading="lazy" width="800" height="1000">{spark(44) if star else ''}<span class="idx">0{n}</span></figure>
    <h3>{zh}<span class="en">{en}</span></h3>
    <p class="meta">{kind} · {meta}</p>
  </a>
  <p class="work-desc">{text}</p>
</li>
'''
    main = f'''<section class="section" style="border-top:0">
  <div class="container">
    <div class="section-head reveal">
      <h2>全部作品</h2>
      <span class="en">selected works</span>
      <p class="note">每件作品按「成品 → 设计过程 → 200 字总结」呈现。</p>
    </div>
    <ol class="works-list">
{rows}    </ol>
  </div>
</section>
'''
    return page(b, '作品 · 雷文仪 my universe', '雷文仪作品集：指尖宇宙、乘风2026观众流转、王者荣耀共创之夜节目统筹、从策展概念到开幕。', 'works', main)


# ---------------------------------------------------------------- work page
def work_page(b, slug, no, en, zh, lede, facts, showcase, steps, summary, prev, next_):
    print(f'summary chars [{slug}]:', sum(len(p) for p in summary))
    facts_html = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    steps_html = ''
    for i, (title, body) in enumerate(steps, 1):
        steps_html += f'<article class="step reveal"><h3>{title}</h3>{body}</article>\n'
    summary_html = ''.join(f'<p>{p}</p>' for p in summary)
    nav = ''
    if prev:
        nav += f'<a class="prev" href="{prev[0]}"><small>← 上一件</small>{prev[1]}</a>'
    if next_:
        nav += f'<a class="next" href="{next_[0]}"><small>下一件 →</small>{next_[1]}</a>'
    main = f'''<article>
<header class="work-hero">
  <div class="container">
    <p class="crumb"><a href="{b}works/index.html">作品</a> / 0{no}</p>
    <h1><span class="en">{en}</span>{zh}</h1>
    <p class="lede">{lede}</p>
    <dl class="work-facts">
{facts_html}    </dl>
  </div>
</header>

<section class="work-section" id="piece">
  <div class="container">
    <h2><span class="no">01</span><span class="en">the piece</span>作品成品</h2>
    <p class="sec-note">作品须在线可浏览或播放。</p>
    <div class="showcase reveal">
{showcase}    </div>
  </div>
</section>

<section class="work-section" id="process">
  <div class="container">
    <h2><span class="no">02</span><span class="en">process</span>设计过程</h2>
    <p class="sec-note">用户洞察 → 草图 → 交互逻辑 / 执行流程 → 关键参数或调试记录。</p>
    <div class="process">
{steps_html}    </div>
  </div>
</section>

<section class="work-section" id="summary">
  <div class="container">
    <h2><span class="no">03</span><span class="en">summary</span>200 字总结</h2>
    <div class="summary reveal">
{summary_html}    </div>
  </div>
</section>

<nav class="work-nav container" aria-label="作品导航">
{nav}</nav>
</article>'''
    return page(b, f'{zh} · 雷文仪 my universe', lede, 'works', main)


def todo(text):
    return f'<div class="todo"><b>待补充</b><span>{text}</span></div>'


def steps(list_items):
    return '<ul>' + ''.join(f'<li>{x}</li>' for x in list_items) + '</ul>'


def paras(*ps):
    return ''.join(f'<p>{p}</p>' for p in ps)


SKETCH = '''<svg class="sketch" viewBox="0 0 800 420" role="img" aria-labelledby="skT skD">
<title id="skT">指尖宇宙草图</title><desc id="skD">画布右侧是从右下伸向中心的指腹与同心椭圆纹路，左侧是标题与卡片区域</desc>
<g fill="none" stroke="#7C5A18" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4">
<rect x="300" y="20" width="470" height="380" rx="8"/>
<path d="M560 210c-30-40-10-110 50-120s120 30 110 90l180 220"/>
<ellipse cx="615" cy="190" rx="30" ry="22" transform="rotate(14 615 190)"/>
<ellipse cx="615" cy="190" rx="75" ry="48" transform="rotate(14 615 190)"/>
<ellipse cx="615" cy="190" rx="125" ry="70" transform="rotate(14 615 190)"/>
<ellipse cx="615" cy="190" rx="180" ry="92" transform="rotate(14 615 190)"/>
<rect x="40" y="60" width="220" height="190" rx="8"/>
<line x1="260" y1="150" x2="560" y2="200"/>
</g>
<g fill="#A9822F">
<circle cx="615" cy="190" r="6"/><circle cx="615" cy="98" r="6"/><circle cx="480" cy="140" r="6"/><circle cx="760" cy="160" r="6"/><circle cx="492" cy="290" r="6"/>
</g>
<g font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="20" fill="#7C5A18">
<text x="60" y="100">my universe</text><text x="560" y="60">stars on ridges</text><text x="330" y="370">fingerprint = orbits</text>
</g>
</svg>'''



def w_universe():
    b = '../'
    showcase = f'''      <p class="sec-note" style="margin:0 0 var(--s-4)">可交互成品：开场从整只手推近到指腹，指纹的纹路延伸成星轨。点击或用键盘选中星点，卡片会展开。</p>
      {stage(b, compact=True)}
      <figcaption style="margin-top:var(--s-4)">指尖宇宙 · 2026 · 网页交互</figcaption>
'''
    s = [
        ('用户洞察', paras(
            '作品集首页的访客通常在十秒内决定是否继续往下看。课程评审需要快速找到作品，潜在合作方想先知道「你是谁、做过什么」。传统导航把这两件事分开：先读简介，再进作品列表。',
            '我希望入口本身就是一件作品：访客的第一次点击已经是在看内容，而不是在找菜单。')),
        ('草图', f'<p>草图确定了三件事：从整只手推近到一个指腹，指纹的纹路向外延伸成星轨，卡片固定在左上方展开、不遮挡指腹。</p><figure class="figure">{SKETCH}</figure>'),
        ('交互逻辑', steps([
            '开场：整只手用 1.5 秒推近到指腹，指纹从 0.3 倍放大到 1，星点随后依次出现。',
            '默认：星点缓慢闪烁，标签常驻，不用悬停也能知道每颗星是什么。',
            '悬停或键盘聚焦：星点放大到 1.3 倍并旋转 20°。',
            '点击或回车：打开卡片，焦点移入卡片；链接指向完整的作品页。',
            '关闭：右上角 ×、Esc 键或点击卡片外的遮罩，焦点回到刚才的星点。',
            '没有 JavaScript 或系统开启「减少动效」：跳过开场，直接呈现指腹与星点，并保留一组文字链接。'])),
        ('关键参数', steps([
            '画布 1000 × 1100，纹路中心 (470, 540)，倾角 14°。',
            '16 条纹路，横轴半径 24 – 462，纵轴比例从 0.82 收到 0.50。',
            '星点位置由「半径 + 角度」计算，新增经历只需加一组参数。',
            '开场 1500ms，星点在 1200ms 后每 110ms 出现一颗。',
            '卡片宽 420px；桌面固定在左侧，移动端居中弹出。'])),
    ]
    summary = ['《指尖宇宙》是我为个人作品集设计的交互式开场。镜头从整只手推近到指腹，指纹的纹路向外延伸成星轨，四颗星落在轨道上对应四件作品，指腹中心的星是「关于我」。访客点击星点时，卡片在旁边展开，先给语境，再引导进入完整作品。',
               '技术上只用 SVG、CSS 与少量原生 JavaScript，纹路与星点位置由中心点、倾角和半径三个参数计算，之后增删经历不用重新排版。整站按移动优先布局，手机和桌面共用一套结构。']
    return work_page(b, 'universe', 1, 'my universe', '指尖宇宙 · 交互式个人星图',
                     '个人作品集的开场交互。镜头从整只手推近到指腹，指纹的纹路延伸成星轨，四颗星对应四件作品，指腹中心的星是「关于我」。',
                     [('我的角色', '交互设计、前端实现'), ('时间', '2026.12'), ('类型', '网页交互（SVG + CSS + 原生 JavaScript）'), ('状态', '已上线，即本站首页')],
                     showcase, s, summary, ('curating.html', '从策展概念到开幕'), ('chengfeng.html', '《乘风2026》录制日观众流转'))

FLOW = [
    ('票据更换', '观众凭报名信息到指定窗口换取录制票，核对姓名与场次。', '核对报名信息与到场名单，确保各场次到场观众符合录制要求。', '报名与核验累计覆盖超 1 万人次'),
    ('物品寄存', '随身物品按区域编号寄存，凭号牌取回。', '安排寄存与取回顺序，避免散场时在出口堆积。', '按区域编号，凭号牌取回'),
    ('分批候场', '按观众区域分批进入候场区，听取录制规范、投票方式与互动要点的说明。', '维持候场区秩序，向观众说明录制规范、投票方式与互动要点。', '按区域分批候场'),
    ('入场', '按区域入场就座，配合广告植入环节的拍摄需求。', '引导观众配合拍摄需求，控制入场节奏。', '15 场直播公演录制执行'),
    ('物料核对', '入场前核对应援物料，录制结束后按批次离场。', '核对应援物料，处理因档期调整产生的费用与答疑。', '各环节零差错'),
]


def w_chengfeng():
    b = '../'
    tabs = ''.join(f'<button type="button" role="tab" id="ft-{i}" aria-controls="fp-{i}" aria-selected="{"true" if i == 0 else "false"}">{i + 1} {t}</button>'
                   for i, (t, _, _, _) in enumerate(FLOW))
    panels = ''.join(f'''<div class="flow-panel" role="tabpanel" id="fp-{i}" aria-labelledby="ft-{i}" tabindex="0">
  <h4>{t}</h4>
  <p><b>观众做什么：</b>{a}</p>
  <p><b>我负责什么：</b>{c}</p>
  <p><b>关键记录：</b>{d}</p>
</div>''' for i, (t, a, c, d) in enumerate(FLOW))
    trace = [
        ('cf-credits-720.webp', 1706, 1279, 'wide', '片尾字幕：「导演组实习生 雷文仪」。'),
        ('cf-script-720.webp', 1280, 1707, '', '《乘风 2026》一公上半场 · 直播台本（2026.04.10 最终直播版本，观众组用）。'),
        ('cf-voting-720.webp', 1280, 1707, '', '公演前测试投票器。'),
        ('cf-devices-720.webp', 1279, 1706, '', '投票器按编号分捆摆放，配合分区签到表使用。'),
        ('cf-stage-720.webp', 1706, 1279, 'wide', '公演彩排时，工作人员为艺人代位。'),
    ]
    photos = ''.join(f'''<figure class="{cls}"><img src="../assets/img/{img}" alt="{cap}" loading="lazy" width="{w}" height="{h}"><figcaption>{cap}</figcaption></figure>'''
                     for img, w, h, cls, cap in trace)
    showcase = f'''      <div class="showcase-split">
        <figure class="lead">
          <img src="../assets/img/chengfeng-720.webp" alt="《乘风2026》录制现场" width="1284" height="1924">
          <figcaption>《乘风2026》录制现场，2026。</figcaption>
        </figure>
        <div class="showcase-flow">
          <p class="sec-note" style="margin:0 0 var(--s-4)">可交互成品：录制日的观众流转，共五步，可用左右方向键切换。</p>
          <div class="flow" data-flow>
            <div class="flow-tabs" role="tablist" aria-label="观众流转步骤">
{tabs}            </div>
{panels}            <p class="flow-status" aria-live="polite"></p>
          </div>
        </div>
      </div>
      <h3 class="sub">工作留痕</h3>
      <div class="photo-grid">
{photos}      </div>
'''
    s = [
        ('用户洞察', paras('观众从各地赶来，多数是第一次进录制现场。报名阶段累计覆盖超 1 万人次，到场观众对票据、寄存、候场和投票规则都不熟悉，任何一步不清楚，都会在候场区形成拥堵。',
                           '以 4 月 10 日一公上半场为例：直播时长 150–180 分钟，观众要在开录前完成入场，并在录制中用投票器参与投票。所以流程的目标不是「快」，而是让观众在任何位置都知道下一步去哪里。')),
        ('草图', paras('流程按「换票 → 寄存 → 候场 → 入场」单向推进，观众不走回头路。投票器按区域编号分捆，与分区签到表一一对应，入场时按区域分批发放。') + '<figure class="figure"><img src="../assets/img/cf-devices-720.webp" alt="投票器与分区签到表" loading="lazy" width="1279" height="1706"></figure>'),
        ('执行流程', steps([f'{t}：{a}' for t, a, _, _ in FLOW])),
        ('关键参数与记录', steps(['15 场直播公演录制', '累计服务观众超 1 万人次', '各环节零差错完成', '一公上半场直播台本：2026.04.10，直播时长 150–180 分钟', '片尾字幕署名：导演组实习生'])),
    ]
    summary = ['《乘风2026》录制日观众流转是一件流程设计作品，素材来自我在导演组的实习。节目报名累计覆盖超 1 万人次，录制日观众需要在短时间内完成票据更换、随身物品寄存、分批候场和入场。',
               '我把这段经历整理为五个可以点击的步骤，每一步说明观众做什么、我负责什么，并标注关键记录。整个过程参与了 15 场直播公演的录制，各环节零差错。它把只能在场内看到的现场协调，转成了评审和同行可以在线复看、复用的流程说明。']
    return work_page(b, 'chengfeng', 2, 'Ride the Wind 2026', '《乘风2026》录制日观众流转',
                     '把导演组实习中的观众入场与流转工作，整理成可以逐步点击的流程说明。',
                     [('我的角色', '导演组实习生'), ('时间', '2026.03 – 06'), ('地点', '芒果 TV 节目组'), ('规模', '15 场直播公演，服务观众超 1 万人次')],
                     showcase, s, summary, ('universe.html', '指尖宇宙'), ('honor.html', '王者荣耀共创之夜 · 节目统筹'))

VIDEOS = [
    ('BV1cxnS6wEk3', '姚晓棠张弛现场干农活，《菜可以拿走 把祝福留下》'),
    ('BV1qhnS6oEDC', '黄子弘凡携手长生花海，上演《王者100周年超前点播》'),
]


def video_grid():
    return ''.join(
        f'''<figure>
  <iframe src="https://player.bilibili.com/player.html?bvid={bv}&page=1&autoplay=0&danmaku=0&high_quality=1" scrolling="no" allowfullscreen loading="lazy" title="{title}（B站）"></iframe>
  <figcaption>{title} · B站「王者荣耀」官方账号</figcaption>
</figure>'''
        for bv, title in VIDEOS)


def w_honor():
    b = '../'
    stage_flow = [
        ('报名初审', '整理报名信息，按节目需求完成第一轮筛选。'),
        ('试镜评估', '组织试镜，记录评估结果，确定演员名单。'),
        ('彩排', '对接演员时间，推进彩排全流程，向舞台调度反馈进度。'),
        ('正式演出', '现场对接演员，保障两个舞台节目按流程呈现。'),
    ]
    showcase = f'''      <div class="showcase-split">
        <figure class="lead">
          <img src="../assets/img/honor-720.webp" alt="2026 王者荣耀共创之夜现场，手持演职证" width="958" height="1278">
          <figcaption>2026 王者荣耀共创之夜现场（十一周年庆典）。</figcaption>
        </figure>
        <div class="showcase-flow">
          <p class="sec-note" style="margin:0 0 var(--s-4)">统筹流程：从报名初审到正式演出。</p>
          <ol class="flow-list">
{"".join(f"<li><b>{t}</b>{d}</li>" for t, d in stage_flow)}          </ol>
        </div>
      </div>
      <h3 class="sub">舞台节目视频</h3>
      <div class="video-grid">
{video_grid()}      </div>
      <h3 class="sub">工作留痕</h3>
      <div class="photo-grid">
        <figure><img src="../assets/img/hn-badges-720.webp" alt="演职员证与彩排证" loading="lazy" width="1280" height="1707"><figcaption>演职员证与彩排证（内场 B 区，有效期 2026.10.23 – 24）。</figcaption></figure>
        <figure class="wide"><img src="../assets/img/hn-team-720.webp" alt="工作人员合影" loading="lazy" width="1706" height="1279"><figcaption>2026.10.25，深圳体育馆，工作人员合影。</figcaption></figure>
      </div>
'''
    s = [
        ('用户洞察', paras('两个舞台节目的演员都来自公开招募，需要经过报名初审与试镜评估两轮筛选。进入彩排后，演员的时间、舞台的调度和正式演出的节点要同时对接，任何一环脱节都会影响节目呈现。')),
        ('草图', paras('流程分四段，每段有明确的产出物：名单、试镜记录、彩排表、演出流程单。彩排与正式演出分两天进行，演职人员按内场区域分区通行。') + '<figure class="figure"><img src="../assets/img/hn-badges-720.webp" alt="演职员证与彩排证" loading="lazy" width="1280" height="1707"></figure>'),
        ('执行流程', steps([f'{t}：{d}' for t, d in stage_flow])),
        ('关键参数与记录', steps(['两个舞台节目：《这是我爱的王者荣耀》《菜可以拿走，把祝福留下》', '两个舞台相关内容在抖音、微博、B站累计获点赞超 100 万次、转发超 180 万次'])),
    ]
    summary = ['《王者荣耀共创之夜》节目统筹记录了我作为演艺执行负责的两个舞台节目。工作从演员招募开始，经过报名初审、试镜评估、彩排，到正式演出结束。网页按这四个阶段展开，每个阶段写明我负责什么、产出什么。',
               '两个舞台的相关内容在抖音、微博、B站累计获点赞超 100 万次、转发超 180 万次。比起传播数据，我更想呈现一台晚会背后招募与彩排的组织过程：谁在什么时候做什么，问题出现在哪一步，又是怎么被解决的。']
    return work_page(b, 'honor', 3, 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹',
                     '作为演艺执行，负责两个舞台节目从演员招募、试镜评估到彩排与正式演出的全流程统筹。',
                     [('我的角色', '演艺执行'), ('时间', '2026.08 – 10'), ('节目', '《这是我爱的王者荣耀》《菜可以拿走，把祝福留下》'), ('传播', '累计点赞超 100 万次、转发超 180 万次')],
                     showcase, s, summary, ('chengfeng.html', '《乘风2026》录制日观众流转'), ('curating.html', '从策展概念到开幕'))

ARTICLES = [
    ('新展预告丨身体图式 Body Schema', '宏藝空間 · 2024.08.13', 'https://mp.weixin.qq.com/s/AJ_RD30AwBcbGrR8bys9Zg'),
    ('宏藝美育丨巴洛克风格（GAS 小课堂）', '宏藝空間 · 2024.08.28', 'https://mp.weixin.qq.com/s/Me-0xazw0w4JQ0XpHtbnJg'),
    ('「展览」“情感的诗篇：人体的自我映照” 正在展出', 'STEVE O ArtCenter · 2024.08.08', 'https://mp.weixin.qq.com/s/mjuDTutb0rsnNk_V9uiVcg'),
]


def w_curating():
    b = '../'
    flow = [
        ('策展概念', '跟随策展人梳理展览思路与宣传方向，撰写展览推文。'),
        ('作品点位与灯光', '协调作品在空间中的位置与灯光布置，配合布展调整灯光。'),
        ('布展与安全搬运', '协助布展，监督作品安全搬运，确保藏品处于适宜的温湿度与安防条件。'),
        ('开幕与导览', '开幕当天接待来宾、导览讲解，现场摄影并在修图后发布到社交媒体。'),
        ('日常维护', '艺术品日常维护与编目，接待展厅访客。'),
    ]
    articles = ''.join(
        f'<li><a href="{url}" target="_blank" rel="noopener noreferrer"><b>{title}</b><span>{meta} · 微信公众号 ↗</span></a></li>'
        for title, meta, url in ARTICLES)
    showcase = f'''      <div class="photo-grid">
        <figure class="wide"><img src="../assets/img/art-vip-720.webp" alt="2024 年 7 月，深圳宏艺空间展览现场" width="1707" height="1280"><figcaption>2024 年 7 月，深圳 · 宏艺空间。</figcaption></figure>
        <figure class="wide"><img src="../assets/img/art-camera-720.webp" alt="展厅内手持相机的雷文仪" width="1440" height="960"><figcaption>展厅内的摄影记录。</figcaption></figure>
      </div>
      <h3 class="sub">展览推文</h3>
      <ul class="link-list">
{articles}      </ul>
      <p class="sec-note" style="margin:var(--s-4) 0 0">协助流程：从策展概念到开幕。</p>
      <ol class="flow-list">
{"".join(f"<li><b>{t}</b>{d}</li>" for t, d in flow)}      </ol>
'''
    s = [
        ('用户洞察', paras('展览协助的工作分两个层面：面向作品的是点位、灯光、搬运和藏品环境；面向人的是来宾接待、导览和社交媒体宣传。两层都依赖同一个东西，观众在空间里怎么走、先看到什么。')),
        ('草图', paras('作品点位与灯光一起确定：先定动线，再定每件作品的位置，最后调整灯光突出作品。')),
        ('协助流程', steps([f'{t}：{d}' for t, d in flow])),
        ('关键记录', steps(['深圳 Great Art Space：「龙」「身体图式」主题展览，2024.07 – 08', '深圳 Steve O 艺术中心：《情感诗学：身体的自我映照》，2024.07', '展览推文三篇，链接见上方成品区。'])),
    ]
    summary = ['「从策展概念到开幕」整理了我在深圳两家艺术空间担任艺术助理的经历。在 Great Art Space，我协助「龙」「身体图式」主题展览的策展、布展与灯光调整，负责开幕与日常活动的摄影记录和藏品编目；在 Steve O 艺术中心，我跟随策展人从策展概念到开幕，协调作品点位与灯光布置，监督作品安全搬运，并负责来宾接待与导览。',
               '这段经历让我理解一场展览是被人一步步安排出来的：先定动线，再定点位，最后用灯光把作品交给你看。']
    return work_page(b, 'curating', 4, 'from concept to opening', '从策展概念到开幕 · 展览协助',
                     '在深圳两家艺术空间担任艺术助理，从策展概念到开幕，协助展览落地。',
                     [('我的角色', '艺术助理'), ('时间', '2024.07 – 08'), ('地点', '深圳 Great Art Space · Steve O 艺术中心'), ('展览', '「龙」「身体图式」「情感诗学」等')],
                     showcase, s, summary, ('honor.html', '王者荣耀共创之夜 · 节目统筹'), ('universe.html', '指尖宇宙'))

# ---------------------------------------------------------------- about
def about():
    b = ''
    timeline = [
        ('2026.09 – 至今', '岭南大学', '艺术科技与商业 · 理学硕士在读', []),
        ('2026.08 – 10', '2026 王者荣耀共创之夜（十一周年庆典）', '演艺执行', ['负责两个舞台节目的演员招募、筛选与现场对接，完成从报名初审、试镜评估到彩排与正式演出的全流程统筹。']),
        ('2026.03 – 06', '芒果 TV《乘风2026》节目组', '导演组实习生', ['观众招募：累计覆盖观众超 1 万人次。', '现场管理：参与 15 场直播公演录制执行，累计服务观众上万人次，各环节零差错。', '艺人统筹与报销统筹。']),
        ('2025.10', '简牍艺术田野考察', '个人实践', ['研习晋、秦、汉时期简牍的形制、书体与历史；走访长沙、荆州、云梦等地博物馆并参加研讨会。']),
        ('2025.03 – 06', '肇庆市端州中学', '美术教师兼副班主任', ['讲授 24 节美术课，管理 52 人班级；作为实习组组长编写每周实习简报。']),
        ('2024.07 – 08', '深圳 Great Art Space', '艺术助理', ['协助「龙」「身体图式」主题展览，负责摄影记录、藏品维护与编目。']),
        ('2024.07', '深圳 Steve O 艺术中心', '艺术助理', ['从策展概念到开幕全程协助策展人，协调作品点位与灯光布置，负责来宾接待与导览。']),
        ('2022.09 – 2026.06', '肇庆学院', '书法学 · 艺术学士', ['GPA 81.01 / 100。2023 学年「优秀学生干部」，肇庆学院第十次学生代表大会学生代表。', '美术学院、设计学院学生会策划部部长：带领 5 人团队，学期内落地 4 场院系活动，服务 300+ 人次。', '班级宣传委员兼文娱委员；宣传部干事；舞蹈协会外联部部长。']),
    ]
    tl = ''
    for time, title, sub, items in timeline:
        lis = '<ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>' if items else ''
        tl += f'<li class="reveal"><time>{time}</time><h3>{title}<small>{sub}</small></h3>{lis}</li>\n'
    main = f'''<section class="container about-top">
  <figure class="reveal"><img src="assets/img/life.webp" alt="雷文仪生活照" width="958" height="1278"></figure>
  <div class="reveal">
    <p class="eyebrow">LEI Wenyi</p>
    <h1><span class="en">about me</span>雷文仪</h1>
    <div class="prose">
      <p class="lede" style="font-size:var(--fs-lead);color:var(--text-2)">书法学本科，岭南大学艺术科技与商业硕士在读。做过综艺导演组实习生、晚会演艺执行、艺术空间助理和中学美术老师。</p>
      <p>我的经历横跨舞台和展厅：在录制现场负责过超 1 万人次观众的入场与流转，也在画廊里调过灯光、编过藏品目录。本科的书法训练让我对纸、线条和展厅里的光比较敏感；现在读艺术科技与商业，想弄清楚技术能把现场的体验延伸到哪里。<a href="works/universe.html">指尖宇宙</a>是第一次尝试。</p>
    </div>
    <div class="tags">
      <span class="tag">综艺演艺执行</span><span class="tag">活动策划</span><span class="tag">展览协助</span><span class="tag">书法与篆刻</span><span class="tag">摄影</span><span class="tag">交互设计</span>
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>履历</h2>
      <span class="en">timeline</span>
    </div>
    <ol class="timeline">
{tl}    </ol>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head reveal">
      <h2>能力</h2>
      <span class="en">skills</span>
    </div>
    <div class="two-col">
      <dl class="fact-list">
        <div><dt>工具</dt><dd>Microsoft Office、WPS Office、剪映</dd></div>
        <div><dt>语言</dt><dd>普通话（母语）、英语（熟练）、粤语（基础）</dd></div>
        <div><dt>现场执行</dt><dd>观众招募与入场流转、艺人统筹、节目彩排对接、费用报销闭环</dd></div>
        <div><dt>展览</dt><dd>策展协助、作品点位与灯光、藏品编目、导览接待</dd></div>
      </dl>
      <div class="prose">
        <p>兴趣：播音主持、拉丁舞（已获教师资格证书）、跆拳道（黑带）、篆刻、书法、国画、摄影。</p>
      </div>
    </div>
    <figure class="qr-card reveal" id="wechat">
      <img src="assets/img/wechat-qr.webp" alt="雷文仪的微信二维码" width="560" height="560" loading="lazy">
      <figcaption>扫码加微信</figcaption>
    </figure>
  </div>
</section>

{contact(b)}'''
    return page(b, '关于我 · 雷文仪 LEI Wenyi', '雷文仪：岭南大学艺术科技与商业硕士在读，书法学本科。综艺演艺执行、活动策划与展览协助的完整履历。', 'about', main)


def notfound():
    b = ''
    main = f'''<section class="container nf">
  <span class="en">lost in space</span>
  <h1>这颗星还没点亮</h1>
  <p>你访问的页面不存在，或者已经移动到别的轨道上。</p>
  <div><a class="btn btn-primary" href="index.html">回到首页</a> <a class="btn btn-outline" href="works/index.html">看作品</a></div>
</section>
'''
    return page(b, '页面不存在 · 雷文仪 my universe', '页面不存在。', '', main)


if __name__ == '__main__':
    pages = {
        'index.html': index(),
        'works/index.html': works_index(),
        'works/universe.html': w_universe(),
        'works/chengfeng.html': w_chengfeng(),
        'works/honor.html': w_honor(),
        'works/curating.html': w_curating(),
        'about.html': about(),
        '404.html': notfound(),
    }
    for path, html in pages.items():
        full = os.path.join(ROOT, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', path, len(html))
    print('ok')
