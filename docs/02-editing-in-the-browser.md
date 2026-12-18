# 2. Editing your site in the browser

There are two ways to edit, and both work in any browser. Neither needs anything installed.

## Quick edits: the pencil

1. Open the file on GitHub, for example `_pages/about.md`.
2. Click the **pencil** icon (Edit this file).
3. Make your change and click **Commit changes**. Write a short message about what you changed, for example "Add about me text".

## Bigger edits: the web editor

Press the **`.`** (full stop) key on your repository's page. A VS Code editor opens in the browser at `github.dev`.

1. Edit as many files as you like. You can drag images from your computer into the `assets/images` folder.
2. Open the **Source Control** panel on the left (the branching icon).
3. Type a message, click **Commit & Push**.

## Seeing your changes

Every commit rebuilds your site, which takes about a minute. To watch it happen, open the **Actions** tab. A yellow dot means it's building, a green tick means it's live, and a red cross means something is wrong (see [Troubleshooting](09-troubleshooting.md)).

Refresh your site with **Ctrl+F5** (Windows) or **Cmd+Shift+R** (Mac) to skip the browser's cache.

## How a page is written

Every page has two parts:

```markdown
---
title: "About"          <- front matter: settings, between two lines of ---
layout: single
---

## About me             <- content: written in Markdown

I make **2D platformers** and enjoy level design.
```

- **Front matter** is the settings block at the top. Keep the `---` lines and the `name: value` shape. Put text in "quotes" if it contains a colon.
- **Content** is Markdown: `## Heading`, `**bold**`, `- bullet`, `[link text](https://...)`. See the [Markdown guide](https://www.markdownguide.org/basic-syntax/).

## Writing TODOs

Every place you need to write something starts with `TODO:`. Search for it (Ctrl+Shift+F in the web editor) to find what's left. The [portfolio check](08-before-you-submit.md) lists any you miss.

**Next:** [Adding a project case study](03-adding-a-project.md)
