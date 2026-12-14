// Hero slider
(function () {
  var hero = document.querySelector('.hero');
  var slides = [].slice.call(hero.querySelectorAll('.slide'));
  var dots = hero.querySelector('.dots');
  var i = 0, timer;
  slides.forEach(function (_, k) {
    var b = document.createElement('button');
    b.setAttribute('aria-label', (k + 1) + '번째 사진');
    b.onclick = function () { go(k); restart(); };
    dots.appendChild(b);
  });
  function go(n) {
    slides[i].classList.remove('on'); dots.children[i].classList.remove('on');
    i = (n + slides.length) % slides.length;
    slides[i].classList.add('on'); dots.children[i].classList.add('on');
  }
  function restart() { clearInterval(timer); timer = setInterval(function () { go(i + 1); }, 5500); }
  hero.querySelector('.prev').onclick = function () { go(i - 1); restart(); };
  hero.querySelector('.next').onclick = function () { go(i + 1); restart(); };
  hero.addEventListener('mouseenter', function () { clearInterval(timer); });
  hero.addEventListener('mouseleave', restart);
  var x0 = null;
  hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  hero.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 40) { go(i + (dx < 0 ? 1 : -1)); restart(); }
    x0 = null;
  });
  go(0); restart();
})();

// Mobile menu
document.querySelector('.menu').onclick = function () { document.querySelector('.gnb').classList.toggle('open'); };
document.querySelectorAll('.gnb a').forEach(function (a) { a.onclick = function () { document.querySelector('.gnb').classList.remove('open'); }; });

// Latest posts from the blog (data/posts.json is refreshed by GitHub Actions)
(function () {
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function img(src) { return src ? '<img src="' + esc(src) + '" alt="" loading="lazy" referrerpolicy="no-referrer">' : '<img src="img/logo.png" alt="" style="object-fit:contain;padding:30px">'; }
  fetch('data/posts.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (d) {
    var el;
    if ((el = document.querySelector('[data-feed=pass]'))) {
      el.innerHTML = d.pass.map(function (p) {
        var t = p.title.replace(/^2027학년도\s*/, '').replace(/^(수시\s*)?합격 소식\s*/, '');
        return '<a href="' + esc(p.link) + '" target="_blank" rel="noopener">' + img(p.img) + '<p>' + esc(t) + '<small>' + esc(p.date) + '</small></p></a>';
      }).join('');
    }
    if ((el = document.querySelector('[data-feed=news]'))) {
      el.innerHTML = d.news.concat(d.pass.slice(0, Math.max(0, 6 - d.news.length))).slice(0, 6).map(function (p) {
        var tag = p.cat.replace('★', '').replace(' 소식', '');
        return '<li><a href="' + esc(p.link) + '" target="_blank" rel="noopener"><span class="tag">' + esc(tag) + '</span><b>' + esc(p.title) + '</b><time>' + esc(p.date.slice(5)) + '</time></a></li>';
      }).join('');
    }
    if ((el = document.querySelector('[data-feed=column]'))) {
      el.innerHTML = d.column.map(function (p) {
        return '<a href="' + esc(p.link) + '" target="_blank" rel="noopener">' + img(p.img) + '<span class="tag">' + esc(p.cat) + '</span><p>' + esc(p.title) + '</p></a>';
      }).join('');
    }
  }).catch(function () {});
})();
