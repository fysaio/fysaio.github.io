---
layout: default
---

<section class="folder-card hero">
  <span class="folder-corner folder-corner--tl" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--tr" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--bl" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--br" aria-hidden="true"></span>
  <span class="tape-strip tape-strip--tr" aria-hidden="true"></span>

  <div class="hero-text">
    <span class="tag hero-line hero-line-1">TECHNOLOGIST</span>
    <h1 class="hero-line hero-line-2">Praise <mark class="hl-green">Oluwafisayo</mark> Omosanya</h1>
    <p class="hero-bio hero-line hero-line-3">Africa is moving money, identity and data onto phones faster than it is writing the rules for them. I build software in public and write about the systems that should come first.</p>
    <div class="hero-actions hero-line hero-line-4">
      <a class="keycap keycap--orange" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">Read writing &rarr;</span></a>
      <a class="keycap" href="{{ '/projects/' | relative_url }}"><span class="keycap-face">Projects</span></a>
    </div>
  </div>
  <div class="hero-media">
    <span class="tape-strip tape-strip--portrait" aria-hidden="true"></span>
    <img class="portrait" src="{{ '/assets/me.png' | relative_url }}" alt="Praise Oluwafisayo Omosanya" width="184" height="235" fetchpriority="high">
  </div>
</section>

<div class="keytray" aria-label="Focus areas" data-reveal>
  <span class="keytray-screw keytray-screw--tl" aria-hidden="true"></span>
  <span class="keytray-screw keytray-screw--tr" aria-hidden="true"></span>
  <span class="keytray-screw keytray-screw--bl" aria-hidden="true"></span>
  <span class="keytray-screw keytray-screw--br" aria-hidden="true"></span>
  <div class="keytray-keys">
    <a class="keycap keycap--tray" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">Technology</span></a>
    <a class="keycap keycap--tray keycap--blue" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">Policy</span></a>
    <a class="keycap keycap--tray" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">Systems</span></a>
    <a class="keycap keycap--tray keycap--yellow" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">Africa</span></a>
    <a class="keycap keycap--tray keycap--orange" href="{{ '/projects/' | relative_url }}"><span class="keycap-face">Build in Public</span></a>
  </div>
</div>

{% assign visible_posts = "" | split: "" %}
{% for post in site.posts %}
  {% unless post.title == "First post" or post.content contains "your text here" %}
    {% assign visible_posts = visible_posts | push: post %}
  {% endunless %}
{% endfor %}

{% if visible_posts.size > 0 %}
<section class="section" data-reveal-group>
  <div class="section-head" data-reveal>
    <h2 class="section-label">Latest writing</h2>
    <a class="keycap keycap--sm" href="{{ '/writing/' | relative_url }}"><span class="keycap-face">All writing &rarr;</span></a>
  </div>
  {% assign grid_mod = "post-grid--three" %}
  {% if visible_posts.size == 1 %}
    {% assign grid_mod = "post-grid--single" %}
  {% elsif visible_posts.size == 2 %}
    {% assign grid_mod = "post-grid--two" %}
  {% endif %}
  <div class="post-grid {{ grid_mod }}">
    {% for post in visible_posts limit:3 %}
      {% include post-card.html post=post %}
    {% endfor %}
  </div>
</section>
{% endif %}

<div data-reveal>
  {% include subscribe.html %}
</div>
