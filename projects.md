---
layout: default
title: Projects
permalink: /projects/
hero: green
description: "Open-source projects by Fisayo Omosanya, with what they can do and the essays behind them."
---
{% assign projects_sorted = site.projects | sort: "date" | reverse %}
<section class="sec c-green hero-sec">
  <div class="deco" aria-hidden="true"><div class="patch" data-torn style="right:-40px;top:90px;width:260px;height:190px;background-color:var(--yellow);transform:rotate(4deg)"></div></div>
  <div class="wrap" style="padding-top:var(--s7);padding-bottom:var(--s8)">
    <span class="tag">Projects</span>
    <h1 style="margin-top:var(--s4);max-width:14ch">Things I'm building</h1>
    <p class="lede">Each one has a story. The essay explains why. The code lives on GitHub.</p>
  </div>
</section>

<section class="sec c-blue torn">
  <div class="wrap">
    {% for project in projects_sorted %}
    {% assign essay = site.posts | where: "project", project.slug | first %}
    <article class="project folder">
      <i class="sheet2"></i>
      <div class="back">
        <div class="proj-head">
          <div>
            <span class="sticker">{{ project.status }}</span>
            <h2 style="margin-top:var(--s3)">{{ project.title }}</h2>
            <p class="lede" style="margin-top:var(--s2)">{{ project.tagline }}</p>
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
          <span class="meta">From the essay &middot; {{ essay.date | date: "%d %b %Y" }}</span>
          <h3>{{ essay.title | escape }}</h3>
          <p>{{ essay.description | default: essay.excerpt | strip_html | truncatewords: 32 }}</p>
          <span class="key go sm" aria-hidden="true"><span>Continue reading {% include icons.html name="arrow-right" px="16" %}</span></span>
        </a>
        {% endif %}
      </div>
    </article>
    {% endfor %}
  </div>
</section>
