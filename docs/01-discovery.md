# TBRPC Website Redesign: Discovery Notes

Status: draft, based on admin screenshots and Site Health export shared 2026-12-01.
Items marked "confirm" still need to be checked against the live site.

## 1. Current platform

| Item | Value |
|---|---|
| Host | WP Engine (install name `tampabayregion`), nginx, PHP 8.2, MySQL 8.4 |
| WordPress | 7.1.5 |
| Theme | Hello Elementor Child 2.0.0 (parent Hello Elementor 3.4.5). Blank starter; all design lives in Elementor. |
| Page builder | Elementor 3.34.2 + Elementor Pro 3.34.1 (current release is 4.4.2, a major jump) |
| Editor | Classic Editor plugin active; staff have not used the block editor |
| Users | 12 |
| Uploads | 8.3 GB |
| Database | 76 MB |
| Active plugins | 34 (plus 7 WP Engine must-use plugins) |
| Auto-updates | Disabled for every plugin and theme; nearly all are behind |

### Custom post types registered through ACF

Only two. The "36 post types" figure in Site Health counts every type in the
system, including Elementor and plugin internals.

| Post type | Items | Fields / taxonomies |
|---|---|---|
| Staff | 17 | Staff Fields Group, Staff Types taxonomy |
| Members | 4 | Member fields (Council Members page is still a draft, so this is likely incomplete) |

Other content types come from plugins: Events (The Events Calendar),
Documents (Document Library Pro), Before/After sliders (BEAF), Tables (TablePress),
Forms (Gravity Forms), Popups (Elementor Pro).

### Elementor templates

42 templates in Elementor's library: header, footer, single post, single event,
archive, search, 404, loop items, saved sections, and at least two site-wide
popups (Non-Discrimination Civil Rights Disclosure; Resilient Shorelines Resource
Hub). Site-wide popups are an accessibility and usability concern and should be
replaced by in-page content.

## 2. Content inventory

| Type | Count | Notes |
|---|---|---|
| Pages | 39 (36 published) | Built April 2023, mostly untouched since. Hierarchy: About, Services (Civic Technology, Economic Development, Emergency Management, ...). |
| Posts (news) | 257 (252 published) | Every post is individually built in Elementor. Categories: Awards, Featured News, Newsletters, Press Releases, Recent Projects. Tags by program. |
| Events | 266 (262 published) | Almost all are governance meetings (Council, Executive Budget Committee, Nominating Committee, ABCM, LEPC, Stormwater, Coastal Master Plan workgroups). Categories are only Online / Hybrid. |
| Documents | 218 | Document Library Pro entries. Categories: Meeting Materials, Document Library. Tags by committee. **Every entry links to SharePoint**, nothing is uploaded to WordPress. |
| Media | 659 in "Media Archive" folder; total unknown | 8.3 GB suggests large video/image files. Cleanup candidate. |

### Orphaned content (from Yoast)

| Type | Orphaned | Of |
|---|---|---|
| Posts | 180 | 257 |
| Documents | 216 | 218 |
| Events | 221 | 266 |

"Orphaned" means no page on the site links to the item. This is the measurable
version of the complaint that visitors cannot tell what TBRPC does: the work is
published, but nothing connects it to the program or committee it belongs to.

## 3. Key findings

1. **Three disconnected content systems.** News is tagged by program, documents
   by committee, events by delivery format. No page assembles a program's or
   committee's news, documents, meetings, and staff in one place.
2. **Site-wide popups** interrupt every visit and are hard to make accessible.
3. **Documents live on SharePoint.** Risks: links break when files move,
   sharing settings can require sign-in, files are not searchable from the site,
   and the DOJ Title II rule covers them wherever they are hosted.
4. **Heavy Elementor add-on stack.** ElementsKit, Essential Addons, Templately,
   a custom "WHA Elementor Widget" (v1.0.0, single author), Posts and Category
   Filter, three Cool Plugins event add-ons. Four are untested with Elementor 4.
   Third-party widgets are the usual source of accessibility failures.
5. **UserWay overlay** is active. Overlays do not satisfy WCAG 2.1 AA and have
   been cited in complaints against public entities.
6. **Maintenance debt.** Updates disabled, Yoast Premium license expired,
   Document Library Pro two major versions behind, PHP flagged as older.
7. **Analytics access.** Site Kit is installed but not authenticated for the
   current admin; Clarity login is unavailable. Need someone with Google
   Analytics 4 property access to export top pages, or proceed without.

## 4. Recommended approach

**Redesign within Elementor on a new custom child theme.** Rationale:

- Content stays in place; no migration. Pages and posts are restyled through
  new global styles and Theme Builder templates.
- Staff keep the editor they know.
- WP Engine provides staging/dev copies. Build there, test, push to live.
- Accessibility is controlled by using only Elementor core and Pro widgets and
  dropping the add-on plugins.

Alternative considered: full block theme rebuild. Cleaner long term, but
requires rebuilding ~38 pages and ~250 Elementor-built posts and retraining
staff. Roughly double the effort. Revisit only if TBRPC wants off Elementor.

### Plugin plan

