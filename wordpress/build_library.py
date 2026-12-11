"""Builds the Document Library widget for tbrpc.org.

  dist/library.html   paste into an HTML widget on the Document Library page
  ../concepts/b-explore/wp-library/index.html   preview on GitHub Pages

The widget reads every Document Library Pro entry live from the WordPress REST API
(/wp-json/wp/v2/dlp_document), so documents staff add in WordPress appear on their own.
Staff control it from WordPress alone:
  - Type tabs: add a document category named exactly like a tab (for example "Reports & Studies").
    Without one, the type is read from the title.
  - Program and committee filters: the document tags already in use.
  - Area filter: Regional unless a tag or the title names a county or city. Tag a document
    "Regional" (or "Region-Wide"), a county ("Pasco" or "Pasco County"), or a city ("Largo", filed under its county) to set it.
  - Most Requested: tag a document "Most Requested". Without any, the four listed in FEATURED show.
"""
import json, pathlib

HERE = pathlib.Path(__file__).parent
DIST = HERE / 'dist' / 'library.html'
PREVIEW = HERE.parent / 'concepts' / 'b-explore' / 'wp-library' / 'index.html'
FOOTER = json.loads((HERE / 'footer.json').read_text())
NEWSLETTER = dict(FOOTER['follow_links']).get('TBRPC Newsletters', '/contact/')

CONFIG = {
    'types': [['Meeting Materials', 'Meeting Materials', '#8A6D1A', ''],
              ['Plans and Strategies', 'Plans & Strategies', '#185568', 'PLAN'],
              ['Reports and Studies', 'Reports & Studies', '#3F7F88', 'REPORT'],
              ['Guides and Toolkits', 'Guides & Toolkits', '#A85A16', 'GUIDE'],
              ['Funding and Grants', 'Funding & Grants', '#6B5B95', 'FUND'],
              ['Governance and Membership', 'Governance & Membership', '#0E2229', 'GOV']],

    # live document tags -> filters
    # Program order matches the site menu (Data & Technology last).
    'programOrder': ['Resiliency Planning', 'Emergency Management', 'Environmental Planning', 'Economic Development', 'Data & Technology'],
    'programTags': {'Economic Development': 'Economic Development', 'Emergency Preparedness': 'Emergency Management',
                    'Environmental Planning': 'Environmental Planning', 'Resiliency Planning': 'Resiliency Planning',
                    'Data & Technology': 'Data & Technology', 'Civic Technology': 'Data & Technology',
                    'Geographic Information Systems': 'Data & Technology', 'GIS': 'Data & Technology', 'Stormwater Funding': 'Environmental Planning',
                    'Clean Air Tampa Bay': 'Environmental Planning'},
    'committeeTags': {'Tampa Bay Regional Planning Council': 'Tampa Bay Regional Planning Council', 'Agency on Bay and Coastal Management': 'Agency on Bay and Coastal Management',
                      'Tampa Bay Local Emergency Planning Committee': 'Local Emergency Planning Committee',
                      'Tampa Bay Regional Resiliency Coalition': 'Regional Resiliency Coalition',
                      'Tampa Bay Regional Resiliency Coalition Work Groups': 'Regional Resiliency Coalition',
                      'Stormwater Committee': 'Stormwater Education and Training Committee', 'Courtney Campbell': 'Courtney Campbell Scenic Highway',
                      'Comprehensive Economic Development Strategy Committee': 'Comprehensive Economic Development Strategy (CEDS) Committee'},
    'committeeProgram': {'Agency on Bay and Coastal Management': 'Environmental Planning', 'Local Emergency Planning Committee': 'Emergency Management',
                         'Regional Resiliency Coalition': 'Resiliency Planning', 'Stormwater Education and Training Committee': 'Environmental Planning',
                         'Comprehensive Economic Development Strategy (CEDS) Committee': 'Economic Development', 'Courtney Campbell Scenic Highway': 'Environmental Planning'},
    # same colors as the event calendar and the header's upcoming events (EV_STYLE in concepts/b-explore/build.py)
    'committeeColor': {'Tampa Bay Regional Planning Council': '#185568', 'Agency on Bay and Coastal Management': '#E59641', 'Local Emergency Planning Committee': '#D8402B',
                       'Regional Resiliency Coalition': '#C97A1F', 'Stormwater Education and Training Committee': '#3F7F88',
                       'Courtney Campbell Scenic Highway': '#4F7A3A', 'Comprehensive Economic Development Strategy (CEDS) Committee': '#5C6B8A'},
    # each program takes the color of its main group
    'programColor': {'Resiliency Planning': '#C97A1F', 'Emergency Management': '#D8402B', 'Environmental Planning': '#4F7A3A',
                     'Economic Development': '#5C6B8A', 'Data & Technology': '#185568'},
    # meeting titles that name a committee without a tag
    'titleCommittee': [[r'\bABCM\b|Bay and Coastal', 'Agency on Bay and Coastal Management'],
                       [r'\bLEPC\b|\bHMEP\b|Emergency Planning', 'Local Emergency Planning Committee'],
                       [r'Resiliency Coalition|Coalition|Work ?Group|\bWG\b|RISWG|Sustainability and Resiliency Network', 'Regional Resiliency Coalition'],
                       [r'Stormwater', 'Stormwater Education and Training Committee'],
                       [r'Courtney Campbell|Scenic Highway|\bCAC\b', 'Courtney Campbell Scenic Highway'],
                       [r'\bCEDS\b', 'Comprehensive Economic Development Strategy (CEDS) Committee'],
                       [r'\bTBRPC\b|Council Meeting|Executive Budget|Nominating', 'Tampa Bay Regional Planning Council']],
    # type from the title when no type category is set; first match wins
    'titleType': [['Governance and Membership', r'Annual Report|Roster|Policies|About the LEPC|Bylaws'],
                  ['Funding and Grants', r'Funding|Funded|NOFO|\bRFP\b|Application'],
                  ['Reports and Studies', r'Analysis|Study|Report|Assessment|Impacts?\b|Profile|White Paper|Debrief|Survey|Projections|Valuation'],
                  ['Plans and Strategies', r'\bPlan\b|Strateg(y|ies)|\bCEDS\b|Strategic|Guidebook|Ordinance|Conceptual'],
                  ['Guides and Toolkits', r'Guide|Toolkit|Template|Evacuate or Stay|Materials|Presentation|Resources|Hub$|Flyer|Graphics']],
    'meetingWords': r'Meeting|Agenda|Webinar|Summit|Forum|Session|Committee|Workshop|\bWG\b|Work ?Group|Network',
    # title, one-line description, image from the Media Library, where to anchor the crop, optional zoom (trims white margins)
    # Most Requested card beside the search, one document at a time; False hides it
    'showFeatured': True,
    'featured': [['TBRPC Initiatives Plan 2025-2029', 'The Council’s five-year plan: mission, vision, values, and priorities.', 'https://tbrpc.org/wp-content/uploads/2026/08/Initiatives-Plan.png', 'center 12%', 1.3],
                 ['Tampa Bay Comprehensive Economic Development Strategy (CEDS)', 'The region’s economic development strategy and priorities.', 'https://tbrpc.org/wp-content/uploads/2026/11/Tampa-Plant-Park-768x512.jpeg', 'center'],
                 ['2025 Hazardous Materials Emergency Plan', 'How the region prepares for hazardous materials releases.', 'https://tbrpc.org/wp-content/uploads/2023/10/HMEP-768x266.jpg', '30% center'],
                 ['Data Center White Paper, 2026', 'Guidance for local governments weighing data center proposals.', 'https://tbrpc.org/wp-content/uploads/2026/08/Data-center-scaled-e1786035133430-768x488.jpg', 'center']],
    # older edition -> newer edition (the older one shows a note with an Open It link to the newer one)
    'superseded': {'TBRPC Initiatives Plan 2019-2024': 'TBRPC Initiatives Plan 2025-2029', 'TBRPC Strategic Policy Plan': 'TBRPC Initiatives Plan 2025-2029',
                   'TBRPC Regulatory Plan, 2022-2023': 'TBRPC Regulatory Plan, 2024-2025', 'TBRPC Regulatory Plan, 2023-2024': 'TBRPC Regulatory Plan, 2024-2025',
                   'FY2026 Stormwater Education Funding Application Materials': 'FY2027 Stormwater Education Funding Application Materials',
                   'FY2025 Stormwater Education Application': 'FY2027 Stormwater Education Funding Application Materials',
                   'FY2024 Stormwater Education Application': 'FY2027 Stormwater Education Funding Application Materials',
                   'FY2025 Stormwater Funding NOFO': 'FY2027 Stormwater Education Funding Application Materials',
                   'Stormwater Funding RFP 2024': 'FY2027 Stormwater Education Funding Application Materials',
                   'LEPC HAZMAT Plan': '2025 Hazardous Materials Emergency Plan',
                   '2023 Hazardous Materials Emergency Plan': '2025 Hazardous Materials Emergency Plan'},
    # Area filter: Regional or a county. A document is Regional unless a tag or its title names
    # a county or a city in it (a Tampa study files under Hillsborough County).
    # Staff can set it with doc tags: "Regional", a county ("Pasco County"), or a city ("Largo").
    'counties': {'Citrus County': r'\bCitrus County\b', 'Hernando County': r'\bHernando\b', 'Hillsborough County': r'\bHillsborough\b',
                 'Manatee County': r'\bManatee County\b', 'Pasco County': r'\bPasco\b', 'Pinellas County': r'\bPinellas\b'},
    # cities, used only to file a document under its county: city, county, title pattern
    'cities': [['Brooksville', 'Hernando County', r'\bBrooksville\b'], ['Crystal River', 'Citrus County', r'\bCrystal River\b'],
               ['Inverness', 'Citrus County', r'\bInverness\b'], ['Tampa', 'Hillsborough County', r'\bTampa\b(?! Bay)'],
               ['Plant City', 'Hillsborough County', r'\bPlant City\b'], ['Temple Terrace', 'Hillsborough County', r'\bTemple Terrace\b'],
               ['Bradenton', 'Manatee County', r'\bBradenton\b'], ['Palmetto', 'Manatee County', r'\bPalmetto\b'],
               ['Dade City', 'Pasco County', r'\bDade City\b'], ['New Port Richey', 'Pasco County', r'\bNew Port Richey\b'],
               ['Port Richey', 'Pasco County', r'(?<!New )\bPort Richey\b'], ['Zephyrhills', 'Pasco County', r'\bZephyrhills\b'],
               ['Clearwater', 'Pinellas County', r'\bClearwater\b'], ['Dunedin', 'Pinellas County', r'\bDunedin\b'],
               ['Gulfport', 'Pinellas County', r'\bGulfport\b'], ['Largo', 'Pinellas County', r'\bLargo\b'],
               ['Oldsmar', 'Pinellas County', r'\bOldsmar\b'], ['Pinellas Park', 'Pinellas County', r'\bPinellas Park\b'],
               ['Safety Harbor', 'Pinellas County', r'\bSafety Harbor\b'], ['St. Pete Beach', 'Pinellas County', r'\bSt\.? Pete Beach\b'],
               ['St. Petersburg', 'Pinellas County', r'\bSt\.? Petersburg\b'], ['Tarpon Springs', 'Pinellas County', r'\bTarpon Springs\b']],
    'popular': ['Hurricane', 'Stormwater', 'Economic Impact', 'Resiliency', 'CEDS', 'Funding', 'Hazardous Materials'],
}

