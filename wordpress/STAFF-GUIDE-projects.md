# Recent Projects Page: Staff Guide

The Recent Projects page (/projects/) lists every blog post in the **Recent Projects** category. It updates on its own; visitors see changes on their next visit. Older work belongs in the Document Library rather than this page.

## Adding a project
1. Posts → Add New. Write the post as usual.
2. Category: **Recent Projects**.
3. Featured image: required (it is the card picture).
4. Tags:
   - One or more program tags: **Data & Technology Projects**, **Resiliency Planning Projects**, **Emergency Preparedness Projects**, **Environmental Planning Projects**, **Economic Development Projects**. The first one in that order becomes the card's label. **Data & Technology Projects** (slug `data-technology-projects`; create it once), **Civic Technology Projects**, and **GIS** all show as Data & Technology. Use Data & Technology Projects for new posts.
   - One status tag, only while the project isn't finished: **Upcoming Project**, **In Progress Project** (slug `active-project`), or **Ongoing Project**. Finished projects need no status tag.
5. Publish.

## Status tags (one-time setup)
Create these tags in Posts → Tags. The **slug** must match exactly:

| Name | Slug | Use for |
|---|---|---|
| Upcoming Project | upcoming-project | Not started yet |
| In Progress Project | active-project | Has an end date and is underway |
| Ongoing Project | ongoing-project | Continuing work with no end date |

Upcoming, In Progress, and Ongoing projects get a badge on their picture. Any project without one of these tags counts as Completed and gets no badge. The All / Upcoming / In Progress / Ongoing / Completed buttons appear once at least one project has a status, and each button only appears if a project has that status. When a project finishes, remove its status tag. The older **Completed Project** tag (`completed-project`) still works but isn't needed.

## Area
Set the Area with county tags, named with just the county (Pinellas, not Pinellas County). Create these tags once in Posts → Tags. The **slug** must match exactly:

| Name | Slug |
|---|---|
| Citrus | citrus |
| Hernando | hernando |
| Hillsborough | hillsborough |
| Manatee | manatee |
| Pasco | pasco |
| Pinellas | pinellas |
| Region-Wide | region-wide |
| Outside the Region | outside-region |

- Add one tag for each county the project covers. A project tagged Hillsborough, Pasco, and Pinellas shows "Hillsborough, Pasco, Pinellas" on its card and appears under each of those counties in the Area filter. Up to four counties are listed by name; five or more show as "Multiple Counties" but still appear under each county.
- Use **Region-Wide** for work that covers the whole region. The card says "Tampa Bay Region" and the project appears under every county.
- Use **Outside the Region** for work done for a client outside the six counties (for example, the Southwest Florida Resiliency Hub). The card says "Outside the Region", and the Area filter gets its own Outside the Region option. Don't add county tags to these.
- County tags always win. Posts without any county tag fall back to place names in the title and the start of the post (county names, plus Clearwater, Largo, St. Petersburg, Dunedin, New Port Richey, Port Richey, Brooksville, and Bradenton). That guess can be wrong; for example, "Tampa-St. Petersburg-Clearwater MSA" reads as Pinellas only. Tag the post to fix it.
