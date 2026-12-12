/* 指尖宇宙：星尘绘制、星点定位、开场推近、卡片
   单一数据源：纹路中心 C、倾角 TILT、半径范围 RX。
   星点位置 = onRing(半径, 角度)，由 HTML 上的 data-ring / data-angle 指定。 */
(function () {
  'use strict';

  var VW = 1000, VH = 1100;
  var C = { x: 470, y: 540 };
  var TILT = 14;
  var RX_MIN = 24, RX_MAX = 462;
  var RATIO_INNER = 0.82, RATIO_OUTER = 0.50;
  var NS = 'http://www.w3.org/2000/svg';

  // 纵轴比例随半径由 0.82 收到 0.50，与静态 SVG 里的纹路一致
  function ratio(rx) {
    var t = Math.max(0, Math.min(1, (rx - RX_MIN) / (RX_MAX - RX_MIN)));
    return RATIO_INNER + (RATIO_OUTER - RATIO_INNER) * t;
  }

  function onRing(rx, deg) {
    var a = deg * Math.PI / 180;
    var t = TILT * Math.PI / 180;
    var lx = rx * Math.cos(a);
    var ly = rx * ratio(rx) * Math.sin(a);
    return {
      x: C.x + lx * Math.cos(t) - ly * Math.sin(t),
      y: C.y + lx * Math.sin(t) + ly * Math.cos(t)
    };
  }

  function svgEl(name, attrs) {
    var n = document.createElementNS(NS, name);
    for (var k in attrs) { n.setAttribute(k, attrs[k]); }
    return n;
  }

  function sparkPath(s) {
    var q = s * 0.36;
    return 'M0,' + (-s) + 'C' + q + ',' + (-q) + ' ' + q + ',' + (-q) + ' ' + s + ',0' +
      'C' + q + ',' + q + ' ' + q + ',' + q + ' 0,' + s +
      'C' + (-q) + ',' + q + ' ' + (-q) + ',' + q + ' ' + (-s) + ',0' +
      'C' + (-q) + ',' + (-q) + ' ' + (-q) + ',' + (-q) + ' 0,' + (-s) + 'Z';
  }

  // 点是否落在指腹（右下方向伸出的手指）之内
  function onFinger(p) {
    var ax = 28 * Math.PI / 180;
    var dx = p.x - C.x, dy = p.y - C.y;
    var du = dx * Math.cos(ax) + dy * Math.sin(ax);
    var dn = dx * Math.sin(ax) - dy * Math.cos(ax);
    return du > -150 && Math.abs(dn) < 150;
  }

  // 星尘：落在纹路上的小星，与外圈轨道上的细点
  var RIDGE_STARS = [
    [72, -120, 6], [120, 35, 7], [168, -20, 6], [216, 160, 7], [264, 75, 6],
    [96, 205, 6], [288, -75, 7], [336, 130, 6], [364, -150, 6], [410, 20, 6]
  ];

  function drawDust(svg) {
    var g = svg.querySelector('.stage-dust');
    if (!g) { return; }
    RIDGE_STARS.forEach(function (d, i) {
      var p = onRing(d[0], d[1]);
      var star = svgEl('path', {
        d: sparkPath(d[2]), fill: '#C9A24A', stroke: '#A9822F', 'stroke-width': 0.5,
        transform: 'translate(' + p.x.toFixed(1) + ' ' + p.y.toFixed(1) + ') rotate(' + (i * 23 % 40 - 20) + ')',
        'fill-opacity': 0.95
      });
      star.style.animationDelay = (-i * 0.37) + 's';
      star.classList.add('dust-star');
      g.appendChild(star);
    });
    var seed = 7;
    function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
    for (var i = 0; i < 64; i++) {
      var rx = 300 + rnd() * (RX_MAX - 300);
      var pt = onRing(rx, rnd() * 360);
      if (onFinger(pt)) { continue; }
      g.appendChild(svgEl('circle', {
        cx: pt.x.toFixed(1), cy: pt.y.toFixed(1), r: (0.9 + rnd() * 1.6).toFixed(2),
        fill: '#FFFFFF', 'fill-opacity': (0.4 + rnd() * 0.5).toFixed(2)
      }));
    }
  }

  function placeStars(stage) {
    stage.querySelectorAll('.star').forEach(function (btn) {
      var p = btn.dataset.ring ? onRing(Number(btn.dataset.ring), Number(btn.dataset.angle)) : C;
      btn.style.left = (p.x / VW * 100).toFixed(2) + '%';
      btn.style.top = (p.y / VH * 100).toFixed(2) + '%';
    });
  }

  // 开场：整只手推近到指腹（仅一次，系统开启「减少动效」时跳过）
  function playIntro(stage) {
    if (stage.dataset.introDone || window.matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
    stage.dataset.introDone = '1';
    stage.classList.add('is-intro');
    setTimeout(function () { stage.classList.remove('is-intro'); }, 2600);
  }

  function dialogController(dialog, data) {
    if (!dialog) { return function () {}; }
    var closeBtn = dialog.querySelector('.dialog-close');
    dialog.addEventListener('click', function (e) { if (e.target === dialog) { dialog.close(); } });
    closeBtn.addEventListener('click', function () { dialog.close(); });

    return function (id, trigger) {
      var d = data[id];
      if (!d) { return; }
      dialog.querySelector('.tag').textContent = d.tag;
      var h3 = dialog.querySelector('h3');
      h3.innerHTML = '';
      var en = document.createElement('span');
      en.className = 'en';
      en.textContent = d.en;
      var zh = document.createElement('span');
      zh.textContent = d.zh;
      h3.append(en, zh);
      dialog.querySelector('.meta').textContent = d.meta;
      var img = dialog.querySelector('img');
      img.src = d.img; img.alt = d.alt;
      dialog.querySelector('.text').textContent = d.text;
      var link = dialog.querySelector('a');
      link.href = d.href;
      link.textContent = d.link;
      if (typeof dialog.showModal === 'function') {
        dialog.showModal();
      } else {
        dialog.setAttribute('open', '');
      }
      dialog.addEventListener('close', function () { trigger.focus(); }, { once: true });
    };
  }

  function init(stage) {
    drawDust(stage);
    placeStars(stage);
    playIntro(stage);

    var data = {};
    var src = document.getElementById('starData');
    if (src) { try { data = JSON.parse(src.textContent); } catch (e) { data = {}; } }
    var open = dialogController(document.getElementById('starDialog'), data);

    stage.querySelectorAll('.star').forEach(function (btn) {
      btn.addEventListener('click', function () { open(btn.dataset.id, btn); });
    });
  }

  document.querySelectorAll('.stage').forEach(init);
})();
