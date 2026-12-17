/* 骄峰 · 攀岩内容与体验 | 站点交互 */
(function () {
  // 有 JS 才启用滚动显现（无 JS 时内容默认可见）
  document.documentElement.classList.add("js");

  // 移动端菜单
  var nav = document.querySelector('.nav');
  var btn = document.querySelector('.menu');
  if (btn && nav) btn.addEventListener('click', function () { nav.classList.toggle('open'); });
  document.querySelectorAll('.nav a').forEach(function (a) {
    a.addEventListener('click', function () { nav && nav.classList.remove('open'); });
  });

  // 滚动显现
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });

  // 当前页高亮
  var path = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav a.link').forEach(function (a) {
    var href = a.getAttribute('href');
    if (href === path || (path === '' && href === 'index.html')) a.setAttribute('aria-current', 'page');
  });

  // 计划筛选（plan.html）
  document.querySelectorAll('[data-filter]').forEach(function (b) {
    b.addEventListener('click', function () {
      var k = b.getAttribute('data-filter');
      document.querySelectorAll('[data-filter]').forEach(function (x) { x.classList.remove('y'); });
      b.classList.add('y');
      document.querySelectorAll('.tl').forEach(function (tl) {
        tl.style.display = (k === 'all' || tl.dataset.kind === k) ? '' : 'none';
      });
    });
  });
})();
