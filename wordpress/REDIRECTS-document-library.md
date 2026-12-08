# Redirects: Document Library Replaces the Meeting Materials Library

Add these in **Yoast SEO → Redirects** (Yoast SEO Premium). All are **301 Moved Permanently**.

Paste the latest `library.html` into the Document Library widget first, so the library understands the `?tag=` links below.

## 1. Plain Redirects (Redirects Tab)

| Old URL | New URL | Why |
|---|---|---|
| `/meeting-materials-library/` | `/document-library/?type=meetings` | The old Meeting Materials Library page |
| `/council-meeting-materials/` | `/document-library/?type=meetings&committee=Council` | **Edit the existing redirect.** It already sends this address to `/meeting-materials-library/`; point it straight here so there's no redirect chain |
| `/document-category/meeting-materials/` | `/document-library/?type=meetings` | Document Library Pro's own Meeting Materials category page |
| `/document-category/document-library/` | `/document-library/` | Document Library Pro's own Document Library category page |
| `/document-tag/future-of-the-region-awards/` | `/document-library/` | This tag has no documents, so it goes to the library home |

Leave `/abm-meeting-agendas/` alone. It already goes to the ABM page.

## 2. One Regex Redirect for All Old Tag Pages (Regex Redirects Tab)

Add this **after** the Future of the Region rule above, so that rule wins for its address.

| Old URL (regex) | New URL |
|---|---|
| `^document-tag/([^/]+)/?$` | `/document-library/?tag=$1` |

This covers every `/document-tag/.../` page. Each one opens the library with the matching filter already on:

| Old tag page | Opens the library filtered to |
|---|---|
| `/document-tag/agency-on-bay-and-coastal-management/` | Agency on Bay and Coastal Management |
| `/document-tag/ceds/` | Comprehensive Economic Development Strategy (CEDS) Committee |
| `/document-tag/clean-air-tampa-bay/` | Clean Air Tampa Bay |
| `/document-tag/coalition-workgroups/` | Regional Resiliency Coalition |
| `/document-tag/courtney-campbell/` | Courtney Campbell Scenic Highway |
| `/document-tag/economic-development/` | Economic Development |
| `/document-tag/emergency-preparedness/` | Emergency Management |
| `/document-tag/environmental-planning/` | Environmental Planning |
| `/document-tag/lepc/` | Local Emergency Planning Committee |
| `/document-tag/resiliency-planning/` | Resiliency Planning |
| `/document-tag/stormwater-committee/` | Stormwater Education and Training Committee |
| `/document-tag/stormwater-funding/` | A search for "stormwater funding" (5 documents) |
| `/document-tag/tampa-bay-regional-planning-council/` | Council |
| `/document-tag/tbrrc/` | Regional Resiliency Coalition |
| `/document-tag/technical-assistance/` | Technical Assistance |

## 3. Other Cleanup

- **Tab bar in the header:** the "Meeting Materials Library" tab links to the old page. Either remove it, or change its link to `/document-library/?type=meetings` and rename it "Meeting Materials". The redirect covers it either way, but a direct link skips the extra hop.
- **Links in menus and pages:** search the site for links to `meeting-materials-library` (menus, committee pages such as LEPC, ABCM, and Stormwater) and change them to the matching link from the staff guide, for example `/document-library/?type=meetings&committee=lepc`.
- **Old page:** once the redirect works, set the Meeting Materials Library page to **Draft** so it drops out of the sitemap. Keep it as a backup for now; don't delete it.
- **Test page:** `/document-library-test/` is published and listed in the sitemap. Set it to **Draft** (or **Private**) when you no longer need it.
- **Clear caches:** clear the WP Engine cache after adding the redirects, then test each old address in a private window.
