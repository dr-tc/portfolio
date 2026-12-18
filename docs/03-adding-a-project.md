# 3. Adding a project case study

This is the most important guide. Employers look at your projects first, and they want to know **what you did and how you think**, not only what the game looks like.

## Make the page

1. Open the `_projects` folder.
2. Open `example-team-game.md`, copy all of it, and create a new file in `_projects` named after your project, for example `will-of-the-wool.md`. Use lowercase and hyphens, no spaces. The file name becomes the address: `/projects/will-of-the-wool/`.
3. Paste and fill it in. When you have done your own projects, **delete both `example-` files**.

The project appears on your Projects page automatically. Set `featured: true` on your best two or three to show them on your Home page too. Use `order:` to choose the order (1 first).

## The facts box (front matter)

| Field | What to write |
|---|---|
| `title` | The game's name |
| `summary` | One sentence: what the game is + what you did. It appears on the project card. |
| `teaser` | Card image, ideally a 16:9 screenshot, e.g. `/assets/images/wool/cover.jpg` |
| `teaser_alt` | What the image shows, for screen readers |
| `role` | Your role, e.g. "Gameplay programmer and project lead" |
| `team_size` | A number. Use `1` for solo work |
| `duration` | e.g. "6 weeks, Semester 1 2025" |
| `context` | Module, game jam or personal project |
| `tools` | A list in square brackets: `["Unity", "C#", "Blender"]` |
| `play_url` | Optional: itch.io or other link where people can play it |
| `code_url` | Optional: a public GitHub repository |
| `video_id` | Optional: the YouTube id (the part after `watch?v=`) of a gameplay video or trailer |

Leave optional fields blank rather than deleting them.

## The case study (content)

Keep the six headings. Aim for 300 to 600 words in total, with two to four images.

1. **Overview:** what the game is, in two or three sentences, for someone who's never seen it.
2. **My contribution:** what *you* did. In team projects, name the systems, levels or assets you made. Write "I built", not "we built".
3. **Process:** how the project ran. Mention planning, version control, Kanban or sprints, and how the design changed.
4. **Challenges and solutions:** one or two real problems, what you tried, and what worked. Employers read this section most closely.
5. **Feedback and iteration:** what playtesters or teammates said, and what you changed because of it.
6. **What I learned:** two or three points you'll take into your next project.

### Weak vs strong

> **Weak:** We made a platformer in Unity. I did a lot of the coding and it was really fun.

> **Strong:** I programmed the player controller and three enemy types for a five-person 2D platformer. Early playtests showed players missed jumps, so I added coyote time and jump buffering. Our completion rate in the next round went from 2 of 6 testers to 5 of 6.

## Don't forget

- Your **board game** project counts. It shows mechanics design, playtesting and balancing.
- Group work is fine. Just be clear about which parts were yours, and credit your teammates.
- Proofread. Use UK English.

**Next:** [Adding your CV](04-adding-your-cv.md)
