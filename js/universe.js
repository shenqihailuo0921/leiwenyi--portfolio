/* 指尖宇宙：星轨绘制与星点定位
   单一数据源：中心点 C、倾角 tilt、半径表 RINGS。
   星点位置 = onRing(半径, 角度)，由 HTML 上的 data-ring / data-angle 指定。 */
(function () {
  'use strict';

  var VW = 1000, VH = 1100;
  var C = { x: 533, y: 673 };
  var TILT = -24;
  var RATIO = 0.5;
  var RINGS = [110, 180, 250, 320, 390, 460];
  var NS = 'http://www.w3.org/2000/svg';

  function onRing(rx, deg) {
    var a = deg * Math.PI / 180;
    var t = TILT * Math.PI / 180;
    var lx = rx * Math.cos(a);
    var ly = rx * RATIO * Math.sin(a);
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

  function drawOrbits(svg) {
    var defs = svgEl('defs', {});
    var grad = svgEl('radialGradient', { id: 'hazeGrad' });
    [[0, 0], [0.42, 0.05], [0.66, 0.62], [0.86, 0.4], [1, 0]].forEach(function (s) {
      defs.appendChild(svgEl('stop', {
        offset: s[0],
        'stop-color': '#AFC3E3',
        'stop-opacity': s[1]
      }));
    });
    defs.appendChild(grad);
    svg.appendChild(defs);

    svg.appendChild(svgEl('ellipse', {
      cx: C.x, cy: C.y, rx: 480, ry: 240, fill: 'url(#hazeGrad)',
      transform: 'rotate(' + TILT + ' ' + C.x + ' ' + C.y + ')'
    }));

    RINGS.forEach(function (rx) {
      svg.appendChild(svgEl('ellipse', {
        cx: C.x, cy: C.y, rx: rx, ry: rx * RATIO,
        fill: 'none', stroke: '#7F97C4', 'stroke-opacity': 0.55, 'stroke-width': 1,
        transform: 'rotate(' + TILT + ' ' + C.x + ' ' + C.y + ')'
      }));
    });

    var seed = 7;
    function rnd() { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; }
    for (var i = 0; i < 72; i++) {
      var p = onRing(RINGS[i % RINGS.length] + (rnd() - 0.5) * 16, rnd() * 360);
      svg.appendChild(svgEl('circle', {
        cx: p.x.toFixed(1), cy: p.y.toFixed(1), r: (0.9 + rnd() * 1.7).toFixed(2),
        fill: '#C9A24A', 'fill-opacity': (0.3 + rnd() * 0.5).toFixed(2)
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

  function dialogController(dialog, data) {
    if (!dialog) { return function () {}; }
    var closeBtn = dialog.querySelector('.dialog-close');
    dialog.addEventListener('click', function (e) { if (e.target === dialog) { dialog.close(); } });
    closeBtn.addEventListener('click', function () { dialog.close(); });

    return function (id, trigger) {
      var d = data[id];
      if (!d) { return; }
      dialog.querySelector('.tag').textContent = d.tag;
      dialog.querySelector('h3').innerHTML = '';
      var en = document.createElement('span');
      en.className = 'en';
      en.textContent = d.en;
      var zh = document.createElement('span');
      zh.textContent = d.zh;
      dialog.querySelector('h3').append(en, zh);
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
    var svg = stage.querySelector('.stage-orbits');
    if (!svg || svg.childElementCount) { return; }
    drawOrbits(svg);
    placeStars(stage);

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
