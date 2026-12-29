---
layout: default
title: "Fisayo Omosanya | Software, policy, Africa"
hero: yellow
description: "Fisayo Omosanya, also known as Praise Omosanya (Praise Oluwafisayo Omosanya), is a software developer and writer from Nigeria."
---
{% include visible-posts.html %}
{% assign latest_project = site.projects | sort: "date" | reverse | first %}

<section class="sec c-yellow hero-sec">
  <div class="deco" aria-hidden="true">
    <svg style="left:-120px;top:40px;width:520px" viewBox="0 0 560 400" fill="none" stroke="#6B2FD0" stroke-width="14" stroke-linecap="round"><path d="M60 330C-30 220 30 80 150 60c110-18 160 60 90 120S60 260 120 140"/></svg>
    <div class="patch dots" data-torn style="right:-30px;top:10px;width:300px;height:210px;background-color:var(--sky);transform:rotate(3deg)"></div>
    <div class="patch" data-torn style="left:-30px;bottom:20px;width:200px;height:130px;background-color:var(--cream);transform:rotate(-4deg)"></div>
  </div>
  <div class="wrap">
    <div class="card">
      <div class="tape" style="right:-28px;top:20px;transform:rotate(14deg)" aria-hidden="true"></div>
      <div class="hero-grid">
        <div>
          <h1>Fisayo Omosanya</h1>
          <p class="lede">I build open-source software and write about technology, policy and Africa's digital economy.</p>
          <div class="actions">
            <a class="key go" href="{{ '/writing/' | relative_url }}"><span>Read my writing {% include icons.html name="arrow-right" px="18" %}</span></a>
            <a class="key" href="{{ '/projects/' | relative_url }}"><span>See projects</span></a>
          </div>
        </div>
        <div class="portrait">
          <div class="tape" style="left:50%;top:-18px;margin-left:-55px;transform:rotate(-5deg)" aria-hidden="true"></div>
          <img src="{{ '/assets/me-ink.png' | relative_url }}" alt="Illustrated portrait of Fisayo Omosanya" width="240" height="306" fetchpriority="high">
        </div>
      </div>
    </div>
  </div>
</section>

{% if latest_project %}
<section class="sec c-blue torn">
  <div class="deco" aria-hidden="true">
    <svg style="left:-80px;top:20px;width:360px" viewBox="0 0 360 240" fill="none" stroke="#8DB4F4" stroke-width="12" stroke-linecap="round"><path d="M20 180C80 40 200 40 230 130s100 40 120-50"/></svg>
    <div class="patch" data-torn style="right:-60px;bottom:-30px;width:280px;height:200px;background-color:var(--yellow);transform:rotate(-6deg)"></div>
  </div>
  <div class="wrap">
    <div class="head"><h2 style="color:var(--cream)">Latest project</h2><a class="key sm" href="{{ '/projects/' | relative_url }}"><span>All projects {% include icons.html name="arrow-right" px="16" %}</span></a></div>
    <div class="card proj-head-inline">
      <div style="display:flex;flex-direction:column;gap:var(--s2);align-items:flex-start">
        <span class="sticker">{{ latest_project.status }}</span>
        <h3 style="font-size:36px;letter-spacing:-.03em;font-weight:800;line-height:1">{{ latest_project.title }}</h3>
        <p style="color:var(--ink2);max-width:34em">{{ latest_project.tagline }}</p>
      </div>
      <a class="key go" href="{{ '/projects/' | relative_url }}"><span>See the project {% include icons.html name="arrow-right" px="18" %}</span></a>
    </div>
  </div>
</section>
{% endif %}

{% if ordered_posts.size > 0 %}
<section class="sec c-purple torn">
  <div class="deco" aria-hidden="true">
    <svg style="right:-60px;top:10px;width:380px" viewBox="0 0 380 260" fill="none" stroke="#6B2FD0" stroke-width="12" stroke-linecap="round"><path d="M40 210C100 60 220 50 250 140s90 50 110-40"/></svg>
    <div class="patch" data-torn style="left:-40px;bottom:-20px;width:240px;height:160px;background-color:var(--yellow);transform:rotate(4deg)"></div>
  </div>
  <div class="wrap">
    <div class="head"><h2>Latest writing</h2><a class="key sm" href="{{ '/writing/' | relative_url }}"><span>All writing {% include icons.html name="arrow-right" px="16" %}</span></a></div>
    <div class="grid2">
      {% for post in ordered_posts limit:2 %}{% include post-card.html post=post %}{% endfor %}
    </div>
  </div>
