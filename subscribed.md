---
layout: default
title: "You're on the list"
permalink: /subscribed/
hero: yellow
description: "Subscription confirmed for Fisayo Omosanya's essays on technology, policy and Africa's digital economy."
noindex: true
sitemap: false
---
{% include visible-posts.html %}
{% assign latest_post = ordered_posts.first %}
<section class="sec c-yellow hero-sec">
  <div class="wrap" style="padding-top:var(--s7);padding-bottom:var(--s9)">
    <div class="folder" style="max-width:760px">
      <i class="sheet2"></i>
      <div class="back">
        <span class="tag">Email</span>
        <h1 style="margin-top:var(--s4);max-width:12ch"><span class="hl">You're on the list</span></h1>
        <p class="lede">You're confirmed. When I publish a new essay, it lands in your inbox. Until then, read the latest one.</p>
        <div class="actions">
          {% if latest_post %}<a class="key go" href="{{ latest_post.url | relative_url }}"><span>Read the latest essay {% include icons.html name="arrow-right" px="18" %}</span></a>{% endif %}
          <a class="key" href="{{ '/' | relative_url }}"><span>Home</span></a>
        </div>
      </div>
    </div>
  </div>
</section>
