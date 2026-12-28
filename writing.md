---
layout: default
title: Writing
permalink: /writing/
description: "Essays by Praise Oluwafisayo Omosanya on technology, leadership, policy and Africa's digital economy."
theme: writing
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-60px;top:-20px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M-20 500 C180 300 320 560 480 340 C580 200 700 440 600 540"/>
    <path class="b" d="M1080 560 C1240 680 1440 580 1380 460 C1330 350 1150 420 1230 520 C1290 600 1450 560 1510 510" stroke-width="10"/>
  </svg>
  <div class="patch p-halftone" data-torn style="left:-30px;top:30px;width:270px;height:190px;transform:rotate(-4deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="right:-20px;top:400px;width:210px;height:150px;transform:rotate(5deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 210 150">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26" stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="folder">
      <div class="card">
        <div class="tape" style="right:-30px;top:-10px;transform:rotate(12deg)" aria-hidden="true"></div>
        <span class="tag">Essays</span>
        <h1><span class="hl">Writing</span></h1>
        <p class="lede">Short, direct essays on technology, policy and Africa's digital economy. I take a position and say why.</p>
      </div>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<main class="sheet sheet2 pad grid" data-torn-top style="margin-top:0">
  <div class="patch p-c" data-torn style="right:-40px;top:40px;width:260px;height:190px;transform:rotate(5deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap" style="z-index:3;position:relative">
    {% assign ordered_posts = site.posts | sort: "title" | reverse | sort: "date" | reverse %}
    {% if ordered_posts.size > 0 %}
    <div class="slabs">
      {% for post in ordered_posts %}
        {% include post-card.html post=post %}
      {% endfor %}
    </div>
    {% endif %}

    <section class="home-section">
      {% include subscribe.html heading="Get the first essay in your inbox." %}
    </section>
  </div>
</main>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Blog",
  "name": "Writing | Praise Oluwafisayo Omosanya",
  "url": "https://fysaio.github.io/writing/",
  "description": "Short, direct essays on technology, policy and Africa's digital economy.",
  "author": {
    "@type": "Person",
    "@id": "https://fysaio.github.io/#person",
    "name": "Praise Oluwafisayo Omosanya"
  }
}
</script>
