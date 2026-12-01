# Design direction and homepage concepts

Status: first round, 2026-12-01. Two interactive homepage prototypes live in
`concepts/`. Open `index.html` in a browser, or use the published links shared
in chat.

## Brand inputs

From the 2023 website style guide and the 2023 logo set:

| Token | Value | Notes |
|---|---|---|
| Teal (primary) | `#185568` | Logo "RPC", headings, links |
| Light teal | `#5C9DA5` | Logo "TB", water motif. Decorative only: 3.3:1 on white fails for text |
| Sun | `#E3A538` | Logo sun. Backgrounds with dark text only |
| Yellow 2 | `#E1B132` | Style guide accent |
| Headings | Merriweather 700/900 | |
| Body / UI | Public Sans 400 to 800 | Also the typeface of the U.S. Web Design System |

### Contrast problems in current usage (WCAG 2.1 AA needs 4.5:1 for text)

| Pairing on the live site | Ratio | Verdict |
|---|---|---|
| White text on yellow buttons (`#E49741`) | 2.39 | Fail |
| Yellow links on white | 2.39 | Fail |
| Style guide text gray `#7A7A7A` on white | 4.29 | Fail |
| Teal `#185568` on white | 8.27 | Pass |
| Near-black on sun yellow | 7.3 to 8.7 | Pass |

Rule for the new design: yellow is a background or an accent line, never a
text color, and buttons on yellow use dark text.

## Concept A: Horizon (retired 2026-12-01, Sarah chose Concept B)

White, editorial, built around the logo's own motif (sun, Skyway cables,
water) drawn as line art in the hero. Merriweather headlines, Public Sans body.

- Hero states what TBRPC does in one sentence, no slider.
- A yellow "I'm looking for" band routes the four most common visitor tasks.
- Programs as a ruled list, not cards, with one plain sentence each.
- Meetings and news side by side, demoted below the purpose statement.
- Member counties listed; summit call to action; full footer with the
  accessibility statement and public records notice as page links, not popups.

Best for: a calm, trustworthy, text-forward public agency site that is cheap
to maintain and easy to make accessible. Fewer photos to keep fresh.

## Concept B: Explore

Dark header and hero, full-bleed photography, "Explore" button that opens a
four-column menu, image tiles for the six programs, horizontally scrolling
meeting cards, lead-story news layout. All Public Sans, heavy weights. This
is the nasa.gov pattern applied to TBRPC's brand and photos.

