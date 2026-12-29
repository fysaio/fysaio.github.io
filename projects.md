---
layout: default
title: Projects
permalink: /projects/
hero: green
description: "Open-source projects by Fisayo Omosanya, with what they can do and the writing behind them."
---
{% assign projects_sorted = site.projects | sort: "date" | reverse %}
<section class="sec c-green hero-sec">
  <div class="deco" aria-hidden="true">
    <svg style="right:-90px;top:-10px;width:320px" viewBox="0 0 360 240" fill="none" stroke="#2B63E8" stroke-width="12" stroke-linecap="round"><path d="M30 190C90 50 200 40 240 130s80 50 100-40"/></svg>
    <div class="patch" data-torn style="right:-110px;bottom:-30px;width:240px;height:160px;background-color:var(--yellow);transform:rotate(4deg)"></div>
  </div>
  <div class="wrap">
    <h1 style="max-width:14ch">Things I'm building</h1>
    <p class="lede">Each one has a story. The writing explains why. The code lives on GitHub.</p>
  </div>
</section>

<section class="sec c-blue torn">
  <div class="deco" aria-hidden="true">
    <svg style="left:-70px;top:30px;width:340px" viewBox="0 0 340 260" fill="none" stroke="#8DB4F4" stroke-width="12" stroke-linecap="round"><path d="M30 220C80 70 190 40 230 140s80 50 100-30"/></svg>
    <div class="patch" data-torn style="right:-40px;bottom:-20px;width:240px;height:170px;background-color:var(--yellow);transform:rotate(-5deg)"></div>
  </div>
  <div class="wrap">
    {% for project in projects_sorted %}
    {% assign essay = site.posts | where: "project", project.slug | first %}
    <article class="project card">
      <div class="proj-head">
        <div>
          <span class="sticker">{{ project.status }}</span>
          <h2 style="margin-top:var(--s2)">{{ project.title }}</h2>
          <p class="lede" style="margin-top:var(--s1)">{{ project.tagline }}</p>
        </div>
        <div class="keys"><a class="key go" href="{{ project.repo }}" rel="noopener"><span>View on GitHub {% include icons.html name="arrow-right" px="18" %}</span></a></div>
      </div>

      <div class="shots">
        {% if project.terminal %}
        <div class="term">
          <div class="bar"><i></i><i></i><i></i><b>terminal</b></div>
          <pre>{{ project.terminal | escape }}</pre>
        </div>
        {% endif %}
        {% for shot in project.screenshots %}
        <figure class="shot">
          <div class="bar"><i></i><i></i><i></i></div>
          <img src="{{ shot.src | relative_url }}" alt="{{ shot.caption | escape }}" loading="lazy">
          <figcaption>{{ shot.caption }}</figcaption>
        </figure>
        {% endfor %}
      </div>

      {% if project.capabilities %}
      <ul class="chips">{% for c in project.capabilities %}<li>{{ c }}</li>{% endfor %}</ul>
      {% endif %}

      {% if essay %}
      <a class="teaser" href="{{ essay.url | relative_url }}">
        <span class="meta">From the writing &middot; {{ essay.date | date: "%d %b %Y" }}</span>
        <h3>{{ essay.title | escape }}</h3>
        <p>{{ essay.description | default: essay.excerpt | strip_html | truncatewords: 32 }}</p>
        <span class="key go sm" aria-hidden="true"><span>Continue reading {% include icons.html name="arrow-right" px="16" %}</span></span>
      </a>
      {% endif %}
    </article>
    {% endfor %}
  </div>
</section>
