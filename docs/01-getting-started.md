# 1. Getting started: your own copy, live on the web

By the end of this guide you will have your own portfolio site at `https://YOUR-USERNAME.github.io/portfolio/`.

## Before you start

- A GitHub account. Use a professional username, because it appears in your web address. Something like `jo-bloggs` is better than `xXsniperXx`.
- Optional: apply for the free [GitHub Student Developer Pack](https://education.github.com/pack) with your university email.

## Step 1: Make your own copy

1. Go to the template: <https://github.com/dr-tc/portfolio>
2. Click the green **Use this template** button, then **Create a new repository**.
3. Set **Repository name** to `portfolio`. Keep it **Public**, because GitHub Pages needs a public repository on a free account.
4. Click **Create repository**.

## Step 2: Turn on GitHub Pages

1. In your new repository, go to **Settings > Pages**.
2. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
3. Set **Branch** to `master` and the folder to `/ (root)`, then click **Save**.
4. Wait one or two minutes, then refresh. A box at the top shows **Your site is live at ...**. Open that link.

## Step 3: Point the site at your address

1. In your repository, open `_config.yml` and click the pencil icon to edit it.
2. Change these lines in the **STEP 1** section:
   - `url:` becomes `"https://YOUR-USERNAME.github.io"`
   - `baseurl:` stays `"/portfolio"` if your repository is called `portfolio`
   - `title:`, `description:` and `name:` get your details
3. Click **Commit changes**.
4. Wait a minute and refresh your site. The header shows your name.

If the site looks plain with no styling, `baseurl` is wrong. See [Troubleshooting](09-troubleshooting.md).

## Step 4: Fill in your professional links

In the **STEP 2** section of `_config.yml`, add the full address for each profile you have. LinkedIn, GitHub, itch.io and ArtStation are already listed. Any link without a `url` is hidden, so leave out anything you don't have.

Only add accounts that you would be happy for an employer to read.

## What's in the template

| You edit | What it is |
|---|---|
| `_config.yml` | Your name, address, links and CV |
| `_pages/index.md` | Home page |
| `_pages/about.md` | About page |
| `_pages/contact.md` | Contact page |
| `_pages/projects.md` | Projects page intro (the cards are automatic) |
| `_projects/` | One file per project case study |
| `_data/skills.yml` | Your skills, shown on Home and About |
| `assets/images/`, `assets/downloads/` | Your images and your CV |

You don't need to touch `_layouts`, `_includes`, `_sass` or `assets/js`.

**Next:** [Editing your site in the browser](02-editing-in-the-browser.md)