CSS = r"""
#tbx-library{--hd:#18596B;--n:#0E2229;--t:#185568;--tl:#5C9DA5;--tp:#A9CBD1;--ink:#15262C;--ink2:#4A5C62;--line:#D7E2E5;--mist:#F1F6F7;--sun:#E3A538;
  --sans:"Public Sans","Helvetica Neue",Arial,sans-serif;--serif:"Merriweather",Georgia,serif;--focus:0 0 0 3px #fff,0 0 0 6px #E3A538;
  font-family:var(--sans);color:var(--ink);font-size:16px;line-height:1.5;--px:clamp(14px,3vw,40px);width:100%;max-width:1221px;margin:0 auto;padding:0 var(--px);box-sizing:border-box;text-align:left}
#tbx-library *,#tbx-library *::before,#tbx-library *::after{box-sizing:border-box}
#tbx-library button{all:unset;box-sizing:border-box;cursor:pointer;font-family:var(--sans)}
#tbx-library button:focus-visible,#tbx-library a:focus-visible,#tbx-library select:focus-visible,#tbx-library input:focus-visible{outline:none!important;box-shadow:var(--focus)!important;border-radius:6px}
#tbx-library h1,#tbx-library h2,#tbx-library h3,#tbx-library p,#tbx-library ul,#tbx-library ol{margin:0;padding:0}
#tbx-library ul,#tbx-library ol{list-style:none}
#tbx-library li{margin:0}
#tbx-library a{color:var(--t)}
#tbx-library .vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
#tbx-library .tl-head{padding:3rem 0 2rem}
#tbx-library.no-head{padding-top:clamp(2rem,4vw,3rem)}
/* inside an Elementor HTML widget: same top and bottom space as the Projects widget (the Elementor section padding is 0) */
.elementor-widget-html #tbx-library.no-head{padding-top:clamp(2rem,3.5vw,3.125rem);padding-bottom:clamp(3rem,6vw,5rem)}
/* 1221px wide like the Meeting Materials Library; side margins only when the screen is narrower */
@media (min-width:1300px){#tbx-library{--px:0px}}
/* inside an Elementor HTML widget: same side margins as the Projects widget, so the pages line up with each other and the header */
.elementor-widget-html #tbx-library{--px:20px;max-width:none}
@media(min-width:768px){.elementor-widget-html #tbx-library{--px:5vw}}
@media(min-width:1240px){.elementor-widget-html #tbx-library{--px:0px}}
#tbx-library h1{font:900 clamp(2.4rem,5vw,4rem)/1.08 var(--serif);color:var(--hd)!important;letter-spacing:-.01em}
#tbx-library .tl-lede{color:var(--ink2);max-width:46em;font-size:1.1rem;margin-top:.75rem}
#tbx-library .tl-lede2{font-size:1rem;margin:0 0 1.6rem}
#tbx-library h2,#tbx-library h1.tl-title{display:inline-block;font:900 36px/1.2 var(--serif);color:var(--hd)!important;letter-spacing:normal;padding-bottom:5px;border-bottom:4px solid #E59642;margin:0 0 1.1rem}
#tbx-library h1.tl-title{display:block;font-size:clamp(40px,4.2vw,54px);line-height:1.05;padding-bottom:0;border-bottom:0;margin:0 0 .9rem}
#tbx-library .tl-crumbs ol{display:flex;flex-wrap:wrap;align-items:center;list-style:none;margin:0 0 1.25rem;padding:0;font-size:.9rem;color:var(--ink2)}
#tbx-library .tl-crumbs li{margin:0;display:flex;align-items:center}
#tbx-library .tl-crumbs li+li::before{content:"\203A";margin:0 .55rem;opacity:.7;font-size:1.15em;line-height:1}
#tbx-library .tl-crumbs a{color:var(--n);text-decoration:underline;text-underline-offset:3px}
#tbx-library .tl-feat[hidden]{display:none}
#tbx-library .tl-top{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);grid-template-areas:"intro feat";gap:.9rem 2.5rem;align-items:stretch;margin-bottom:1.5rem}
#tbx-library .tl-intro{grid-area:intro}
#tbx-library .tl-intro .tl-search{margin-bottom:0}
/* Popular sits under Most Requested, level with the search bar */
#tbx-library .tl-top .tl-pop{grid-area:feat;align-self:end;min-height:38px;margin:0;position:relative;z-index:1}
#tbx-library .tl-top .tl-feat{grid-area:feat;margin:0}
#tbx-library .tl-feat{position:relative;margin-bottom:1.5rem}
#tbx-library .tl-fin{display:flex;flex-direction:column;gap:.45rem}
/* desktop: the card fills the space beside the search and never makes the row taller */
@media (min-width:901px){#tbx-library .tl-fin{position:absolute;inset:0 0 auto 0}}
#tbx-library .tl-fh{display:flex;align-items:center;justify-content:space-between;gap:.5rem}
#tbx-library .tl-fk{font-weight:700;font-size:.72rem;letter-spacing:.07em;text-transform:uppercase;color:var(--ink2)}
#tbx-library .tl-fnav{display:flex;align-items:center;gap:.35rem;font-size:.8rem;color:var(--ink2)}
#tbx-library .tl-fnav button{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;border:1.5px solid var(--line);background:#fff;color:var(--n)}
#tbx-library .tl-fnav button:hover{border-color:var(--t)}
#tbx-library .tl-fnav svg{width:13px;height:13px}
#tbx-library .tl-fnav[hidden]{display:none}
#tbx-library .tl-feat ol{list-style:none;display:grid}
#tbx-library .tl-feat .tl-card.has-img{flex-direction:row}
#tbx-library .tl-feat .tl-card{background:#F7FAFB;border-color:#E3EBED;box-shadow:none}
#tbx-library .tl-feat .tl-thumb{flex:0 0 96px;aspect-ratio:auto;min-height:108px}
#tbx-library .tl-feat .tl-thumb .k{display:none}
#tbx-library .tl-feat .tl-cb .k2{display:block;font-size:.66rem}
#tbx-library .tl-feat .tl-thumb .k{font-size:.62rem;left:.45rem;top:.45rem}
#tbx-library .tl-feat .tl-cb{padding:.65rem .85rem;gap:.2rem;min-width:0}
#tbx-library .tl-feat .tl-card h3{font-size:.92rem}
#tbx-library .tl-feat .tl-card p{font-size:.8rem;-webkit-line-clamp:2}
#tbx-library .tl-feat .tl-card .d{font-size:.72rem}
#tbx-library .tl-feat li{grid-area:1/1}
#tbx-library .tl-feat li[hidden]{display:flex!important;visibility:hidden}
#tbx-library .tl-card{position:relative;display:flex;flex-direction:column;border:1px solid var(--line);border-top:5px solid var(--c);border-radius:8px;background:#fff;overflow:hidden}
#tbx-library .tl-card:hover{border-color:var(--t);border-top-color:var(--c)}
#tbx-library .tl-card.has-img{border-top:1px solid var(--line)}
#tbx-library .tl-card.has-img:hover{border-color:var(--t)}
#tbx-library .tl-thumb{position:relative;aspect-ratio:2.4/1;background:var(--n);overflow:hidden}
#tbx-library .tl-thumb img{position:absolute;inset:0;display:block;width:100%!important;height:100%!important;max-width:none!important;object-fit:cover;border-radius:0!important;margin:0!important}
#tbx-library .tl-thumb .k{position:absolute;left:.6rem;top:.6rem;display:inline-flex;align-items:center;line-height:1;padding:.38rem .55rem .32rem;background:#fff;color:var(--n);border-radius:3px;box-shadow:0 1px 2px rgba(14,34,41,.28),0 3px 10px rgba(14,34,41,.22)}
@supports (text-box:trim-both cap alphabetic){#tbx-library .tl-thumb .k{text-box:trim-both cap alphabetic;padding:.42rem .55rem}}
#tbx-library .tl-cb{display:flex;flex-direction:column;gap:.3rem;padding:.8rem 1rem .9rem;flex:1}
#tbx-library .tl-cb .k2{display:none}
#tbx-library .tl-card .k{font-size:.74rem;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--c)}
#tbx-library .tl-card h3{font:700 1rem/1.3 var(--sans)}
#tbx-library .tl-card h3 a{color:var(--hd)!important;text-decoration:none}
#tbx-library .tl-card h3 a::after{content:"";position:absolute;inset:0}
#tbx-library .tl-card:hover h3 a{text-decoration:underline}
#tbx-library .tl-card p{color:var(--ink2);font-size:.88rem;line-height:1.4!important;margin:0!important;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
#tbx-library .tl-card .d{margin-top:auto;padding-top:.15rem;font-size:.8rem;color:var(--ink2)}
#tbx-library .tl-browse{padding:0}
#tbx-library .tl-search{display:flex;align-items:center;gap:.5rem;max-width:560px;height:38px;padding:0 .25rem 0 .9rem;border:1.5px solid var(--n);border-radius:999px;background:#fff;margin:0 0 1.1rem}
#tbx-library .tl-search:focus-within{box-shadow:var(--focus)}
#tbx-library .tl-search svg{width:16px;height:16px;flex:none;color:var(--ink2)}
#tbx-library .tl-search input{flex:1;min-width:0;height:100%!important;border:0!important;background:transparent!important;box-shadow:none!important;padding:0!important;margin:0!important;font:500 .92rem var(--sans)!important;color:var(--ink)!important;outline:none!important}
#tbx-library .tl-search input::placeholder{color:#6B7C82;opacity:1}
#tbx-library .tl-search input::-webkit-search-cancel-button,#tbx-library .tl-search input::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
#tbx-library .tl-search input:focus::placeholder{color:transparent}
#tbx-library .tl-search button{padding:.2rem .75rem;border-radius:999px;color:var(--ink2);font-weight:600;font-size:.95rem}
#tbx-library .tl-search button[hidden]{display:none}
#tbx-library .tl-pop button[hidden]{display:none}
#tbx-library .tl-pop{display:flex;flex-wrap:nowrap;white-space:nowrap;overflow:hidden;align-items:center;gap:.25rem .45rem;margin:0 0 1.5rem;font-size:.8rem;color:var(--ink2)}
#tbx-library .tl-pop::-webkit-scrollbar{display:none}
#tbx-library .tl-pop>*{flex:none}
#tbx-library .tl-pop button{color:var(--t);font-weight:600;font-size:.8rem;text-decoration:underline;text-underline-offset:3px;padding:.2rem 0}
/* type row: one line, no scroll bar (it shifted the row on hover); arrows and edge fades show there is more */
#tbx-library .tl-tabw{position:relative;margin:0 0 1.5rem}
#tbx-library .tl-tabs{display:flex;gap:.4rem;flex-wrap:nowrap;overflow-x:auto;overscroll-behavior-x:contain;scrollbar-width:none;margin:0;padding:2px 0}
#tbx-library .tl-tabs::-webkit-scrollbar{display:none}
#tbx-library .tl-tarr{position:absolute;top:50%;transform:translateY(-50%);z-index:2;display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;border-radius:50%;border:1.5px solid var(--line);background:#fff;color:var(--n);box-shadow:0 2px 8px rgba(14,34,41,.12)}
#tbx-library .tl-tarr:hover{border-color:var(--t)}
#tbx-library .tl-tarr svg{width:13px;height:13px}
#tbx-library .tl-tarr.prev{left:0}
#tbx-library .tl-tarr.next{right:0}
#tbx-library .tl-tarr[hidden]{display:none}
@media (hover:none){#tbx-library .tl-tarr{display:none}}
#tbx-library .tl-tabs button{flex:none}
#tbx-library .tl-tabs.fr{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 64px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 64px),transparent)}
#tbx-library .tl-tabs.fl{-webkit-mask-image:linear-gradient(90deg,transparent,#000 64px);mask-image:linear-gradient(90deg,transparent,#000 64px)}
#tbx-library .tl-tabs.fr.fl{-webkit-mask-image:linear-gradient(90deg,transparent,#000 64px,#000 calc(100% - 64px),transparent);mask-image:linear-gradient(90deg,transparent,#000 64px,#000 calc(100% - 64px),transparent)}
#tbx-library .tl-tabs button{display:inline-flex;align-items:center;gap:.45rem;min-height:34px;padding:.2rem .8rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font-weight:600;font-size:.86rem;white-space:nowrap}
#tbx-library .tl-tabs button:hover{border-color:var(--t)}
#tbx-library .tl-tabs .n{font-weight:500;color:var(--ink2);font-size:.78rem}
#tbx-library .tl-tabs button[aria-pressed="true"]{background:var(--n);color:#fff;border-color:var(--n)}
#tbx-library .tl-tabs button[aria-pressed="true"] .n{color:#cfe0e3}
#tbx-library .tl-main{display:grid;grid-template-columns:260px minmax(0,1fr);gap:2.5rem;align-items:start}
#tbx-library .tl-rail{position:static;display:flex;flex-direction:column;gap:1.5rem}
/* desktop: filters stay in view under the site header and scroll on their own when taller than the screen */
/* sticky sidebar without its own scroll box: a sidebar taller than the screen scrolls with the page until its end shows, then stays */
@media (min-width:901px){#tbx-library .tl-rail{position:sticky;top:var(--rt,137px);align-self:start}}
#tbx-library fieldset{border:0;margin:0;padding:0;min-width:0}
#tbx-library legend{font-weight:800;font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--n);margin:0 0 .6rem;padding:0}
#tbx-library label.ck{display:flex;align-items:flex-start;gap:.55rem;padding:.3rem 0;font-size:.95rem;line-height:1.3;cursor:pointer;color:var(--ink)}
#tbx-library label.ck[hidden]{display:none}
#tbx-library label.ck input{width:18px;height:18px;margin:.1rem 0 0;flex:none;accent-color:var(--t)}
#tbx-library label.ck .n{margin-left:auto;padding-left:.5rem;color:var(--ink2);font-size:.85rem}
#tbx-library label.ck.zero{color:#8a9a9f}
#tbx-library .sw{width:10px;height:10px;border-radius:2px;flex:none;margin-top:.3rem}
#tbx-library select{width:100%;min-width:0;min-height:44px;padding:.3rem 2rem .3rem .7rem!important;border:1.5px solid var(--line)!important;border-radius:8px!important;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M1 4l5 5 5-5' fill='none' stroke='%2315262C' stroke-width='2'/%3E%3C/svg%3E") no-repeat right .7rem center/11px!important;-webkit-appearance:none;appearance:none;font:500 .92rem var(--sans)!important;color:var(--ink)!important;box-shadow:none}
#tbx-library .more{color:var(--t);font-weight:600;font-size:.9rem;text-decoration:underline;padding:.2rem 0}
#tbx-library .tl-fbtn,#tbx-library .btn.tl-done{display:none}
#tbx-library .tl-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:.75rem 1rem;margin:0 0 .9rem}
#tbx-library .tl-count{color:var(--ink2);outline:none!important}
#tbx-library .tl-bar{scroll-margin-top:90px}
#tbx-library .tl-count b{color:var(--n)}
#tbx-library .tl-sort{display:flex;align-items:center;gap:.5rem;font-size:.9rem;color:var(--ink2)}
#tbx-library .tl-sort label{margin:0;font:inherit;color:inherit;cursor:pointer}
/* sort dropdown: the same custom dropdown as the rest of the site */
#tbx-library .dd-sel{position:relative;display:inline-block;vertical-align:top}
#tbx-library button.dd-btn{display:flex;align-items:center;justify-content:space-between;gap:.75rem;width:100%;min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;background:#fff;color:var(--ink);font:500 .95rem var(--sans);text-align:left;white-space:nowrap}
#tbx-library button.dd-btn:hover{border-color:var(--t)}
#tbx-library button.dd-btn::after{content:"";flex:none;width:9px;height:9px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-3px) rotate(45deg);transition:transform .15s}
#tbx-library button.dd-btn[aria-expanded="true"]::after{transform:translateY(2px) rotate(-135deg)}
#tbx-library .dd-list{position:absolute;top:calc(100% + 4px);right:0;min-width:100%;z-index:60;list-style:none;margin:0;padding:.3rem 0;background:#fff;border:1px solid var(--line);border-radius:8px;box-shadow:0 12px 28px rgba(14,34,41,.18)}
#tbx-library .dd-list[hidden]{display:none}
#tbx-library .dd-list:focus{outline:none}
#tbx-library .dd-list li{margin:0;padding:.55rem .9rem;cursor:pointer;color:var(--ink);white-space:nowrap;font-size:.95rem;list-style:none}
#tbx-library .dd-list li[aria-selected="true"]{font-weight:700;color:var(--n)}
#tbx-library .dd-list li.on{background:var(--mist)}
#tbx-library select:focus:not(:focus-visible){outline:none!important;box-shadow:none!important}
#tbx-library .tl-sub{margin:.7rem 0 .35rem;font-size:.8rem;font-weight:700;color:var(--ink2)}
#tbx-library .tl-chips{display:flex;flex-wrap:wrap;gap:.4rem;margin:0 0 1rem}
#tbx-library .tl-chips:empty{display:none}
#tbx-library .tl-chips button{display:inline-flex;align-items:center;gap:.45rem;min-height:34px;padding:.2rem .75rem;border-radius:999px;border:1.5px solid var(--tp);background:var(--mist);color:var(--n);font-weight:600;font-size:.85rem}
#tbx-library .tl-chips button svg{width:10px;height:10px}
#tbx-library .tl-chips .clear{background:none;border-color:transparent;color:var(--t);text-decoration:underline}
#tbx-library .tl-list{border-top:1px solid var(--line)}
#tbx-library .lr{position:relative;display:grid;grid-template-columns:56px minmax(0,1fr) auto;gap:1rem;align-items:start;padding:1.1rem .6rem;margin:0 -.6rem;border-bottom:1px solid var(--line)}
#tbx-library .lr:hover{background:linear-gradient(90deg,var(--mist),#fff 70%);border-radius:10px}
#tbx-library .lr-ico{width:48px;height:58px;border-radius:4px 14px 4px 4px;display:grid;place-items:center;color:#fff;font:800 .55rem/1 var(--sans);letter-spacing:0;padding:0 2px;text-align:center;overflow:hidden}
#tbx-library .lr-date{width:56px;text-align:center;border-radius:6px;padding:.35rem 0 .4rem;color:#fff;line-height:1.05}
#tbx-library .lr-date span{display:block;font:800 .7rem var(--sans);letter-spacing:.06em;text-transform:uppercase}
#tbx-library .lr-date b{display:block;font:800 1.45rem var(--sans)}
#tbx-library .lr-date i{display:block;font:600 .7rem var(--sans);font-style:normal;opacity:.92}
#tbx-library .lr-k{font-size:.75rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;margin-bottom:.2rem}
#tbx-library .lr h3{font:700 1.08rem/1.35 var(--sans)}
#tbx-library .lr h3 a{color:var(--hd)!important;text-decoration:none}
#tbx-library .lr h3 a::after{content:"";position:absolute;inset:0}
#tbx-library .lr-new{margin-top:.45rem;font-size:.88rem;color:#8A5A00;font-weight:600}
#tbx-library .lr-new a{position:relative;z-index:1;margin-left:.35rem;color:inherit!important;font-weight:700;text-decoration:underline;white-space:nowrap}
#tbx-library .lr-new a svg{width:.8em;height:.8em;margin-left:.2rem;vertical-align:-.05em}
#tbx-library .lr:hover h3 a{text-decoration:underline}
#tbx-library .lr mark{background:#FCE7B4;color:inherit;padding:0 .05em}
#tbx-library .lr-ev:empty{display:none}
#tbx-library .lr-ev{margin-left:-.25rem}
#tbx-library .lr-ev a{position:relative;z-index:1;color:var(--t)!important;font-weight:600;text-decoration:none!important;border-bottom:1.5px solid transparent;cursor:pointer}
#tbx-library .lr-ev a:hover,#tbx-library .lr-ev a:focus-visible{color:var(--t)!important;border-bottom-color:currentColor}
/* the title is underlined when the row (which opens the document) is hovered, but not while a tag or Meeting Details is */
#tbx-library .lr:has(.lr-ev a:hover,.lr-m button:hover) h3 a{text-decoration:none!important}
#tbx-library .lr-m{display:flex;flex-wrap:wrap;align-items:center;gap:.35rem .5rem;margin-top:.45rem;font-size:.85rem;color:var(--ink2)}
#tbx-library .lr-m button{position:relative;z-index:1;border:1px solid var(--line);background:#fff;border-radius:4px;padding:.1rem .45rem;font-weight:600;font-size:.78rem;color:var(--ink2);line-height:1.5}
#tbx-library .lr-m button:hover{border-color:var(--t);color:var(--t)}
#tbx-library .lr-m .cm{border-left:4px solid var(--c)}
#tbx-library .lr-m .gp{border:0;border-radius:999px;background:#EEF3F4;color:var(--ink2);padding:.15rem .65rem}
#tbx-library .lr-m .gp:hover{background:#E1EAEC;color:var(--t)}
#tbx-library .lr-open{align-self:center;display:inline-flex;align-items:center;gap:.3rem;color:var(--t);font-weight:700;font-size:.85rem;white-space:nowrap}
#tbx-library .lr-open svg{width:14px;height:14px}
#tbx-library .tl-moreb{display:flex;justify-content:center;margin-top:1.5rem}
#tbx-library .tl-moreb[hidden],#tbx-library .tl-empty[hidden],#tbx-library .tl-load[hidden]{display:none}
#tbx-library .btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:.65rem 1.4rem;border-radius:999px;border:2px solid var(--n);color:var(--n);font-weight:700;font-size:1rem;background:#fff}
#tbx-library .btn:hover{background:var(--n);color:#fff}
#tbx-library .btn.dark{background:var(--n);color:#fff}
#tbx-library .tl-empty,#tbx-library .tl-load{padding:2rem;border:1px dashed var(--line);border-radius:8px;color:var(--ink2);margin-top:1rem}
#tbx-library .tl-help{margin:0 calc(-1 * var(--px));padding:clamp(2.5rem,5vw,4rem) var(--px);background:var(--mist);border-radius:0}
#tbx-library .tl-help ul{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.25rem}
#tbx-library .tl-help li{background:#fff;border-radius:8px;padding:1.4rem 1.4rem 1.5rem;border-top:4px solid var(--sun)}
#tbx-library .tl-help h3{font:700 1.1rem/1.3 var(--sans);color:var(--n);margin-bottom:.4rem}
#tbx-library .tl-help p{color:var(--ink2);font-size:.95rem;margin-bottom:.75rem}
#tbx-library .tl-help a{font-weight:700}
/* tablets: two cards side by side */
@media (min-width:541px) and (max-width:900px){
  #tbx-library .tl-feat ol{grid-template-columns:repeat(2,minmax(0,1fr));gap:.75rem}
  #tbx-library .tl-feat li{grid-area:auto}
  #tbx-library .tl-feat li[hidden]{display:none!important}
  #tbx-library .tl-feat .tl-card p{display:none}
}
@media (max-width:1100px){#tbx-library .tl-top{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);column-gap:1.75rem}
  #tbx-library .tl-feat .tl-card p{-webkit-line-clamp:2}}
@media (max-width:900px){
  #tbx-library .tl-top{grid-template-columns:minmax(0,1fr);grid-template-areas:"intro" "pop" "feat";gap:0;margin-bottom:1.5rem}
  #tbx-library .tl-top .tl-pop{grid-area:pop;align-self:auto;min-height:0;margin:.8rem 0 1.5rem}
  #tbx-library .tl-feat .tl-thumb{flex:0 0 88px;min-height:96px}
  #tbx-library .tl-feat{margin-bottom:0}
  /* type goes in the text, not over the small photo */
  #tbx-library .tl-feat .tl-thumb .k{display:none}
  #tbx-library .tl-feat .tl-cb .k2{display:block;font-size:.68rem}
  #tbx-library .tl-main{grid-template-columns:minmax(0,1fr)}
  #tbx-library .tl-rail{position:static;display:none;border:1px solid var(--line);border-radius:8px;padding:1.1rem}
  #tbx-library .tl-rail.open{display:flex}
  #tbx-library .tl-fbtn{display:inline-flex;align-items:center;gap:.4rem;min-height:44px;padding:.3rem 1.1rem;border-radius:999px;border:1.5px solid var(--n);color:var(--n);font-weight:700;margin:0 0 1rem}
  #tbx-library .btn.tl-done{display:inline-flex}
  #tbx-library .tl-help ul{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:540px){
  #tbx-library .tl-pop,#tbx-library .tl-pop button{font-size:.76rem}
  #tbx-library .tl-pop{gap:0 .5rem}
  #tbx-library .tl-pop button{padding:.15rem .1rem}
  #tbx-library .tl-feat .tl-cb{padding:.6rem .75rem;gap:.15rem}
  #tbx-library .tl-feat .tl-card h3{font-size:.9rem}
  #tbx-library h2{font-size:28px}
  #tbx-library h1.tl-title{font-size:34px}
  #tbx-library .tl-card.has-img{flex-direction:row}
  #tbx-library .tl-card.has-img .tl-thumb{flex:0 0 76px;aspect-ratio:auto;min-height:76px}
  #tbx-library .tl-card.has-img .tl-thumb .k,#tbx-library .tl-card p{display:none}
  #tbx-library .tl-cb .k2{display:block;font-size:.68rem}
  #tbx-library .tl-cb{padding:.7rem .85rem;gap:.2rem}
  #tbx-library .tl-card h3{font-size:.95rem}
  #tbx-library .lr{grid-template-columns:48px minmax(0,1fr);gap:.8rem}
  #tbx-library .lr-ico{width:42px;height:50px}
  #tbx-library .lr-date{width:48px}
  #tbx-library .lr-open{display:none}
  #tbx-library .tl-tabs{flex-wrap:nowrap;overflow-x:auto;margin-left:calc(-1 * var(--px));margin-right:calc(-1 * var(--px));padding:0 var(--px) .3rem;scrollbar-width:none}
  #tbx-library .tl-tabs::-webkit-scrollbar{display:none}
}
"""