- Hero photo of the Sunshine Skyway (already in TBRPC's media library).
- Featured row of three image cards under the hero.
- Six program tiles with photos from the current site.
- Meetings as a scroll-snap row with keyboard and button controls.
- Region section with the regional map.

Best for: a site that feels current and visual and shows the region. Costs:
every program and story needs a good photo, the dark palette needs discipline
to stay accessible, and a mega menu needs careful keyboard testing.

Deliberate departure: Concept B drops Merriweather. If the serif is a brand
requirement, it can return for H1 and H2 only.

## About nasa.gov and the "nasapress" repository

- The GitHub repository `nasa/nasapress` is not the current nasa.gov theme. It
  is a 2018 WordPress theme for NASA Glenn Research Center's legacy sites,
  built on the NASA Glenn Web Design System (a flavor of the U.S. Web Design
  System). NASA marked it deprecated in March 2026 and says it should stay
  pinned to WordPress 6.3.5 in maintenance mode. Do not build on it.
- The current nasa.gov (relaunched 2023) is WordPress with the block editor,
  but its theme and blocks have not been released as open source.
- What is reusable is the design system both are rooted in: the U.S. Web
  Design System (USWDS), which is free, open source, accessible by design,
  and already uses TBRPC's body typeface, Public Sans. We can borrow its
  components and accessibility patterns directly in the new theme.

## Both concepts share

- Skip link, landmarks, logical heading order, visible focus ring
  (yellow on white offset), 48px minimum targets, reduced-motion support.
- Menus as buttons with `aria-expanded`, closable with Escape.
- No auto-playing carousels or site-wide popups.
- Meeting dates, news, program names and photos taken from the live site.

## Open decisions for Sarah

1. Which direction, or which parts of each?
2. Keep Merriweather for headings?
3. Hero: purpose statement (both concepts) or featured news (current site)?
4. Top tasks in the router band: are the four chosen the right four?

## Round two additions (2026-12-01, later)

Sarah's direction after seeing round one:

- Mega menu like nasa.gov: Explore button opens a panel with the section list
  at left, that section's links in the middle, and featured items at right.
  Built into Concept B, with a mobile drill-down version.
- Title Case for headings, navigation and buttons. Applied to both concepts.
- A NASA+ style page for meeting recordings, which became the **Regional
  Information Center**: recordings, reports, maps and hubs in topic rows with
  a type filter. This is TBRPC's analog of NASA+ and a different way of
  reaching resources than the program pages.
- A **Get Involved** page modeled on nasa.gov/get-involved.
- A **News and Events** section with the sub-navigation bar under the header.
- A planning-flavored analog of nasa.gov/multimedia, built as **Planning Tools
  and Visualizations**: maps and apps, 3D and augmented reality, StoryMaps,
  dashboards, videos, photo library.

Concept B now has five pages generated by `concepts/b-explore/build.py`, which
holds the shared header, Explore menu, footer and scripts. Edit the script and
run `python3 build.py` to regenerate.

### Page template inventory (from the nasa.gov pages Sarah listed)

| nasa.gov page | TBRPC equivalent | Status |
|---|---|---|
| /news/ | News and Events | Prototyped (`news.html`) |
| /2026-news-releases/ | News Releases by year | Planned: archive view of the news page with year filter |
| /news/recently-published/ | Recently Published | Planned: one chronological feed across news, documents, recordings, events |
| /newsletters/ | Newsletters | Planned: Council Newsletter, Quarterly EM Newsletter, Bay Soundings, subscribe |
| /events/ | Events and Meetings Calendar | Planned: The Events Calendar views restyled; feeds the home and news pages |
| /social-media/ | Social Media | Planned: directory of TBRPC and program accounts |
| /news/media-contacts | Media Contacts | Planned: press contact, logos link, recent releases |
| /nasa-brand-center/ | Brand Center | Planned: logos, colors, photo use, templates for member governments and partners |
| /about/ | About TBRPC | Planned: who we are, history since 1962, member governments, leadership, staff |
| /budgets-plans-and-reports/ | Budgets, Plans and Reports | Planned: Initiatives Plan, annual reports, budget, CEDS, Regulatory Plan |
| /budgets-plans-and-reports/agency-financial-reports/ | Financial Reports | Planned: audited financial statements and budgets by year |
| science.nasa.gov/3d-resources/ | 3D Resources | Planned: downloadable 3D models and AR assets, under Planning Tools |
| /interactives/ | Interactives | Planned: apps and simulations, under Planning Tools |
| plus.nasa.gov | Regional Information Center | Prototyped (`information-center.html`) |
| /get-involved/ | Get Involved | Prototyped (`get-involved.html`) |
| /multimedia/ | Planning Tools and Visualizations | Prototyped (`tools.html`) |

Suggested build order for the remaining templates: About, Budgets/Plans/Reports,
Events, Newsletters, Recently Published, then the smaller directory pages.

## Round three additions (2026-12-01, evening)

Direction: **Concept B only.** Concept A is retired and no longer maintained.

- NASA-style footer on every page: logo, agency name and mission, "Join Us",
  a three-column site tree, Follow with social icons, legal links row, and
  "Page Last Updated / Page Editor / Responsible Official" metadata. In
  WordPress this metadata comes from the post's modified date and author, plus
  a per-page "responsible official" field.
- Header stretched to the viewport edges like nasa.gov on wide screens
  (Explore and search at far left, logo centered, section menus at far right).
  Thinner underlines site-wide.
- **Projects** page (nasa.gov/missions): status tabs, search, program, county
  and year filters over a card grid. Built from live-site projects.
- **Events and Meetings** page (nasa.gov/events): upcoming and past tabs, type
  filters, month groupings, past events link to recordings and materials,
  annual events block.
- **Organization** page (nasa.gov/organization): the Council as governing body,
  officers, committees, Executive Director, Deputy, six program areas, and the
  boards and coalitions grid. Names marked "to be confirmed" need staff input.
- **Regional Vital Signs** strip at the top of the Information Center
  (science.nasa.gov earth indicators): five stat tiles with sparklines.
  Values are illustrative; indicators and data sources to be chosen with staff.

Pages in Concept B now: home, information-center, get-involved, news, events,
projects, organization, tools. All generated by `concepts/b-explore/build.py`.

## Round four additions (2026-12-01, late)

Direction changes: logo moves to the far left with Explore and search beside
it; the hero headline is now "Planning for the Future of Tampa Bay"; dropdown
hover pills and double focus rings removed; thinner underlines.

Contrast check on the Concept B palette: every text pairing passes WCAG AA
4.5:1. Smallest margin is the source line on dark tiles at 5.1:1; most pairs
are above 7:1 and white-on-dark is 16:1.

### New page templates and the inspiration behind each

| Page | File | Modeled on |
|---|---|---|
| Who We Are (About hub) | `about.html` | naco.org/page/about-naco, naco.org/page/leadership-governance |
| What Guides Us | `guides.html` | tbep.org/about-tbep/what-guides-us |
| Our Members | `members.html` | abag.ca.gov/about-abag/what-we-do/our-members |
| Membership Benefits | `membership.html` | centralina.org/about/centralina-membership |
| Leadership | `leadership.html` | tampabay.org/leadership |
| Organization | `organization.html` | nasa.gov/organization |
| Services | `services.html` | centralina.org/services |
| Reserve the Council Chambers | `meeting-space.html` | migcom.com/meeting-space |
| Get Involved | `get-involved.html` | nasa.gov/get-involved |
| How to Attend a Meeting | `attend.html` | suncoasttpa.org/how-to-attend-a-meeting |
| Projects | `projects.html` | nasa.gov/missions |
| Events and Meetings | `events.html` | nasa.gov/events |
| News and Events | `news.html` | nasa.gov/news |
| In the News | `in-the-news.html` | tbep.org/in-the-news |
| Regional Information Center | `information-center.html` | plus.nasa.gov |
| Regional Vital Signs | `vital-signs.html` | vitalsigns.mtc.ca.gov, science.nasa.gov earth indicators |
| Planning Tools and Visualizations | `tools.html` | nasa.gov/multimedia |
| Developments of Regional Impact | `dri.html` | Common inquiry; links to FloridaCommerce DRI database |
| Homepage | `index.html` | nasa.gov |

### Vital Signs architecture (decided)

- Indicators are pulled from source APIs on a schedule (Census, BLS, BEA,
  NOAA, OpenFEMA, EPA AirNow, FloridaCommerce) and partner datasets such as the
  Tampa Bay Partnership's State of the Region, citing its published
  methodology. Every tile shows its source.
- Stored in WordPress with metadata (source, endpoint, cadence, last refresh,
  caveats). Charts render from stored data; a failed fetch shows the last good
  value with its date. No manual maintenance.
- Indicator groups map to CEDS goals so the annual EDA report is a snapshot of
  the page. A disaster recovery group tracks FEMA obligations after the 2024
  storms.

### Still placeholders needing staff input

Names of Council members, officers and the Executive Director; city
membership roster; dues; meeting room capacity and rates; mission and vision
wording; history dates marked "to be confirmed"; DRI examples; all Vital Signs
values; news coverage entries; recording durations.

## Initiatives Plan 2025–2029 applied (2026-12-01)

Sarah shared the adopted plan. Content now drawn from it: exact mission and
vision; six core values (Integrity, Collaboration, Innovation, Sustainability,
Quality, Resilience); Executive Director Wren Krahl, CP-PHR; membership of
6 counties, 23 municipalities, 3 ex officio, 3 gubernatorial appointees; the
three pillars (regional collaboration, technical assistance, intergovernmental
coordination via the Government Liaison Program); three strategic priorities;
the Regional Information Center named as a Priority 3 initiative; ABCM founded
1985; the Coalition's 7 counties, 26 municipalities and 100+ private partners.

Look and feel from the plan: Merriweather headlines in teal or white on
yellow blocks, Public Sans body, yellow-outlined callouts, full-bleed photo
bands. Concept B now uses Merriweather 900 for H1 and H2 to match.

Responsive fixes: page-header padding no longer removes side gutters below
1280px; right-hand menus compact at 1320px and fold into Explore below 1120px;
sub-navigation uses safe centering so the first item never clips.

Note: the public artifact link cannot be republished without Sarah's approval
in the app; a fresh private link carries the current version.

## Round five: full demo build (2026-12-01, night)

Sarah asked for a fully realized demo rather than a concept. Concept B now has
55 linked pages with no dead internal links. Remaining `#` links are
placeholders for external sites or for list items below the ones prototyped.

### Structural decisions from this round

- **TBRPC+ Live** replaces "Information Center" in the header, with a Live
  badge like NASA+. It is the Regional Information Center, reframed as live
  data about the region: Vital Signs from source APIs, live webcams, weather
  and tides, traffic and ports, live economic indicators, disaster recovery
  feeds, and meetings as they stream. Nothing on it is hand-maintained.
- **Multimedia** replaces "Planning Tools" and now holds the Council's own
  work products: Plans, Documents and Reports (the library), maps and apps,
  3D and AR, StoryMaps and dashboards, videos, photo library, newsletters.
- **Shared tags.** Every resource carries Topic, Program, Committee and
  Project tags. The same four taxonomies apply to news, events, recordings,
  projects and documents, so a tag on any item leads to everything related.
  In WordPress: four shared taxonomies registered across all post types, with
  Document Library Pro, The Events Calendar and posts all using them.
- Footer stretched to match the header on wide screens.

### Pages added this round

Program pages (6): resiliency, emergency, environment, economy, civictech, maps.
Committee pages (6): council, abcm, coalition, lepc, stormwater, scenic.
Single templates: article, event, project, recording, resource.
Utility: staff, careers, rfps, contact, newsletters, media, brand,
accessibility, privacy, documents, webcams, search, summit, awards,
hub-hurricane, subscribe, public-records, request-assistance, sitemap.

All generated by `concepts/b-explore/build.py`. `sitemap.html` lists every page.

## Live cameras research (2026-12-01)

Public landmark cameras found by web search, now listed on `webcams.html`
with operator and source link. Not yet verified as currently streaming;
embedding will need each operator's permission or embed code.

| Place | Operator |
|---|---|
| Gulfport Casino, beach and marina | The Gabber Newspaper |
| Sunshine Skyway, Howard Frankland, Gandy | FDOT via FL511 |
| Anna Maria City Pier; Hudson Beach; USF Marine Science; SkyTower | FOX 13 |
| Clearwater Beach | Hilton Clearwater Beach (also Frenchy's, Pier House 60) |
| Downtown Tampa skyline | EarthCam at the Epicurean Hotel |
| Hillsborough River | SkylineWebcams at University of Tampa |
| St. Pete Pier and marina | City of St. Petersburg |
| Manatee Viewing Center, Apollo Beach | Tampa Electric (seasonal, two cameras) |
| Homosassa Springs (above and underwater) | Florida State Parks with Save the Manatee Club |
| Crystal River | Discover Crystal River |
| Anclote River near Elfers | USGS with Pasco County |
| Werner-Boyce Salt Springs, Port Richey; St. Joseph Sound, Dunedin; Bradenton Beach | EarthCam |
| Port Tampa Bay cruise terminal | Port Tampa Bay |
| Fort De Soto historic fort (wildlife) | Eckerd College |

Gaps: no public landmark camera found for Hernando County (Weeki Wachee or
Hernando Beach), Tarpon Springs sponge docks, Safety Harbor pier or the
Courtney Campbell Causeway. Those would be good partner asks. Vital Signs
renamed Regional Indicators at Sarah's request.

## Round six (2026-12-01, late evening)

- Header: Explore and search beside the logo; News and Events, Multimedia, and
  a yellow LIVE DATA badge at right. "Resources" renamed back to Multimedia.
- Explore menu: Council and Committees split into The Council and Committees
  and Coalitions; a Services section added; every panel title links to its
  landing page (program pages, services, council, about).
- Homepage: Recently Published row with link to a new `recent.html` feed;
  homepage sections full width; "Convening the Tampa Bay Region Since 1962".
- Live Cameras: real operator streams embedded click-to-play (FOX 13 wetmet
  frames, EarthCam HLS, YouTube for Tampa Electric, Explore.org, Crystal River,
  SkylineWebcams; Gulfport via The Gabber's Ozolio embed). Titles link to the
  source. Four cameras remain stills (FDOT, USGS, Port, Fort De Soto). The
  Claude preview blocks third-party video; streams play on the real site.
  Operators should be asked for permission before launch.
- Program pages now carry the live site's staff contacts (Alana Todd, Amy
  Bidwell, Sarah Vitale, Ashley Mott, Sarah Haslinger), the live sub-activity
  lists, and recent projects from each program's page. Staff directory lists
  all 17 staff with extensions. Committee pages name their staff leads.
- Copy: Oxford commas in series; two-item pairs left alone. Breadcrumbs use
  chevrons. Vital Signs renamed Regional Indicators.

### Live-site issues found in the audit (fix in the rebuild)
Staging-host links on Upcoming Meetings "View All"; mailto mismatches on the
Emergency Management and About pages; malformed "Hazard Vulnerability
Assessments" link; RRAP link pointing to the Coalition page; inconsistent
committee names; footer copyright 2018-2023; Disaster Recovery Hub and RIC on
Notion; PDFs on SharePoint.
