---
layout: default
title: Writing
---
<h1>Writing</h1>
{% for post in site.posts %}
<a class="wr-row" href="{{ post.url }}">
  <span class="wr-date">{{ post.date | date: "%d %b %Y" }}</span>
  <span class="wr-title">{{ post.title }}</span>
</a>
{% endfor %}
