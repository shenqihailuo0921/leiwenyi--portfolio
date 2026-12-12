#!/usr/bin/env python3
"""Build the static HTML pages for 雷文仪 · my universe.

Usage:  python3 _src/build.py
Output: index.html, works/*.html, about.html, 404.html (paths relative to repo root)
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SPARK = 'M0,-13C1.2,-4.5 4.5,-1.2 13,0C4.5,1.2 1.2,4.5 0,13C-1.2,4.5 -4.5,1.2 -13,0C-4.5,-1.2 -1.2,-4.5 0,-13Z'
EMAIL = 'a13717139722@163.com'


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def head(b, title, desc, depth_root='.'):
    fonts = ''.join(
        f'<link rel="stylesheet" href="{b}assets/fonts/{f}">'
        for f in ('cormorant.css', 'noto-sans-sc-300.css', 'noto-sans-sc-400.css', 'noto-sans-sc-500.css'))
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
    # id, ring, angle, side, number, label
    ('about', None, 0, 'top', '', '关于我'),
    ('chengfeng', 390, -120, 'left', '02', '乘风2026'),
    ('honor', 320, -62, 'top', '03', '共创之夜'),
    ('curating', 390, 38, 'left', '04', '策展协助'),
    ('universe', 320, 150, 'left', '01', '指尖宇宙'),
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
                         text='你正在体验的这件作品：掌纹被看作星轨，每段经历是一颗可以点亮的星。',
                         img=b + 'assets/img/palm.webp', alt='掌心插画与星轨', href=b + 'works/universe.html', link='查看设计过程 →'),
    }


def stage(b, compact=False):
    parts = []
    for i, ring, a, side, no, label in STARS:
        pos = '' if ring is None else f' data-ring="{ring}" data-angle="{a}"'
        cls = 'star is-center' if ring is None else 'star'
        size = 34 if ring is None else 26
        parts.append(
            f'<button class="{cls}" type="button" data-id="{i}"{pos} data-side="{side}" '
            f'aria-haspopup="dialog" aria-label="{label}">'
            f'{spark(size)}<span class="star-label"><small>{no}</small>{label}</span></button>')
    stars = '\n      '.join(parts)
    fallback = ''.join(f'<li><a href="{d["href"]}">{d["zh"]}</a></li>' for d in star_data(b).values())
    data = json.dumps(star_data(b), ensure_ascii=False).replace('<', '\\u003c')
    cls = 'stage stage--compact' if compact else 'stage'
    return f'''<div class="stage-wrap">
  <div class="{cls}" data-universe>
    <img class="stage-palm" src="{b}assets/img/palm.webp" width="800" height="1080" alt="手掌插画，掌心叠着星轨" decoding="async">
    <svg class="stage-orbits" viewBox="0 0 1000 1100" aria-hidden="true"></svg>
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
      <p>邮件是最快的方式。写明项目类型、时间与你的角色，我会带着具体问题回复。<br>可合作方向：综艺与晚会现场执行 · 活动策划与流程设计 · 展览协助 · 书法与简牍相关工作坊</p>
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
        <a href="{b}about.html">关于我</a>
        <a href="{b}works/index.html">全部作品</a>
      </div>
    </div>
  </div>
</section>
'''


def page(b, title, desc, cur, main):
    return head(b, title, desc) + '<body>\n' + header(b, cur) + '<main id="main">\n' + main + '\n</main>\n' + footer(b)


# ---------------------------------------------------------------- index
def index():
    b = ''
    works = [
        ('universe', 'my universe', '指尖宇宙', '交互式个人星图 · 交互设计与实现 · 2026.12', 'palm.webp', True),
        ('chengfeng', 'Ride the Wind 2026', '《乘风2026》录制日观众流转', '流程设计 · 导演组实习生 · 2026.03 – 06', 'chengfeng.webp', False),
        ('honor', 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹', '演艺执行 · 两个舞台节目 · 2026.08 – 10', 'honor.webp', False),
        ('curating', 'from concept to opening', '从策展概念到开幕', '展览协助 · 深圳两家艺术空间 · 2024.07', 'art-camera.webp', False),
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
      <p class="lede">综艺演艺执行 × 活动策划 × 艺术策展。<br>参与 <b>15 场</b>直播公演录制执行，累计服务观众超 <b>1 万人次</b>；书法学本科，岭南大学艺术科技与商业硕士在读。</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#works">查看精选作品</a>
        <a class="link-arrow" href="#contact">有项目想聊？联系我 →</a>
      </div>
      <p class="hero-hint">{spark(14)} 点亮掌心的星点，进入我的宇宙</p>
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
        ('chengfeng', 'Ride the Wind 2026', '《乘风2026》录制日观众流转', '流程设计', '导演组实习生 · 2026.03 – 06', 'chengfeng.webp', False, '把观众入场与流转的工作整理成可以逐步点击的流程说明，参与 15 场直播公演录制执行。'),
        ('honor', 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹', '演艺执行', '两个舞台节目 · 2026.08 – 10', 'honor.webp', False, '从演员招募、试镜评估到彩排与正式演出的全流程统筹。'),
        ('curating', 'from concept to opening', '从策展概念到开幕', '展览协助', '深圳两家艺术空间 · 2024.07', 'art-vip.webp', False, '策展、布展与灯光调整，作品点位协调，开幕接待与导览，摄影记录与藏品编目。'),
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
<title id="skT">指尖宇宙草图</title><desc id="skD">画布中偏右是手掌轮廓与同心椭圆，左侧是标题与卡片区域</desc>
<g fill="none" stroke="#7C5A18" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4">
<rect x="300" y="20" width="470" height="380" rx="8"/>
<path d="M430 300c-10-40 5-90 10-120 3-16 12-20 15-3l6 50 8-120c2-20 14-22 16-3l6 116 14-136c3-20 15-19 16 0l2 138 16-110c3-18 14-17 15 2l4 118c1 30-8 70-22 96"/>
<ellipse cx="520" cy="235" rx="60" ry="30" transform="rotate(-24 520 235)"/>
<ellipse cx="520" cy="235" rx="120" ry="60" transform="rotate(-24 520 235)"/>
<ellipse cx="520" cy="235" rx="185" ry="92" transform="rotate(-24 520 235)"/>
<rect x="40" y="60" width="220" height="190" rx="8"/>
<line x1="260" y1="150" x2="470" y2="220"/>
</g>
<g fill="#A9822F">
<circle cx="520" cy="235" r="6"/><circle cx="404" cy="318" r="6"/><circle cx="620" cy="196" r="6"/><circle cx="392" cy="212" r="6"/><circle cx="690" cy="300" r="6"/>
</g>
<g font-family="Cormorant Garamond, Georgia, serif" font-style="italic" font-size="20" fill="#7C5A18">
<text x="60" y="100">my universe</text><text x="560" y="150">stars</text><text x="330" y="370">orbit −24°</text>
</g>
</svg>'''


def w_universe():
    b = '../'
    showcase = f'''      <p class="sec-note" style="margin:0 0 var(--s-4)">可交互成品：点击或用键盘选中星点，卡片会在掌心上方展开。</p>
      {stage(b, compact=True)}
      <figcaption style="margin-top:var(--s-4)">指尖宇宙 · 2026 · 网页交互</figcaption>
      {todo('15–20 秒录屏（MP4，放在 assets/video/universe.mp4），展示点击星点与卡片展开的过程。')}
'''
    s = [
        ('用户洞察', paras(
            '作品集首页的访客通常在十秒内决定是否继续往下看。课程评审需要快速找到作品，潜在合作方想先知道「你是谁、做过什么」。传统导航把这两件事分开：先读简介，再进作品列表。',
            '我希望入口本身就是一件作品：访客的第一次点击已经是在看内容，而不是在找菜单。')),
        ('草图', f'<p>草图确定了三件事：手掌居中偏右，星轨沿指根方向倾斜，卡片固定在左上方展开、不遮挡掌心。</p><figure class="figure">{SKETCH}</figure>'),
        ('交互逻辑', steps([
            '默认：星点缓慢闪烁，标签常驻，不用悬停也能知道每颗星是什么。',
            '悬停或键盘聚焦：星点放大到 1.3 倍并旋转 20°。',
            '点击或回车：打开卡片，焦点移入卡片；链接指向完整的作品页。',
            '关闭：右上角 ×、Esc 键或点击卡片外的遮罩，焦点回到刚才的星点。',
            '没有 JavaScript：显示一组文字链接列表，内容不丢失。'])),
        ('关键参数', steps([
            '画布 1000 × 1100，星轨中心 (533, 673)，倾角 −24°。',
            '六条星轨半径 110 – 460，纵轴为横轴的 0.5 倍。',
            '星点位置由「半径 + 角度」计算，新增经历只需加一组参数。',
            '卡片宽 420px；桌面固定在左侧，移动端居中弹出。',
            '动效 280ms，缓动 cubic-bezier(.2,.7,.2,1)，只动 transform 与 opacity；系统开启「减少动效」时关闭闪烁与位移动画。'])),
    ]
    summary = ['《指尖宇宙》是我为个人作品集设计的交互式开场。手掌插画的掌心被处理成一片星域：六条椭圆星轨以掌心为中心倾斜排布，四颗星对应四件作品，掌心的星是「关于我」。访客点击星点时，卡片在掌心上方展开，先给语境，再引导进入完整作品。',
               '技术上只用了 SVG、CSS 与少量原生 JavaScript，星点位置由中心点、倾角和半径三个参数计算，之后增删经历不用重新排版。整站按移动优先布局，从 320px 手机到桌面共用一套结构。']
    return work_page(b, 'universe', 1, 'my universe', '指尖宇宙 · 交互式个人星图',
                     '个人作品集的开场交互。手掌插画上叠着六条星轨，四颗星对应四件作品，掌心的星是「关于我」。点一颗星，卡片在掌心上方展开。',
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
    showcase = f'''      <figure>
        <img src="../assets/img/chengfeng.webp" alt="《乘风2026》录制现场" width="1284" height="1924" style="aspect-ratio:16/9;object-fit:cover;object-position:50% 28%;border-radius:var(--r-m)">
        <figcaption>《乘风2026》录制现场，2026。</figcaption>
      </figure>
      <p class="sec-note" style="margin:var(--s-8) 0 var(--s-4)">可交互成品：录制日的观众流转，共五步，可用左右方向键切换。</p>
      <div class="flow" data-flow>
        <div class="flow-tabs" role="tablist" aria-label="观众流转步骤">
{tabs}        </div>
{panels}        <p class="flow-status" aria-live="polite"></p>
      </div>
      {todo('15–20 秒演示视频（MP4 或 B站链接），展示五步流程的点击过程；如有可公开的现场片段，建议一并放入。')}
'''
    s = [
        ('用户洞察', paras('观众从各地赶来，多数是第一次进录制现场。报名阶段累计覆盖超 1 万人次，到场观众对票据、寄存、候场和投票规则都不熟悉，任何一步不清楚，都会在候场区形成拥堵。',
                           '所以流程的目标不是「快」，而是让观众在任何位置都知道下一步去哪里。')),
        ('草图', f'<p>动线按「换票 → 寄存 → 候场 → 入场」单向推进，观众不走回头路。</p>{todo("现场动线照片或手绘流程图（脱敏后）。")}{todo("候场区、入口指示牌的照片。")}'),
        ('执行流程', steps([f'{t}：{a}' for t, a, _, _ in FLOW])),
        ('关键参数与记录', steps(['15 场直播公演录制', '累计服务观众超 1 万人次', '各环节零差错完成']) + todo('排班表、观众须知或应援物料清单（脱敏截图）。')),
    ]
    summary = ['《乘风2026》录制日观众流转是一件流程设计作品，素材来自我在导演组的实习。节目报名累计覆盖超 1 万人次，录制日观众需要在短时间内完成票据更换、随身物品寄存、分批候场和入场。',
               '我把这段经历整理为五个可以点击的步骤，每一步说明观众做什么、我负责什么，并标注关键记录。整个过程参与了 15 场直播公演的录制，各环节零差错。它把只能在场内看到的现场协调，转成了评审和同行可以在线复看、复用的流程说明。']
    return work_page(b, 'chengfeng', 2, 'Ride the Wind 2026', '《乘风2026》录制日观众流转',
                     '把导演组实习中的观众入场与流转工作，整理成可以逐步点击的流程说明。',
                     [('我的角色', '导演组实习生'), ('时间', '2026.03 – 06'), ('地点', '芒果 TV 节目组'), ('规模', '15 场直播公演，服务观众超 1 万人次')],
                     showcase, s, summary, ('universe.html', '指尖宇宙'), ('honor.html', '王者荣耀共创之夜 · 节目统筹'))


def w_honor():
    b = '../'
    stage_flow = [
        ('报名初审', '整理报名信息，按节目需求完成第一轮筛选。'),
        ('试镜评估', '组织试镜，记录评估结果，确定演员名单。'),
        ('彩排', '对接演员时间，推进彩排全流程，向舞台调度反馈进度。'),
        ('正式演出', '现场对接演员，保障两个舞台节目按流程呈现。'),
    ]
    showcase = f'''      <figure>
        <img src="../assets/img/honor.webp" alt="2026 王者荣耀共创之夜现场，手持演职证" width="958" height="1278" style="aspect-ratio:16/9;object-fit:cover;object-position:50% 22%;border-radius:var(--r-m)">
        <figcaption>2026 王者荣耀共创之夜现场（十一周年庆典）。</figcaption>
      </figure>
      <p class="sec-note" style="margin:var(--s-8) 0 var(--s-4)">统筹流程：从报名初审到正式演出。</p>
      <ol class="flow-list">
{"".join(f"<li><b>{t}</b>{d}</li>" for t, d in stage_flow)}      </ol>
      {todo('两个舞台节目的演出视频：上传到 B站后，用 iframe 嵌入 BV 号即可在线播放。')}
'''
    s = [
        ('用户洞察', paras('两个舞台节目的演员都来自公开招募，需要经过报名初审与试镜评估两轮筛选。进入彩排后，演员的时间、舞台的调度和正式演出的节点要同时对接，任何一环脱节都会影响节目呈现。')),
        ('草图', f'<p>流程分四段，每段有明确的产出物：名单、试镜记录、彩排表、演出流程单。</p>{todo("试镜评分表、彩排流程表或排练现场照片（脱敏后）。")}'),
        ('执行流程', steps([f'{t}：{d}' for t, d in stage_flow])),
        ('关键参数与记录', steps(['两个舞台节目：《这是我爱的王者荣耀》《菜可以拿走，把祝福留下》', '两个舞台相关内容在抖音、微博、B站累计获点赞超 100 万次、转发超 180 万次']) + todo('演出片段链接（B站 BV 号）或可公开的现场照片。')),
    ]
    summary = ['《王者荣耀共创之夜》节目统筹记录了我作为演艺执行负责的两个舞台节目。工作从演员招募开始，经过报名初审、试镜评估、彩排，到正式演出结束。网页按这四个阶段展开，每个阶段写明我负责什么、产出什么。',
               '两个舞台的相关内容在抖音、微博、B站累计获点赞超 100 万次、转发超 180 万次。比起传播数据，我更想呈现一台晚会背后招募与彩排的组织过程：谁在什么时候做什么，问题出现在哪一步，又是怎么被解决的。']
    return work_page(b, 'honor', 3, 'Co-Creation Night 2026', '王者荣耀共创之夜 · 节目统筹',
                     '作为演艺执行，负责两个舞台节目从演员招募、试镜评估到彩排与正式演出的全流程统筹。',
                     [('我的角色', '演艺执行'), ('时间', '2026.08 – 10'), ('节目', '《这是我爱的王者荣耀》《菜可以拿走，把祝福留下》'), ('传播', '累计点赞超 100 万次、转发超 180 万次')],
                     showcase, s, summary, ('chengfeng.html', '《乘风2026》录制日观众流转'), ('curating.html', '从策展概念到开幕'))


def w_curating():
    b = '../'
    flow = [
        ('策展概念', '跟随策展人梳理展览思路与宣传方向，撰写展览推文。'),
        ('作品点位与灯光', '协调作品在空间中的位置与灯光布置，配合布展调整灯光。'),
        ('布展与安全搬运', '协助布展，监督作品安全搬运，确保藏品处于适宜的温湿度与安防条件。'),
        ('开幕与导览', '开幕当天接待来宾、导览讲解，现场摄影并在修图后发布到社交媒体。'),
        ('日常维护', '艺术品日常维护与编目，接待展厅访客。'),
    ]
    showcase = f'''      <div class="photo-grid">
        <figure class="wide"><img src="../assets/img/art-vip.webp" alt="2024 年 7 月，深圳宏艺空间展览现场" width="1707" height="1280"></figure>
        <figure class="wide"><img src="../assets/img/art-camera.webp" alt="展厅内手持相机的雷文仪" width="1440" height="960"></figure>
      </div>
      <figcaption>左：2024 年 7 月，深圳 · 宏艺空间。右：展厅内的摄影记录。</figcaption>
      <p class="sec-note" style="margin:var(--s-8) 0 var(--s-4)">协助流程：从策展概念到开幕。</p>
      <ol class="flow-list">
{"".join(f"<li><b>{t}</b>{d}</li>" for t, d in flow)}      </ol>
      {todo('你参与过的展览现场照片（作品、点位与灯光），需确认可以公开展示。')}
'''
    s = [
        ('用户洞察', paras('展览协助的工作分两个层面：面向作品的是点位、灯光、搬运和藏品环境；面向人的是来宾接待、导览和社交媒体宣传。两层都依赖同一个东西，观众在空间里怎么走、先看到什么。')),
        ('草图', f'<p>作品点位与灯光一起确定：先定动线，再定每件作品的位置，最后调整灯光突出作品。</p>{todo("展位平面图，或灯光调整前后的对比照片。")}'),
        ('协助流程', steps([f'{t}：{d}' for t, d in flow])),
        ('关键记录', steps(['深圳 Great Art Space：「龙」「身体图式」主题展览，2024.07 – 08', '深圳 Steve O 艺术中心：《情感诗学：身体的自我映照》，2024.07']) + todo('你撰写的展览推文链接（小红书等）。')),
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
        {todo('微信二维码图片（assets/img/wechat-qr.png）。')}
        {todo('脱敏后的中英文简历 PDF（去掉住址与手机号后放在 assets/docs/）。')}
      </div>
    </div>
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
