---
layout: default
title: Writing
permalink: /writing/
hero: purple
description: "Essays by Fisayo Omosanya on technology, leadership, policy and Africa's digital economy."
---
{% include visible-posts.html %}
<section class="sec c-purple hero-sec">
  <div class="deco" aria-hidden="true"><div class="patch dots" data-torn style="left:-30px;top:30px;width:270px;height:190px;background-color:var(--sky);transform:rotate(-4deg)"></div></div>
  <div class="wrap" style="padding-top:var(--s7);padding-bottom:var(--s8)">
    <span class="tag" style="background:var(--yellow)">Essays</span>
    <h1 style="margin-top:var(--s4);max-width:12ch"><span class="hl">Writing</span></h1>
    <p class="lede">Short, direct essays on technology, policy and Africa's digital economy.</p>
  </div>
</section>
<section class="sec c-pink torn">
  <div class="wrap">
    {% if ordered_posts.size > 0 %}
    <div class="grid2">{% for post in ordered_posts %}{% include post-card.html post=post %}{% endfor %}</div>
    {% endif %}
    <div class="folder" style="margin-top:var(--s8);max-width:760px">
      <i class="sheet2"></i>
      <div class="back">{% include subscribe.html heading="Get the next essay in your inbox" %}</div>
    </div>
  </div>
</section>
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Blog",
  "name": "Writing | Fisayo Omosanya",
  "url": "https://fysaio.github.io/writing/",
  "description": "Short, direct essays on technology, policy and Africa's digital economy.",
  "author": {"@id": "https://fysaio.github.io/#person"}
}
</script>
