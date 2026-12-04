# Page Templates (Concept B)

Every page in the prototype uses one of three headings, plus the home page. The measurements below are set in one place: the "TEMPLATE SYSTEM" block at the end of `FIX_CSS` in `concepts/b-explore/build.py`. Change them there and every page follows.

## Shared Measurements

| Item | Value |
|---|---|
| Breadcrumb | 14.4px, 24px above the title |
| Title (h1) | 35px on phones up to 58px on desktop; detail pages 30px up to 51px |
| Intro | 17px up to 20px, 16px below the title |
| Filters, tabs, or figures inside a heading | 32px below the intro |
| First content under a photo heading | 48px |
| First content under a plain or detail heading | 40px |
| Space before the footer (page ends on white) | 64px on phones up to 96px on desktop |
| Page ends on a colored band | The band runs to the footer with its own padding |
| Section headings in reading columns | 28px |
| Photo heading height | One height for every page (up to 440px) |

## 1. Photo Heading (95 pages)

A photograph behind the breadcrumb, title, and intro. Used for sections and for anything with its own identity.

- **Program pages (6)** with tabs: Resiliency, Emergency Management, Environment, Economy, Civic Technology, Maps and Data.
- **Sub-program pages (32)** with tabs: every `program-*-*.html` page.
- **Project pages (42):** the 37 project pages, the four resource hubs (Data Center, REACH, Recovery, Red Tide), and the sample `project.html`. Body: reading column with a side box.
- **Committee pages (6):** Council, ABCM, Resiliency Coalition, LEPC, Stormwater, Scenic Highway. Body: reading column with a side box.
- **Governance pages (4):** Governance, Budget, Civil Rights, Careers. Body: "On This Page" layout.
- **Section and event pages (5):** News and Events, Get Involved, Future of the Region Awards, Resiliency Summit, Hurricane Resource Hub. Body: full-width bands.

## 2. Plain Heading (35 pages)

Breadcrumb, title, and intro on white (or on the dark background in the Live Data section). Used for utility, listing, and reference pages.

- **Full-width bands (14):** About, What Guides Us, Leadership, Membership Benefits, Services, Staff Directory, Meeting Space, Agendas and Materials, DRI Records, In the News, Recently Published, Requests for Proposals, Subscribe, Resources.
- **Listings with filters (9):** Projects, Events, Our Members, Videos and Recordings, Regional Information Center, Indicators, Cameras, Search, Sitemap.
- **Two columns with a side box (9):** Brand Center, Contact, Documents, Job, Media Resources, Newsletters, Public Records, Request Assistance, RFP.
- **"On This Page" layout (3):** Accessibility, How to Attend, Privacy.

## 3. Detail Heading (4 pages)

Breadcrumb, a small label, the title, and a line of facts (date, contact). No intro. Used for a single item: News Article, Event, Meeting Recording, Resource.

## Home

The home page keeps its own layout.

## What Changed in the December 2026 Consistency Pass

- Title, intro, and breadcrumb sizes are the same on every page. Nine listing pages had their own sizes.
- News and Events and Resources now use the standard headings. Both had one-off headings with no breadcrumb or intro.
- The gap under the heading is 48px (photo) or 40px (plain and detail) everywhere. It ranged from 0 to 87px.
- Filters and tabs sit 32px under the intro everywhere. They ranged from 0 to 40px.
- The space before the footer is the same on every page that ends on white. It ranged from 168 to 291px. Colored bands now run to the footer.
- Photo headings are one height. There were four.

## How to Check

Every page was measured in a browser at 390, 820, and 1440px wide (title size, intro size, and the gaps in the table above). A page that drifts from the table is a bug in that page, not a new template.
