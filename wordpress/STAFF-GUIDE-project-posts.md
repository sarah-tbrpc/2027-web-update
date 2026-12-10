# Recent Project Posts: Staff Guide

Every Recent Projects post uses the **Single Project** template. It draws the banner, sidebar, previous/next links, and Related Projects cards. Staff write plain content in the post, and the template formats it. Nobody pastes HTML into individual posts.

## Writing a post (WordPress editor)

Write in this order. The template turns each part into the matching piece of the page.

| You add | It becomes |
|---|---|
| **Featured image**: a photo or map of the place. Avoid a report cover with words on it, since the title sits on top of the image. | The banner |
| **Title**, in Title Case | The banner title |
| **Tags**: program, status (if not finished), and county (see `STAFF-GUIDE-projects.md`) | The breadcrumb, status badge, and the Status, Program, and Area rows |
| **First paragraph**: one or two sentences on what the project is and who it was for | The large summary line |
| **Buttons block** (optional): Download the Report, then one more link | Round buttons under the summary. The first is dark and the second is outlined. |
| **Quote block** (optional): an award, one line | The highlighted award line |
| **Heading "About the Project"** + two short paragraphs | Main column |
| **Heading "Key Findings"** + 3 to 5 bullets. For tools, use "What It Does". | Main column, with orange bullets |
| **Heading "What We Delivered"** + bullets | Main column |
| **Heading "Project Details"** + a bullet list of `Label: value` lines: Area, Timeline, Partners, Funding | **Sidebar.** Everything from this heading down goes in the sidebar. |
| **Heading "Downloads"** + a bullet list of links, each followed by its type and date | Sidebar download rows with file icons |
| **Heading "Questions?"** + a paragraph: name (bold), title, email, phone, one per line (Shift+Enter) | Sidebar contact |

Added automatically: Status, Program, and Area at the top of Project Details (from the tags), plus the Request Similar Work button.

- **Area:** to word the area your own way, add an `Area:` line under Project Details. It replaces the one built from the county tags.
- **Images, videos, and tables:** you can add these anywhere in the main column. Images and YouTube embeds resize on their own.

Drafts written in `wordpress/project_posts.json` are built by `python3 wordpress/build_project_posts.py` into `wordpress/dist/posts/<slug>.html`. To use one, open the post, switch the WordPress editor to **Code editor** (⋮ menu), and paste it in. If the post was built with Elementor, paste it into one **Text Editor** widget instead.

## Setting up the template (one time)

1. **Templates → Theme Builder → Single Post → 2027 Single Project.**
2. Delete every widget **except Post Content**: the banner Heading and Breadcrumbs, Post Navigation, and the related-posts Heading and Loop Grid.
3. Add a container **above** Post Content. Set Content Width to **Full Width**, Padding to **0**, and Gap to **0**. Put one **HTML** widget in it and paste in `wordpress/dist/project-template.html`.
4. Set the Post Content container to **Full Width**, Padding **0**. The template moves the content into its own layout.
5. **Display Conditions:** Include → Posts → In Category → **Recent Projects**.
6. Publish, then clear the WP Engine cache.

The editor shows the banner and the Project Details box, but the content doesn't move into its two-column layout inside Elementor. Use Preview or the live post to see the finished page.

Posts that still contain the older pasted block (an HTML widget with `#tbx-post`) keep that block's layout. They get the new banner and footer parts but no second sidebar.

## Full-page posts

Some project posts are built as their own small sites, with tabs, flip boxes, and their own big headings: Data Centers, Shorelines, Red Tide, Hurricane Resources, and Stormwater Stewardship. The template recognizes those widgets. For those posts it keeps the content full width as built, adds only the banner above it, and puts previous/next and the related cards below. To force this on any post, add the tag `full-width-layout`.

## The cards at the bottom

"More from [Program]" shows the three newest posts that share the post's program tags. That can be a project, news, an award, a press release, or an event, each labeled by type. Newsletters are left out. If there aren't three, other recent projects fill the row. Posts with no program tag show "More Projects".
