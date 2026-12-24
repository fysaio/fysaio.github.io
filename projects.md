---
layout: default
title: Projects
permalink: /projects/
description: "Open-source software and public experiments by Praise Oluwafisayo Omosanya. Browse active repositories and tools on GitHub."
theme: projects
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-80px;top:10px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M1380 90 C1200 -20 980 60 1060 200 C1130 320 1320 240 1240 140 C1170 60 900 140 700 90"/>
    <path class="b" d="M80 660 C-10 520 80 400 200 440 C320 480 260 600 160 580" stroke-width="10"/>
  </svg>
  <div class="patch p-halftone" data-torn style="left:-20px;top:40px;width:260px;height:190px;transform:rotate(-4deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="right:-10px;top:400px;width:200px;height:150px;transform:rotate(5deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="card">
      <div class="tape" style="right:-34px;top:-10px;transform:rotate(14deg)" aria-hidden="true"></div>
      <span class="tag">Open source</span>
      <h1><span class="hl">Projects</span></h1>
      <p class="lede">Software and experiments, built in public. Everything is open source on GitHub.</p>
      <div class="actions">
        <a class="key primary" href="https://github.com/fysaio">See everything on GitHub &rarr;</a>
      </div>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<section class="sheet sheet2 pad" data-torn-top>
  <div class="patch p-a" data-torn style="right:-40px;top:60px;width:300px;height:240px;transform:rotate(4deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-c" data-torn style="left:-50px;bottom:10px;width:280px;height:200px;transform:rotate(-5deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 280 200">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26 " stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="wrap">
    {% include subscribe.html first=true %}
  </div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "Projects | Praise Oluwafisayo Omosanya",
  "description": {{ page.description | jsonify }},
  "url": "https://fysaio.github.io/projects/",
  "author": {
    "@type": "Person",
    "@id": "https://fysaio.github.io/#person",
    "name": "Praise Oluwafisayo Omosanya"
  }
}
</script>
