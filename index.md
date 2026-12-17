---
layout: default
---

<div class="hero">
  <div class="hero-text">
    <span class="tag">TECHNOLOGIST</span>
    <h1>Praise Oluwafisayo Omosanya</h1>
    <p>Building in public and writing about where Africa's digital economy should go.</p>
  </div>
  <img class="portrait" src="/assets/me.png" alt="Praise Oluwafisayo Omosanya">
</div>

<div class="cards">
  <a class="card" href="/projects/"><div class="art"></div><h2>Projects</h2><p>The things I've built, in public.</p></a>
  <a class="card" href="/writing/"><div class="art"></div><h2>Writing</h2><p>Notes and essays on Africa's digital economy.</p></a>
</div>

<div class="section-label">About</div>
<p class="intro">I'm a Nigerian technologist. I build software, I write about how Africa's digital economy should be run, and I do both in public. This site is where the code, the notes and the plans live.</p>

<div class="section-label">What I'm doing now</div>
<div class="steps">
  <div class="step"><div class="big-number">01</div><h3>Reading</h3><p>A 30-step study plan on Africa's digital economy. Every step ends with something I write.</p></div>
  <div class="step"><div class="big-number">02</div><h3>Building</h3><p>Open source projects, built in public.</p></div>
  <div class="step"><div class="big-number">03</div><h3>Writing</h3><p>Notes and essays on policy, systems and where the digital economy is going.</p></div>
</div>

<div class="section-label">Latest writing</div>
{% for post in site.posts limit:3 %}
<a class="snippet" href="{{ post.url }}">
  <span class="snippet-date">{{ post.date | date: "%d %b %Y" }}</span><br>
  <span class="snippet-title">{{ post.title }}</span>
  <p>{{ post.description | default: post.excerpt | strip_html | truncatewords: 28 }}</p>
</a>
{% endfor %}
<a class="more" href="/writing/">All writing &rarr;</a>

<div class="section-label">Elsewhere</div>
<div class="elsewhere">
  <a href="https://x.com/fysaio">X @fysaio</a>
  <a href="https://github.com/fysaio">GitHub</a>
  <a href="/feed.xml">RSS</a>
</div>

{% include subscribe.html %}
