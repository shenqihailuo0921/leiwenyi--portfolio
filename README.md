# 雷文仪 · my universe（指尖宇宙）

个人作品集网站。课程：Interactive Arts and Technology。

线上地址：部署后填写，例如 `https://<用户名>.github.io/<仓库名>/`

## 目录

```
.
├── index.html              首页：指尖宇宙开场、精选作品、关键数据、关于摘要、联系
├── works/
│   ├── index.html          作品列表
│   ├── universe.html       01 指尖宇宙（交互式个人星图）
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

1. 在 GitHub 新建一个仓库（公开），例如 `leiwenyi-portfolio`。
2. 在本目录执行：

```bash
git init
git add .
git commit -m "Initial commit: my universe portfolio"
git branch -M main
git remote add origin git@github.com:<用户名>/leiwenyi-portfolio.git
git push -u origin main
```

3. 打开仓库的 Settings → Pages，Source 选「Deploy from a branch」，Branch 选 `main` / `(root)`，保存。
4. 约 1–3 分钟后，站点在 `https://<用户名>.github.io/leiwenyi-portfolio/` 上线。之后每次 `git push` 会自动更新。

`.nojekyll` 已经放在根目录，以下划线开头的 `_src` 目录不会被 Jekyll 忽略。

## 提交前还要补充的材料

站点里所有需要补充的位置都用红色「待补充」标出，补完后删除对应的 `.todo` 块。

| 位置 | 需要的材料 |
|---|---|
| `works/universe.html` | 15–20 秒录屏，放到 `assets/video/universe.mp4` |
| `works/chengfeng.html` | 演示视频或 B站链接；现场动线照片或手绘流程图；候场区、指示牌照片；排班表或物料清单（脱敏） |
| `works/honor.html` | 两个舞台节目的演出视频（B站 BV 号）；试镜评分表、彩排流程表或排练照片（脱敏） |
| `works/curating.html` | 展览现场照片（作品、点位、灯光），需确认可以公开展示；展位平面图或灯光对比照片；展览推文链接 |
| `about.html` | 微信二维码 `assets/img/wechat-qr.png`；脱敏后的中英文简历 PDF（去掉住址和手机号） |

嵌入 B站视频的方法：在作品页的 `.showcase` 里放入

```html
<iframe src="//player.bilibili.com/player.html?bvid=BVxxxxxxxx&page=1&autoplay=0" allowfullscreen title="..."></iframe>
```

## 修改内容

- 文案与页面结构都在 `_src/build.py`，改完运行 `python3 _src/build.py` 重新生成 HTML。
- 颜色、字体、间距在 `css/style.css` 顶部的 `:root` 里。
- 星点位置由 `_src/build.py` 里的 `STARS`（半径、角度、标签方向）控制，星轨参数在 `js/universe.js` 顶部。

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
