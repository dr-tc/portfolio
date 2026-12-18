# 9. Troubleshooting

## My change isn't showing

- Wait a minute, then hard refresh: **Ctrl+F5** (Windows) or **Cmd+Shift+R** (Mac).
- Check the **Actions** tab. If the newest **pages build and deployment** run has a red cross, the build failed. Open it to see the error, which usually names the file and line.

## The build failed

Almost always a typo in front matter or `_config.yml`:

| Error mentions | Likely cause | Fix |
|---|---|---|
| `YAML Exception` / `did not find expected key` | Text with a colon `:` not in quotes, or wrong indentation | Put the value in "double quotes". Line up the indentation with the line above, using spaces not tabs. |
| `Liquid Exception` / `Unknown tag` | A `{% include ... %}` with a typo or a missing `%}` | Copy the include again from the guide or the component reference |
| `could not locate the included file` | Wrong include name | Check spelling, e.g. `figure` not `figures` |

To undo a bad change: open the file, click **History**, open the last working version and copy it back.

## The site has no styling, or links go to the wrong place

`baseurl` in `_config.yml` doesn't match your repository name. If your repository is `github.com/jo-bloggs/portfolio`, it must be `baseurl: "/portfolio"`.

When you link to your own pages in Markdown, include the repository name or use `relative_url`:

```liquid
[My projects]({{ '/projects/' | relative_url }})
```

A plain `[My projects](/projects/)` skips the `/portfolio` part and breaks on GitHub Pages. The portfolio check reports these as broken links.

## My image doesn't show

- File names are **case-sensitive** online. `Cover.JPG` and `cover.jpg` are different files.
- The path starts with `/assets/images/...` and matches the folder exactly.
- No spaces in file names.

## My project doesn't appear on the Projects page

- The file must be inside `_projects/` and end in `.md`.
- The front matter needs both `---` lines and a `title:`.

## Still stuck?

Bring the error message (a screenshot of the failed Actions run is ideal) to the lab session.
