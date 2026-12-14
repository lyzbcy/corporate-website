---
layout: page
title: 藏品库
permalink: /collection/
---

<section class="vault" id="vault">
  <a class="vault-back" href="{{ site.baseurl }}/#portfolio"><i class="fas fa-arrow-left" aria-hidden="true"></i> 返回精选作品</a>
  <header class="vault-hero">
    <span class="vault-kicker">THE COLLECTOR'S VAULT</span>
    <h1>藏品库</h1>
    <p>点击藏品，在 GitHub 查看对应的 Skill。需要私库访问权限。</p>
  </header>

  <div class="vault-wall" id="vaultWall">
    <div class="vault-spot" aria-hidden="true"></div>
    {% assign shelf_numbers = site.data.collection.items | map: "shelf" | uniq | sort %}
    {% for sn in shelf_numbers %}
    {% assign shelf_items = site.data.collection.items | where: "shelf", sn %}
    <div class="vault-shelf">
      <div class="vault-items">
        {% for item in shelf_items %}
        <a class="vault-item" href="{{ item.url | escape }}" target="_blank" rel="noopener noreferrer">
          <span class="vault-halo" aria-hidden="true"></span>
          <span class="vault-figure" aria-hidden="true"><i class="fas {{ item.icon | escape }}"></i></span>
          <span class="vault-plaque">{{ item.name | escape }} <i class="fas fa-external-link-alt" aria-hidden="true"></i></span>
          <span class="vault-dust" aria-hidden="true"><i></i><i></i><i></i></span>
        </a>
        {% endfor %}
      </div>
      <div class="vault-board"></div>
      <div class="vault-brackets" aria-hidden="true"><span></span><span></span></div>
    </div>
    {% endfor %}
  </div>
</section>

<script>
(function () {
  var wall = document.getElementById('vaultWall');
  var spotRAF = null;

  wall.addEventListener('mousemove', function (e) {
    if (spotRAF) return;
    spotRAF = requestAnimationFrame(function () {
      var r = wall.getBoundingClientRect();
      wall.style.setProperty('--sx', (e.clientX - r.left) + 'px');
      wall.style.setProperty('--sy', (e.clientY - r.top) + 'px');
      spotRAF = null;
    });
  });
  wall.addEventListener('mouseover', function (e) {
    if (e.target.closest('.vault-item')) wall.classList.add('is-lit');
  });
  wall.addEventListener('mouseout', function (e) {
    if (e.target.closest('.vault-item') && !wall.contains(e.relatedTarget)) wall.classList.remove('is-lit');
  });
})();
</script>
