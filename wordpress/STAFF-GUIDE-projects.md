# Recent Projects Page: Staff Guide

The Recent Projects page (/projects/) lists every blog post in the **Recent Projects** category. It updates on its own; visitors see changes on their next visit. Older work belongs in the Document Library rather than this page.

## Adding a project
1. Posts → Add New. Write the post as usual.
2. Category: **Recent Projects**.
3. Featured image: required (it is the card picture).
4. Tags:
   - One or more program tags: **Civic Technology Projects**, **GIS**, **Resiliency Planning Projects**, **Emergency Preparedness Projects**, **Environmental Planning Projects**, **Economic Development Projects**. The first one in that order becomes the card's label. **Civic Technology Projects** and **GIS** both show as Data & Technology.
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
Area comes from place names in the title and the start of the post: county names, plus Clearwater, Largo, St. Petersburg, Dunedin (Pinellas), New Port Richey and Port Richey (Pasco), Brooksville (Hernando), Bradenton (Manatee). A post naming three or more counties, or none, shows as **Multiple Counties**. To place a project in a county, name the county in the title or first sentence.
