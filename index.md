---
layout: default
---

<section class="hero">
  <div class="hero-text">
    <span class="tag">TECHNOLOGIST</span>
    <h1>Praise Oluwafisayo Omosanya</h1>
    <p class="hero-bio">Nigerian technologist building open-source software in public and writing about policy, systems, and where Africa's digital economy should go.</p>
    <div class="hero-actions">
      <a class="btn-pixel" href="{{ '/writing/' | relative_url }}">Read writing &rarr;</a>
      <a class="btn-pixel btn-secondary" href="{{ '/projects/' | relative_url }}">Projects</a>
    </div>
  </div>
  <div class="hero-media">
    <img class="portrait" src="{{ '/assets/me.png' | relative_url }}" alt="Praise Oluwafisayo Omosanya">
  </div>
</section>

{% assign visible_posts = "" | split: "" %}
{% for post in site.posts %}
  {% unless post.title == "First post" or post.content contains "your text here" %}
    {% assign visible_posts = visible_posts | push: post %}
  {% endunless %}
{% endfor %}

<section class="section">
  <div class="section-head">
    <h2 class="section-label">Latest writing</h2>
    <a class="section-more" href="{{ '/writing/' | relative_url }}">All writing &rarr;</a>
  </div>
  {% if visible_posts.size == 0 %}
    <div class="empty-card">
      <div class="empty-card-art" aria-hidden="true"></div>
      <div class="empty-card-body">
        <h3>First essays in progress</h3>
        <p>Notes and essays on Africa's digital economy will appear here soon.</p>
      </div>
    </div>
  {% else %}
    {% assign grid_mod = "post-grid--three" %}
    {% if visible_posts.size == 1 %}
      {% assign grid_mod = "post-grid--single" %}
    {% elsif visible_posts.size == 2 %}
      {% assign grid_mod = "post-grid--two" %}
    {% endif %}
    <div class="post-grid {{ grid_mod }}">
      {% for post in visible_posts limit:3 %}
        {% include post-card.html post=post %}
      {% endfor %}
    </div>
  {% endif %}
</section>

{% include subscribe.html %}
