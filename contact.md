---
layout: default
title: Contact
permalink: /contact/
---

<header class="folder-card page-head">
  <span class="folder-corner folder-corner--tl" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--tr" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--bl" aria-hidden="true"></span>
  <span class="folder-corner folder-corner--br" aria-hidden="true"></span>
  <span class="tape-strip tape-strip--tr" aria-hidden="true"></span>
  <span class="tag">CONTACT</span>
  <h1><mark class="hl-green">Contact</mark></h1>
  <p class="page-lead">If you're building in Africa's digital economy, working on policy, or you think I'm wrong about something I wrote, tell me.</p>
</header>

<div class="hero-actions">
  <a class="keycap keycap--blue" href="https://x.com/fysaio">
    <span class="keycap-face">
      <svg class="btn-icon" viewBox="0 0 24 24" width="15" height="15" fill="currentColor" aria-hidden="true">
        <path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/>
      </svg>
      <span>X DM</span>
    </span>
  </a>
  <a id="contact-email-btn" class="keycap" href="{{ '/contact/' | relative_url }}">
    <span class="keycap-face">
      <svg class="btn-icon" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">
        <rect x="2" y="4" width="20" height="16"/>
        <polyline points="2,6 12,13 22,6"/>
      </svg>
      <span>Email</span>
    </span>
  </a>
</div>
<noscript>
  <p class="contact-note">Enable JavaScript to use the Email link, or message me via X DM.</p>
</noscript>

<script>
(function () {
  var codes = [111,108,117,119,97,102,105,115,97,121,111,56,56,56,56,64,103,109,97,105,108,46,99,111,109];
  var addr = String.fromCharCode.apply(null, codes);
  var btn = document.getElementById("contact-email-btn");
  if (btn) {
    btn.href = "mailto:" + addr;
  }
})();
</script>