PREV_SVG = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M10 3L5 8l5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
NEXT_SVG = PREV_SVG.replace('M10 3L5 8l5 5', 'M6 3l5 5-5 5')
SEARCH_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>'

# "Can’t Find What You Need?" section, hidden for now; set True to bring it back
SHOW_HELP = False
HELP = f"""  <section class="tl-help" aria-labelledby="tl-help-h"><h2 id="tl-help-h">Can’t Find What You Need?</h2>
    <ul>
      <li><h3>Need Another Format?</h3><p>Ask for any document in large print, plain text, an accessible PDF, or another language.</p><a href="mailto:{FOOTER['email']}?subject=Accessible%20document%20request">Request an Accessible Version</a></li>
      <li><h3>Looking for Older Records?</h3><p>Documents not listed here are available under Florida’s public records law. Call {FOOTER['phone']} or email us.</p><a href="mailto:{FOOTER['email']}?subject=Public%20records%20request">Make a Public Records Request</a></li>
      <li><h3>Hear About New Documents</h3><p>Sign up for TBRPC newsletters to hear about new plans, reports, and meetings.</p><a href="{NEWSLETTER}" target="_blank" rel="noopener">Sign Up for Newsletters<span class="vh"> (opens in a new tab)</span></a></li>
    </ul>
  </section>
"""

