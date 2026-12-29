---
layout: default
title: Writing
permalink: /writing/
hero: purple
description: "Writing by Fisayo Omosanya on technology, leadership, policy and Africa's digital economy."
---
{% include visible-posts.html %}
<section class="sec c-purple hero-sec">
  <div class="deco" aria-hidden="true">
    <svg style="right:-90px;top:-10px;width:320px" viewBox="0 0 360 240" fill="none" stroke="#6B2FD0" stroke-width="12" stroke-linecap="round"><path d="M30 190C90 50 200 40 240 130s80 50 100-40"/></svg>
    <div class="patch dots" data-torn style="right:-110px;bottom:-30px;width:240px;height:160px;background-color:var(--sky);transform:rotate(-4deg)"></div>
  </div>
  <div class="wrap">
    <h1 style="max-width:12ch"><span class="hl">Writing</span></h1>
    <p class="lede">On technology, policy, leadership and Africa's digital economy.</p>
  </div>
</section>
<section class="sec c-pink torn">
  <div class="deco" aria-hidden="true">
    <svg style="left:-70px;top:30px;width:340px" viewBox="0 0 340 260" fill="none" stroke="#6B2FD0" stroke-width="12" stroke-linecap="round"><path d="M30 220C80 70 190 40 230 140s80 50 100-30"/></svg>
    <div class="patch" data-torn style="right:-40px;top:20px;width:240px;height:170px;background-color:var(--yellow);transform:rotate(5deg)"></div>
    <div class="patch" data-torn style="left:-40px;bottom:-20px;width:220px;height:150px;background-color:var(--mint);transform:rotate(-4deg)"></div>
  </div>
  <div class="wrap">
    {% if ordered_posts.size > 0 %}
    <div class="grid2">{% for post in ordered_posts %}{% include post-card.html post=post %}{% endfor %}</div>
    {% endif %}
    <div class="card" style="margin-top:var(--s5);max-width:760px">
      {% include subscribe.html %}
    </div>
  </div>
</section>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Blog",
  "name": "Writing | Fisayo Omosanya",
  "url": "https://fysaio.github.io/writing/",
  "description": "On technology, policy, leadership and Africa's digital economy.",
  "author": {"@id": "https://fysaio.github.io/#person"}
}
</script>
