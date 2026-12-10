# Recent Project Posts: Staff Guide

Every Recent Projects post uses the **Single Project** template. It draws the banner, sidebar, previous/next links, and More from [Program] cards. Staff write plain content in the post, and the template formats it.

## Starting a new project post (fill-in starter)

1. **Posts → Add New.** If the post opens in Elementor, click **Back to WordPress Editor**.
2. Open the **⋮** menu (top right) and choose **Code editor**. Paste in all of `wordpress/project-post-starter.html`, then switch back to **Visual editor**.
3. Do the tagging checklist at the top of the starter (also below, under **Tagging a project post**), then delete that paragraph.
4. Replace every bit of **[bracket text]**, and delete any line or block you don't need, such as the award or the Client line. While you're signed in, leftover brackets show **highlighted in yellow** on the post, so nothing goes live half-filled.
5. Set the **Title** and **Featured image**.
6. Publish, then clear the WP Engine cache.

The starter works for **finished and current projects**. Each bracket says what to write for each case. Use your judgment, and delete anything that doesn't apply.

| Section | Finished project | Current project (upcoming, in progress, ongoing) |
|---|---|---|
| First paragraph | What it was, who it was for, and why it mattered | The same, in the present tense ("The Council is leading...") |
| Buttons | **Download the Report** plus one more link | The most useful live link (draft plan, survey, dashboard, event), or delete |
| Quote block | An award, one line, or delete | Usually delete |
| About the Project | Why it happened, then what was done | Why it's happening, then what's being done |
| Findings heading | "Key Findings" (study) or "What It Does" (tool) | "Project Goals" or "What We're Working On" |
| Deliverables & Resources | Every deliverable, each linked to its file | Add "(expected spring 2027)" after anything not done yet, and link it when it's ready |
| **Project Updates** | Delete | Dated lines, newest first: "**March 2027:** Draft plan released for public comment" |
| **Project Details** | **Type**, **Timeframe** ("2025 to 2026"), **Partners**, **Funding**, **Client** | The same, with **Timeframe** "2025 to present" and a **Next Milestone** line |
| Questions? | Staff contact | Staff contact |

Bold-label lines under Project Details become sidebar rows. Any label works: **Type:**, **Partners:**, **Next Milestone:**, **Budget:**. For several partners, put each on its own line with Shift+Enter. Add **Area:** only to word the area differently from the county tags.

### Keeping a current project up to date
- **Something happens:** add a line at the top of **Project Updates**, update **Next Milestone**, and link any new file in **Deliverables & Resources**. Then click Update and clear the cache.
- **Current projects show a Last Updated date** in the sidebar automatically, so visitors can see the post is kept up to date.
- **When the project finishes:**
  - Remove the status tag (`active-project` or `ongoing-project`). The post then shows **Completed** and moves to Completed on the Projects page.
  - Then switch the headings to the finished wording, change Timeframe to the final years, such as 2023 to 2026, delete Next Milestone, and make the main button **Download the Report**.
  - Project Updates can stay as a record or be deleted.

Everything from **Project Details** down goes into the sidebar. Status, Program, Area, and Year come from the tags and the post date automatically.

A preview of the blank starter, as staff see it with the yellow highlights: https://sarah-tbrpc.github.io/2027-web-update/wp-project-post/starter.html

## Timeframe

- **The start year is the post's publish date.** Publish the post when the project starts, or set the date in the Post panel (Publish) to the month it started.
- **Current projects** (In Progress or Ongoing tag) show "2023 to Present" in Project Details and on the Projects page card. The Projects page Year filter lists them under every year from the start through this year.
- **Finished projects** show the start year. To show the full span, add a `Timeframe:` line under Project Details, such as `Timeframe: 2023 to 2026`. The Projects page still files a finished project under its start year only.

## Tagging a project post

Set these in the right-hand **Post** panel before publishing. The tags decide where the post shows up on the Projects page and what the banner and sidebar say.

**Category:** check **Recent Projects**. Without it, the post isn't a project. It won't appear on the Projects page and won't use this template.

**Tags:** type each one exactly as shown and pick it from the list, so you don't create a near-duplicate.

| Kind | Tag to type | How many | What it does |
|---|---|---|---|
| **Program** | `Resiliency Planning Projects` | One or more | Program row and filter on the Projects page. The first program in this table's order sets the breadcrumb and the "More from …" cards |
| | `Emergency Preparedness Projects` | | Shows as Emergency Management |
| | `Environmental Planning Projects` | | |
| | `Economic Development Projects` | | |
| | `data-technology-projects` | | Shows as Data & Technology |
| **Status** | `active-project` | One, only while not finished | **In Progress** badge, plus a Last Updated date |
| | `ongoing-project` | | **Ongoing** badge, for continuing programs with no end date |
| | `upcoming-project` | | **Upcoming** badge. Create it the first time it's needed. |
| | *(no status tag)* | | **Completed** |
| **Area** | `citrus`, `hernando`, `hillsborough`, `manatee`, `pasco`, `pinellas` | One per county | Area row, banner line, and Area filter. Four counties or fewer are listed by name; five or more show "Multiple Counties". |
| | `region-wide` | Instead of counties | "Tampa Bay Region", listed under every county |
| | `outside-region` | Instead of counties | "Outside the Region" |
| **Layout** | `full-width-layout` | Only if needed | Keeps a post built as its own page full width, with no sidebar. Posts with tabs or flip boxes get this automatically. |

**Examples**
- Clean Air Tampa Bay: Recent Projects · Resiliency Planning Projects, Environmental Planning Projects · active-project · hernando, hillsborough, pasco, pinellas
- Resilience Roadmap: Recent Projects · Resiliency Planning Projects · ongoing-project · region-wide
- Visualizing Downtown Clearwater: Recent Projects · data-technology-projects · pinellas (no status tag, so it shows as Completed)

**When a project finishes:** remove its status tag. Leave the others.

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
| **Heading "Deliverables & Resources"** + bullets. Link each deliverable's words to its file or page; leave it plain if there's nothing to open. Add related pages after, and "All Project Files" last if the files share one Document Library folder. | One list in the main column. Linked rows get an arrow. |
| **Heading "Project Details"** + a bullet list of `Label: value` lines: Area, Timeframe, Partners, Funding | **Sidebar.** Everything from this heading down goes in the sidebar. |
| **Heading "Downloads"** (older posts) + a list of links | Joined into the Deliverables & Resources list. Each file is matched to the deliverable with the same words, and the rest are added at the end. |
| **Heading "Questions?"** + a paragraph: name (bold), title, email, phone, one per line (Shift+Enter) | Sidebar contact |
| **Heading "For Members"** + one or two sentences (optional) | The For Members box under Project Details. Leave it out to use the standard text for the post's first program. |

Added automatically: Status, Program, and Area at the top of Project Details (from the tags), plus a For Members box with a Member Services link and the Request Similar Work button. A project in more than one program shows "Related Projects & News" at the bottom, with posts that share the most programs first.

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
