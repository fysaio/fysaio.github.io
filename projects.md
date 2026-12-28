---
layout: default
title: Projects
permalink: /projects/
description: "Open-source software and experiments built in public by Praise Oluwafisayo Omosanya."
theme: projects
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-60px;top:-20px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M-20 420 C120 220 350 280 280 420 C220 530 60 440 160 310 C250 190 470 250 430 370"/>
    <path class="b" d="M1080 540 C1240 690 1440 600 1380 470 C1330 360 1160 430 1240 530 C1300 600 1460 560 1520 500" stroke-width="11"/>
  </svg>
  <div class="patch p-halftone" data-torn style="right:-20px;top:20px;width:280px;height:200px;transform:rotate(4deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-a" data-torn style="left:-30px;top:410px;width:210px;height:150px;transform:rotate(-5deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 210 150">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26" stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="folder">
      <div class="card">
        <div class="tape" style="right:-30px;top:-10px;transform:rotate(12deg)" aria-hidden="true"></div>
        <span class="tag">Code</span>
        <h1><span class="hl">Projects</span></h1>
        <p class="lede">Software and experiments, built in public. Everything is open source on GitHub.</p>
      </div>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<main class="sheet sheet2 pad grid" data-torn-top style="margin-top:0">
  <div class="patch p-c" data-torn style="left:-40px;top:40px;width:260px;height:190px;transform:rotate(-5deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap" style="z-index:3;position:relative">
    {% assign ordered_projects = site.projects | sort: "date" | reverse %}
    {% if ordered_projects.size > 0 %}
    <div class="project-grid">
      {% for project in ordered_projects %}
      {% assign project_updates = site.updates | where: "project", project.slug | sort: "date" | reverse %}
      {% assign latest_update = project_updates | first %}
      <div class="folder">
        <article class="card">
          <span class="sticker{% if forloop.index0 == 1 %} lilac{% endif %}">{{ project.status | default: "ACTIVE" }}</span>
          <span class="tag">Project</span>
          <h2 style="margin-top:16px;font-size:30px">{{ project.title }}</h2>
          <p class="lede" style="margin-top:16px;font-size:18px">{{ project.description }}</p>
          {% if latest_update %}
            <p class="project-meta" style="margin-top:16px">Latest log ({{ latest_update.date | date: "%d %b %Y" }}): {{ latest_update.title }}</p>
          {% endif %}
          <div class="actions">
            <a class="key primary" href="{{ project.url | relative_url }}">View build log &rarr;</a>
            {% if project.repo %}
              <a class="key" href="{{ project.repo }}" target="_blank" rel="noopener">GitHub repo</a>
            {% endif %}
          </div>
        </article>
      </div>
      {% endfor %}
    </div>
    {% endif %}

    <div class="actions" style="margin-top:48px">
      <a class="key" href="https://github.com/fysaio" target="_blank" rel="noopener">See everything on GitHub &rarr;</a>
    </div>
  </div>
</main>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "Projects | Praise Oluwafisayo Omosanya",
  "url": "https://fysaio.github.io/projects/",
  "description": "Open-source software and experiments built in public by Praise Oluwafisayo Omosanya.",
  "author": {
    "@type": "Person",
    "@id": "https://fysaio.github.io/#person",
    "name": "Praise Oluwafisayo Omosanya"
  }
}
</script>
