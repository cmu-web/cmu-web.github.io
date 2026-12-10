---
title: Web Kilt
repo: cmu-web-kilt
description: "Components and working examples that fit Carnegie Mellon's web template, for CMS sites and web apps."
nav_exclude: true
---

# Carnegie Mellon Web Kilt

<div class="cmu-split">
  <div>
    <p class="cmu-lead">Components and working examples that fit Carnegie Mellon's web template, for CMS sites and web apps.</p>
    <p><a class="btn" href="https://webkilt.andrew.cmu.edu/">Explore the Web Kilt</a></p>
  </div>
  <figure class="cmu-shot cmu-shot--browser"><img src="https://webkilt.andrew.cmu.edu/0/images/cmu-web-preview.webp" alt="The Carnegie Mellon Web Kilt's home page." width="1040" height="656"></figure>
</div>

## What It Does

- **Starts with the template.** It documents the markup CMU's template
  already styles, then adds components where you need more: page layouts,
  callouts, status pills, dialogs, file drop zones and more.
- **Lightweight, with no build step.** Plain CSS and JavaScript, with no
  required framework.
- **Every example ready to copy,** with steps for Cascade and other CMSs, and
  notes for React, Astro, Django, Rails, Svelte and Vue.
- **Writing conventions,** so the words on the page feel at home at CMU too.

## Who It's For

Anyone building a CMU website or app: a Cascade site, a custom web app or a quick prototype. Use the pieces you need alongside the template.

## For AI Coding Assistants

The Web Kilt has an MCP server, so an assistant like Claude, Copilot or Cursor can
use it while it works. Add it as a remote server in the assistant's settings:

| Setting        | Value                                |
| -------------- | ------------------------------------ |
| Transport      | Streamable HTTP                      |
| URL            | `https://webkilt.andrew.cmu.edu/mcp` |
| Authentication | None                                 |

Ask it to set up the Web Kilt for your project. It gives installation steps for your kind of site or app, finds components and their markup, supplies the writing conventions and the link preview guidance, and checks your HTML for common mistakes.

## Code and License

The code is on GitHub at [cmu-web-kilt](https://github.com/cmu-web/cmu-web-kilt){: .external}, under
the BSD 3-Clause License. CMU's names, marks and artwork aren't covered by
that license. To report a problem or suggest something, open an issue there.
