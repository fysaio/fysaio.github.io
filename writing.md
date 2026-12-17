---
layout: default
title: Writing
permalink: /writing/
---

{% assign visible_posts = "" | split: "" %}
{% for post in site.posts %}
  {% unless post.title == "First post" or post.content contains "your text here" %}
    {% assign visible_posts = visible_posts | push: post %}
  {% endunless %}
{% endfor %}

<header class="page-head">
  <span class="tag">{{ visible_posts | size }} {% if visible_posts.size == 1 %}POST{% else %}POSTS{% endif %}</span>
  <h1>Writing</h1>
  <p class="page-lead">Short, direct essays on technology, policy and Africa's digital economy. I take a position and say why.</p>
</header>

{% if visible_posts.size == 0 %}
  <div data-reveal>
    {% include subscribe.html heading="Get the first essay in your inbox." %}
  </div>
{% else %}
  {% assign grid_mod = "post-grid--three" %}
  {% if visible_posts.size == 1 %}
    {% assign grid_mod = "post-grid--single" %}
  {% elsif visible_posts.size == 2 %}
    {% assign grid_mod = "post-grid--two" %}
  {% endif %}
  <div class="post-grid {{ grid_mod }}" data-reveal-group>
    {% for post in visible_posts %}
      {% include post-card.html post=post %}
    {% endfor %}
  </div>
{% endif %}
