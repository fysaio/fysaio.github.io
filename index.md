---
layout: default
theme: home
description: "Praise Oluwafisayo Omosanya is a software developer and writer. Open-source projects and essays on technology, policy and Africa's digital economy."
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-140px;top:-30px;width:1700px;height:860px;z-index:0;opacity:.82" viewBox="0 0 1700 860" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M90 760 C-40 560 10 300 190 200 C330 120 470 190 430 330 C390 470 200 440 240 300 C280 170 520 60 760 90"/>
    <path class="a" d="M1180 820 C1330 740 1500 780 1560 650 C1620 520 1480 430 1400 520 C1330 600 1450 700 1560 640" stroke-width="10"/>
  </svg>
  <div class="patch p-cream" data-torn style="left:-30px;top:430px;width:210px;height:150px;transform:rotate(-3deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 210 150">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26 " stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="patch p-halftone" data-torn style="right:-20px;top:-10px;width:300px;height:230px;transform:rotate(2deg);z-index:1" aria-hidden="true"></div>

  <div class="wrap hero" style="z-index:3">
    <div class="card">
      <div class="tape" style="right:-34px;top:-10px;transform:rotate(14deg)" aria-hidden="true"></div>
      <div class="hero-grid">
        <div>
          <span class="tag">Technologist</span>
          <h1>Praise Oluwafisayo Omosanya</h1>
          <p class="lede">Software developer and writer. I build open-source software and write essays on technology, policy and Africa's digital economy.</p>
          <div class="actions">
            <a class="key primary" href="{{ '/writing/' | relative_url }}">Read writing &rarr;</a>
            <a class="key" href="{{ '/projects/' | relative_url }}">Projects</a>
          </div>
          <p class="home-links">
            <a href="{{ '/about/' | relative_url }}">About me</a>
            <span aria-hidden="true">&middot;</span>
            <a href="{{ '/contact/' | relative_url }}">Contact</a>
          </p>
        </div>
        <div class="portrait">
          <div class="tape" style="left:50%;top:-20px;margin-left:-60px;transform:rotate(-5deg);width:110px" aria-hidden="true"></div>
          <img src="{{ '/assets/me-ink.png' | relative_url }}" alt="Illustrated portrait of Praise Omosanya" width="250" height="319" fetchpriority="high">
        </div>
      </div>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

{% assign visible_posts = "" | split: "" %}
{% for post in site.posts %}
  {% unless post.title == "First post" or post.content contains "your text here" %}
    {% assign visible_posts = visible_posts | push: post %}
  {% endunless %}
{% endfor %}
{% assign grouped_posts = visible_posts | group_by_exp: "p", "p.date | date: '%Y-%m-%d'" %}
{% assign ordered_posts = "" | split: "" %}
{% for day in grouped_posts %}
  {% assign day_posts = day.items | sort: "title" %}
  {% for p in day_posts %}
    {% assign ordered_posts = ordered_posts | push: p %}
  {% endfor %}
{% endfor %}

<section class="sheet sheet2 pad" data-torn-top>
  <svg class="scribble" style="left:-120px;top:20px;width:1500px;height:560px;z-index:0;opacity:.82" viewBox="0 0 1500 560" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="b" d="M40 120 C200 -30 420 20 400 170 C380 330 120 330 150 190 C180 60 520 40 760 150 C980 250 1120 80 1300 120 C1460 160 1480 330 1330 420"/>
  </svg>
  <div class="patch p-b" data-torn style="right:-60px;bottom:10px;width:380px;height:360px;transform:rotate(-7deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 380 360">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M194 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M188 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26 M182 132 l12 -26 M16 170 l12 -26 M48 170 l12 -26 M80 170 l12 -26 M112 170 l12 -26 M144 170 l12 -26 M176 170 l12 -26 " stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="patch p-c" data-torn style="left:-50px;bottom:-40px;width:260px;height:190px;transform:rotate(4deg);z-index:1" aria-hidden="true"></div>
  <svg class="decor" style="right:70px;top:40px;width:300px;z-index:2;transform:rotate(-8deg)" viewBox="0 0 330 120" aria-hidden="true">
    <g stroke="#17141C" stroke-width="2.4" stroke-linejoin="round">
      <path d="M2 40 L0 62 Q0 72 10 72 H100 Q110 72 110 62 L108 40 Z" fill="#2B63E8"/>
      <path d="M16 6 H94 Q102 6 104 14 L108 36 Q109 42 102 42 H8 Q1 42 2 36 L6 14 Q8 6 16 6 Z" fill="#F3ECD9"/>
      <g transform="translate(110 0)">
        <path d="M2 40 L0 62 Q0 72 10 72 H100 Q110 72 110 62 L108 40 Z" fill="#2B63E8"/>
        <path d="M16 6 H94 Q102 6 104 14 L108 36 Q109 42 102 42 H8 Q1 42 2 36 L6 14 Q8 6 16 6 Z" fill="#F3ECD9"/>
      </g>
      <g transform="translate(220 0)">
        <path d="M2 40 L0 62 Q0 72 10 72 H100 Q110 72 110 62 L108 40 Z" fill="#2B63E8"/>
        <path d="M16 6 H94 Q102 6 104 14 L108 36 Q109 42 102 42 H8 Q1 42 2 36 L6 14 Q8 6 16 6 Z" fill="#FF6A2B"/>
      </g>
    </g>
    <text x="55" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#17141C">&lt;/&gt;</text>
    <text x="165" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#17141C">&gt;_</text>
    <text x="275" y="34" text-anchor="middle" font-family="Inter" font-weight="800" font-size="22" fill="#17141C">&nearr;</text>
  </svg>

  <div class="wrap">
    {% if ordered_posts.size > 0 %}
    <div class="section-head">
      <span class="tag">Latest writing</span>
    </div>
    <div class="slabs">
      {% for post in ordered_posts limit:2 %}
        {% include post-card.html post=post %}
      {% endfor %}
    </div>
    {% endif %}
    {% if ordered_posts.size > 0 %}
      {% include subscribe.html %}
    {% else %}
      {% include subscribe.html first=true %}
    {% endif %}
  </div>
</section>

{% include website-jsonld.html %}
{% include person-jsonld.html %}
