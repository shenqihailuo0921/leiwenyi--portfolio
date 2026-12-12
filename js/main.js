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

  document.querySelectorAll('[data-year]').forEach(function (el) {
    el.textContent = String(new Date().getFullYear());
  });
})();