</section>
{% endif %}

<section class="sec c-mint torn" id="about">
  <div class="deco" aria-hidden="true">
    <svg style="left:-70px;top:30px;width:340px" viewBox="0 0 340 260" fill="none" stroke="#17141C" stroke-opacity=".16" stroke-width="12" stroke-linecap="round"><path d="M30 220C80 70 190 40 230 140s80 50 100-30"/></svg>
    <div class="patch" data-torn style="right:-40px;top:20px;width:240px;height:170px;background-color:var(--yellow);transform:rotate(-5deg)"></div>
    <div class="patch dots" data-torn style="left:-40px;bottom:-20px;width:220px;height:150px;background-color:var(--sky);transform:rotate(4deg)"></div>
  </div>
  <div class="wrap">
    <div class="card about">
      <h2>The person behind the writing</h2>
      <p>I'm Fisayo Omosanya, a software developer and writer from Nigeria. My full name is Praise Oluwafisayo Omosanya. Some people know me as Praise, others as Fisayo. Same person.</p>
      <p>I build open-source software in public and write about technology, policy, leadership and Africa's digital economy. This site is where the work and the thinking live.</p>
      <p>Music runs through everything I do. Jazz and blues first. Then African soul and indigenous African sounds: juju, highlife, Fuji. And Afrobeats, always.</p>
      <p>I love film, and African cinema runs deep for me: Kunle Afolayan, Kemi Adetiba, Tunde Kelani, Mati Diop, Abderrahmane Sissako, Youssef Chahine. I also follow Nolan, Villeneuve and Fincher. A good film and good food is how I switch off after a long month.</p>
      <p>I love motorsport and fast cars. I love travelling, new places and new people, and a long conversation about tech, life, philosophy, love and policy that lasts as long as it wants to.</p>
    </div>
  </div>
</section>

<section class="sec c-yellow torn">
  <div class="deco" aria-hidden="true">
    <svg style="right:-70px;bottom:10px;width:360px" viewBox="0 0 360 240" fill="none" stroke="#6B2FD0" stroke-width="12" stroke-linecap="round"><path d="M30 190C90 50 200 40 240 130s80 50 100-40"/></svg>
    <div class="patch dots" data-torn style="left:-40px;top:20px;width:220px;height:150px;background-color:var(--sky);transform:rotate(-4deg)"></div>
  </div>
  <div class="wrap" style="max-width:760px">
    <div class="card">{% include subscribe.html %}</div>
  </div>
</section>

<section class="sec c-pink torn" id="contact">
  <div class="deco" aria-hidden="true">
    <svg style="right:-50px;top:20px;width:360px" viewBox="0 0 360 240" fill="none" stroke="#6B2FD0" stroke-width="12" stroke-linecap="round"><path d="M20 180C90 40 190 50 230 140s80 40 110-50"/></svg>
    <div class="patch" data-torn style="right:-40px;bottom:-30px;width:240px;height:160px;background-color:var(--yellow);transform:rotate(5deg)"></div>
  </div>
  <div class="wrap">
    <h2>Say hello</h2>
    <p class="lede">Building something in Africa? Working on policy? Think I'm wrong? Find me where you already are.</p>
    <div style="margin-top:var(--s3)">
      <div class="plate">
        <i></i><i></i><i></i><i></i>
        <a class="key ico sm" href="https://x.com/fysaio" aria-label="X on x.com/fysaio" title="X" rel="me"><span>{% include icons.html name="x" px="22" %}</span></a>
        <a class="key ico sm" href="https://github.com/fysaio" aria-label="GitHub" title="GitHub" rel="me"><span>{% include icons.html name="github" px="22" %}</span></a>
        <a class="key ico sm" href="https://www.instagram.com/fysaioo/" aria-label="Instagram" title="Instagram" rel="me"><span>{% include icons.html name="instagram" px="22" %}</span></a>
        <a class="key ico sm" href="https://discord.com/users/1378437600699879596" aria-label="Discord" title="Discord" rel="me"><span>{% include icons.html name="discord" px="22" %}</span></a>
        <a class="key ico sm go" data-email-link href="#contact" aria-label="Email Fisayo" title="Email"><span>{% include icons.html name="mail" px="22" %}</span></a>
      </div>
    </div>
  </div>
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
