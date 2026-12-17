---
layout: default
title: Contact
permalink: /contact/
---

<header class="page-head page-head--plain">
  <span class="tag">CONTACT</span>
  <h1>Contact</h1>
  <p class="page-lead">I want to hear from you on collaboration, critique of my essays, and opportunities.</p>
</header>

<div class="hero-actions">
  <a class="btn-pixel" href="https://x.com/fysaio">X DMs (@fysaio) &rarr;</a>
  <a id="contact-email-btn" class="btn-pixel btn-secondary" href="{{ '/contact/' | relative_url }}">Email</a>
</div>
<noscript>
  <p class="contact-note">Enable JavaScript to reveal the email link, or reach out via X DMs.</p>
</noscript>

<script>
(function () {
  var codes = [111,108,117,119,97,102,105,115,97,121,111,56,56,56,56,64,103,109,97,105,108,46,99,111,109];
  var addr = String.fromCharCode.apply(null, codes);
  var btn = document.getElementById("contact-email-btn");
  if (btn) {
    btn.href = "mailto:" + addr;
    btn.textContent = addr;
  }
})();
</script>
