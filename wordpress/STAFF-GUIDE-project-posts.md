# Recent Project Posts: Staff Guide

Every Recent Projects post uses the same body, so projects look alike and show the same facts in the same places.

## What every post includes

| Part | What goes in it | Required? |
|---|---|---|
| Featured image | A photo or map of the place or work. Not a report cover with words on it (the title sits on top of the image). | Yes |
| Title | The project's name, Title Case. | Yes |
| Summary | One or two sentences: what the project is and who it was for. | Yes |
| Download the Report button | Links to the final report's Document Library entry. | If there is a report |
| Second button | One link: a StoryMap, dashboard, partner page, or website. | Optional |
| Recognition | An award, one line. | Optional |
| Key Numbers | 3 or 4 numbers, each with a short label. Use findings (dollars, jobs, acres, assets) or scope (counties, miles, horizons, meetings). | Yes |
| About the Project | Two short paragraphs: why the project happened, and what was done and how. | Yes |
| Key Findings | 3 to 5 bullets. For plans and tools, use outcomes instead (what changed or what people can now do). | Yes |
| What We Delivered | The products: reports, maps, data, workshops, tools. | Yes |
| Project Details (sidebar) | Status, program, area, timeline, partners, and funding. | Yes |
| Downloads (sidebar) | Every file, each with type and date. Files should also be in the Document Library. | If there are files |
| Questions? (sidebar) | Staff contact: name, title, email, phone. | Yes |
| Request Similar Work | Added automatically. | Automatic |

## Making a post
1. Send the content (fill in the table above) to be added to `wordpress/project_posts.json`, or add it there yourself. Anything in [square brackets] is a placeholder and shows yellow in the preview.
2. Run `python3 wordpress/build_project_posts.py`. It lists any placeholders still to fill.
3. In WordPress, open the post with Elementor. Delete the old body content and add one **HTML** widget. Paste in `wordpress/dist/posts/<slug>.html`.
4. Set the featured image, the **Recent Projects** category, and the tags (see `STAFF-GUIDE-projects.md`): program tags, a status tag if not finished, and county tags.
5. Update, then clear the WP Engine cache.

## One-time changes to the single post template (Templates → Theme Builder → Single Post, 48740)
- **Banner:** add a dark overlay to the banner section (Style → Background Overlay: color #0E2229, opacity about 0.65) so the title reads on any image.
- **Previous / Next:** in the Post Navigation widget, turn on **In same Term** and choose **Categories**, so it moves between projects rather than all posts. Note: this applies to every post using this template.
- **Related Posts:** set the Posts widget query to **Related**, by **Categories**, so a project shows other projects rather than newsletters.
