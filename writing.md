---
layout: default
title: Writing
---
{% for post in site.posts %}
<a class="post-row" href="{{ post.url }}">
  <span class="post-date">{{ post.date | date: "%d %b %Y" }}</span>
  <span class="post-title">{{ post.title }}</span>
</a>
{% endfor %}
