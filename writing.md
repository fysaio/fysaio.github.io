---
layout: default
title: Writing
permalink: /writing/
description: "Short, direct essays by Praise Omosanya on technology, policy, and Africa's digital economy. Clear positions and arguments."
theme: writing
---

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

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-100px;top:60px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M60 600 C-20 420 60 240 220 220 C400 200 420 380 300 400 C180 420 190 240 420 150 C640 70 900 110 1100 60"/>
    <path class="b" d="M1250 640 C1400 560 1480 420 1380 330 C1300 260 1190 330 1260 420 C1320 490 1420 450 1440 380" stroke-width="10"/>
  </svg>
  <div class="patch p-a" data-torn style="right:30px;top:-10px;width:260px;height:150px;transform:rotate(-3deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-cream" data-torn style="left:-20px;top:380px;width:200px;height:140px;transform:rotate(3deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 200 140">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26 " stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="card">
      <div class="tape" style="right:-34px;top:-10px;transform:rotate(14deg)" aria-hidden="true"></div>
      <span class="tag">Essays</span>
      <h1><span class="hl">Writing</span></h1>
      <p class="lede">Short, direct essays on technology, policy and Africa's digital economy. I take a position and say why.</p>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<section class="sheet sheet2 pad" data-torn-top>
  <div class="patch p-a" data-torn style="right:-40px;bottom:20px;width:320px;height:260px;transform:rotate(-6deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="left:-60px;bottom:-30px;width:250px;height:180px;transform:rotate(5deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap">
    {% if ordered_posts.size == 0 %}
      {% include subscribe.html heading="Get the first essay in your inbox." first=true %}
    {% else %}
      <div class="slabs">
        {% for post in ordered_posts %}
          {% include post-card.html post=post %}
        {% endfor %}
      </div>
      {% include subscribe.html %}
    {% endif %}
  </div>
</section>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Blog",
  "name": "Writing | Praise Oluwafisayo Omosanya",
  "description": {{ page.description | jsonify }},
  "url": "https://fysaio.github.io/writing/",
  "author": {
    "@type": "Person",
    "@id": "https://fysaio.github.io/#person",
    "name": "Praise Oluwafisayo Omosanya"
  },
  "blogPost": [
    {% for post in ordered_posts %}
    {
      "@type": "BlogPosting",
      "headline": {{ post.title | jsonify }},
      "datePublished": "{{ post.date | date_to_xmlschema }}",
      "url": "{{ post.url | absolute_url }}"
    }{% unless forloop.last %},{% endunless %}
    {% endfor %}
  ]
}
</script>
