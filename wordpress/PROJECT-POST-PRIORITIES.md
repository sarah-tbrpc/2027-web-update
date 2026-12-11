# Project Posts: Fix Order

From a REST audit of tbrpc.org on December 11, 2026. It covers all 46 posts in the Recent Projects category.

## What the audit found

- **None of the 46 posts use the new layout yet.** Every post is still built in Elementor, with no Project Details, Timeframe, For Members, or Deliverables & Resources section. Clearwater is written, but it isn't pasted yet.
- **11 posts have no county tag**, so they don't appear when someone filters by county. The county is in the title of almost all of them, so these are quick fixes.
- **1 typo tag.** "manateee" (three e's) is on Annual Disaster Planning Guides, so that post doesn't appear under Manatee.
- **32 posts have no status tag.** That's fine for finished work: no tag means Completed. But any of those that are still going show as Completed, with a single year.
- **9 posts have under 100 words.** They need real content, not just a new layout.
- **4 posts are resource hubs, not projects:** Data Center, Resilient Shorelines, Red Tide, and Hurricane. They are long, living pages and shouldn't be forced into the project layout.

---

## Step 1: Tags only (about 30 minutes, no layout changes)

Do this first. The filters on /projects/ improve right away for every post, and the member pages we may build later depend on these tags.

### 1a. Fix the typo tag
1. On **Annual Disaster Planning Guides for Participating Counties** (48048), add **Manatee** and remove **manateee**.
2. Go to Posts > Tags and delete **manateee**.

### 1b. Add the missing county tags

| Post | ID | Add |
|---|---|---|
| Economic Analysis of Multi-Use Trails in Hillsborough County | 51665 | Hillsborough |
| Visualizing Downtown Clearwater | 51336 | Pinellas |
| 2025 Hernando County Vulnerability Assessment | 50533 | Hernando |
| 2025 Citrus County Vulnerability Assessment | 50532 | Citrus |
| An Industrial Land Strategy for Hernando County | 49790 | Hernando |
| Clearwater US 19 Conceptual Animations & Video Production | 48046 | Pinellas |
| Conceptual Master Planning in Downtown New Port Richey | 48043 | Pasco |
| Largo Medical Arts District Strategic Plan | 48036 | Pinellas |
| A Visioning Exercise in Resilient Design: Main Street, New Port Richey | 48477 | Pasco |
| Visualizing Development Strategies for Highway U.S. 19 in Pasco | 48033 | Pasco |
| An Industrial Land Strategy for Pasco County | 48633 | Pasco |

### 1c. Confirm status on recent untagged posts
These have no status tag, so they show as Completed. Add **active-project** or **ongoing-project** to any that are still underway.

| Post | ID | Year |
|---|---|---|
| Economic Analysis of Multi-Use Trails in Hillsborough County | 51665 | 2026 |
| Southwest Florida Resiliency Hub | 51490 | 2026 |
| Visualizing Downtown Clearwater | 51336 | 2026 (staff said it started in 2023) |
| Roadmap to Adaptation | 50534 | 2025 |
| 2025 Hernando County Vulnerability Assessment | 50533 | 2025 |
| 2025 Citrus County Vulnerability Assessment | 50532 | 2025 |
| Tampa Bay Regional Inundation Coordination (TBRIC) | 48628 | 2023 |
| Project Phoenix 2.0 | 48047 | 2023 |
| Tampa Bay Catastrophic Plan | 48037 | 2023 |
| Regional Evacuation Study for Tampa Bay | 48038 | 2023 |

---

## Step 2: Move posts to the new layout, in this order

Use `project-post-starter.html` for each post. The order puts work done **for a specific member government** first, because that's what a commissioner or city manager looks for at budget time. Regional work comes next, and older work last.

### Tier 1: Recent work for a specific member (do these first)
| # | Post | ID | Note |
|---|---|---|---|
| 1 | Visualizing Downtown Clearwater | 51336 | Already written. Just paste it. |
| 2 | 2025 Hernando County Vulnerability Assessment | 50533 | Thin (102 words). Add findings and the report link. |
| 3 | 2025 Citrus County Vulnerability Assessment | 50532 | Thin (113 words). Can reuse the Hernando structure. |
| 4 | Economic Analysis of Multi-Use Trails in Hillsborough County | 51665 | Newest post. |
| 5 | Annual Disaster Planning Guides for Participating Counties | 48048 | Ongoing. Shows repeat yearly value to three counties. |
| 6 | Local Mitigation Strategy Updates | 48097 | Ongoing. A required plan we help members with. |
| 7 | An Industrial Land Strategy for Hernando County | 49790 | |
| 8 | Economic Impact and Tourism Analysis of The Florida Aquarium | 49881 | |
| 9 | Clean Air Tampa Bay Climate Action Planning | 48946 | Active, four counties. Thin (95 words). |

### Tier 2: Current regional flagships
| # | Post | ID | Note |
|---|---|---|---|
| 10 | Tampa Bay Coastal Master Plan | 50000 | Active. |
| 11 | Resilience Roadmap | 51299 | Very thin (55 words). Needs content. |
| 12 | Roadmap to Adaptation | 50534 | Thin (98 words). |
| 13 | Southwest Florida Resiliency Hub | 51490 | Outside the region. Shows our reach beyond it. |
| 14 | 2023 Economic Valuation of Tampa Bay | 48945 | Good source of value figures for members. |
| 15 | Tampa Bay Regional Inundation Coordination (TBRIC) | 48628 | |
| 16 | Project Phoenix 2.0: The Recovery | 48047 | |
| 17 | Tampa Bay Catastrophic Plan | 48037 | |
| 18 | Regional Evacuation Study for Tampa Bay | 48038 | Thin (77 words). |

### Tier 3: Earlier work for a specific member (2022 to 2023)
| # | Post | ID |
|---|---|---|
| 19 | MacDill Air Force Base Military Installation Resilience Review | 49177 |
| 20 | Largo Medical Arts District Strategic Plan | 48036 |
| 21 | Suncoast Parkway Extension Corridor Land Use | 48044 |
| 22 | Clearwater US 19 Conceptual Animations & Video Production | 48046 |
| 23 | Visualizing Development Strategies for Highway U.S. 19 in Pasco | 48033 |
| 24 | Conceptual Master Planning in Downtown New Port Richey | 48043 |
| 25 | A Visioning Exercise in Resilient Design: Main Street, New Port Richey | 48477 |
| 26 | An Industrial Land Strategy for Pasco County | 48633 |
| 27 | Clear Sky Tampa Bay | 47995 |

### Tier 4: Ongoing programs and products
| # | Post | ID | Note |
|---|---|---|---|
| 28 | TBRPC's ArcGIS GeoHub | 49071 | Very thin (33 words). |
| 29 | Stormwater Stewardship Month | 50183 | |
| 30 | Bay Soundings | 47993 | |
| 31 | Tarpon Tag | 47334 | |
| 32 | Florida's Coast-to-Coast Trail | 48508 | |

### Tier 5: Older regional studies (2019 to 2022), light touch only
For these, add Timeframe, Project Details, and a link to the report. Skip For Members unless the work is still used.

| # | Post | ID |
|---|---|---|
| 33 | Safe Shelter Hurricane Shelter Vulnerability Assessment | 48095 |
| 34 | Model Shoreline Ordinance Template | 46035 |
| 35 | Resilient Ready Tampa Bay | 48003 |
| 36 | Resilience & Energy Assessment of Housing and Communities | 48085 |
| 37 | Comprehensive Planning for Clean Water | 16400 |
| 38 | Taking Stock: Climate-Driven Heat Impacts | 48092 |
| 39 | Peril of Flood Checklist & Workshops | 48094 |
| 40 | CSAP SLR Recommendations 2019 | 48093 |
| 41 | Resilient Tampa Bay Transportation | 48091 |

### Separate decision: the resource hubs
Data Center Resource Hub (50949), Resilient Shorelines Resource Hub (49493), Red Tide Resource Hub (48531), and Hurricane Resource Hub (48519).

These are living pages of 900 to 1,900 words each. Leave them out of the project layout for now. Decide later whether they get their own hub layout and stay listed on /projects/.

---

## Pace
- **Step 1:** one sitting.
- **Tier 1:** about 9 posts, at 20 to 30 minutes each if the facts are at hand.
- **Tiers 2 and 3:** a few posts a week, spread across staff by program.
- **Tier 5:** batch these. Most need only the details box and a report link.
