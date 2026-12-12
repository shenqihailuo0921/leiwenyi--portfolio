/* 通用交互：导航状态、进入视口显现、复制邮箱、可点击流程 */
(function () {
  'use strict';

  var reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  var header = document.querySelector('.site-header');
  if (header && 'IntersectionObserver' in window) {
    var sentinel = document.createElement('div');
    sentinel.setAttribute('aria-hidden', 'true');
    header.parentNode.insertBefore(sentinel, header);
    new IntersectionObserver(function (entries) {
      header.classList.toggle('is-stuck', !entries[0].isIntersecting);
    }).observe(sentinel);
  }

  var revealItems = document.querySelectorAll('.reveal');
  if (reduced || !('IntersectionObserver' in window)) {
    revealItems.forEach(function (el) { el.classList.add('is-in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) { entry.target.classList.add('is-in'); io.unobserve(entry.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    revealItems.forEach(function (el) { io.observe(el); });
  }

  document.querySelectorAll('[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var text = btn.getAttribute('data-copy');
      var status = document.getElementById(btn.getAttribute('data-copy-status') || '');
      var label = btn.textContent;
      function done(msg) {
        if (status) { status.textContent = msg; }
        btn.textContent = msg.split('：')[0];
        setTimeout(function () { btn.textContent = label; }, 1800);
      }
      function fail() { if (status) { status.textContent = '请手动复制：' + text; } }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(function () { done('已复制：' + text); }, fail);
      } else { fail(); }
    });
  });

  document.querySelectorAll('[data-flow]').forEach(function (flow) {
    var tabs = Array.prototype.slice.call(flow.querySelectorAll('[role="tab"]'));
    var panels = Array.prototype.slice.call(flow.querySelectorAll('[role="tabpanel"]'));
    var status = flow.querySelector('.flow-status');
    var current = 0;
    function render(i, focus) {
      current = i;
      tabs.forEach(function (t, k) { t.setAttribute('aria-selected', String(k === i)); });
      panels.forEach(function (p, k) { p.hidden = k !== i; });
      if (status) { status.textContent = '第 ' + (i + 1) + ' 步 / 共 ' + tabs.length + ' 步'; }
      if (focus) { tabs[i].focus(); }
    }
    tabs.forEach(function (t, i) { t.addEventListener('click', function () { render(i); }); });
    flow.querySelector('.flow-tabs').addEventListener('keydown', function (e) {
      var next = null;
      if (e.key === 'ArrowRight') { next = (current + 1) % tabs.length; }
      if (e.key === 'ArrowLeft') { next = (current - 1 + tabs.length) % tabs.length; }
      if (e.key === 'Home') { next = 0; }
      if (e.key === 'End') { next = tabs.length - 1; }
      if (next !== null) { e.preventDefault(); render(next, true); }
    });
    render(0);
  });

  // 照片查看器：点击任意照片放大，方向键切换，Esc 关闭
  var zoomables = Array.prototype.slice.call(document.querySelectorAll('.photo-grid img, .showcase .lead img, .step .figure img'));
  if (zoomables.length) {
    var lb = document.createElement('dialog');
    lb.className = 'lightbox';
    lb.setAttribute('aria-label', '照片查看');
    lb.innerHTML = '<button class="dialog-close" type="button" aria-label="关闭">×</button>' +
      '<button class="lightbox-nav lb-prev" type="button" aria-label="上一张">‹</button>' +
      '<button class="lightbox-nav lb-next" type="button" aria-label="下一张">›</button>' +
      '<img alt=""><figcaption></figcaption>';
    document.body.appendChild(lb);
    var lbImg = lb.querySelector('img');
    var lbCap = lb.querySelector('figcaption');
    var current = 0;

    function fullSrc(img) { return img.getAttribute('data-full') || img.currentSrc.replace('-720.webp', '.webp'); }
    function show(i) {
      current = (i + zoomables.length) % zoomables.length;
      var img = zoomables[current];
      lbImg.src = fullSrc(img);
      lbImg.alt = img.alt;
      lbCap.textContent = img.closest('figure') ? img.closest('figure').querySelector('figcaption').textContent : img.alt;
    }
    zoomables.forEach(function (img, i) {
      img.classList.add('zoomable');
      img.setAttribute('tabindex', '0');
      img.setAttribute('role', 'button');
      img.setAttribute('aria-haspopup', 'dialog');
      img.setAttribute('aria-label', '放大查看：' + (img.alt || '照片'));
      img.addEventListener('click', function () { show(i); lb.showModal(); });
      img.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); show(i); lb.showModal(); } });
    });
    lb.querySelector('.dialog-close').addEventListener('click', function () { lb.close(); });
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(current - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(current + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) { lb.close(); } });
    lb.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(current - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); show(current + 1); }
    });
  }

  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
