# 7. Changing the look

Keep it simple. A clean, readable site is more professional than a heavily styled one. Look and feel is part of the marks, but content matters more.

## Pick a colour scheme

In `_config.yml`, change `minimal_mistakes_skin`. Try `"default"`, `"air"`, `"dark"`, `"contrast"`, `"mint"` or `"sunrise"`. Commit and refresh to compare.

**Check the contrast.** Text has to be easy to read. Paste your text and background colours into the [WebAIM contrast checker](https://webaim.org/resources/contrastchecker/) and aim for **AA**.

## Home page banner

In `_pages/index.md`, add a wide screenshot from your best game as the banner:

```yaml
header:
  overlay_image: /assets/images/wool/banner.jpg
  overlay_filter: "0.5"   # darkens the image so white text stays readable (0 to 1)
```

## Logo and favicon

- **Logo:** upload a small square image and set `logo: "/assets/images/logo.png"` in `_config.yml`.
- **Favicon** (the tab icon): make one at [favicon.io](https://favicon.io), upload the 32 × 32 PNG over `assets/images/favicon.png`, and increase `favicon_version` by 1.

## Skills

Edit `_data/skills.yml`. For each skill, say what you **built** with it. "Programmed enemy AI for a team platformer" is evidence. "Passionate about Unity" isn't.

**Next:** [Before you submit](08-before-you-submit.md)