| Keep | Remove | Decide later |
|---|---|---|
| Elementor + Pro | ElementsKit Lite | GTranslate (keep if used; verify accessible markup) |
| ACF Pro | Essential Addons | WP Media Folder |
| The Events Calendar + Pro | Templately | WP RSS Aggregator (what feeds?) |
| Gravity Forms | WHA Elementor Widget | Advanced Database Cleaner (run once, then remove) |
| Document Library Pro (update) | Posts and Category Filter PRO | |
| Yoast SEO (renew or drop Premium) | Event Countdown, Event Single Page Builder, Events Widgets Pro | |
| TablePress | BEAF Before/After | |
| Stream | WP Popups Lite | |
| Site Kit, Clarity | Classic Editor | |
| User Role Editor, Disable Comments | UserWay (after new build passes audit) | |
| WP All Export, WordPress Importer (keep for migration tasks) | Events Calendar Search Addon (already inactive) | |

## 5. Proposed information architecture (draft, confirm against live nav)

The organizing idea: every program and every committee gets a hub page that
automatically shows its own news, documents, meetings, and staff.

```
Home
  What we do                      (one-page overview of all programs, plain language)
  Programs
    Regional Planning             (comprehensive plan reviews, DRIs, regional policy)  confirm
    Resiliency & Environment      (Regional Resiliency Coalition, Resilient Shorelines,
                                   Coastal Master Plan, Clean Air Tampa Bay, tree canopy)
    Economic Development          (CEDS / Economic Development District, economic &
                                   fiscal impact analysis)
    Emergency Management          (LEPC, HMEP, hurricane preparedness resources)
    Civic Technology              (planning & design visualization, 3D, AR, StoryMaps)
    Technical Assistance          (how local governments request help; project examples)
  Projects & Reports              (filterable library; replaces "Recent Projects" posts
                                   + "Document Library" documents)
  Council & Committees
    About the Council             (mission, history, member governments)
    Council Members & Leadership
    Committees                    (ABCM, LEPC, Stormwater, Executive Budget, Nominating...)
      [each]: purpose, members, upcoming meetings, agendas & materials
    Meeting calendar
    Public notices / RFPs
  News & Events
    News                          (press releases, awards, newsletters)
    Events                        (summits, awards, workshops; separate from meetings)
    Newsletter signup
  About
    Staff
    Careers
    Contact
    Accessibility statement       (required content for Title II compliance)
    Non-discrimination notice     (replaces popup)
```

### Content model changes needed

- Create one shared **Program** taxonomy and one shared **Committee** taxonomy,
  applied to posts, events, documents, and staff. Map existing post tags and
  document tags onto them (mostly one-to-one).
- Add an **Event type** taxonomy (Council meeting, Committee meeting, Workshop,
  Summit, Public event) so meetings and public events can be shown separately.
- Add **Project** as a post category or custom type with fields: client /
  partner, year, program, deliverable link.
- Complete the **Members** post type (member governments and appointees) so the
  Council Members page can be published.

## 6. Accessibility (DOJ Title II web rule)

- Standard: WCAG 2.1 Level AA. Deadline for entities serving 50,000+ people was
  April 24, 2026, so the site is already past its compliance date.
- Build requirements: skip link, visible focus states, keyboard-operable menus
  and accordions, 4.5:1 text contrast, proper heading order, alt text on all
  meaningful images, labeled form fields, captions/transcripts for video, no
  auto-playing carousels, no site-wide popups, reduced-motion support.
- Testing: automated (axe, WAVE, Lighthouse) plus manual keyboard and screen
  reader (NVDA) passes on every template before launch.
- Documents: adopt a documents policy. Options to decide:
  1. Upload current and future PDFs to WordPress (searchable, stable links,
     accessible-PDF check on upload). Keep SharePoint as the working archive.
  2. Keep SharePoint links but verify every link is "anyone with the link,"
     and run accessibility checks on the files.
  Either way, pre-2026 materials not needed for current business can be
  designated archived content, which the rule exempts if clearly labeled.
- Publish an Accessibility Statement page with a contact method for problems.
- Remove UserWay once the native build passes testing.
- Staff checklist for publishing: alt text, heading use, link text, PDF check.

## 7. Open questions

1. Confirm the live top-level navigation and which programs TBRPC wants to lead with.
2. Who has Google Analytics 4 access? Top pages for 12 months would validate the IA.
3. Are SharePoint document links set to anonymous access? Any that expire?
4. What does WP RSS Aggregator feed, and is it still used?
5. Are the Before/After sliders used on live pages?
6. Does anyone use the Elementor Pro Submissions (form entries) or is Gravity Forms the only form system?
7. Who can create a WP Engine staging copy when build starts?

## 8. Next steps

1. Collect design inspirations from Sarah (links + what to borrow from each).
2. Produce 2 to 3 interactive homepage and program-page concepts (HTML prototypes in this repo).
3. Agree on IA and content model.
4. Create WP Engine staging copy; update core and plugins; remove add-ons.
5. Build new child theme + Theme Builder templates on staging.
6. Content normalization (taxonomy mapping, popups to pages, documents policy).
7. Accessibility audit, fixes, staff training, launch.
