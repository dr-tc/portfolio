---
title: "Contact"
layout: single
permalink: /contact/
excerpt: "How to get in touch."
---

TODO: one line saying what you are open to, e.g. I'm looking for a games industry placement for 2027 and happy to talk about my work.

{% comment %} Your professional links come from the "author: links:" section of _config.yml {% endcomment %}
{% assign has_links = site.author.links | where_exp: "l", "l.url" | size %}
{% if has_links == 0 %}TODO: add your LinkedIn, GitHub or itch.io address under "author: links:" in _config.yml.{% endif %}
<ul>
{% for link in site.author.links %}{% if link.url %}
  <li><a href="{{ link.url }}" target="_blank" rel="noopener noreferrer"><i class="{{ link.icon }}" aria-hidden="true"></i> {{ link.label }}</a></li>
{% endif %}{% endfor %}
</ul>

{% include cv-button.html %}

{% comment %}
  OPTIONAL contact form. Follow docs/06-contact-form.md first, then
  remove the "comment" lines around this include and paste in your form link.

  include google-form title="Send me a message" src="https://forms.gle/YOUR-FORM-ID" height="800"
{% endcomment %}
