# 5. Images and video

## Adding an image

1. Make a folder per project in `assets/images`, e.g. `assets/images/wool/`. (On GitHub, type `wool/cover.jpg` as the file name when uploading, and the folder is created.)
2. Upload your images. Use lowercase file names with no spaces: `boss-fight.jpg`, not `Boss Fight FINAL(2).JPG`.
3. Show it on a page:
   ```liquid
   {% include figure image_path="/assets/images/wool/boss-fight.jpg" alt="Player dodging the boss's spin attack" caption="The boss fight after the second balance pass" %}
   ```

**Alt text is required.** Describe what the image shows for people using screen readers. The [portfolio check](08-before-you-submit.md) flags images without it.

### Image size

Keep each image under about 500 KB so pages load quickly.

- Screenshots: 1600 px wide is plenty.
- Save as `.jpg` for screenshots and art, `.png` for pixel art and UI.
- To shrink images, use [Squoosh](https://squoosh.app) in your browser.
- Pixel art: scale up by a whole number (×4, ×8) using "nearest neighbour" so it stays crisp.

## Adding a video

Upload gameplay videos to YouTube (Unlisted is fine), not to your repository, because GitHub limits file size.

**On a project page:** put the id in the front matter. For `https://www.youtube.com/watch?v=abc123XYZ`, the id is `abc123XYZ`:

```yaml
video_id: abc123XYZ
```

**Anywhere else:**

```liquid
{% include video id="abc123XYZ" provider="youtube" %}
```

Keep it short. A 60 to 90 second gameplay reel is better than a 10 minute playthrough.

## Galleries and more

The [component reference](https://dr-tc.github.io/portfolio/reference/components/) has galleries, buttons, quotes and a two-column layout. Each one shows the code to copy.

**Next:** [Contact form (optional)](06-contact-form.md)
