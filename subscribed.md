---
layout: default
title: "You're on the list"
description: "Subscription confirmed for Praise Oluwafisayo Omosanya's essays on technology, policy, and Africa's digital economy."
permalink: /subscribed/
theme: writing
noindex: true
sitemap: false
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
{% assign latest_post = ordered_posts.first %}

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-100px;top:60px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M60 600 C-20 420 60 240 220 220 C400 200 420 380 300 400 C180 420 190 240 420 150 C640 70 900 110 1100 60"/>
    <path class="b" d="M1250 640 C1400 560 1480 420 1380 330 C1300 260 1190 330 1260 420 C1320 490 1420 450 1440 380" stroke-width="10"/>
  </svg>
  <div class="patch p-a" data-torn style="right:30px;top:-10px;width:260px;height:150px;transform:rotate(-3deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="card">
      <div class="tape" style="right:-34px;top:-10px;transform:rotate(14deg)" aria-hidden="true"></div>
      <span class="tag">Email</span>
      <h1><span class="hl">You're on the list</span></h1>
      <p class="lede">You're confirmed. When I publish a new essay, it lands in your inbox. Until then, read the latest one.</p>
      <div class="actions">
        {% if latest_post %}
          <a class="key primary" href="{{ latest_post.url | relative_url }}">Read the latest essay</a>
        {% else %}
          <a class="key primary" href="{{ '/writing/' | relative_url }}">Read the latest essay</a>
        {% endif %}
      </div>
      <p class="home-links">
        <a href="{{ '/' | relative_url }}">Back to the home page</a>
      </p>
    </div>
  </div>
</main>
