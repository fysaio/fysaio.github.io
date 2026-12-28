---
layout: default
theme: home
description: "Praise Oluwafisayo Omosanya is a software developer and writer. Open-source projects and essays on technology, policy and Africa's digital economy."
redirect_from:
  - /about/
  - /contact/
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-60px;top:-20px;width:1500px;height:700px;z-index:0;opacity:.82" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
    <path class="a" d="M-20 420 C120 220 350 280 280 420 C220 530 60 440 160 310 C250 190 470 250 430 370"/>
    <path class="b" d="M1080 540 C1240 690 1440 600 1380 470 C1330 360 1160 430 1240 530 C1300 600 1460 560 1520 500" stroke-width="11"/>
  </svg>
  <div class="patch p-halftone" data-torn style="right:-20px;top:24px;width:280px;height:200px;transform:rotate(4deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-a" data-torn style="left:-30px;top:410px;width:210px;height:150px;transform:rotate(-5deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 210 150">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26" stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>

  <div class="wrap hero inner" style="z-index:3">
    <div class="folder">
      <div class="card">
        <div class="tape" style="right:-30px;top:-10px;transform:rotate(12deg)" aria-hidden="true"></div>
        <div class="hero-grid">
          <div>
            <span class="tag">Developer and writer</span>
            <h1>Praise Oluwafisayo <span class="hl">Omosanya</span></h1>
            <p class="lede">Software developer and writer. I build open-source software and write essays on technology, policy and Africa's digital economy.</p>
            <div class="actions">
              <a class="key primary" href="{{ '/writing/' | relative_url }}">Read writing &rarr;</a>
              <a class="key" href="{{ '/projects/' | relative_url }}">Projects</a>
            </div>
          </div>
          <div class="portrait">
            <div class="tape" style="left:50%;top:-14px;width:72px;height:22px;margin-left:-36px;transform:rotate(-2deg)" aria-hidden="true"></div>
            <img src="{{ '/assets/me-ink.png' | relative_url }}" alt="Illustrated portrait of Praise Omosanya" width="280" height="280" fetchpriority="high" decoding="async">
          </div>
        </div>
      </div>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<main class="sheet sheet2 pad grid" data-torn-top style="margin-top:0">
  <div class="patch p-c" data-torn style="right:-40px;top:40px;width:260px;height:190px;transform:rotate(5deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="left:-40px;bottom:140px;width:240px;height:170px;transform:rotate(-4deg);z-index:1" aria-hidden="true"></div>

  <div class="wrap" style="z-index:3;position:relative">
    {% assign latest_project = site.projects | sort: "date" | reverse | first %}
    {% if latest_project %}
    <section class="home-section home-section--first">
      <div class="section-head">
        <h2 class="section-title">Latest project</h2>
        <a class="tag" href="{{ '/projects/' | relative_url }}">All projects &rarr;</a>
      </div>
      {% assign latest_update = site.updates | where: "project", latest_project.slug | sort: "date" | reverse | first %}
      <div class="slabs">
        <a class="slab" href="{{ latest_project.url | relative_url }}">
          <div class="meta">
            <span>{{ latest_project.status | default: "ACTIVE" }}</span>
            {% if latest_update %}<span>{{ latest_update.date | date: "%d %b %Y" | upcase }}</span>{% endif %}
          </div>
          <b>{{ latest_project.title }}</b>
          <p>{{ latest_project.description }}</p>
          {% if latest_update %}
            <p class="project-meta">Latest update: {{ latest_update.title }}</p>
          {% endif %}
          <span class="go">View project &rarr;</span>
        </a>
      </div>
    </section>
    {% endif %}

    {% assign ordered_posts = site.posts | sort: "title" | reverse | sort: "date" | reverse %}
    {% if ordered_posts.size > 0 %}
    <section class="home-section">
      <div class="section-head">
        <h2 class="section-title">Latest writing</h2>
        <a class="tag" href="{{ '/writing/' | relative_url }}">All essays &rarr;</a>
      </div>
      <div class="slabs">
        {% for post in ordered_posts limit: 2 %}
          {% include post-card.html post=post %}
        {% endfor %}
      </div>
    </section>
    {% endif %}

    <section class="home-section" id="about">
      <div class="section-head">
        <h2 class="section-title">About</h2>
      </div>
      <div class="folder">
        <div class="card">
          <div class="tape" style="right:-30px;top:-10px;transform:rotate(12deg)" aria-hidden="true"></div>
          <span class="tag">Profile</span>
          <p style="margin-top:16px">I'm Praise Oluwafisayo Omosanya, a software developer and writer. Most people call me Praise, and friends call me Fisayo.</p>
          <p style="margin-top:16px">I build open-source software in public and write essays on technology, policy, leadership and Africa's digital economy. This site is where the code and the notes live.</p>
          <p style="margin-top:16px">You can read my <a href="{{ '/writing/' | relative_url }}">essays on technology and policy</a>, browse my <a href="{{ '/projects/' | relative_url }}">open-source projects</a>, or follow my work on <a href="https://x.com/fysaio">X</a>, <a href="https://github.com/fysaio">GitHub</a> and <a href="https://www.instagram.com/fysaioo/">Instagram</a>.</p>
        </div>
      </div>
    </section>

    <section class="home-section" id="off-the-clock">
      <div class="section-head">
        <h2 class="section-title">Off the clock</h2>
      </div>
      <div class="clock-grid">
        <div class="clock-card">
          <span class="tag">Music</span>
          <p>I love jazz, and I have a soft spot for old Nigerian music.</p>
        </div>
        <div class="clock-card">
          <span class="tag">Racing</span>
          <p>I love motorsport and I love fast cars.</p>
        </div>
        <div class="clock-card">
          <span class="tag">Film</span>
          <p>African cinema runs deep for me: Kunle Afolayan, Kemi Adetiba, Tunde Kelani, Mati Diop, Abderrahmane Sissako, Youssef Chahine. I also follow Nolan, Villeneuve and Fincher. A good film and good food is how I unwind after a long month.</p>
        </div>
        <div class="clock-card">
          <span class="tag">Travel and talk</span>
          <p>I love travelling, spending time in new places and meeting new people, and talking about tech, life, philosophy, love and policy for as long as the conversation lasts.</p>
        </div>
      </div>
    </section>

    <section class="home-section" id="subscribe">
      {% include subscribe.html %}
    </section>

    <section class="home-section" id="contact">
      <div class="section-head">
        <h2 class="section-title">Contact</h2>
      </div>
      <p class="lede" style="margin-bottom:24px">Building something in Africa? Working on policy? Think I'm wrong? Find me wherever you already are. I read everything.</p>
      <div class="plate">
        <span class="plate-screw plate-screw--tl" aria-hidden="true"></span>
        <span class="plate-screw plate-screw--tr" aria-hidden="true"></span>
        <span class="plate-screw plate-screw--bl" aria-hidden="true"></span>
        <span class="plate-screw plate-screw--br" aria-hidden="true"></span>
        <a class="key icon" href="https://x.com/fysaio" aria-label="X (@fysaio)" title="X (@fysaio)">{% include icons.html name="x" %}</a>
        <a class="key icon" href="https://github.com/fysaio" aria-label="GitHub (fysaio)" title="GitHub (fysaio)">{% include icons.html name="github" %}</a>
        <a class="key icon" href="https://www.instagram.com/fysaioo/" aria-label="Instagram (@fysaioo)" title="Instagram (@fysaioo)">{% include icons.html name="instagram" %}</a>
        <a class="key icon" href="https://discord.com/users/1378437600699879596" aria-label="Discord (fysaio)" title="Discord (fysaio)">{% include icons.html name="discord" %}</a>
        <a class="key icon primary" href="#contact" data-email-link aria-label="Email Praise Omosanya" title="Email Praise Omosanya">{% include icons.html name="mail" %}</a>
      </div>
    </section>
  </div>
</main>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebSite",
  "name": "Praise Oluwafisayo Omosanya",
  "alternateName": ["Praise Omosanya", "Fisayo Omosanya"],
  "url": "https://fysaio.github.io/"
}
</script>
{% include person-jsonld.html %}
