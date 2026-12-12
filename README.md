# 雷文仪 · my universe（指尖宇宙）

个人作品集网站。课程：Interactive Arts and Technology。

线上地址：https://shenqihailuo0921.github.io/leiwenyi--portfolio/

## 目录

```
.
├── index.html              首页：指尖宇宙开场、精选作品、关键数据、关于摘要、联系
├── works/
│   ├── index.html          作品列表
│   ├── universe.html       01 指尖宇宙（开场从整只手推近到指腹，指纹纹路延伸成星轨）
│   ├── chengfeng.html      02 《乘风2026》录制日观众流转
│   ├── honor.html          03 王者荣耀共创之夜 · 节目统筹
│   └── curating.html       04 从策展概念到开幕
├── about.html              关于我 + 联系
├── 404.html
├── css/style.css           全部样式与设计令牌
├── js/main.js              导航、进入视口显现、复制邮箱、流程切换
├── js/universe.js          星轨绘制与星点定位
├── assets/                 图片、自托管字体（Cormorant Garamond、Noto Sans SC，SIL OFL）
├── archive/                提交时的全页截图存档
└── _src/build.py           生成 HTML 的脚本（内容改动在这里改，再重新生成）
```

纯静态站点，不需要安装依赖或构建即可部署。

## 部署到 GitHub Pages

仓库：`https://github.com/shenqihailuo0921/leiwenyi--portfolio`（分支 `main`）

每次更新内容后：

```bash
git add .
git commit -m "说明改了什么"
git push
```

首次开启 Pages：打开仓库的 Settings → Pages，Source 选「Deploy from a branch」，Branch 选 `main` / `(root)`，保存。之后每次 `git push` 会自动更新，约 1–3 分钟生效。

`.nojekyll` 已经放在根目录，以下划线开头的 `_src` 目录不会被 Jekyll 忽略。

## 素材说明

- 乘风：片尾字幕、一公上半场直播台本、投票器与分区签到表、观众列队照片。
- 共创之夜：演职员证与彩排证、工作人员合影，以及两个舞台节目的视频（B站「王者荣耀」官方账号，嵌入代码在 `_src/build.py` 的 `VIDEOS`）。
- 策展：三篇微信公众号推文链接（`ARTICLES`）。
- 关于我：微信二维码 `assets/img/wechat-qr.webp`。

嵌入 B站视频的写法：

```html
<iframe src="https://player.bilibili.com/player.html?bvid=BVxxxxxxxx&page=1&autoplay=0&danmaku=0&high_quality=1"
        scrolling="no" allowfullscreen loading="lazy" title="视频标题"></iframe>
```

## 修改内容

- 首页开场动画：`css/style.css` 里的 `palmZoom` / `artIn` / `starIn`，时长与延迟可调。

- 文案与页面结构都在 `_src/build.py`，改完运行 `python3 _src/build.py` 重新生成 HTML。
- **改过文案后必须再运行 `python3 _src/subset_fonts.py`**：中文字体是按站内用字裁剪的（每个字重一个文件，约 100 KB），新加的字如果不在裁剪范围里会显示成系统字体。需要 `pip install fonttools brotli`，以及 `npm i @fontsource/noto-sans-sc` 后把它的 `files` 目录作为参数传入。
- 字体只保留 Noto Sans SC 300 / 400 / 500 与 Cormorant Garamond 500（正体、斜体），文件在 `assets/fonts/`。
- 颜色、字体、间距在 `css/style.css` 顶部的 `:root` 里。
- 指腹与指纹纹路是 `_src/build.py` 里 `finger_svg()` 生成的静态 SVG；星点位置由 `STARS`（纹路半径、角度、标签方向）控制，参数在 `js/universe.js` 顶部。

## 重新生成截图存档

需要 Node.js 与 playwright-core：

```bash
npm i playwright-core
FULL=1 DIALOG=1 node _src/screenshot.mjs archive/$(date +%Y-%m-%d) "" "$PWD"
```

## 隐私

站点只公开展示邮箱。住址、手机号没有放进任何页面；补充简历 PDF 时请先删除这两项。

## 字体许可

Cormorant Garamond、Noto Sans SC 均为 SIL Open Font License，通过 Fontsource 获取。