# Title and intro, off because the page banner already says "Document Library"; set True to show them
SHOW_HEAD = False
# No photo banner on the page: the widget shows a breadcrumb and the page title "Document Library".
# Set False if the page keeps its banner (then the heading reads "Browse the Library").
NO_BANNER = True
CRUMBS = [['Home', '/'], ['Document Library', '']]
HEAD = """  <div class="tl-head">
    <h1>Document Library</h1>
    <p class="tl-lede">Plans, reports, guides, and meeting materials published by the Council and its committees and working groups. Search by title, or narrow by type, program, group, and area.</p>
  </div>
"""

CRUMB_HTML = '<nav class="tl-crumbs" aria-label="Breadcrumb"><ol>' + ''.join(
    f'<li><a href="{u}">{t}</a></li>' if u else f'<li aria-current="page">{t}</li>' for t, u in CRUMBS) + '</ol></nav>'
TITLE = (CRUMB_HTML + '<h1 class="tl-title" id="tl-browse-h">Document Library</h1>') if NO_BANNER else '<h2 class="tl-title" id="tl-browse-h">Browse the Library</h2>'

HTML = f"""<div id="tbx-library"{'' if SHOW_HEAD else ' class="no-head"'}>
{HEAD if SHOW_HEAD else ''}  <section class="tl-browse" aria-labelledby="tl-browse-h">
    <div class="tl-top"><div class="tl-intro">{TITLE}
    <p class="tl-lede tl-lede2">Plans, reports, guides, and meeting materials published by the Council and its committees and working groups. Search by title, or narrow by type, program, group, and area.</p>
    <form class="tl-search" role="search" onsubmit="return false">{SEARCH_SVG}<label class="vh" for="tl-q">Search the library</label><input id="tl-q" type="search" placeholder="Search documents by title" autocomplete="off"><button type="button" id="tl-qx" hidden>Clear</button></form>
    </div>
    <p class="tl-pop"><span>Popular:</span>{''.join(f'<button type="button" data-prog="{p[1]}">{p[0]}</button>' if isinstance(p,list) else f'<button type="button" data-q="{p}">{p}</button>' for p in CONFIG['popular'])}</p>
    <aside class="tl-feat" id="tl-feat" aria-labelledby="tl-feat-h" aria-roledescription="carousel" hidden><div class="tl-fin">
      <div class="tl-fh"><p class="tl-fk" id="tl-feat-h">Most Requested</p><div class="tl-fnav"><button type="button" id="tl-fprev" aria-label="Previous document">{PREV_SVG}</button><span id="tl-fpos" aria-live="polite"></span><button type="button" id="tl-fnext" aria-label="Next document">{NEXT_SVG}</button></div></div>
      <ol id="tl-feat-list"></ol>
    </div></aside></div>
    <div class="tl-tabw"><button type="button" class="tl-tarr prev" id="tl-tprev" aria-label="Scroll types left" tabindex="-1" hidden>{PREV_SVG}</button><div class="tl-tabs" id="tl-tabs" role="group" aria-label="Document type"></div><button type="button" class="tl-tarr next" id="tl-tnext" aria-label="Scroll types right" tabindex="-1" hidden>{NEXT_SVG}</button></div>
    <button type="button" class="tl-fbtn" aria-expanded="false" aria-controls="tl-rail">Filters <span id="tl-fn"></span></button>
    <div class="tl-main">
      <div class="tl-rail" id="tl-rail">
        <fieldset><legend>Program</legend><div id="tl-prog"></div></fieldset>
        <fieldset><legend>Group</legend><div id="tl-comm"></div></fieldset>
        <fieldset><legend>Area</legend><div id="tl-area"></div></fieldset>
        <button type="button" class="btn dark tl-done" id="tl-done">Show Results</button>
      </div>
      <div>
        <div class="tl-bar"><p class="tl-count" id="tl-count" aria-live="polite" tabindex="-1"></p><div class="tl-sort"><span id="tl-sort-l">Sort by</span><div class="dd-sel"><button type="button" class="dd-btn" id="tl-sort" aria-haspopup="listbox" aria-expanded="false" aria-labelledby="tl-sort-l tl-sort"><span>Newest first</span></button><ul class="dd-list" id="tl-sort-list" role="listbox" tabindex="-1" aria-labelledby="tl-sort-l" hidden><li role="option" id="tl-so-new" data-v="new" aria-selected="true">Newest first</li><li role="option" id="tl-so-old" data-v="old" aria-selected="false">Oldest first</li><li role="option" id="tl-so-az" data-v="az" aria-selected="false">Title A–Z</li></ul></div></div></div>
        <ul class="tl-chips" id="tl-chips" aria-label="Active filters"></ul>
        <p class="tl-load" id="tl-load">Loading documents…</p>
        <ol class="tl-list" id="tl-list"></ol>
        <div class="tl-empty" id="tl-empty" hidden><p style="margin-bottom:.5rem"><b>No documents match.</b> Try fewer words, or clear a filter.</p><p>Looking for something older? <a href="mailto:{FOOTER['email']}?subject=Public%20records%20request">Email us a public records request</a>.</p></div>
        <div class="tl-moreb" id="tl-more" hidden><button type="button" class="btn" id="tl-moreb">Show More</button></div>
      </div>
    </div>
  </section>
{HELP if SHOW_HELP else ""}</div>"""

