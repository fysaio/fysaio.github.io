---
layout: default
title: "You're on the list"
permalink: /subscribed/
hero: yellow
description: "Subscription confirmed for Fisayo Omosanya's writing on technology, policy and Africa's digital economy."
noindex: true
sitemap: false
---
{% include visible-posts.html %}
{% assign latest_post = ordered_posts.first %}
<section class="sec c-yellow hero-sec">
  <div class="deco" aria-hidden="true">
    <svg style="left:-100px;top:30px;width:460px" viewBox="0 0 560 400" fill="none" stroke="#6B2FD0" stroke-width="14" stroke-linecap="round"><path d="M60 330C-30 220 30 80 150 60c110-18 160 60 90 120S60 260 120 140"/></svg>
    <div class="patch dots" data-torn style="right:-30px;top:10px;width:260px;height:180px;background-color:var(--sky);transform:rotate(3deg)"></div>
  </div>
  <div class="wrap">
    <div class="card" style="max-width:760px">
      <h1 style="max-width:12ch"><span class="hl">You're on the list</span></h1>
      <p class="lede">You're confirmed. When I publish new writing, it lands in your inbox. Until then, read the latest piece.</p>
      <div class="actions">
        {% if latest_post %}<a class="key go" href="{{ latest_post.url | relative_url }}"><span>Read the latest writing {% include icons.html name="arrow-right" px="18" %}</span></a>{% endif %}
        <a class="key" href="{{ '/' | relative_url }}"><span>Home</span></a>
      </div>
    </div>
  </div>
</section>
