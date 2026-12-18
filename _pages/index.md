---
# HOME PAGE: an employer decides in seconds whether to keep reading.
# Say who you are, what you do, and show your best work straight away.
title: "Your Name"
layout: splash
permalink: /
header:
  overlay_color: "#1c1c1c"
  # overlay_image: /assets/images/your-banner.jpg   # optional: a wide screenshot from your best game
  overlay_filter: "0.5"
  actions:
    - label: "See my projects"
      url: "/projects/"
excerpt: "TODO: your specialism in one line, e.g. Gameplay programmer and level designer, BSc Game Design & Development at Ulster University."
---

## Hello, I'm Your Name

TODO: two or three sentences. What you make, what you are best at, and what you are looking for (for example a placement in 2027). Keep it about your work, not your love of games.

{% include cv-button.html %}

## Featured projects

{% include project-cards.html featured=true %}

## Skills

{% include skills skills=site.data.skills %}