JS = r"""(()=>{
const R=document.getElementById('tbx-library'); if(!R||R.dataset.ready) return; R.dataset.ready='1';
const C=__CONFIG__;
// the REST address of whatever WordPress site the widget is on (live or staging); the GitHub preview reads tbrpc.org
const wpApi=document.querySelector('link[rel="https://api.w.org/"]');
const API=wpApi?wpApi.href.replace(/\/?$/,'/')+'wp/v2/':'https://tbrpc.org/wp-json/wp/v2/';
const KEY='tbx-lib-v5', $=id=>document.getElementById(id), PAGE=25;
const TYPE={}; C.types.forEach(([k,l,c,i])=>TYPE[k]={label:l,color:c,icon:i});
const typeByLabel={}; C.types.forEach(([k,l])=>{ typeByLabel[l.toLowerCase()]=k; typeByLabel[k.toLowerCase()]=k; });
const MONTHS='January|February|March|April|May|June|July|August|September|October|November|December';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const dec=s=>{ const t=document.createElement('textarea'); t.innerHTML=s; return t.value; };
const clean=t=>dec(t).replace(/[\u2013\u2014]/g,'-').replace(/\s+/g,' ').trim().replace(/,? TBRPC,? (\d{4})$/,', $1').replace(/,? TBRPC$/,'');
const pretty=s=>s.replace(/(\d{4})-(\d{4})/g,'$1\u2060–\u2060$2').replace(/ - /g,' – ');
const re=p=>new RegExp(p,'i');
const mdate=t=>{ const m=t.match(new RegExp('('+MONTHS+')\\.? (\\d{1,2}),? (\\d{4})')); if(!m) return ''; const d=new Date(m[1]+' '+m[2]+', '+m[3]+' 12:00'); return isNaN(d)?'':d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0'); };
function classify(raw,tags,cats){
  const title=clean(raw.title.rendered), tn=raw.doc_tags.map(i=>tags[i]).filter(Boolean), cn=raw.doc_categories.map(i=>cats[i]).filter(Boolean);
  const md=mdate(title);
  const meeting=cn.includes('Meeting Materials')&&!cn.includes('Document Library')&&(md||re(C.meetingWords).test(title));
  let comm=[...new Set(tn.filter(t=>C.committeeTags[t]).map(t=>C.committeeTags[t]))];
  if(!comm.length){ const hit=C.titleCommittee.find(([p])=>re(p).test(title)); if(hit) comm=[hit[1]]; }
  const prog=new Set(tn.filter(t=>C.programTags[t]).map(t=>C.programTags[t])); comm.forEach(c=>C.committeeProgram[c]&&prog.add(C.committeeProgram[c]));
  let type=meeting?'Meeting Materials':(cn.map(c=>typeByLabel[c.toLowerCase()]).find(k=>k&&k!=='Meeting Materials')||(C.titleType.find(([,p])=>re(p).test(title))||['Reports and Studies'])[0]);
  const area=new Set();
  tn.forEach(t=>{ if(/^(regional|region-?wide)$/i.test(t)) area.add('Regional'); const ck=Object.keys(C.counties).find(k=>{ const l=k.toLowerCase(), x=t.toLowerCase(); return l===x||l===x+' county'; }); if(ck) area.add(ck); const c=C.cities.find(([n])=>n.toLowerCase()===t.toLowerCase()); if(c) area.add(c[1]); });
  if(!area.size){ Object.entries(C.counties).forEach(([n,p])=>re(p).test(title)&&area.add(n)); C.cities.forEach(([n,co,p])=>{ if(re(p).test(title)) area.add(co); }); }
  if(!area.size) area.add('Regional');
  return {title,date:raw.date.slice(0,10),meet:meeting?md:'',type,programs:[...prog].sort((a,b)=>pr(a)-pr(b)),committees:comm.sort(),areas:[...area],
    url:raw.download_url||raw.link,page:raw.link,newer:C.superseded[title]||'',featured:tn.includes('Most Requested')};
}
async function getAll(){
  const j=async u=>{ const r=await fetch(API+u,{credentials:'omit'}); if(!r.ok) throw new Error(r.status); return [await r.json(),r]; };
  const [[tg],[ct],[first,res]]=await Promise.all([j('doc_tags?per_page=100&_fields=id,name'),j('doc_categories?per_page=100&_fields=id,name'),
    j('dlp_document?per_page=100&page=1&_fields=id,date,link,title,doc_categories,doc_tags,download_url')]);
  const pages=+res.headers.get('X-WP-TotalPages')||1; let all=first;
  if(pages>1){ const rest=await Promise.all(Array.from({length:pages-1},(_,i)=>j('dlp_document?per_page=100&page='+(i+2)+'&_fields=id,date,link,title,doc_categories,doc_tags,download_url'))); rest.forEach(([a])=>all=all.concat(a)); }
  const tags={},cats={}; tg.forEach(t=>tags[t.id]=dec(t.name)); ct.forEach(t=>cats[t.id]=dec(t.name));
  return all.map(d=>classify(d,tags,cats));
}
let docs=[];
const S={q:'',type:'',prog:new Set(),comm:new Set(),area:new Set(),sort:'new',shown:PAGE};
const P=new URLSearchParams(location.search);
S.q=P.get('q')||'';
// ?type= takes a tab name or a short name: meetings, plans, reports, guides, funding, governance
{ const t=(P.get('type')||'').toLowerCase().replace(/[-+_]/g,' ').trim(), short={meetings:'Meeting Materials',plans:'Plans and Strategies',reports:'Reports and Studies',guides:'Guides and Toolkits',funding:'Funding and Grants',governance:'Governance and Membership'};
  S.type=t?(short[t]||typeByLabel[t]||typeByLabel[t.replace(' and ',' & ')]||''):''; }
P.getAll('program').forEach(v=>S.prog.add(v)); P.getAll('committee').forEach(v=>S.comm.add(v)); P.getAll('area').forEach(v=>S.area.add(v));
const when=d=>d.meet||d.date, words=()=>S.q.toLowerCase().split(/\s+/).filter(Boolean).map(w=>w.length>5?w.replace(/(ions?|ies|cy|ce|ing|ed|y|s)$/,''):w.length>3?w.replace(/s$/,''):w);
const fmt=iso=>new Date(iso+'T12:00:00').toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'});
const match=(d,skip)=>{
  if(skip!=='type'&&S.type&&d.type!==S.type) return false;
  if(skip!=='prog'&&S.prog.size&&!d.programs.some(p=>S.prog.has(p))) return false;
  if(skip!=='comm'&&S.comm.size&&!d.committees.some(c=>S.comm.has(c))) return false;
  if(skip!=='area'&&S.area.size&&!d.areas.some(a=>S.area.has(a))) return false;
  const t=d.title.toLowerCase(); return words().every(w=>t.includes(w));
};
const ARW='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const X='<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M1 1l8 8M9 1L1 9" stroke="currentColor" stroke-width="1.8"/></svg>';
const NT='<span class="vh"> (opens in a new tab)</span>';
const hi=s=>{ let h=esc(pretty(s)); words().forEach(w=>{ h=h.replace(new RegExp('('+esc(w).replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>'); }); return h; };
function newerNote(t){ const n=docs.find(x=>x.title===t);
  return `<p class="lr-new">A newer edition is available: ${esc(pretty(t))}.${n?`<a href="${esc(n.url)}" target="_blank" rel="noopener">Open It${ARW}<span class="vh"> (${esc(pretty(t))}, opens in a new tab)</span></a>`:''}</p>`; }
function row(d){
  const m=d.type==='Meeting Materials', col=m?(C.committeeColor[d.committees[0]]||'#185568'):TYPE[d.type].color, dt=new Date(when(d)+'T12:00:00');
  const lead=m?`<div class="lr-date" style="background:${col}" aria-hidden="true"><span>${dt.toLocaleDateString('en-US',{month:'short'})}</span><b>${dt.getDate()}</b><i>${dt.getFullYear()}</i></div>`:`<div class="lr-ico" style="background:${col}" aria-hidden="true">${TYPE[d.type].icon}</div>`;
  const tags=d.programs.map(p=>`<button type="button" class="cm" style="--c:${C.programColor[p]||'#185568'}" data-f="prog" data-v="${esc(p)}" aria-label="Filter by program: ${esc(p)}">${esc(p)}</button>`).join('')
    +d.committees.map(c=>`<button type="button" class="gp" data-f="comm" data-v="${esc(c)}" aria-label="Filter by group: ${esc(c)}">${esc(c)}</button>`).join('');
  const lbl=m?(d.meet?'Meeting '+fmt(d.meet):'Posted '+fmt(d.date)):'Published '+fmt(d.date);
  return `<li class="lr">${lead}<div><p class="lr-k" style="color:${col}">${TYPE[d.type].label}</p><h3><a href="${esc(d.url)}" target="_blank" rel="noopener">${hi(d.title)}${NT}</a></h3><div class="lr-m"><span>${lbl}</span>${m&&d.meet?`<span class="lr-ev" data-u="${esc(d.url)}"></span>`:''}${tags}</div>${d.newer?newerNote(d.newer):''}</div><span class="lr-open" aria-hidden="true">Open ${ARW}</span></li>`;
}
let fp,fc,fa;
const pr=v=>{ const i=C.programOrder.indexOf(v); return i<0?99:i; }, isCity=v=>C.cities.some(([n])=>n===v), rank=v=>v==='Regional'||v==='Tampa Bay Regional Planning Council'?0:C.counties[v]?1:isCity(v)?2:1;
function facet(box,key,skip,set,colors,nofold){
  const vals=[...new Set(docs.flatMap(d=>d[key]))].sort(key==='programs'?(a,b)=>pr(a)-pr(b)||a.localeCompare(b):(a,b)=>rank(a)-rank(b)||a.localeCompare(b));
  box.innerHTML=vals.map((v,i)=>`<label class="ck" data-v="${esc(v)}"${i>5&&!nofold?' data-extra':''}><input type="checkbox" value="${esc(v)}"${set.has(v)?' checked':''}>${colors?`<span class="sw" style="background:${colors[v]||'#185568'}"></span>`:''}<span>${esc(v)}</span><span class="n"></span></label>`).join('')+(vals.length>6&&!nofold?'<button type="button" class="more" aria-expanded="false">Show all</button>':'');
  const more=box.querySelector('.more'), fold=o=>box.querySelectorAll('[data-extra]').forEach(l=>l.hidden=!o&&!l.querySelector('input').checked);
  if(more){ fold(false); more.onclick=()=>{ const o=more.getAttribute('aria-expanded')!=='true'; more.setAttribute('aria-expanded',o); more.textContent=o?'Show fewer':'Show all'; fold(o); }; }
  box.onchange=e=>{ const v=e.target.value; e.target.checked?set.add(v):set.delete(v); S.shown=PAGE; run(); };
  box._count=()=>box.querySelectorAll('label.ck').forEach(l=>{ const v=l.dataset.v, n=docs.filter(d=>d[key].includes(v)&&match(d,skip)).length; l.querySelector('.n').textContent=n; l.classList.toggle('zero',!n); });
}
function chips(){
  const c=[]; if(S.q) c.push(['q','','“'+S.q+'”']); if(S.type) c.push(['type','',TYPE[S.type]?TYPE[S.type].label:S.type]);
  S.prog.forEach(v=>c.push(['prog',v,v])); S.comm.forEach(v=>c.push(['comm',v,v])); S.area.forEach(v=>c.push(['area',v,v]));
  $('tl-chips').innerHTML=c.map(([k,v,l])=>`<li><button type="button" data-k="${k}" data-v="${esc(v)}" aria-label="Remove filter: ${esc(l)}">${esc(l)} ${X}</button></li>`).join('')+(c.length>1?'<li><button type="button" class="clear" data-k="all">Clear all</button></li>':'');
  const n=S.prog.size+S.comm.size+S.area.size; $('tl-fn').textContent=n?'('+n+')':'';
}
function sync(){ const u=new URLSearchParams(location.search); ['q','type','program','committee','area','from','to','tag'].forEach(k=>u.delete(k));
  if(S.q)u.set('q',S.q); if(S.type)u.set('type',S.type); S.prog.forEach(v=>u.append('program',v)); S.comm.forEach(v=>u.append('committee',v)); S.area.forEach(v=>u.append('area',v));
  const s=u.toString(); history.replaceState(history.state,'',location.pathname+(s?'?'+s:'')+location.hash); }
function run(){
  if(!docs.length) return;
  const r=docs.filter(d=>match(d));
  r.sort(S.sort==='az'?(a,b)=>a.title.localeCompare(b.title):S.sort==='old'?(a,b)=>(a.meet||a.date).localeCompare(b.meet||b.date):(a,b)=>(b.meet||b.date).localeCompare(a.meet||a.date));  /* by the date shown: meeting date for meeting materials */
  $('tl-list').innerHTML=r.slice(0,S.shown).map(row).join(''); events(r.slice(0,S.shown));
  $('tl-count').innerHTML=r.length?`Showing <b>${Math.min(S.shown,r.length)}</b> of <b>${r.length}</b> ${r.length===1?'document':'documents'}`:'';
  $('tl-empty').hidden=!!r.length; $('tl-more').hidden=r.length<=S.shown;
  $('tl-tabs').querySelectorAll('button').forEach(b=>{ b.setAttribute('aria-pressed',String(b.dataset.type===S.type)); b.querySelector('.n').textContent=docs.filter(d=>(!b.dataset.type||d.type===b.dataset.type)&&match(d,'type')).length; });
  fp._count(); fc._count(); fa._count(); $('tl-qx').hidden=!S.q; chips(); sync();
}
/* meeting materials: time, format, and a link to the meeting's entry in the events calendar (The Events Calendar REST API),
   matched by date and by the words in the title and group */
const EVAPI=API.replace(/wp\/v2\/$/,'tribe/events/v1/'), EVD={}, EVgot={};
const ALIAS={abcm:'agency bay coastal management',lepc:'local emergency planning',hmep:'hazardous materials emergency preparedness',ccshcac:'courtney campbell scenic highway corridor advisory',
  cac:'corridor advisory',tbrpc:'council',ceds:'comprehensive economic development strategy',wg:'work group',tsrn:'sustainability resiliency network'};
const EVSTOP=new Set('meeting meetings materials material agenda packet minutes and the of on for to a tampa bay regional quarterly'.split(' '));
const etoks=t=>{ const w=(t.toLowerCase().replace(/&#8211;|&amp;|&#038;/g,' ').match(/[a-z0-9]+/g)||[]).flatMap(x=>ALIAS[x]?ALIAS[x].split(' '):[x]); return new Set(w.filter(x=>!EVSTOP.has(x)&&!/^\d+$/.test(x))); };
const ampm=s=>{ const [h,m]=s.slice(11,16).split(':').map(Number); return (h%12||12)+(m?':'+String(m).padStart(2,'0'):':00')+(h<12?' a.m.':' p.m.'); };
const FMT={'online-event':'Online','hybrid-event':'In Person & Online','in-person-event':'In Person'};
async function evRange(a,b){ const k=a+b; if(EVgot[k]) return EVgot[k];
  return EVgot[k]=(async()=>{ for(let pg=1;pg<20;pg++){ const r=await fetch(EVAPI+`events?start_date=${a}&end_date=${b} 23:59&per_page=50&page=${pg}`,{credentials:'omit'}); if(!r.ok) break; const j=await r.json();
      (j.events||[]).forEach(e=>{ const d=e.start_date.slice(0,10); (EVD[d]=EVD[d]||[]).some(x=>x.id===e.id)||EVD[d].push(e); }); if(!j.next_rest_url) break; } })().catch(()=>{}); }
async function events(list){
  const ms=list.filter(d=>d.type==='Meeting Materials'&&d.meet); if(!ms.length) return;
  const ds=ms.map(d=>d.meet).sort(); await evRange(ds[0],ds[ds.length-1]);
  ms.forEach(d=>{ const sp=[...document.querySelectorAll('#tl-list .lr-ev')].find(x=>x.dataset.u===d.url); if(!sp) return;
    /* words in the document title count double; the group's name breaks ties */
    const wt=etoks(d.title), wc=etoks(d.committees.join(' ')), c=(EVD[d.meet]||[]).filter(e=>!(e.categories||[]).some(x=>x.slug==='holidays'));
    let best=null, bs=0; c.forEach(e=>{ const et=[...etoks(e.title)], n=2*et.filter(x=>wt.has(x)).length+et.filter(x=>wc.has(x)).length; if(n>bs){ bs=n; best=e; } });
    if(!best||bs<(c.length===1?1:2)) return;
    const f=(best.categories||[]).map(x=>FMT[x.slug]).filter(Boolean)[0];
    sp.innerHTML='· '+[best.all_day?'':ampm(best.start_date), f].filter(Boolean).map(esc).join(' · ')+` · <a href="${esc(best.url)}">Meeting Details</a>`; });
}
function render(){
  $('tl-load').hidden=true;
  $('tl-q').placeholder='Search '+docs.length+' documents by title';
  // tabs, only types that have documents
  $('tl-tabs').innerHTML='<button type="button" data-type="" aria-pressed="true">All <span class="n"></span></button>'+C.types.filter(([k])=>docs.some(d=>d.type===k)).map(([k,l])=>`<button type="button" data-type="${k}" aria-pressed="false">${l} <span class="n"></span></button>`).join('');
  // featured: documents tagged "Most Requested", otherwise the list in the settings above
  let feat=docs.filter(d=>d.featured).slice(0,4).map(d=>[d,'']);
  if(!feat.length) feat=C.featured.map(([t,b,img,pos,z])=>[docs.find(d=>d.title===t),b,img,pos,z]).filter(([d])=>d);
  $('tl-feat-list').innerHTML=feat.map(([d,b,img,pos,z])=>{ const k=`<span class="k">${TYPE[d.type].label}</span>`;
    return `<li class="tl-card${img?' has-img':''}" aria-roledescription="slide" style="--c:${TYPE[d.type].color}">${img?`<div class="tl-thumb"><img src="${esc(img)}" alt="" loading="lazy" decoding="async" style="object-position:${pos||'center'}${z?`;transform:scale(${z});transform-origin:center top`:''}">${k}</div>`:''}<div class="tl-cb">${img?k.replace('class="k"','class="k k2"'):k}<h3><a href="${esc(d.url)}" target="_blank" rel="noopener">${esc(pretty(d.title))}${NT}</a></h3>${b?`<p>${esc(b)}</p>`:''}<span class="d">Published ${new Date(d.date+'T12:00:00').toLocaleDateString('en-US',{month:'long',year:'numeric'})}</span></div></li>`; }).join('');
  $('tl-feat').hidden=!C.showFeatured||!feat.length;
  // one card at a time: arrows, swipe on phones
  const slides=[...$('tl-feat-list').children]; let fi=0;
  // tablets show two at a time, everything else one
  const two=matchMedia('(min-width:541px) and (max-width:900px)'), per=()=>two.matches&&slides.length>2?2:1;
  const show=i=>{ const n=per(), L=slides.length; fi=((Math.floor(i/n)*n)%L+L)%L; slides.forEach((li,j)=>li.hidden=!(j>=fi&&j<fi+n));
    const last=Math.min(fi+n,L); $('tl-fpos').textContent=(n>1&&last>fi+1?(fi+1)+'–'+last:(fi+1))+' of '+L; };
  $('tl-fprev').onclick=()=>show(fi-per()); $('tl-fnext').onclick=()=>show(fi+per());
  two.addEventListener('change',()=>show(fi));
  R.querySelector('.tl-fnav').hidden=slides.length<2;
  let sx=null; $('tl-feat-list').ontouchstart=e=>{ sx=e.touches[0].clientX; }; $('tl-feat-list').ontouchend=e=>{ if(sx===null) return; const dx=e.changedTouches[0].clientX-sx; if(Math.abs(dx)>40) show(fi+(dx<0?1:-1)); sx=null; };
  if(slides.length) show(0);
  // ?tag= links from elsewhere on the site
  const AL={lepc:'Local Emergency Planning Committee',abcm:'Agency on Bay and Coastal Management',coalition:'Regional Resiliency Coalition',ceds:'Comprehensive Economic Development Strategy (CEDS) Committee',
    /* old Document Library Pro tag slugs, so /document-tag/<slug>/ can redirect to ?tag=<slug> */
    'tampa-bay-regional-planning-council':'Tampa Bay Regional Planning Council',tbrpc:'Tampa Bay Regional Planning Council','courtney-campbell':'Courtney Campbell Scenic Highway','stormwater-committee':'Stormwater Education and Training Committee',
    tbrrc:'Regional Resiliency Coalition','coalition-workgroups':'Regional Resiliency Coalition','emergency-preparedness':'Emergency Management'};
  const tag=P.get('tag'); if(tag){ const t=AL[tag.toLowerCase()]||tag.replace(/-/g,' '), all=docs.flatMap(d=>d.programs.concat(d.committees,d.areas)), lc=t.toLowerCase(), hit=all.find(v=>v.toLowerCase()===lc||v.toLowerCase()===lc+' county');
    if(hit)(docs.some(d=>d.programs.includes(hit))?S.prog:docs.some(d=>d.areas.includes(hit))?S.area:S.comm).add(hit); else S.q=t; $('tl-q').value=S.q; }
  fp=$('tl-prog'); fc=$('tl-comm'); fa=$('tl-area'); facet(fp,'programs','prog',S.prog); facet(fc,'committees','comm',S.comm); facet(fa,'areas','area',S.area,null,true);
  run();
}
// events (set once)
const q=$('tl-q'); q.value=S.q; let tm;
q.addEventListener('input',()=>{ clearTimeout(tm); tm=setTimeout(()=>{ S.q=q.value.trim(); S.shown=PAGE; run(); },120); });
$('tl-qx').onclick=()=>{ q.value=''; S.q=''; run(); q.focus(); };
const rail=R.querySelector('.tl-rail'), railTop=()=>rail.style.setProperty('--rt',Math.min(137,innerHeight-rail.offsetHeight-24)+'px');
railTop(); addEventListener('resize',railTop); if(window.ResizeObserver) new ResizeObserver(railTop).observe(rail);
/* Popular stays on one line: links that would not fit whole are hidden */
const popFit=()=>{ const P=R.querySelector('.tl-pop'), bs=[...P.querySelectorAll('button')]; bs.forEach(b=>b.hidden=false); const r=P.getBoundingClientRect().right; let cut=false; bs.forEach(b=>{ if(cut||b.getBoundingClientRect().right>r+1){ b.hidden=true; cut=true; } }); };
popFit(); addEventListener('resize',popFit); if(document.fonts) document.fonts.ready.then(popFit);
R.querySelectorAll('.tl-pop button').forEach(b=>b.onclick=()=>{ if(b.dataset.prog){ const v=b.dataset.prog; S.prog.add(v); const cb=fp.querySelector(`input[value="${CSS.escape(v)}"]`); if(cb) cb.checked=true; } else { q.value=b.dataset.q; S.q=b.dataset.q; } S.shown=PAGE; run(); });
{ const t=$('tl-tabs'), fade=()=>{ const r=t.scrollLeft+t.clientWidth<t.scrollWidth-4, l=t.scrollLeft>4; t.classList.toggle('fr',r); t.classList.toggle('fl',l); $('tl-tnext').hidden=!r; $('tl-tprev').hidden=!l; };
  $('tl-tnext').onclick=()=>t.scrollBy({left:t.clientWidth*.7,behavior:'smooth'}); $('tl-tprev').onclick=()=>t.scrollBy({left:-t.clientWidth*.7,behavior:'smooth'}); t.addEventListener('scroll',fade,{passive:true}); addEventListener('resize',fade); new MutationObserver(fade).observe(t,{childList:true}); }
$('tl-tabs').onclick=e=>{ const b=e.target.closest('button'); if(!b) return; S.type=b.dataset.type; S.shown=PAGE; run(); };
// sort dropdown: button + listbox, keyboard and mouse
{ const btn=$('tl-sort'), list=$('tl-sort-list'), items=[...list.children]; let act=0;
  const hi=i=>{ act=(i+items.length)%items.length; items.forEach((li,j)=>li.classList.toggle('on',j===act)); list.setAttribute('aria-activedescendant',items[act].id); };
  const open=()=>{ list.hidden=false; btn.setAttribute('aria-expanded','true'); hi(items.findIndex(li=>li.dataset.v===S.sort)); list.focus({preventScroll:true}); };
  const close=f=>{ list.hidden=true; btn.setAttribute('aria-expanded','false'); if(f) btn.focus({preventScroll:true}); };
  const pick=i=>{ const li=items[i]; items.forEach(x=>x.setAttribute('aria-selected',String(x===li))); btn.firstChild.textContent=li.textContent; close(true); if(S.sort!==li.dataset.v){ S.sort=li.dataset.v; run(); } };
  btn.onclick=()=>list.hidden?open():close(true);
  btn.onkeydown=e=>{ if(e.key==='ArrowDown'||e.key==='ArrowUp'){ e.preventDefault(); open(); } };
  list.onkeydown=e=>{ const k=e.key; if(k==='ArrowDown'){ e.preventDefault(); hi(act+1); } else if(k==='ArrowUp'){ e.preventDefault(); hi(act-1); }
    else if(k==='Home'){ e.preventDefault(); hi(0); } else if(k==='End'){ e.preventDefault(); hi(items.length-1); }
    else if(k==='Enter'||k===' '){ e.preventDefault(); pick(act); } else if(k==='Escape'){ e.preventDefault(); close(true); } else if(k==='Tab') close(false); };
  items.forEach((li,i)=>{ li.onclick=()=>pick(i); li.onmousemove=()=>hi(i); });
  document.addEventListener('click',e=>{ if(!list.hidden&&!e.target.closest('#tbx-library .dd-sel')) close(false); });
  // wide enough for the longest option, so the box never changes size
  const cs=getComputedStyle(btn), cx=document.createElement('canvas').getContext('2d'); cx.font=cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
  btn.parentNode.style.width=Math.ceil(Math.max(...items.map(li=>cx.measureText(li.textContent).width))+parseFloat(cs.paddingLeft)+parseFloat(cs.paddingRight)+3+12+9+4)+'px'; }
$('tl-moreb').onclick=()=>{ const f=S.shown; S.shown+=PAGE; run(); const a=$('tl-list').children[f]; if(a) a.querySelector('a').focus(); };
const box=k=>k==='prog'?fp:k==='area'?fa:fc, unck=(f,v)=>{ const cb=box(f).querySelector(`input[value="${CSS.escape(v)}"]`); if(cb) cb.checked=false; };
$('tl-list').onclick=e=>{ const b=e.target.closest('button[data-f]'); if(!b) return; (b.dataset.f==='prog'?S.prog:S.comm).add(b.dataset.v);
  const cb=box(b.dataset.f).querySelector(`input[value="${CSS.escape(b.dataset.v)}"]`); if(cb){ cb.checked=true; cb.closest('label').hidden=false; } S.shown=PAGE; run();
  const bar=R.querySelector('.tl-bar'), bt=bar.getBoundingClientRect().top; if(bt<0) window.scrollTo({top:scrollY+bt-90,behavior:'instant'}); };
$('tl-chips').onclick=e=>{ const b=e.target.closest('button'); if(!b) return; const k=b.dataset.k, v=b.dataset.v;
  if(k==='q'||k==='all'){ S.q=''; q.value=''; } if(k==='type'||k==='all') S.type='';
  if(k==='prog'){ S.prog.delete(v); unck('prog',v); } if(k==='comm'){ S.comm.delete(v); unck('comm',v); } if(k==='area'){ S.area.delete(v); unck('area',v); }
  if(k==='all'){ S.prog.forEach(x=>unck('prog',x)); S.comm.forEach(x=>unck('comm',x)); S.area.forEach(x=>unck('area',x)); S.prog.clear(); S.comm.clear(); S.area.clear(); }
  const i=[...$('tl-chips').querySelectorAll('button')].indexOf(b); S.shown=PAGE; run();
  const left=[...$('tl-chips').querySelectorAll('button')], nx=left[Math.min(i,left.length-1)]||$('tl-count'); nx.focus({preventScroll:true}); };
const fb=R.querySelector('.tl-fbtn'), panel=o=>{ fb.setAttribute('aria-expanded',o); $('tl-rail').classList.toggle('open',o); };
fb.onclick=()=>panel(fb.getAttribute('aria-expanded')!=='true');
$('tl-done').onclick=()=>{ panel(false); $('tl-count').scrollIntoView({block:'start'}); fb.focus({preventScroll:true}); };
// show a saved copy at once (under 7 days old), then refresh it if it is over 10 minutes old
let cache=null; try{ cache=JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){}
const now=Date.now();
if(cache&&now-cache.t<7*864e5&&Array.isArray(cache.d)&&cache.d.length){ docs=cache.d; render(); }
if(!cache||now-cache.t>6e5||!docs.length){
  getAll().then(d=>{ const changed=JSON.stringify(d)!==JSON.stringify(docs); try{ localStorage.setItem(KEY,JSON.stringify({t:Date.now(),d})); }catch(e){}
    if(changed||!R.querySelector('.lr')){ docs=d; if(fp){ fp.innerHTML=''; fc.innerHTML=''; fa.innerHTML=''; } render(); } })
  .catch(()=>{ if(!docs.length){ $('tl-load').innerHTML='The library could not load right now. Please refresh the page, or email <a href="mailto:__EMAIL__">__EMAIL__</a> for a document.'; } });
}
})();"""


def build():
    js = JS.replace('__CONFIG__', json.dumps(CONFIG, ensure_ascii=False)).replace('__EMAIL__', FOOTER['email'])
    block = f'<!-- TBRPC Document Library. Paste into an HTML widget on the Document Library page. Reads documents live from Document Library Pro. -->\n<style>{CSS.strip()}</style>\n{HTML}\n<script>\n{js}\n</script>\n'
    DIST.parent.mkdir(exist_ok=True)
    DIST.write_text(block)
    PREVIEW.parent.mkdir(parents=True, exist_ok=True)
    PREVIEW.write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                       '<title>Document Library widget preview | TBRPC</title><meta name="robots" content="noindex">'
                       '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:wght@400;500;600;700;800&display=swap">'
                       '<style>body{margin:0;background:#fff}.pv{background:#F1F6F7;border-bottom:1px solid #D7E2E5;padding:.8rem clamp(20px,4vw,56px);font:500 .9rem "Public Sans",Arial,sans-serif;color:#4A5C62}</style></head><body>'
                       '<p class="pv">Preview of the Document Library HTML widget. It reads the live documents on tbrpc.org.</p>' + block + '</body></html>')
    print('built', DIST, len(block), 'bytes')


if __name__ == '__main__':
    build()
