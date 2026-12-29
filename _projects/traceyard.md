---
title: "TraceYard"
status: "Building"
tagline: "Verification for coding agents. It checks that a fix really fixes the bug."
repo: "https://github.com/fysaio/traceyard"
date: 2026-12-28
terminal: |
  $ npx traceyard repro src/cart.test.ts --at <failing-sha>
  ✓ failure reproduced at original commit
  $ npx traceyard verify
  ✓ same test passes on candidate fix
  $ npx traceyard guard
capabilities:
  - Reproduce a failure
  - Inspect the evidence
  - Verify a repair
  - Flakiness check
  - Vitest
  - Jest
  - Pytest
  - Browser journey replay
# Add real screenshots (PNG, about 1400px wide) under /assets/projects/traceyard/ then uncomment:
# screenshots:
#   - src: /assets/projects/traceyard/dashboard.png
#     caption: "Hosted dashboard: run checks"
#   - src: /assets/projects/traceyard/evidence.png
#     caption: "Evidence view: assertion and output"
---
