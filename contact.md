---
layout: default
title: Contact
permalink: /contact/
description: "Contact Praise Omosanya for collaboration, opportunities, or feedback on essays about software, policy, and Africa's digital economy."
theme: contact
---

<main class="sheet" style="overflow:hidden">
  <svg class="scribble" style="left:-60px;top:-20px;width:1500px;height:700px;z-index:0" viewBox="0 0 1500 700" fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" filter="url(#crayon)" aria-hidden="true">
    <path class="a" d="M1400 560 C1240 700 1000 640 1060 500 C1120 380 1300 440 1230 540 C1170 620 900 560 760 640"/>
    <path class="b" d="M40 100 C140 -10 340 20 320 140 C300 250 100 230 150 130" stroke-width="10"/>
  </svg>
  <div class="patch p-halftone" data-torn style="right:-20px;top:20px;width:280px;height:200px;transform:rotate(3deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="left:-30px;top:420px;width:210px;height:150px;transform:rotate(-4deg);z-index:1" aria-hidden="true">
    <svg class="hatch" width="100%" height="100%" viewBox="0 0 210 150">
      <path d="M34 56 l12 -26 M66 56 l12 -26 M98 56 l12 -26 M130 56 l12 -26 M162 56 l12 -26 M28 94 l12 -26 M60 94 l12 -26 M92 94 l12 -26 M124 94 l12 -26 M156 94 l12 -26 M22 132 l12 -26 M54 132 l12 -26 M86 132 l12 -26 M118 132 l12 -26 M150 132 l12 -26 " stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
  <div class="wrap hero inner" style="z-index:3">
    <div class="card">
      <div class="tape" style="right:-34px;top:-10px;transform:rotate(14deg)" aria-hidden="true"></div>
      <span class="tag">Contact</span>
      <h1><span class="hl">Contact</span></h1>
      <p class="lede">If you're building in Africa's digital economy, working on policy, or you think I'm wrong about something I wrote, tell me.</p>
    </div>
  </div>
</main>

<div class="strip" aria-hidden="true"><span id="ticker"></span></div>
<div class="rim" data-rim></div>

<section class="sheet sheet2 pad" data-torn-top>
  <div class="patch p-a" data-torn style="left:-40px;top:40px;width:260px;height:190px;transform:rotate(-5deg);z-index:1" aria-hidden="true"></div>
  <div class="patch p-b" data-torn style="right:-50px;bottom:0;width:320px;height:240px;transform:rotate(6deg);z-index:1" aria-hidden="true"></div>
  <div class="wrap">
    <div class="slabs">
      <a class="slab" href="https://x.com/fysaio"><b>X DM</b><span>@fysaio. My tweets, and the fastest way to reach me.</span></a>
      <a id="contact-email-slab" class="slab" href="{{ '/contact/' | relative_url }}"><b>Email</b><span>For anything longer than a tweet.</span></a>
      <a class="slab" href="https://github.com/fysaio"><b>GitHub</b><span>The code, in the open.</span></a>
    </div>
  </div>
</section>

<script>
(function () {
  var codes = [111,108,117,119,97,102,105,115,97,121,111,56,56,56,56,64,103,109,97,105,108,46,99,111,109];
  var addr = String.fromCharCode.apply(null, codes);
  var slab = document.getElementById("contact-email-slab");
  if (slab) {
    slab.href = "mailto:" + addr;
  }
})();
</script>
