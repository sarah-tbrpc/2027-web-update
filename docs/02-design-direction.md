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

## Concept A: Horizon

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
