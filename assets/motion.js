(function () {
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  // Header scroll shadow after 8px
  var header = document.querySelector(".site-header");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // Post reading progress bar (transform: scaleX only)
  var bar = document.querySelector(".reading-progress-bar");
  var article = document.querySelector(".post-content");
  if (bar && article) {
    var ticking = false;
    var updateProgress = function () {
      ticking = false;
      var rect = article.getBoundingClientRect();
      var total = article.offsetHeight - window.innerHeight * 0.6;
      var passed = -rect.top + window.innerHeight * 0.2;
      var ratio = total > 0 ? Math.min(1, Math.max(0, passed / total)) : 1;
      bar.style.transform = "scaleX(" + ratio.toFixed(4) + ")";
    };
    window.addEventListener("scroll", function () {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateProgress);
      }
    }, { passive: true });
    updateProgress();
  }

  // Pause marquee when tab is hidden
  var track = document.querySelector(".marquee-track");
  if (track) {
    document.addEventListener("visibilitychange", function () {
      track.classList.toggle("is-paused", document.hidden);
    });
  }

  // Scroll reveal with 60ms stagger
  var items = document.querySelectorAll("[data-reveal]");
  if (!items.length) return;

  if (reduced || !("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("is-revealed"); });
    return;
  }

  items.forEach(function (el, idx) {
    var group = el.closest("[data-reveal-group]");
    if (group) {
      var siblings = Array.prototype.slice.call(group.querySelectorAll("[data-reveal]"));
      var pos = siblings.indexOf(el);
      el.style.transitionDelay = (pos * 60) + "ms";
    } else {
      el.style.transitionDelay = (Math.min(idx, 4) * 60) + "ms";
    }
  });

  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add("is-revealed");
        io.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });

  items.forEach(function (el) { io.observe(el); });
})();
