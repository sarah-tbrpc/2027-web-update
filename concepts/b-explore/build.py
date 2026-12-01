#!/usr/bin/env python3
"""Builds the Concept B prototype pages from shared header, menu and footer."""
import pathlib

OUT = pathlib.Path(__file__).parent

CSS = r'''
  :root{
    --night:#0E2229; --night-2:#163440; --teal:#185568; --teal-light:#5C9DA5; --teal-pale:#A9CBD1;
    --sun:#E3A538; --sun-deep:#C98A1E; --ink:#15262C; --ink-2:#4A5C62; --line:#D7E2E5; --paper:#FFFFFF; --mist:#F1F6F7;
    --sans:"Public Sans","Helvetica Neue",Arial,sans-serif; --serif:"Merriweather",Georgia,serif;
    --max:1280px; --gutter:clamp(20px,4vw,56px); --radius:8px;
    --focus:0 0 0 3px #fff,0 0 0 6px var(--sun);
  }
  *,*::before,*::after{box-sizing:border-box}
  @media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
  body{margin:0;font-family:var(--sans);font-size:1.0625rem;line-height:1.6;color:var(--ink);background:var(--paper)}
  img{max-width:100%;height:auto;display:block}
  a{color:var(--teal);text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
  :focus-visible{outline:none;box-shadow:var(--focus);border-radius:4px}
  h1,h2,h3{margin:0;line-height:1.1;letter-spacing:-.015em;text-wrap:balance}
  h1{font-family:var(--serif);font-size:clamp(2.2rem,5vw,4rem);font-weight:900;color:#fff;letter-spacing:-.01em}
  h2{font-family:var(--serif);font-size:clamp(1.6rem,2.8vw,2.3rem);font-weight:900;color:var(--night);letter-spacing:-.005em}
  h3{font-size:1.2rem;font-weight:700;line-height:1.3}
  p{margin:0 0 1em}
  .wrap{max-width:var(--max);margin:0 auto;padding:0 var(--gutter)}
  .wide{max-width:none;padding:0 clamp(20px,5vw,96px)}
  .skip{position:absolute;left:var(--gutter);top:-100px;background:var(--sun);color:var(--ink);padding:.75rem 1rem;z-index:200;font-weight:700;text-decoration:none}
  .skip:focus{top:12px}
  .btn{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;padding:.65rem 1.3rem;font:700 1rem/1.2 var(--sans);text-decoration:none;border-radius:999px;border:2px solid transparent;cursor:pointer}
  .btn svg{width:16px;height:16px;flex:none}
  .btn-sun{background:var(--sun);color:var(--ink)}
  .btn-sun:hover{background:#F0B651;color:var(--ink)}
  .btn-ghost{color:#fff;border-color:rgba(255,255,255,.7);background:transparent}
  .btn-ghost:hover{background:rgba(255,255,255,.12);border-color:#fff;color:#fff}
  .btn-dark{background:var(--night);color:#fff}
  .btn-dark:hover{background:var(--teal);color:#fff}
  .btn-outline{color:var(--night);border-color:var(--night);background:transparent}
  .btn-outline:hover{background:var(--night);color:#fff}
  .visually-hidden{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
  section.band{padding:clamp(3rem,6vw,5.5rem) 0}
  .sec-head{display:flex;align-items:flex-end;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin-bottom:1.75rem}
  .sec-head p{margin:0;color:var(--ink-2);max-width:40em}
  .concept-note{background:#FBEFD3;color:#5A4414;font-size:.9rem}
  .concept-note .wrap{padding:.5rem var(--gutter)}

  /* ---------- Header ---------- */
  header.site{background:var(--night);color:#fff;position:sticky;top:0;z-index:50}
  .bar{display:flex;align-items:center;gap:1.25rem;min-height:84px}
  .bar-left{display:flex;align-items:center;gap:.75rem}
  .bar-right{display:flex;align-items:center;justify-content:flex-end;gap:.25rem;margin-left:auto}
  .logo{display:flex;align-items:center;flex:none}
  .logo img{width:min(250px,44vw)}
  .explore{display:inline-flex;align-items:center;gap:.6rem;min-height:48px;padding:0 1.1rem;background:transparent;border:2px solid rgba(255,255,255,.55);border-radius:999px;color:#fff;font:700 1rem/1 var(--sans);cursor:pointer}
  .explore:hover,.explore[aria-expanded="true"]{background:#fff;color:var(--night);border-color:#fff}
  .explore .plus{width:14px;height:14px;position:relative}
  .explore .plus::before,.explore .plus::after{content:"";position:absolute;background:currentColor;border-radius:2px;inset:6px 0;transition:transform .2s}
  .explore .plus::after{inset:0 6px}
  .explore[aria-expanded="true"] .plus::after{transform:rotate(90deg)}
  .search{display:flex;align-items:center;background:var(--night-2);border-radius:999px;padding:0 .25rem 0 1rem;min-height:48px;border:1px solid rgba(255,255,255,.18)}
  .search input{background:transparent;border:0;color:#fff;font:500 1rem var(--sans);width:180px;min-width:0}
  .search input::placeholder{color:#B9CDD3}
  .search input:focus,.search input:focus-visible{outline:none;box-shadow:none}
  .search button:focus-visible{box-shadow:none}
  .search:focus-within{box-shadow:var(--focus)}
  .search button{width:40px;height:40px;border:0;background:transparent;color:#fff;border-radius:50%;display:grid;place-items:center;cursor:pointer}
  .search button:hover{background:rgba(255,255,255,.12)}
  .search svg{width:20px;height:20px}
  .top-links{display:flex;gap:.25rem;position:relative}
  .top-links a,.top-links button{color:#fff;text-decoration:none;font:600 1rem var(--sans);padding:.75rem .85rem;border-radius:999px;background:none;border:0;cursor:pointer;display:inline-flex;align-items:center;gap:.4rem;white-space:nowrap}
  .top-links a:hover,.top-links button:hover,.top-links button[aria-expanded="true"]{background:rgba(255,255,255,.12)}
  .top-links a[aria-current="page"]{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:1.5px}
  .top-links svg{width:12px;height:12px}
  .drop{position:absolute;right:0;top:calc(100% + 8px);background:var(--night);color:#fff;border-radius:var(--radius);min-width:300px;padding:1.25rem 1.5rem 1.5rem;display:none;box-shadow:0 14px 34px rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.12)}
  .drop[data-open="true"]{display:block}
  .drop .drop-title{display:flex;align-items:center;gap:.6rem;font-size:1.3rem;font-weight:800;color:#fff;margin-bottom:.75rem;text-decoration:none;letter-spacing:-.01em}
  .drop .drop-title:hover{color:var(--sun)}
  .drop .arrow{width:24px;height:24px;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center;flex:none}
  .drop .arrow svg{width:12px;height:12px}
  .drop ul{list-style:none;margin:0;padding:0}
  .top-links .drop li a{display:block;color:#fff;font-weight:500;padding:.45rem 0;text-decoration:none;border-radius:0;white-space:normal}
  .top-links .drop li a:hover{background:none;text-decoration:underline;text-decoration-color:var(--sun)}
  .top-links .drop .drop-title:hover{background:none}
  @media (max-width:1320px){.top-links a,.top-links button{padding:.75rem .55rem;font-size:.93rem}.search input{width:130px}.bar{gap:.75rem}}
  @media (max-width:1120px){.top-links{display:none}}
  @media (max-width:900px){.bar{gap:.5rem}.logo img{width:min(200px,46vw)}.top-links{display:none}.search{padding:0;background:transparent;border:0;margin-left:auto}.search input{display:none}.explore{padding:0 .8rem}}

  .dd{position:relative}
  .top-links button[aria-current="page"],.top-links button[aria-current="page"]:hover{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:1.5px}
  .subnav{background:var(--night-2);border-top:1px solid rgba(255,255,255,.1)}
  .subnav ul{list-style:none;margin:0;padding:0 clamp(20px,5vw,96px);display:flex;justify-content:safe center;gap:.25rem;overflow-x:auto;scrollbar-width:none}
  .subnav a{display:block;color:#fff;text-decoration:none;font-weight:700;font-size:.95rem;padding:.9rem .8rem;white-space:nowrap;border-bottom:3px solid transparent}
  .subnav a:hover{color:var(--sun)}
  .subnav a[aria-current="page"]{border-bottom-color:var(--sun)}
  @media (max-width:900px){.subnav ul{justify-content:flex-start}}

  /* ---------- Explore menu ---------- */
  .mega{display:none;background:var(--night);color:#fff;border-top:1px solid rgba(255,255,255,.12);position:absolute;left:0;right:0;top:100%;max-height:calc(100vh - 76px);overflow:auto;box-shadow:0 30px 60px rgba(0,0,0,.45)}
  .mega[data-open="true"]{display:block}
  .mega .wrap{display:grid;grid-template-columns:250px minmax(0,1fr);gap:4rem;padding-top:2.25rem;padding-bottom:2.75rem}
  .sections{list-style:none;margin:0;padding:0;border-right:1px solid rgba(255,255,255,.18)}
  .sections button,.sections a{display:block;width:100%;text-align:left;background:none;border:0;color:#fff;font:500 1.05rem/1.3 var(--sans);padding:.55rem 1rem .55rem 0;cursor:pointer;text-decoration:none}
  .sections button[aria-selected="true"],.sections button:hover,.sections a:hover{color:var(--sun)}
  .sections button[aria-selected="true"]{font-weight:700;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:1.5px}
  .sections .lang{margin-top:.75rem;padding-top:.75rem;border-top:1px solid rgba(255,255,255,.18)}
  .panel{display:none}
  .panel[data-active="true"]{display:block}
  .back{display:none}
  .label{font-size:.8rem;font-weight:700;color:var(--teal-pale);margin:0 0 1rem;letter-spacing:.04em;text-transform:uppercase}
  .panel-grid{display:grid;grid-template-columns:minmax(0,1fr) 420px;gap:5rem;align-items:start;max-width:1400px}
  .p-title{display:inline-flex;align-items:center;gap:.7rem;font-weight:800;font-size:1.5rem;color:#fff;text-decoration:none;margin-bottom:1rem;letter-spacing:-.01em}
  .p-title:hover{color:var(--sun)}
  .p-title .arrow{width:26px;height:26px;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center;flex:none}
  .p-title .arrow svg{width:13px;height:13px}
  .p-links{list-style:none;margin:0;padding:0;max-width:520px}
  .p-links li{border-bottom:1px solid rgba(255,255,255,.2)}
  .p-links a{display:flex;justify-content:space-between;align-items:center;gap:1rem;color:#fff;text-decoration:none;font-weight:500;padding:.7rem 0}
  .p-links a svg{width:16px;height:16px;flex:none;opacity:.8}
  .p-links a:hover{color:var(--sun)}
  .p-feat{list-style:none;margin:0;padding:0;display:grid;gap:1.25rem}
  .p-feat li{display:grid;grid-template-columns:150px 1fr;gap:1rem;align-items:start;position:relative}
  .p-feat img{border-radius:6px;aspect-ratio:16/10;object-fit:cover;width:100%}
  .kind{display:block;font-size:.78rem;font-weight:700;color:var(--teal-pale);letter-spacing:.04em;text-transform:uppercase}
  .p-feat h3{font-size:1rem;margin-top:.25rem;line-height:1.35}
  .p-feat h3 a{color:#fff;text-decoration:none}
  .p-feat h3 a::after{content:"";position:absolute;inset:0}
  .p-feat li:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .p-feat .meta{display:block;font-size:.8rem;color:#B9CDD3;margin-top:.35rem}
  .feat{display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .feat article{position:relative}
  .feat img{border-radius:6px;aspect-ratio:16/9;object-fit:cover;width:100%}
  .feat .kind{margin-top:.75rem}
  .feat h3{font-size:1.05rem;margin-top:.3rem;line-height:1.35}
  .feat h3 a{color:#fff;text-decoration:none}
  .feat h3 a::after{content:"";position:absolute;inset:0}
  .feat article:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .feat .meta{display:block;font-size:.8rem;color:#B9CDD3;margin-top:.35rem}
  @media (max-width:1100px){.panel-grid{grid-template-columns:minmax(0,1fr) 300px;gap:2.5rem}}
  @media (max-width:900px){
    .mega .wrap{display:block;padding-top:.5rem;padding-bottom:1.5rem}
    .sections{border-right:0}
    .sections li{border-top:1px solid rgba(255,255,255,.12)}
    .sections button,.sections a{padding:.9rem 0;font-size:1.1rem;display:flex;justify-content:space-between;align-items:center}
    .sections button::after{content:"";width:10px;height:10px;border-right:2px solid currentColor;border-top:2px solid currentColor;transform:rotate(45deg);margin-right:.5rem}
    .sections button[aria-selected="true"]{text-decoration:none;font-weight:500;color:#fff}
    .mega[data-drill="true"] .sections{display:none}
    .mega:not([data-drill="true"]) .panels{display:none}
    .back{display:inline-flex;align-items:center;gap:.5rem;background:none;border:0;color:var(--teal-pale);font:600 1rem var(--sans);padding:.9rem 0;cursor:pointer}
    .back::before{content:"";width:10px;height:10px;border-left:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg)}
    .panel-grid{grid-template-columns:1fr;gap:1.5rem}
    .p-links{max-width:none}
    .p-feat li{grid-template-columns:120px 1fr}
    .feat{grid-template-columns:1fr}
    .feat article:nth-child(n+3){display:none}
  }

  /* ---------- Shared page pieces ---------- */
  .page-hero{position:relative;min-height:min(52vh,460px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .page-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .page-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.2) 0%,rgba(14,34,41,.9) 100%)}
  .page-hero .wrap{position:relative;z-index:2;padding-top:5rem;padding-bottom:2.5rem;width:100%}
  .page-hero h1{font-size:clamp(2.2rem,4.5vw,3.6rem)}
  .page-hero p{font-size:clamp(1.05rem,1.4vw,1.25rem);max-width:40em;color:#E6EEF0;margin:1rem 0 0}
  .crumbs{font-size:.9rem;color:#C7D7DC;margin-bottom:.75rem}
  .crumbs a{color:#fff}
  .scroller{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding-top:.25rem;padding-bottom:1rem;scrollbar-width:thin;scrollbar-color:var(--teal-light) transparent}
  .scroller>*{scroll-snap-align:start;flex:0 0 min(300px,78vw);min-width:0}
  .scroll-nav{display:flex;gap:.5rem}
  .scroll-nav button{width:44px;height:44px;border-radius:50%;border:2px solid currentColor;background:transparent;color:inherit;cursor:pointer;display:grid;place-items:center}
  .scroll-nav button:hover{background:var(--sun);color:var(--ink);border-color:var(--sun)}
  .scroll-nav svg{width:18px;height:18px}
'''

SVG_ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SVG_CHEV = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M1 4l5 5 5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>'

SECTIONS = [
 ('resiliency','Resiliency Planning',['Tampa Bay Regional Resiliency Coalition','Coalition Work Groups','Regional Resiliency Action Plan','Tampa Bay Coastal Master Plan','Military Installation Resilience Review','Regional Resiliency Summit'],
  [('summit.jpg','Event','Registration Is Open for the 2027 Regional Resiliency Summit','November 19, 2026'),('cover-roadmap.jpg','Map','Resilience Roadmap: Vulnerability Assessments Across the Region','Updated monthly')]),
 ('emergency','Emergency Management',['Disaster Preparedness and Recovery','Project Phoenix Hurricane Simulation','Hazard Mitigation and Vulnerability Assessments','Tampa Bay Local Emergency Planning Committee','Hurricane Resource Hub','Disaster Recovery Hub'],
  [('phoenix.jpg','Program','Project Phoenix: a Hurricane Simulation for the Tampa Bay Region','Exercise'),('flooding.jpg','Resource','Hurricane Preparedness Resources for Residents and Local Governments','September 3, 2026')]),
 ('environment','Environmental Planning',['Agency on Bay and Coastal Management','Stormwater Outreach and Education Funding','Stormwater Education and Training Committee','Clean Air Tampa Bay','Tampa Bay Coastal Master Plan','Bay Soundings'],
  [('seagrass.jpg','Plan','Tampa Bay Coastal Master Plan: Living Shorelines and Seagrass','Joint workgroup Dec 3'),('oaks.jpg','Report','Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities','October 12, 2026')]),
 ('economy','Economic Development',['Economic Development District (CEDS and EDA)','Comprehensive Economic Development Strategy','Economic and Fiscal Impact Analysis','Data Center Resource Hub'],
  [('cover-trails.jpg','Award','Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County','November 19, 2026'),('datacenter.jpg','Resource','Data Center Resource Hub for Local Governments','August 6, 2026')]),
 ('civictech','Civic Technology',['Planning and Design Visualization','3D Flythroughs and Augmented Reality','StoryMaps and Resource Hubs','Project Phoenix'],
  [('clearwater.jpg','Project','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','September 29, 2026'),('cover-hub.jpg','Project','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','September 29, 2026')]),
 ('maps','Maps and Data',['GeoHub: Regional GIS Data','Open Data Portal','Regional Information Center','Vulnerability Assessment Maps'],
  [('map.jpg','Tool','Explore the Regional GeoHub','Open data'),('cover-ready.jpg','Tool','Resilient Ready Tampa Bay','Interactive map')]),
 ('council','Council and Committees',['Events and Meeting Calendar','How to Attend a Meeting','Agendas and Meeting Materials','Meeting Recordings','Council Members and Leadership','How the Council Is Organized','Agency on Bay and Coastal Management','Regional Resiliency Coalition','Local Emergency Planning Committee','Stormwater Education and Training Committee','Courtney Campbell Scenic Highway'],
  [('council.jpg','Meeting','Council Meeting: Monday, December 14 at 10:00 am','Agenda posted December 7'),('img9079.jpg','Award','TBRPC Honored With 2026 Impact Award From NADO','November 23, 2026')]),
 ('resources','Resources',['Regional Information Center','Regional Vital Signs','Developments of Regional Impact (DRI)','Document Library','Meeting Materials Library','Hurricane Resource Hub','Disaster Recovery Hub','Red Tide Resource Hub','Resilient Shorelines Resource Hub','Data Center Resource Hub','Bay Soundings'],
  [('cover-baysoundings.jpg','Magazine','Bay Soundings: News From the Tampa Bay Estuary','Quarterly'),('cover-initiatives.jpg','Plan','TBRPC Initiatives Plan 2025–2029','April 17, 2025')]),
 ('about','About TBRPC',['Who We Are','What Guides Us','Our Members','Membership Benefits','Leadership','Organization','Staff Directory','Projects','Get Involved','Careers','Reserve the Council Chambers','Contact'],
  [('plant-park.jpg','About','Who We Are and What We Do for the Region','Since 1962'),('summit-collage.jpg','Event','Future of the Region Awards: Nominations Open in January','Annual')]),
]

def subnav(items):
    lis=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if c else ""}>{t}</a></li>' for t,h,c in items)
    return f'<nav class="subnav" aria-label="Section"><ul>{lis}</ul></nav>'

def feat_item(img, kind, title, meta):
    return f'<li><img src="img/{img}" alt="" width="700" height="438"><div><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></div></li>'

LINKMAP={'Who We Are':'about.html','About TBRPC':'about.html','Our Members':'members.html','Meet the Council Members':'members.html','What Guides Us':'guides.html','Leadership':'leadership.html','Council Members and Leadership':'leadership.html','In the News':'in-the-news.html','How to Attend a Meeting':'attend.html','Attend a Meeting':'attend.html','Membership Benefits':'membership.html','Reserve the Council Chambers':'meeting-space.html','All Services':'services.html','Request Technical Assistance':'services.html','Regional Vital Signs':'vital-signs.html','Developments of Regional Impact (DRI)':'dri.html','Events and Meeting Calendar':'events.html','Meeting Recordings':'information-center.html','How the Council Is Organized':'organization.html','Organization and Leadership':'organization.html','Projects':'projects.html','Get Involved':'get-involved.html','Regional Information Center':'information-center.html'}
def panel(key, title, links, feats):
    lis = ''.join(f'<li><a href="{LINKMAP.get(l,"#")}">{l}{SVG_ARROW}</a></li>' for l in links)
    fl = ''.join(feat_item(*f) for f in feats)
    return f'''<div class="panel" id="p-{key}" role="tabpanel" aria-labelledby="t-{key}" data-active="false">
          <button type="button" class="back">All Sections</button>
          <div class="panel-grid">
            <div><a class="p-title" href="#">{title} <span class="arrow">{SVG_ARROW}</span></a><ul class="p-links">{lis}</ul></div>
            <div><p class="label">Featured</p><ul class="p-feat">{fl}</ul></div>
          </div>
        </div>'''

def header(current='', subnav_items=None):
    tabs = ''.join(f'<li role="presentation"><button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="false" tabindex="-1">{t}</button></li>' for k,t,*_ in SECTIONS)
    panels = ''.join(panel(k,t,l,f) for k,t,l,f in SECTIONS)
    cur = lambda name: ' aria-current="page"' if current==name else ''
    sub = subnav(subnav_items) if subnav_items else ''
    return f'''<header class="site">
  <div class="wrap wide bar">
    <a class="logo" href="index.html" aria-label="Tampa Bay Regional Planning Council home"><img src="logo-horizontal-white.png" alt="" width="720" height="126"></a>
    <div class="bar-left">
      <button class="explore" type="button" aria-expanded="false" aria-controls="mega">Explore <span class="plus" aria-hidden="true"></span></button>
      <form class="search" role="search" onsubmit="event.preventDefault()">
        <label class="visually-hidden" for="q">Search the site</label>
        <input id="q" type="search" placeholder="Search">
        <button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
      </form>
    </div>
    <nav class="top-links bar-right" aria-label="Quick links">
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-news"{cur('news')}>News and Events {SVG_CHEV}</button>
      <div class="drop" id="drop-news"><a class="drop-title" href="news.html">News and Events <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="news.html">News Releases</a></li><li><a href="in-the-news.html">In the News</a></li><li><a href="#">Council Newsletter</a></li><li><a href="events.html">Events and Meetings Calendar</a></li><li><a href="information-center.html">Meeting Recordings</a></li><li><a href="#">Regional Resiliency Summit</a></li><li><a href="#">Future of the Region Awards</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="#">Subscribe to Email Updates</a></li></ul></div></div>
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-tools"{cur('tools')}>Planning Tools {SVG_CHEV}</button>
      <div class="drop" id="drop-tools"><a class="drop-title" href="tools.html">Planning Tools <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="tools.html">Maps and Apps</a></li><li><a href="tools.html">3D and Augmented Reality</a></li><li><a href="tools.html">StoryMaps</a></li><li><a href="tools.html">Dashboards and Data</a></li><li><a href="tools.html">Videos</a></li><li><a href="tools.html">Photo Library</a></li></ul></div></div>
      <a href="information-center.html"{cur('ric')}>Information Center</a>
    </nav>
  </div>
  <nav class="mega" id="mega" aria-label="Explore">
    <div class="wrap wide">
      <ul class="sections" role="tablist" aria-label="Sections" aria-orientation="vertical">
        <li role="presentation"><button type="button" role="tab" id="t-home" aria-controls="p-home" aria-selected="true" tabindex="0">Home</button></li>
        {tabs}
        <li class="lang"><a href="#" lang="es">Español</a></li>
      </ul>
      <div class="panels">
        <div class="panel" id="p-home" role="tabpanel" aria-labelledby="t-home" data-active="true">
          <button type="button" class="back">All Sections</button>
          <p class="label">Featured</p>
          <div class="feat">
            <article><img src="img/summit.jpg" alt="A full conference room at the Regional Resiliency Summit" width="1000" height="667"><span class="kind">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3><span class="meta">November 19, 2026</span></article>
            <article><img src="img/oaks.jpg" alt="A road shaded by a canopy of live oaks" width="900" height="594"><span class="kind">Report</span><h3><a href="#">Tampa Bay’s Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3><span class="meta">October 12, 2026</span></article>
            <article><img src="img/council.jpg" alt="Council members standing together in the Council chambers" width="900" height="594"><span class="kind">Recording</span><h3><a href="information-center.html">Watch the November Council Meeting</a></h3><span class="meta">1 hr 42 min</span></article>
          </div>
        </div>
        {panels}
      </div>
    </div>
  </nav>
  {sub}
</header>'''

FOOTER_CSS = r"""
  footer{background:#071820;color:#C7D7DC;font-size:.95rem}
  footer a{color:#fff;text-decoration:none}
  footer a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
  footer .wrap{padding-top:3.5rem;padding-bottom:2rem}
  .f-top{display:grid;grid-template-columns:1.3fr 2fr 1fr;gap:3rem;align-items:start}
  .f-id img{width:64px;height:64px}
  .f-id h2{font-size:1.35rem;font-weight:800;color:#fff;margin:1.5rem 0 .75rem;letter-spacing:-.01em;line-height:1.25}
  .f-id p{max-width:34em;margin:0 0 1rem}
  .f-id .join{display:inline-flex;align-items:center;gap:.5rem;font-weight:800;font-size:1.1rem;margin-top:.5rem}
  .f-id .join .arrow{width:22px;height:22px;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center}
  .f-id .join .arrow svg{width:11px;height:11px}
  .f-tree{display:grid;grid-template-columns:repeat(3,1fr);gap:2rem;padding-top:.5rem}
  footer ul{list-style:none;margin:0;padding:0}
  .f-tree li{padding:.35rem 0}
  .f-tree a{font-weight:500}
  .f-follow h2{font-size:1rem;font-weight:700;color:#C7D7DC;margin:.5rem 0 .75rem}
  .socials{display:flex;gap:.6rem;margin-bottom:1rem}
  .socials a{width:40px;height:40px;border-radius:50%;background:#1F3A45;display:inline-grid;place-items:center;color:#fff}
  .socials a:hover{background:var(--sun);color:var(--ink)}
  .socials svg{width:18px;height:18px}
  .f-follow li{padding:.3rem 0}
  .f-follow li a{font-weight:500}
  .f-bottom{border-top:1px solid #1F3A45;margin-top:2.5rem;padding-top:1.25rem}
  .f-links{display:flex;flex-wrap:wrap;gap:.25rem 1.75rem}
  .f-links a{color:#C7D7DC;font-weight:500}
  .f-meta{display:flex;flex-wrap:wrap;gap:.25rem 2.5rem;margin-top:1.25rem;color:#9FB6BD;font-size:.9rem}
  .f-meta b{color:#fff;font-weight:600;margin-left:.3rem}
  .f-legal{margin-top:1.25rem;font-size:.82rem;color:#8EA6AE;line-height:1.55}
  @media (max-width:1000px){.f-top{grid-template-columns:1fr 1fr}.f-follow{grid-column:1/-1}}
  @media (max-width:640px){.f-top{grid-template-columns:1fr}.f-tree{grid-template-columns:1fr 1fr}}
"""

def footer(page_editor='Sarah Vitale', official='Wren Krahl, Executive Director', updated='Dec 01, 2026'):
    return f"""<footer>
  <div class="wrap">
    <div class="f-top">
      <div class="f-id">
        <img src="logo-icon.png" alt="" width="160" height="160">
        <h2>Tampa Bay Regional Planning Council</h2>
        <p>Since 1962, the Council has been where Tampa Bay's six counties and their cities plan together: for storms and sea level rise, for the economy, for the bay, and for the people who live here.</p>
        <a href="#">About the Council's Mission</a><br>
        <a class="join" href="get-involved.html">Join Us <span class="arrow">{SVG_ARROW}</span></a>
      </div>
      <nav class="f-tree" aria-label="Site">
        <ul><li><a href="index.html">Home</a></li><li><a href="news.html">News and Events</a></li><li><a href="tools.html">Planning Tools</a></li><li><a href="information-center.html">Information Center</a></li><li><a href="vital-signs.html">Regional Vital Signs</a></li><li><a href="projects.html">Projects</a></li><li><a href="events.html">Events</a></li><li><a href="dri.html">DRI Lookup</a></li></ul>
        <ul><li><a href="#">Resiliency Planning</a></li><li><a href="#">Emergency Management</a></li><li><a href="#">Environmental Planning</a></li><li><a href="#">Economic Development</a></li><li><a href="#">Civic Technology</a></li><li><a href="#">Maps and Data</a></li></ul>
        <ul><li><a href="#">Council and Committees</a></li><li><a href="attend.html">Attend a Meeting</a></li><li><a href="members.html">Our Members</a></li><li><a href="leadership.html">Leadership</a></li><li><a href="services.html">Services</a></li><li><a href="membership.html">Membership</a></li><li><a href="meeting-space.html">Meeting Space</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="#" lang="es">TBRPC en Español</a></li></ul>
      </nav>
      <div class="f-follow">
        <h2>Follow TBRPC</h2>
        <div class="socials">
          <a href="#" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg></a>
          <a href="#" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg></a>
          <a href="#" aria-label="LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M6.5 8.5H3.6V21h2.9V8.5zM5 3.5a1.7 1.7 0 100 3.4 1.7 1.7 0 000-3.4zM21 13.3c0-3.3-1.8-5-4.3-5-1.9 0-2.8 1-3.3 1.8V8.5H10.5V21h2.9v-6.2c0-1.6.3-3.2 2.3-3.2s2.3 1.9 2.3 3.3V21H21v-7.7z"/></svg></a>
          <a href="#" aria-label="YouTube"><svg viewBox="0 0 24 24" fill="currentColor"><path d="M22.5 7.2a2.8 2.8 0 00-2-2C18.8 4.8 12 4.8 12 4.8s-6.8 0-8.5.4a2.8 2.8 0 00-2 2A29 29 0 001 12a29 29 0 00.5 4.8 2.8 2.8 0 002 2c1.7.4 8.5.4 8.5.4s6.8 0 8.5-.4a2.8 2.8 0 002-2A29 29 0 0023 12a29 29 0 00-.5-4.8zM9.8 15.3V8.7l5.7 3.3-5.7 3.3z"/></svg></a>
        </div>
        <ul><li><a href="#">More TBRPC Social Accounts</a></li><li><a href="#">TBRPC Newsletters</a></li></ul>
      </div>
    </div>
    <div class="f-bottom">
      <div class="f-links"><a href="#">Sitemap</a><a href="#">For Media</a><a href="#">Privacy Policy</a><a href="#">Public Records</a><a href="#">Non-Discrimination and Civil Rights</a><a href="#">Budget and Annual Reports</a><a href="#">Financial Reports</a><a href="#">Contact TBRPC</a><a href="#">Accessibility</a></div>
      <div class="f-meta"><span>Page Last Updated:<b>{updated}</b></span><span>Page Editor:<b>{page_editor}</b></span><span>Responsible Official:<b>{official}</b></span></div>
      <p class="f-legal">Under Florida law, email addresses are public records. If you do not want your email address released in response to a public records request, do not send electronic mail to this entity. Instead, contact this office by phone or in writing. © 2026 Tampa Bay Regional Planning Council.</p>
    </div>
  </div>
</footer>"""

SCRIPT = r'''<script>
  // Explore menu: section tabs at left, panel at right. Hover, focus, click or arrow keys change the panel.
  const ex=document.querySelector('.explore'), mega=document.getElementById('mega');
  const tabs=[...mega.querySelectorAll('[role="tab"]')];
  const mobile=()=>window.matchMedia('(max-width:900px)').matches;
  function select(tab,focus){
    tabs.forEach(t=>{ const on=t===tab; t.setAttribute('aria-selected',String(on)); t.tabIndex=on?0:-1; document.getElementById(t.getAttribute('aria-controls')).dataset.active=String(on); });
    if(focus) tab.focus();
  }
  let hoverTimer;
  tabs.forEach((t,i)=>{
    t.addEventListener('click',()=>{ select(t); if(mobile()){ mega.dataset.drill='true'; mega.querySelector('.panel[data-active="true"] .back').focus(); } });
    t.addEventListener('focus',()=>{ if(!mobile()) select(t); });
    t.addEventListener('mouseenter',()=>{ if(mobile()) return; clearTimeout(hoverTimer); hoverTimer=setTimeout(()=>select(t),120); });
    t.addEventListener('mouseleave',()=>clearTimeout(hoverTimer));
    t.addEventListener('keydown',e=>{
      if(e.key==='ArrowDown'){ select(tabs[(i+1)%tabs.length],true); e.preventDefault(); }
      if(e.key==='ArrowUp'){ select(tabs[(i-1+tabs.length)%tabs.length],true); e.preventDefault(); }
      if(e.key==='Home'){ select(tabs[0],true); e.preventDefault(); }
      if(e.key==='End'){ select(tabs[tabs.length-1],true); e.preventDefault(); }
    });
  });
  mega.querySelectorAll('.back').forEach(b=>b.addEventListener('click',()=>{ mega.dataset.drill='false'; tabs.find(t=>t.getAttribute('aria-selected')==='true').focus(); }));
  function setMega(open){ ex.setAttribute('aria-expanded',String(open)); mega.dataset.open=String(open); mega.dataset.drill='false'; if(open){ select(tabs[0]); tabs[0].focus(); } }
  ex.addEventListener('click',()=>setMega(ex.getAttribute('aria-expanded')!=='true'));
  const dds=[...document.querySelectorAll('.dd')].map(d=>({b:d.querySelector('button'),p:d.querySelector('.drop')}));
  function setDrop(d,open){ d.b.setAttribute('aria-expanded',String(open)); d.p.dataset.open=String(open); }
  dds.forEach(d=>d.b.addEventListener('click',()=>{ const open=d.b.getAttribute('aria-expanded')==='true'; dds.forEach(x=>setDrop(x,false)); setDrop(d,!open); }));
  document.addEventListener('keydown',e=>{ if(e.key==='Escape'){ if(mega.dataset.open==='true'){ setMega(false); ex.focus(); } dds.forEach(d=>{ if(d.p.dataset.open==='true'){ setDrop(d,false); d.b.focus(); } }); } });
  document.addEventListener('click',e=>{ if(mega.dataset.open==='true'&&!mega.contains(e.target)&&!ex.contains(e.target)) setMega(false); dds.forEach(d=>{ if(d.p.dataset.open==='true'&&!d.p.contains(e.target)&&!d.b.contains(e.target)) setDrop(d,false); }); });
  // Horizontal scrollers
  document.querySelectorAll('[data-scroller]').forEach(sc=>{
    const nav=document.querySelector(`[data-scroll-for="${sc.id}"]`);
    if(nav) nav.querySelectorAll('button').forEach(b=>b.addEventListener('click',()=>sc.scrollBy({left:Number(b.dataset.dir)*320,behavior:'smooth'})));
    sc.addEventListener('keydown',e=>{ if(e.key==='ArrowRight'){sc.scrollBy({left:320,behavior:'smooth'});e.preventDefault();} if(e.key==='ArrowLeft'){sc.scrollBy({left:-320,behavior:'smooth'});e.preventDefault();} });
  });
</script>'''

def page(title, note, body_css, body, current='', subnav_items=None):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<style>{CSS}{FOOTER_CSS}{body_css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="concept-note"><div class="wrap">{note}</div></div>
{header(current, subnav_items)}
<main id="main">
{body}
</main>
{footer()}
{SCRIPT}
</body>
</html>'''

# ============================================================ HOME
HOME_CSS = r'''
  .hero{position:relative;min-height:min(80vh,820px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%}
  .hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.15) 0%,rgba(14,34,41,.25) 45%,rgba(14,34,41,.88) 100%)}
  .hero .wrap{position:relative;z-index:2;padding-top:6rem;padding-bottom:3rem;width:100%}
  .hero p{font-size:clamp(1.1rem,1.5vw,1.3rem);max-width:38em;color:#E6EEF0;margin:1.25rem 0 1.5rem}
  .hero .cta{display:flex;gap:.75rem;flex-wrap:wrap}
  .credit{position:absolute;right:clamp(20px,5vw,96px);bottom:.6rem;font-size:.75rem;color:#B9CDD3;z-index:2}
  .featured{background:var(--night);color:#fff;padding:0 0 3.5rem}
  .featured .wrap{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .card{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--night-2);display:flex;flex-direction:column}
  .card img{aspect-ratio:16/9;object-fit:cover;width:100%}
  .card .body{padding:1.1rem 1.2rem 1.3rem}
  .card h3{margin-top:.3rem}
  .card h3 a{color:#fff;text-decoration:none}
  .card h3 a::after{content:"";position:absolute;inset:0}
  .card:hover{background:#1C4150}
  .card:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:860px){.featured .wrap{grid-template-columns:1fr}}
  .topics{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .tile{position:relative;border-radius:var(--radius);overflow:hidden;aspect-ratio:4/3;background:var(--night);color:#fff;display:flex;align-items:flex-end}
  .tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .5s}
  .tile:hover img{transform:scale(1.04)}
  .tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 35%,rgba(14,34,41,.9) 100%)}
  .tile .t{position:relative;z-index:2;padding:1.25rem}
  .tile h3{font-size:1.45rem;font-weight:800;letter-spacing:-.01em}
  .tile h3 a{color:#fff;text-decoration:none}
  .tile h3 a::after{content:"";position:absolute;inset:0}
  .tile p{margin:.35rem 0 0;color:#DCE7EA;font-size:.98rem;line-height:1.45}
  .tile:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:860px){.topics{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.topics{grid-template-columns:1fr}}
  .meet{background:var(--mist)}
  .mcard{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:1.1rem 1.2rem;display:flex;flex-direction:column;gap:.35rem;min-height:170px}
  .mcard .when{font-weight:800;font-size:1.3rem;color:var(--teal);letter-spacing:-.01em}
  .mcard .when small{font-weight:600;font-size:.9rem;color:var(--ink-2);margin-left:.4rem}
  .mcard h3{font-size:1.08rem}
  .mcard h3 a{color:var(--ink);text-decoration:none}
  .mcard h3 a:hover{text-decoration:underline}
  .mcard .where{color:var(--ink-2);font-size:.95rem;margin-top:auto}
  .meet .scroll-nav{color:var(--night)}
  .news-grid{display:grid;grid-template-columns:1.3fr 1fr;gap:3rem}
  .lead-story{position:relative;border-radius:var(--radius);overflow:hidden;color:#fff;min-height:420px;display:flex;align-items:flex-end;background:var(--night)}
  .lead-story img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .lead-story::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 30%,rgba(14,34,41,.92) 100%)}
  .lead-story .t{position:relative;z-index:2;padding:1.5rem}
  .lead-story h3{font-size:1.6rem;font-weight:800;margin-top:.3rem}
  .lead-story h3 a{color:#fff;text-decoration:none}
  .lead-story h3 a::after{content:"";position:absolute;inset:0}
  .lead-story:has(a:focus-visible){box-shadow:var(--focus)}
  .news-list{list-style:none;margin:0;padding:0}
  .news-list li{border-top:1px solid var(--line);padding:.95rem 0}
  .news-list li:last-child{border-bottom:1px solid var(--line)}
  .news-list time{font-size:.9rem;color:var(--ink-2)}
  .news-list h3{font-size:1.05rem;margin-top:.2rem}
  .news-list h3 a{color:var(--ink);text-decoration:none}
  .news-list h3 a:hover{text-decoration:underline}
  @media (max-width:860px){.news-grid{grid-template-columns:1fr}.lead-story{min-height:320px}}
  .region{background:var(--night);color:#fff}
  .region h2{color:#fff}
  .region .wrap{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .region p{color:#D5E4E8}
  .region ul{list-style:none;margin:1rem 0 0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.4rem 1.5rem;font-weight:600}
  .region li{border-bottom:1px solid rgba(255,255,255,.18);padding:.4rem 0}
  .region img{border-radius:var(--radius);width:100%}
  .region a.btn{margin-top:1.5rem}
  @media (max-width:860px){.region .wrap{grid-template-columns:1fr}}
'''

HOME = f'''
  <section class="hero" aria-labelledby="hero-h">
    <img src="img/hero-skyway.jpg" alt="" width="1800" height="624" fetchpriority="high">
    <div class="wrap wide">
      <h1 id="hero-h">Planning for the Future<br>of Tampa Bay</h1>
      <p>The Tampa Bay Regional Planning Council brings six counties and their cities together to prepare for storms and sea level rise, grow the economy, protect the bay, and plan the region's future as one.</p>
      <div class="cta"><a class="btn btn-sun" href="#topics">Explore Our Work</a><a class="btn btn-ghost" href="#meet-h">Upcoming Meetings</a></div>
    </div>
    <span class="credit">Sunshine Skyway Bridge</span>
  </section>

  <section class="featured" aria-label="Featured">
    <div class="wrap wide">
      <article class="card"><img src="img/summit.jpg" alt="A full conference room at the Regional Resiliency Summit" width="1000" height="667"><div class="body"><span class="kind">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3></div></article>
      <article class="card"><img src="img/oaks.jpg" alt="A road shaded by a canopy of live oaks" width="900" height="594"><div class="body"><span class="kind">Report</span><h3><a href="#">Tampa Bay's Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3></div></article>
      <article class="card"><img src="img/flooding.jpg" alt="A flooded neighborhood street after a storm" width="900" height="594"><div class="body"><span class="kind">Resource</span><h3><a href="#">Hurricane Preparedness and Recovery Resources for Residents and Local Governments</a></h3></div></article>
    </div>
  </section>

  <section class="band" id="topics" aria-labelledby="topics-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="topics-h">Explore Our Work</h2><p>Six programs. Each one gathers its projects, reports, meetings and the staff to call.</p></div>
      <ul class="topics">
        <li class="tile"><img src="img/resiliency.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="#">Resiliency Planning</a></h3><p>Sea level rise, flooding and heat, planned for region-wide.</p></div></li>
        <li class="tile"><img src="img/hurricane.jpg" alt="" width="900" height="594"><div class="t"><h3><a href="#">Emergency Management</a></h3><p>Hurricane planning, hazardous materials safety and recovery.</p></div></li>
        <li class="tile"><img src="img/mangrove.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="#">Environmental Planning</a></h3><p>The bay, its watershed and the air above it.</p></div></li>
        <li class="tile"><img src="img/skyline.jpg" alt="" width="900" height="311"><div class="t"><h3><a href="#">Economic Development</a></h3><p>The region's economic strategy and fiscal impact analysis.</p></div></li>
        <li class="tile"><img src="img/clearwater.jpg" alt="" width="900" height="594"><div class="t"><h3><a href="#">Civic Technology</a></h3><p>3D, augmented reality and storm simulation for public decisions.</p></div></li>
        <li class="tile"><img src="img/map.jpg" alt="" width="1200" height="453"><div class="t"><h3><a href="#">Maps and Data</a></h3><p>GIS analysis and the regional GeoHub.</p></div></li>
      </ul>
    </div>
  </section>

  <section class="band meet" aria-labelledby="meet-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="meet-h">Upcoming Meetings</h2><p>Open to the public, in the Council chambers and online.</p></div>
        <div class="scroll-nav" data-scroll-for="scroller"><button type="button" data-dir="-1" aria-label="Scroll meetings left"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" data-dir="1" aria-label="Scroll meetings right"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
      <ul class="scroller" id="scroller" data-scroller tabindex="0" aria-label="Upcoming meetings, scrollable">
        <li class="mcard"><div class="when">Dec 3<small>Thu, 1:00 pm</small></div><h3><a href="#">Tampa Bay Coastal Master Plan Joint Workgroup</a></h3><div class="where">Online</div></li>
        <li class="mcard"><div class="when">Dec 10<small>Thu, 9:00 am</small></div><h3><a href="#">Agency on Bay and Coastal Management</a></h3><div class="where">Council chambers and online</div></li>
        <li class="mcard"><div class="when">Dec 10<small>Thu, 3:00 pm</small></div><h3><a href="#">Nominating Committee</a></h3><div class="where">Online</div></li>
        <li class="mcard"><div class="when">Dec 14<small>Mon, 9:00 am</small></div><h3><a href="#">Executive Budget Committee</a></h3><div class="where">Council chambers and online</div></li>
        <li class="mcard"><div class="when">Dec 14<small>Mon, 10:00 am</small></div><h3><a href="#">Council Meeting</a></h3><div class="where">Council chambers and online</div></li>
        <li class="mcard"><div class="when">Dec 15<small>Tue</small></div><h3><a href="#">LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance</a></h3><div class="where">Virtual workshop</div></li>
      </ul>
      <p style="margin:0"><a href="#">Full Calendar</a> or <a href="information-center.html">Meeting Recordings</a></p>
    </div>
  </section>

  <section class="band" aria-labelledby="news-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="news-h">News</h2><a href="#">All News</a></div>
      <div class="news-grid">
        <article class="lead-story"><img src="img/img9079.jpg" alt="" width="700" height="462"><div class="t"><span class="kind">Award</span><h3><a href="#">TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations</a></h3></div></article>
        <ul class="news-list">
          <li><time datetime="2026-11-19">November 19, 2026</time><h3><a href="#">Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3></li>
          <li><time datetime="2026-11-04">November 4, 2026</time><h3><a href="#">Council Newsletter, October 2026</a></h3></li>
          <li><time datetime="2026-10-19">October 19, 2026</time><h3><a href="#">Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3></li>
          <li><time datetime="2026-10-12">October 12, 2026</time><h3><a href="#">Debrief on the Dengue Fever Outbreak</a></h3></li>
          <li><time datetime="2026-09-29">September 29, 2026</time><h3><a href="#">Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps</a></h3></li>
        </ul>
      </div>
    </div>
  </section>

  <section class="band region" aria-labelledby="region-h">
    <div class="wrap">
      <div>
        <h2 id="region-h">Who We Serve</h2>
        <p style="margin-top:1rem">Created in 1962, the Council is a public agency governed by elected officials and gubernatorial appointees from its member counties and cities. Members set the direction. Staff do the work.</p>
        <ul><li>Citrus County</li><li>Manatee County</li><li>Hernando County</li><li>Pasco County</li><li>Hillsborough County</li><li>Pinellas County</li></ul>
        <a class="btn btn-sun" href="get-involved.html">Get Involved</a>
      </div>
      <img src="img/map.jpg" alt="Map of the Tampa Bay region showing the member counties along the Gulf coast" width="1200" height="453">
    </div>
  </section>
'''

# ============================================================ INFORMATION CENTER
RIC_CSS = r'''
  body{background:var(--night);color:#fff}
  h2{color:#fff}
  a{color:#fff}
  .ric-head{padding-top:3.5rem;padding-bottom:1.5rem}
  .ric-head h1{font-size:clamp(2.2rem,4.5vw,3.4rem)}
  .ric-head p{color:#C9D9DE;max-width:44em;font-size:1.1rem;margin:.75rem 0 1.5rem}
  .chips{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .chips button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid rgba(255,255,255,.4);background:transparent;color:#fff;font:600 .95rem var(--sans);cursor:pointer}
  .chips button:hover{border-color:#fff}
  .chips button[aria-pressed="true"]{background:#fff;color:var(--night);border-color:#fff}
  .stage{position:relative;border-radius:12px;overflow:hidden;min-height:440px;display:flex;align-items:flex-end;background:var(--night-2);margin:1rem 0 0}
  .stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .stage::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,34,41,.95) 0%,rgba(14,34,41,.6) 50%,rgba(14,34,41,.15) 100%)}
  .stage .t{position:relative;z-index:2;padding:2.5rem;max-width:620px}
  .stage h2{font-size:clamp(1.6rem,3vw,2.4rem);margin-top:.4rem}
  .stage p{color:#D5E4E8;margin:.75rem 0 1.25rem}
  .play{display:inline-flex;align-items:center;gap:.6rem}
  .play .disc{width:28px;height:28px;border-radius:50%;background:var(--ink);color:var(--sun);display:inline-grid;place-items:center}
  .play .disc svg{width:12px;height:12px;margin-left:2px}
  .live{display:inline-block;font-size:.72rem;font-weight:800;letter-spacing:.08em;padding:.15rem .5rem;border-radius:3px;background:#D8402B;color:#fff;vertical-align:middle;margin-left:.5rem}
  .live.soon{background:transparent;border:1.5px solid var(--sun);color:var(--sun)}
  .row{padding-top:2.25rem;padding-bottom:.5rem}
  .row .sec-head{margin-bottom:1rem;align-items:center}
  .row .sec-head p{color:#B9CDD3}
  .row h2{font-size:1.5rem}
  .row .scroll-nav{color:#fff}
  .vcard{position:relative;background:transparent;border-radius:8px}
  .vcard .thumb{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:16/9;background:var(--night-2)}
  .vcard .thumb img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
  .vcard:hover .thumb img{transform:scale(1.04)}
  .vcard .dur{position:absolute;right:.5rem;bottom:.5rem;background:rgba(0,0,0,.75);color:#fff;font-size:.75rem;font-weight:700;padding:.15rem .45rem;border-radius:3px}
  .vcard .pl{position:absolute;left:.6rem;bottom:.6rem;width:34px;height:34px;border-radius:50%;background:rgba(255,255,255,.92);color:var(--night);display:grid;place-items:center}
  .vcard .pl svg{width:13px;height:13px;margin-left:2px}
  .vcard.doc .thumb{aspect-ratio:16/9}
  .vcard .kind{margin-top:.7rem}
  .vcard h3{font-size:1rem;margin-top:.25rem;line-height:1.35}
  .vcard h3 a{text-decoration:none}
  .vcard h3 a::after{content:"";position:absolute;inset:0}
  .vcard:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .vcard .meta{display:block;font-size:.82rem;color:#B9CDD3;margin-top:.3rem}
  .vcard[hidden]{display:none}
  .row[data-empty="true"]{display:none}
  .bodies{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:.75rem}
  .bodies a{display:flex;justify-content:space-between;align-items:center;gap:1rem;padding:1rem 1.1rem;border:1px solid rgba(255,255,255,.2);border-radius:8px;text-decoration:none;font-weight:600;color:#fff}
  .bodies a:hover{border-color:var(--sun);color:var(--sun)}
  .bodies svg{width:16px;height:16px;flex:none}
  .bodies small{display:block;font-weight:400;color:#B9CDD3;font-size:.85rem}
  @media (max-width:860px){.bodies{grid-template-columns:1fr}.stage .t{padding:1.5rem}}
  .vitals{padding-top:2.5rem;padding-bottom:1rem}
  .vitals .sec-head p{color:#B9CDD3}
  .tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1rem}
  .tile-s{background:var(--night-2);border-radius:8px;padding:1.1rem 1.2rem 1rem;display:flex;flex-direction:column;gap:.2rem;min-height:170px}
  .tile-s .lbl{font-size:.9rem;color:#C9D9DE}
  .tile-s .val{font-size:2rem;font-weight:700;line-height:1.1;letter-spacing:-.02em;color:#fff}
  .tile-s .val small{font-size:.95rem;font-weight:500;color:#C9D9DE;margin-left:.25rem;letter-spacing:0}
  .tile-s .delta{font-size:.85rem;color:#C9D9DE;display:flex;align-items:center;gap:.35rem}
  .tile-s .delta svg{width:12px;height:12px}
  .tile-s svg.spark{width:100%;height:36px;margin-top:auto}
  .tile-s .src{font-size:.75rem;color:#8EA6AE}
  @media (max-width:1000px){.tiles{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:600px){.tiles{grid-template-columns:1fr 1fr}}
  .req{border-top:1px solid rgba(255,255,255,.15);margin-top:3rem;padding-top:2.5rem;padding-bottom:3.5rem}
  .req .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
  .req p{margin:0;color:#C9D9DE;max-width:46em}
'''

def vcard(kind, img, title, meta, dur=None, typ='recording', play=True):
    pl = f'<span class="pl" aria-hidden="true"><svg viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z" fill="currentColor"/></svg></span>' if play else ''
    d = f'<span class="dur">{dur}</span>' if dur else ''
    return f'<li class="vcard" data-type="{typ}"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438">{pl}{d}</div><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></li>'

def row(rid, title, desc, cards):
    return f'''<section class="row" aria-labelledby="{rid}-h" data-row>
      <div class="wrap">
        <div class="sec-head"><div><h2 id="{rid}-h">{title}</h2><p>{desc}</p></div>
          <div class="scroll-nav" data-scroll-for="{rid}"><button type="button" data-dir="-1" aria-label="Scroll {title} left"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" data-dir="1" aria-label="Scroll {title} right"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></div>
        <ul class="scroller" id="{rid}" data-scroller tabindex="0" aria-label="{title}, scrollable">{''.join(cards)}</ul>
      </div>
    </section>'''

R, D, M, H = 'recording', 'report', 'map', 'hub'

def spark(points):
    # 12-point sparkline, de-emphasis hue with the current point in the accent
    w,h=200,36; mn,mx=min(points),max(points); rng=(mx-mn) or 1
    xs=[i*(w-8)/(len(points)-1)+4 for i in range(len(points))]
    ys=[h-4-(p-mn)/rng*(h-8) for p in points]
    d=' '.join(f'{"M" if i==0 else "L"}{x:.1f} {y:.1f}' for i,(x,y) in enumerate(zip(xs,ys)))
    return f'<svg class="spark" viewBox="0 0 {w} {h}" aria-hidden="true" preserveAspectRatio="none"><path d="{d}" fill="none" stroke="#5C9DA5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" vector-effect="non-scaling-stroke"/><circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="4" fill="#E3A538"/></svg>'

def tile(label, value, unit, delta_dir, delta_text, points, src):
    arrow={'up':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 10V2M2 6l4-4 4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>','down':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 2v8M2 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>','flat':'<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 6h8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'}[delta_dir]
    return f'<li class="tile-s"><span class="lbl">{label}</span><span class="val">{value}<small>{unit}</small></span><span class="delta">{arrow}{delta_text}</span>{spark(points)}<span class="src">{src}</span></li>'

VITALS = f"""
  <section class="vitals" aria-labelledby="vit-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="vit-h">Regional Vital Signs</h2><p>Five numbers that describe where the region stands. Illustrative values for this prototype; final indicators and sources to be chosen with staff.</p></div><a href="vital-signs.html">All Indicators</a></div>
      <ul class="tiles">
        {tile('Regional population','3.9','M','up','+1.2% vs 2025',[3.42,3.47,3.51,3.56,3.60,3.65,3.70,3.74,3.78,3.82,3.86,3.90],'Sample: U.S. Census estimates')}
        {tile('Sea level trend, St. Petersburg','+3.0','mm/yr','up','Rising; +9 in since 1947',[2.3,2.4,2.4,2.5,2.6,2.6,2.7,2.8,2.8,2.9,2.9,3.0],'Sample: NOAA tide gauge')}
        {tile('Tampa Bay seagrass','30.1','K acres','down','−6% vs 2022 survey',[25.1,26.3,28.0,29.6,32.9,40.6,41.7,40.6,39.0,34.3,32.0,30.1],'Sample: SWFWMD mapping')}
        {tile('Days above 90°F, Tampa','118','days','up','+11 vs 30-year average',[92,97,101,99,104,108,106,112,115,111,116,118],'Sample: NWS Tampa Bay')}
        {tile('Regional jobs','1.9','M','up','+2.1% vs 2025',[1.52,1.55,1.58,1.62,1.57,1.64,1.70,1.75,1.79,1.83,1.86,1.90],'Sample: FloridaCommerce')}
      </ul>
    </div>
  </section>
"""
RIC = f'''
  <div class="wrap ric-head">
    <p class="crumbs"><a href="index.html">Home</a> › Regional Information Center</p>
    <h1>Regional Information Center</h1>
    <p>The region's vital signs, meeting recordings, reports, maps and resource hubs from across the Council's work, organized by topic. Everything here is public. Established as a centralized hub for data and regional insights under the 2025–2029 Initiatives Plan.</p>
    <ul class="chips" aria-label="Filter by type">
      <li><button type="button" aria-pressed="true" data-filter="all">All</button></li>
      <li><button type="button" aria-pressed="false" data-filter="recording">Meeting Recordings</button></li>
      <li><button type="button" aria-pressed="false" data-filter="report">Reports and Plans</button></li>
      <li><button type="button" aria-pressed="false" data-filter="map">Maps and Data</button></li>
      <li><button type="button" aria-pressed="false" data-filter="hub">Resource Hubs</button></li>
    </ul>
    <article class="stage" aria-label="Featured recording">
      <img src="img/council.jpg" alt="" width="900" height="594">
      <div class="t">
        <span class="kind">Latest Council Meeting</span>
        <h2>Council Meeting, November 9, 2026</h2>
        <p>Regional canopy study findings, the 2027 budget outlook, and a resolution supporting the Tampa Bay Coastal Master Plan. Chaptered, with captions and a transcript.</p>
        <a class="btn btn-sun play" href="#"><span class="disc"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2 1l9 5-9 5z" fill="currentColor"/></svg></span>Watch Recording <span style="font-weight:500">· 1 hr 42 min</span></a>
        <a class="btn btn-ghost" href="#" style="margin-left:.5rem">Agenda and Materials</a>
      </div>
    </article>
  </div>

  {VITALS}

  {row('live','Live and Upcoming','Meetings stream live and are posted here within two business days.',[
    vcard('Streams Live · Dec 3, 1:00 pm','seagrass.jpg','Tampa Bay Coastal Master Plan Joint Workgroup','Online. Agenda and join link posted.',None,R,False),
    vcard('Streams Live · Dec 10, 9:00 am','mangrove.jpg','Agency on Bay and Coastal Management','Council chambers and online',None,R,False),
    vcard('Streams Live · Dec 14, 10:00 am','council.jpg','Council Meeting','Council chambers and online. Public comment at the start.',None,R,False),
    vcard('Workshop · Dec 15','hurricane-sat.jpg','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Virtual workshop for facilities',None,R,False)])}

  {row('recent','Latest Meeting Recordings','Every public meeting, searchable by body and date.',[
    vcard('Council','council.jpg','Council Meeting','November 9, 2026','1:42:10'),
    vcard('LEPC','phoenix.jpg','Tampa Bay Local Emergency Planning Committee','November 18, 2026','1:05:33'),
    vcard('Work Group','standing-water.jpg','Resilient Infrastructure and Stormwater Work Group','November 18, 2026','58:20'),
    vcard('ABCM','tarpon.jpg','Agency on Bay and Coastal Management','November 12, 2026','2:10:45'),
    vcard('Committee','river.jpg','Stormwater Education and Training Committee','October 27, 2026','49:12'),
    vcard('Coalition','summit.jpg','Regional Resiliency Coalition Quarterly Meeting','October 15, 2026','1:31:04')])}

  {row('hurricanes','Hurricanes and Disasters','Prepare, respond, recover.',[
    vcard('Resource Hub','flooding.jpg','Hurricane Resource Hub','Updated for the 2026 season',None,H,False),
    vcard('Resource Hub','palms-wind.jpg','Disaster Recovery Hub','Grants, guidance and contacts',None,H,False),
    vcard('Report','hurricane-sat.jpg','Debby, Helene, Milton Post-Hurricanes Session: Final Report','February 2025',None,D,False),
    vcard('Plan','phoenix.jpg','2025 Hazardous Materials Emergency Plan','July 2025',None,D,False),
    vcard('Recording','phoenix.jpg','Project Phoenix 2.0: Hurricane Simulation Exercise','April 2026','1:12:08'),
    vcard('Resource','pines.jpg','Hurricane Preparedness Resources','September 2026',None,H,False)])}

  {row('resiliency','Resiliency and Sea Level Rise','The region’s shared plan for a changing coast.',[
    vcard('Plan','cover-ready.jpg','Regional Resiliency Action Plan','Second edition',None,D,False),
    vcard('Map','cover-roadmap.jpg','Resilience Roadmap','Interactive map of adaptation projects',None,M,False),
    vcard('Recording','summit.jpg','2026 Regional Resiliency Summit: Opening Plenary','March 2026','54:30'),
    vcard('Report','safety-harbor.jpg','2025 Hernando County Vulnerability Assessment','2025',None,D,False),
    vcard('Resource Hub','cover-reach.jpg','REACH: Resilient Shorelines Resource Hub','Living shoreline guidance',None,H,False),
    vcard('Report','cover-hub.jpg','Southwest Florida Resiliency Hub: StoryMaps','September 2026',None,D,False)])}

  {row('bay','The Bay and Environment','Water, shorelines, air and the places in between.',[
    vcard('Plan','seagrass.jpg','Tampa Bay Coastal Master Plan','Joint workgroup in progress',None,D,False),
    vcard('Report','oaks.jpg','Tampa Bay’s Regional Tree Canopy','October 2026',None,D,False),
    vcard('Magazine','cover-baysoundings.jpg','Bay Soundings','Quarterly',None,H,False),
    vcard('Resource Hub','tarpon.jpg','Red Tide Resource Hub','Conditions, science and what to do',None,H,False),
    vcard('Recording','mangrove.jpg','ABCM: Seagrass Recovery Briefing','September 2026','41:17'),
    vcard('Plan','heron.jpg','Clean Air Tampa Bay Climate Action Plan','2025',None,D,False)])}

  {row('economy','Economy and Growth','Strategy, analysis and the numbers behind decisions.',[
    vcard('Strategy','cover-region.jpg','Comprehensive Economic Development Strategy (CEDS)','January 2026',None,D,False),
    vcard('Report','cover-trails.jpg','Economic Analysis of Multi-Use Trails in Hillsborough County','October 2026',None,D,False),
    vcard('Resource Hub','datacenter.jpg','Data Center Resource Hub','For local governments',None,H,False),
    vcard('White Paper','datacenter.jpg','Data Center White Paper','August 2026',None,D,False),
    vcard('Report','cover-coast.jpg','Coast to Coast Trail Economic Impact','2024',None,D,False),
    vcard('Plan','cover-initiatives.jpg','TBRPC Initiatives Plan 2025–2029','April 2025',None,D,False)])}

  {row('maps','Maps and Data','Open data for every member government.',[
    vcard('Tool','map.jpg','Regional GeoHub','GIS layers and downloads',None,M,False),
    vcard('Tool','clearwater.jpg','Open Data Portal','Datasets, APIs and dashboards',None,M,False),
    vcard('Map','cover-ready.jpg','Resilient Ready Tampa Bay','Flood and heat exposure by neighborhood',None,M,False),
    vcard('Recording','clearwater.jpg','Visualizing Downtown Clearwater: 3D Flythrough','September 2026','6:48'),
    vcard('Map','pier.jpg','Coastal Vulnerability Maps','Six counties',None,M,False)])}

  <section class="row" aria-labelledby="bodies-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="bodies-h">Browse Recordings by Body</h2></div></div>
      <ul class="bodies">
        <li><a href="#"><span>Tampa Bay Regional Planning Council<small>Monthly, second Monday</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Agency on Bay and Coastal Management<small>Monthly, second Thursday</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Local Emergency Planning Committee<small>Quarterly</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Regional Resiliency Coalition<small>Quarterly, plus work groups</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Stormwater Education and Training Committee<small>Quarterly</small></span>{SVG_ARROW}</a></li>
        <li><a href="#"><span>Executive Budget Committee<small>As scheduled</small></span>{SVG_ARROW}</a></li>
      </ul>
    </div>
  </section>

  <section class="req">
    <div class="wrap">
      <p>Looking for an older recording or a document that is not posted here? Records before 2024 are available on request under Florida's public records law.</p>
      <a class="btn btn-sun" href="#">Request a Record</a>
    </div>
  </section>
'''

# ============================================================ GET INVOLVED
GI_CSS = r'''
  .intro{padding-top:3rem;padding-bottom:1rem}
  .intro p{font-size:1.15rem;max-width:44em;color:var(--ink-2)}
  .ways{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.25rem}
  .way{position:relative;border-radius:var(--radius);overflow:hidden;background:var(--mist);display:flex;flex-direction:column}
  .way img{aspect-ratio:4/3;object-fit:cover;width:100%}
  .way .body{padding:1.1rem 1.2rem 1.3rem;display:flex;flex-direction:column;gap:.4rem}
  .way h3{font-size:1.15rem}
  .way h3 a{color:var(--night);text-decoration:none}
  .way h3 a::after{content:"";position:absolute;inset:0}
  .way p{margin:0;color:var(--ink-2);font-size:.97rem;line-height:1.5}
  .way:hover{background:#E3EDF0}
  .way:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .way:has(a:focus-visible){box-shadow:var(--focus)}
  @media (max-width:1000px){.ways{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.ways{grid-template-columns:1fr}}
  .aud{background:var(--mist)}
  .aud-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:2.5rem 4rem}
  .aud h3{font-size:1.35rem;font-weight:800;color:var(--night);padding-bottom:.6rem;border-bottom:3px solid var(--sun);display:inline-block;margin-bottom:.75rem}
  .aud ul{list-style:none;margin:0;padding:0}
  .aud li{border-bottom:1px solid var(--line);padding:.6rem 0}
  .aud li a{display:flex;justify-content:space-between;align-items:center;gap:1rem;color:var(--ink);text-decoration:none;font-weight:500}
  .aud li a:hover{color:var(--teal);text-decoration:underline}
  .aud li svg{width:16px;height:16px;flex:none;color:var(--teal)}
  @media (max-width:760px){.aud-grid{grid-template-columns:1fr}}
  .serve{background:var(--night);color:#fff}
  .serve h2{color:#fff}
  .serve .wrap{display:grid;grid-template-columns:1.1fr 1fr;gap:3rem;align-items:center}
  .serve p{color:#D5E4E8}
  .serve img{border-radius:var(--radius);width:100%;aspect-ratio:4/3;object-fit:cover}
  .serve .cta{display:flex;gap:.75rem;flex-wrap:wrap;margin-top:1.25rem}
  @media (max-width:860px){.serve .wrap{grid-template-columns:1fr}}
  .sub{padding:3rem 0}
  .sub .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
  .sub form{display:flex;gap:.5rem;flex-wrap:wrap}
  .sub input{min-height:48px;min-width:260px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;font:inherit}
'''

def way(img, title, text, href='#'):
    return f'<li class="way"><img src="img/{img}" alt="" width="700" height="525"><div class="body"><h3><a href="{href}">{title}</a></h3><p>{text}</p></div></li>'

def aud(title, items):
    lis = ''.join(f'<li><a href="#">{t}{SVG_ARROW}</a></li>' for t in items)
    return f'<div><h3>{title}</h3><ul>{lis}</ul></div>'

GI = f'''
  <section class="page-hero" aria-labelledby="gi-h">
    <img src="img/summit.jpg" alt="" width="1000" height="667">
    <div class="wrap">
      <p class="crumbs"><a href="index.html">Home</a> › About › Get Involved</p>
      <h1 id="gi-h">Get Involved</h1>
      <p>The Council is a public body. Its meetings are open, its committees welcome partners, and much of its work depends on residents, local governments and organizations taking part.</p>
    </div>
  </section>

  <section class="band" aria-labelledby="ways-h" style="padding-top:3rem">
    <div class="wrap">
      <div class="sec-head"><h2 id="ways-h">Ways to Get Involved</h2></div>
      <ul class="ways">
        {way('council.jpg','Attend a Council Meeting','Council meets the second Monday of the month in Pinellas Park and online. No registration needed.','attend.html')}
        {way('img9079.jpg','Speak During Public Comment','Three minutes at the start of every Council meeting, in person or online. Sign up before the meeting begins.')}
        {way('resiliency.jpg','Join a Committee or Work Group','Coalition work groups and the stormwater, bay and emergency planning committees have seats for partners and residents.')}
        {way('hero-skyway.jpg','Bring Your Government Into the Coalition','Cities and counties join the Regional Resiliency Coalition by resolution. Membership is free.')}
        {way('summit-collage.jpg','Nominate a Project for the Future of the Region Awards','Recognize work that makes the region better. Nominations open each January.')}
        {way('summit.jpg','Attend the Regional Resiliency Summit','Two days each spring with the people planning Tampa Bay’s response to flooding, heat and storms.')}
        {way('river.jpg','Apply for Stormwater Education Funding','Annual grants for local governments and nonprofits that teach residents to protect water quality.')}
        {way('plant-park.jpg','Work or Intern With Us','Planners, GIS analysts, emergency managers and communicators. Internships each semester.')}
      </ul>
    </div>
  </section>

  <section class="band aud" aria-labelledby="aud-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="aud-h">Find Your Way In</h2><p>What you can do depends on who you are. Pick the list that fits.</p></div>
      <div class="aud-grid">
        {aud('For Residents',['Attend a meeting or watch the recording','Sign up for public comment','Get hurricane-ready with the Hurricane Resource Hub','Take part in Stormwater Stewardship Month','Read Bay Soundings','Subscribe to Council news'])}
        {aud('For Local Governments',['Request technical assistance for your city or county','Join the Regional Resiliency Coalition','Appoint representatives to Council committees','Apply for stormwater education funding','Run a Project Phoenix hurricane exercise','Reserve the Council chambers for your meeting'])}
        {aud('For Partners and Businesses',['Sponsor the Regional Resiliency Summit','Respond to a request for proposals','Join the Local Emergency Planning Committee as a facility representative','Partner on research or a pilot project','Present to the Council','Share a job or event with the region'])}
        {aud('For Students and Educators',['Apply for an internship','Use regional data for a class project','Request a speaker for your classroom','Explore the GeoHub and open data','Enter the Future of the Region student awards','Read Bay Soundings in the classroom'])}
      </div>
    </div>
  </section>

  <section class="band serve" aria-labelledby="serve-h">
    <div class="wrap">
      <div>
        <h2 id="serve-h">Serve on the Council</h2>
        <p style="margin-top:1rem">The Council's members are elected officials appointed by the member counties and cities, plus citizen members appointed by the Governor of Florida. Gubernatorial appointees serve three-year terms and represent the public at large.</p>
        <p>If you live in the region and want to serve, apply through the Governor's Office of Appointments. If you are an elected official, your county or city appoints its representatives.</p>
        <div class="cta"><a class="btn btn-sun" href="#">Apply for a Gubernatorial Appointment</a><a class="btn btn-ghost" href="leadership.html">Meet the Current Members</a></div>
      </div>
      <img src="img/council.jpg" alt="Council members standing together in the Council chambers" width="900" height="594">
    </div>
  </section>

  <section class="sub" aria-labelledby="sub-h">
    <div class="wrap">
      <div><h2 id="sub-h">Stay in the Loop</h2><p style="margin:.5rem 0 0;color:var(--ink-2)">Council news and meeting notices, about twice a month.</p></div>
      <form onsubmit="event.preventDefault()"><label class="visually-hidden" for="em">Email address</label><input id="em" type="email" autocomplete="email" placeholder="you@example.gov"><button class="btn btn-dark" type="submit">Subscribe</button></form>
    </div>
  </section>
'''

RIC_SCRIPT = r'''  <script>
    // Type filter chips
    const chips=[...document.querySelectorAll('.chips button')];
    chips.forEach(c=>c.addEventListener('click',()=>{
      chips.forEach(x=>x.setAttribute('aria-pressed',String(x===c)));
      const f=c.dataset.filter;
      document.querySelectorAll('.vcard').forEach(v=>{ v.hidden=!(f==='all'||v.dataset.type===f); });
      document.querySelectorAll('[data-row]').forEach(r=>{ r.dataset.empty=String(![...r.querySelectorAll('.vcard')].some(v=>!v.hidden)); });
    }));
  </script>
'''

NOTE_B = 'Concept B, "Explore": a photo-led direction inspired by nasa.gov. Links are placeholders; photos and content are from the live tbrpc.org.'
NOTE_RIC = 'Concept B, Regional Information Center page: a NASA+-style library of meeting recordings, reports, maps and hubs by topic. Recordings, durations and some dates are placeholders.'
NOTE_GI = 'Concept B, Get Involved page: modeled on nasa.gov/get-involved. Programs named are real; details such as term lengths should be checked before publishing.'

(OUT/'index.html').write_text(page('Concept B: Explore | TBRPC Homepage', NOTE_B, HOME_CSS, HOME))
(OUT/'information-center.html').write_text(page('Regional Information Center | TBRPC Concept B', NOTE_RIC, RIC_CSS, RIC+RIC_SCRIPT, 'ric'))
(OUT/'get-involved.html').write_text(page('Get Involved | TBRPC Concept B', NOTE_GI, GI_CSS, GI))

# ============================================================ NEWS AND EVENTS
NEWS_CSS = r"""
  .news-hero{position:relative;min-height:min(60vh,560px);display:flex;align-items:center;color:#fff;background:var(--night)}
  .news-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .news-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,34,41,.75) 0%,rgba(14,34,41,.2) 60%)}
  .news-hero .wrap{position:relative;z-index:2;width:100%}
  .news-hero h1{font-size:clamp(2.6rem,6vw,4.6rem)}
  .lead{display:grid;grid-template-columns:1.4fr 1fr;gap:2.5rem;align-items:start}
  .lead-big{position:relative}
  .lead-big img{border-radius:var(--radius);aspect-ratio:16/9;object-fit:cover;width:100%}
  .lead-big h2{font-size:clamp(1.5rem,2.6vw,2.1rem);margin-top:1rem}
  .lead-big h2 a{color:var(--night);text-decoration:none}
  .lead-big h2 a::after{content:"";position:absolute;inset:0}
  .lead-big:hover h2 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .lead-big p{color:var(--ink-2);margin:.5rem 0 0}
  .kind.dark{color:var(--teal)}
  .side{list-style:none;margin:0;padding:0}
  .side li{display:grid;grid-template-columns:120px 1fr;gap:1rem;padding:1rem 0;border-top:1px solid var(--line);position:relative}
  .side li:last-child{border-bottom:1px solid var(--line)}
  .side img{border-radius:6px;aspect-ratio:4/3;object-fit:cover;width:100%}
  .side h3{font-size:1rem;margin-top:.2rem}
  .side h3 a{color:var(--ink);text-decoration:none}
  .side h3 a::after{content:"";position:absolute;inset:0}
  .side li:hover h3 a{text-decoration:underline}
  .side .meta{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.3rem}
  @media (max-width:860px){.lead{grid-template-columns:1fr}}
  .grid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.5rem}
  .grid li{position:relative}
  .grid img{border-radius:6px;aspect-ratio:16/10;object-fit:cover;width:100%}
  .grid h3{font-size:1.02rem;margin-top:.5rem;line-height:1.35}
  .grid h3 a{color:var(--ink);text-decoration:none}
  .grid h3 a::after{content:"";position:absolute;inset:0}
  .grid li:hover h3 a{text-decoration:underline}
  .grid .meta{display:block;font-size:.85rem;color:var(--ink-2);margin-top:.3rem}
  @media (max-width:1000px){.grid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.grid{grid-template-columns:1fr}}
  .filters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .filters button{min-height:40px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .9rem var(--sans);cursor:pointer}
  .filters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .events{background:var(--mist)}
  .evlist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .ev{background:#fff;border:1px solid var(--line);border-radius:var(--radius);padding:1.1rem 1.2rem;display:flex;gap:1rem;align-items:flex-start;position:relative}
  .ev .d{flex:none;text-align:center;background:var(--night);color:#fff;border-radius:6px;padding:.5rem .7rem;min-width:64px;line-height:1.1}
  .ev .d b{display:block;font-size:1.5rem;font-weight:800}
  .ev .d span{font-size:.75rem;font-weight:700;letter-spacing:.04em}
  .ev h3{font-size:1.05rem}
  .ev h3 a{color:var(--ink);text-decoration:none}
  .ev h3 a::after{content:"";position:absolute;inset:0}
  .ev:hover h3 a{text-decoration:underline}
  .ev p{margin:.3rem 0 0;color:var(--ink-2);font-size:.92rem}
  @media (max-width:900px){.evlist{grid-template-columns:1fr}}
"""

def gi(img, kind, title, meta):
    return f'<li><img src="img/{img}" alt="" width="700" height="438"><span class="kind dark">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></li>'

def ev(mon, day, title, where):
    return f'<li class="ev"><div class="d"><span>{mon}</span><b>{day}</b></div><div><h3><a href="#">{title}</a></h3><p>{where}</p></div></li>'

NEWS = f"""
  <section class="news-hero" aria-labelledby="news-h">
    <img src="img/pines.jpg" alt="" width="900" height="312">
    <div class="wrap"><h1 id="news-h">News and Events</h1></div>
  </section>

  <section class="band" aria-label="Top stories" style="padding-top:3rem">
    <div class="wrap lead">
      <article class="lead-big"><img src="img/img9079.jpg" alt="" width="700" height="462"><span class="kind dark">Award · November 23, 2026</span><h2><a href="#">TBRPC Honored With 2026 Impact Award From the National Association of Development Organizations</a></h2><p>The award recognizes the Council's Data Center Resource Hub, built with and for the region's local governments.</p></article>
      <ul class="side">
        <li><img src="img/summit.jpg" alt="" width="700" height="438"><div><span class="kind dark">Event</span><h3><a href="#">Registration Is Open for the 2027 Regional Resiliency Summit</a></h3><span class="meta">November 19, 2026</span></div></li>
        <li><img src="img/cover-trails.jpg" alt="" width="700" height="438"><div><span class="kind dark">Award</span><h3><a href="#">Award of Merit for the Economic Analysis of Multi-Use Trails in Hillsborough County</a></h3><span class="meta">November 19, 2026</span></div></li>
        <li><img src="img/council.jpg" alt="" width="700" height="438"><div><span class="kind dark">Newsletter</span><h3><a href="#">Council Newsletter, October 2026</a></h3><span class="meta">November 4, 2026</span></div></li>
        <li><img src="img/oaks.jpg" alt="" width="700" height="438"><div><span class="kind dark">Report</span><h3><a href="#">Tampa Bay's Regional Tree Canopy: Current Management and Opportunities for Growth</a></h3><span class="meta">October 12, 2026</span></div></li>
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="latest-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="latest-h">Latest</h2></div>
      <ul class="filters" aria-label="Filter news by type">
        <li><button type="button" aria-pressed="true">All</button></li><li><button type="button" aria-pressed="false">Press Releases</button></li><li><button type="button" aria-pressed="false">Projects</button></li><li><button type="button" aria-pressed="false">Awards</button></li><li><button type="button" aria-pressed="false">Newsletters</button></li><li><button type="button" aria-pressed="false">Resiliency</button></li><li><button type="button" aria-pressed="false">Emergency Preparedness</button></li><li><button type="button" aria-pressed="false">Economic Development</button></li>
      </ul>
      <ul class="grid">
        {gi('cover-trails.jpg','Project','Economic Analysis of Multi-Use Trails in Hillsborough County','October 19, 2026')}
        {gi('hurricane-sat.jpg','Press Release','TBRPC Releases a Debrief on the Dengue Fever Outbreak','October 12, 2026')}
        {gi('cover-hub.jpg','Project','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','September 29, 2026')}
        {gi('clearwater.jpg','Project','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','September 29, 2026')}
        {gi('cover-roadmap.jpg','Project','Resilience Roadmap','September 14, 2026')}
        {gi('flooding.jpg','Resource','Hurricane Preparedness Resources','September 3, 2026')}
        {gi('datacenter.jpg','Press Release','TBRPC Launches New Data Center Hub to Support Local Governments','August 6, 2026')}
        {gi('pier.jpg','Project','Port Richey Waterfront Parks: Workshop Findings and Conceptual Planning','April 9, 2026')}
      </ul>
      <p style="margin-top:1.5rem"><a class="btn btn-outline" href="#">Load More News</a></p>
    </div>
  </section>

  <section class="band events" aria-labelledby="ev-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="ev-h">Upcoming Events and Meetings</h2><p>Public meetings, workshops and the region's annual gatherings.</p></div><a href="#">Full Calendar</a></div>
      <ul class="evlist">
        {ev('Dec','3','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 pm · Online')}
        {ev('Dec','10','Agency on Bay and Coastal Management','Thursday, 9:00 am · Council chambers and online')}
        {ev('Dec','14','Council Meeting','Monday, 10:00 am · Council chambers and online')}
        {ev('Dec','15','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday · Virtual workshop')}
        {ev('Jan','12','Future of the Region Awards: Nominations Open','Submit through February 27')}
        {ev('Mar','18','2027 Regional Resiliency Summit','Two days · Registration open')}
      </ul>
    </div>
  </section>
"""

# ============================================================ PLANNING TOOLS
TOOLS_CSS = r"""
  .tools-head{padding-top:3.5rem;padding-bottom:2rem;display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .tools-head h1{font-size:clamp(3rem,7vw,5.5rem);color:var(--night);line-height:1}
  .spot{border-top:1px solid var(--line);padding-top:1rem}
  .spot .kind{color:var(--teal)}
  .spot-body{display:grid;grid-template-columns:1fr 110px;gap:1.5rem;align-items:center;margin-top:.5rem}
  .spot img{width:110px;height:110px;border-radius:50%;object-fit:cover}
  .spot p{margin:0;font-size:1.05rem}
  .spot .scroll-nav{margin-top:1rem;color:var(--night)}
  @media (max-width:860px){.tools-head{grid-template-columns:1fr}}
  .showcase{position:relative;border-radius:12px;overflow:hidden;min-height:520px;display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .showcase img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .showcase::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 40%,rgba(14,34,41,.92) 100%)}
  .showcase .t{position:relative;z-index:2;padding:2rem;max-width:640px}
  .showcase h2{color:#fff;margin-top:.4rem}
  .showcase p{color:#D5E4E8;margin:.6rem 0 1rem}
  .tgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .tcard{position:relative}
  .tcard .thumb{position:relative;border-radius:8px;overflow:hidden;aspect-ratio:16/10;background:var(--night)}
  .tcard img{width:100%;height:100%;object-fit:cover;transition:transform .4s}
  .tcard:hover img{transform:scale(1.04)}
  .tcard .badge{position:absolute;left:.6rem;top:.6rem;background:rgba(255,255,255,.92);color:var(--night);font-size:.75rem;font-weight:800;padding:.2rem .5rem;border-radius:3px;letter-spacing:.03em}
  .tcard h3{font-size:1.1rem;margin-top:.7rem}
  .tcard h3 a{color:var(--ink);text-decoration:none}
  .tcard h3 a::after{content:"";position:absolute;inset:0}
  .tcard:hover h3 a{text-decoration:underline;text-decoration-color:var(--sun)}
  .tcard p{margin:.3rem 0 0;color:var(--ink-2);font-size:.95rem}
  @media (max-width:900px){.tgrid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.tgrid{grid-template-columns:1fr}}
  .types{background:var(--night);color:#fff}
  .types h2{color:#fff}
  .types ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
  .types a{display:block;padding:1.25rem;border:1px solid rgba(255,255,255,.2);border-radius:8px;color:#fff;text-decoration:none;min-height:130px}
  .types a:hover{border-color:var(--sun)}
  .types strong{display:block;font-size:1.15rem;font-weight:800;margin-bottom:.35rem}
  .types span{color:#C9D9DE;font-size:.95rem}
  @media (max-width:860px){.types ul{grid-template-columns:1fr}}
"""

def tcard(img, badge, title, text):
    return f'<li class="tcard"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438"><span class="badge">{badge}</span></div><h3><a href="#">{title}</a></h3><p>{text}</p></li>'

TOOLS = f"""
  <div class="wrap tools-head">
    <h1>Planning Tools and Visualizations</h1>
    <div class="spot">
      <span class="kind">Latest</span>
      <div class="spot-body"><p>In September 2026 the Council published a 3D flythrough and augmented reality model of downtown Clearwater, so residents could stand on the street and see the redevelopment plan at full scale.</p><img src="img/clearwater.jpg" alt="" width="700" height="438"></div>
      <div class="scroll-nav" aria-hidden="true"><button type="button" tabindex="-1"><svg viewBox="0 0 24 24"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button><button type="button" tabindex="-1"><svg viewBox="0 0 24 24"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>
    </div>
  </div>
  <div class="wrap">
    <article class="showcase">
      <img src="img/phoenix.jpg" alt="" width="700" height="462">
      <div class="t"><span class="kind">Hurricane Simulation</span><h2>Project Phoenix 2.0</h2><p>A simulated Category 4 landfall on Tampa Bay, built from real storm data, used by local governments to rehearse evacuation, shelter and recovery decisions before the season starts.</p><a class="btn btn-sun" href="#">Explore the Simulation</a></div>
    </article>
  </div>

  <section class="band" aria-labelledby="maps-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="maps-h">Maps and Apps</h2><a href="#">All Maps and Apps</a></div>
      <ul class="tgrid">
        {tcard('map.jpg','GIS','Regional GeoHub','Authoritative layers for all six counties: land use, hazards, infrastructure, environment.')}
        {tcard('cover-roadmap.jpg','Map','Resilience Roadmap','Every adaptation project in the region, filterable by county, hazard and status.')}
        {tcard('cover-ready.jpg','Map','Resilient Ready Tampa Bay','Flood and heat exposure by neighborhood, with the actions that reduce it.')}
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="ar-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="ar-h">3D and Augmented Reality</h2><a href="#">All 3D Projects</a></div>
      <ul class="tgrid">
        {tcard('clearwater.jpg','3D · AR','Visualizing Downtown Clearwater','Flythrough and on-site augmented reality for the downtown redevelopment plan.')}
        {tcard('pier.jpg','3D','Port Richey Waterfront Parks','Conceptual designs from the 2026 workshop, modeled in three dimensions.')}
        {tcard('skyline.jpg','3D','Sea Level Rise Street View','Projected water levels rendered on real Tampa streets for 2040, 2070 and 2100.')}
      </ul>
    </div>
  </section>

  <section class="band" aria-labelledby="story-h" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head"><h2 id="story-h">StoryMaps and Dashboards</h2><a href="#">All StoryMaps</a></div>
      <ul class="tgrid">
        {tcard('cover-hub.jpg','StoryMap','Southwest Florida Resiliency Hub','Resilient futures told through maps, photos and data.')}
        {tcard('oaks.jpg','StoryMap','The Regional Tree Canopy','Where the canopy is growing, where it is thinning, and what that means for heat.')}
        {tcard('datacenter.jpg','Dashboard','Data Center Tracker','Proposed and permitted data centers, their power and water demand, by county.')}
      </ul>
    </div>
  </section>

  <section class="band types" aria-labelledby="types-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="types-h">Browse by Type</h2></div>
      <ul>
        <li><a href="#"><strong>Maps and Apps</strong><span>Interactive GIS maps and web applications.</span></a></li>
        <li><a href="#"><strong>3D and Augmented Reality</strong><span>Flythroughs, models and on-site AR experiences.</span></a></li>
        <li><a href="#"><strong>StoryMaps</strong><span>Narrative reports built from maps and media.</span></a></li>
        <li><a href="#"><strong>Dashboards and Data</strong><span>Live indicators and downloadable datasets.</span></a></li>
        <li><a href="#"><strong>Videos</strong><span>Project films, simulations and explainers.</span></a></li>
        <li><a href="#"><strong>Photo Library</strong><span>Regional photography free for member governments to use.</span></a></li>
      </ul>
    </div>
  </section>
"""

NOTE_NEWS = 'Concept B, News and Events page: the nasa.gov/news pattern with a section sub-navigation under the header. Stories are from the live site; filters are illustrative.'
NOTE_TOOLS = 'Concept B, Planning Tools and Visualizations: a planning-flavored take on nasa.gov/multimedia. Some projects shown are illustrative, not yet published.'
NEWS_SUB = [('News Releases','news.html',True),('In the News','in-the-news.html',False),('Council Newsletter','#',False),('Events Calendar','events.html',False),('Meeting Recordings','information-center.html',False),('Resiliency Summit','#',False),('Future of the Region Awards','#',False),('Media Resources','#',False),('Subscribe','#',False)]
TOOLS_SUB = [('Maps and Apps','tools.html',True),('3D and Augmented Reality','#',False),('StoryMaps','#',False),('Dashboards and Data','#',False),('Videos','#',False),('Photo Library','#',False)]
(OUT/'news.html').write_text(page('News and Events | TBRPC Concept B', NOTE_NEWS, NEWS_CSS, NEWS, 'news', NEWS_SUB))
(OUT/'tools.html').write_text(page('Planning Tools and Visualizations | TBRPC Concept B', NOTE_TOOLS, TOOLS_CSS, TOOLS, 'tools', TOOLS_SUB))
print('built news + tools')

# ============================================================ PROJECTS
PROJ_CSS = r"""
  .ph{padding-top:3.5rem;padding-bottom:1.5rem}
  .ph h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .ph p{color:var(--ink-2);max-width:44em;font-size:1.1rem;margin:.75rem 0 1.5rem}
  .toolbar{display:grid;grid-template-columns:1.6fr repeat(3,1fr);gap:.75rem;margin-bottom:1.5rem}
  .toolbar label{display:block;font-size:.85rem;font-weight:700;color:var(--ink-2);margin-bottom:.3rem}
  .toolbar input,.toolbar select{width:100%;min-height:48px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .toolbar input:focus,.toolbar select:focus{outline:none;box-shadow:var(--focus)}
  @media (max-width:900px){.toolbar{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.toolbar{grid-template-columns:1fr}}
  .status-tabs{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .status-tabs button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem var(--sans);cursor:pointer}
  .status-tabs button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .count{color:var(--ink-2);margin:0 0 1rem;font-size:.95rem}
  .pgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.5rem}
  .pcard{position:relative;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
  .pcard[hidden]{display:none}
  .pcard .thumb{position:relative;aspect-ratio:16/9;background:var(--night)}
  .pcard img{width:100%;height:100%;object-fit:cover}
  .pcard .st{position:absolute;left:.6rem;top:.6rem;font-size:.72rem;font-weight:800;letter-spacing:.05em;text-transform:uppercase;padding:.2rem .5rem;border-radius:3px;background:#fff;color:var(--night)}
  .pcard .st.active{background:var(--sun);color:var(--ink)}
  .pcard .body{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
  .pcard .kind{color:var(--teal)}
  .pcard h3{font-size:1.08rem}
  .pcard h3 a{color:var(--ink);text-decoration:none}
  .pcard h3 a::after{content:"";position:absolute;inset:0}
  .pcard:hover{border-color:var(--teal)}
  .pcard:hover h3 a{text-decoration:underline}
  .pcard .where{color:var(--ink-2);font-size:.9rem;margin-top:auto;padding-top:.5rem}
  @media (max-width:900px){.pgrid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.pgrid{grid-template-columns:1fr}}
  .empty{display:none;padding:2rem;border:1px dashed var(--line);border-radius:8px;color:var(--ink-2)}
  .pgrid:has(.pcard:not([hidden])) + .empty{display:none}
  .pgrid:not(:has(.pcard:not([hidden]))) + .empty{display:block}
"""

PROJECTS_DATA = [
 ('cover-trails.jpg','completed','Economic Development','Hillsborough','2026','Economic Analysis of Multi-Use Trails in Hillsborough County','Technical assistance for the Hillsborough Transportation Planning Organization.'),
 ('cover-hub.jpg','completed','Civic Technology','Regional','2026','Southwest Florida Resiliency Hub: Resilient Futures and StoryMaps','StoryMaps and open data for the Southwest Florida Regional Planning Council.'),
 ('clearwater.jpg','completed','Civic Technology','Pinellas','2026','Visualizing Downtown Clearwater: 3D Flythrough and Augmented Reality','Downtown redevelopment plan at full scale, on site.'),
 ('cover-roadmap.jpg','active','Resiliency Planning','Regional','2026','Resilience Roadmap','Every adaptation project in the region, mapped and tracked.'),
 ('datacenter.jpg','active','Economic Development','Regional','2026','Data Center Resource Hub','Guidance for local governments weighing data center proposals.'),
 ('safety-harbor.jpg','completed','Resiliency Planning','Hernando','2025','2025 Hernando County Vulnerability Assessment','Flood exposure of critical assets under current and future conditions.'),
 ('pier.jpg','completed','Resiliency Planning','Citrus','2025','2025 Citrus County Vulnerability Assessment','Statewide Resilient Florida standard, applied county-wide.'),
 ('river.jpg','completed','Civic Technology','Pasco','2026','Port Richey Waterfront Parks: Workshop Findings and Conceptual Planning','Community workshop, concepts and 3D models for two waterfront parks.'),
 ('seagrass.jpg','active','Environmental Planning','Regional','2026','Tampa Bay Coastal Master Plan','A shared plan for the bay’s shoreline, developed with a joint workgroup.'),
 ('oaks.jpg','completed','Environmental Planning','Regional','2026','Tampa Bay Regional Tree Canopy Study','Current management practices and opportunities for growth.'),
 ('phoenix.jpg','active','Emergency Management','Regional','2026','Project Phoenix 2.0 Hurricane Simulation','A simulated Category 4 landfall used to rehearse decisions.'),
 ('heron.jpg','completed','Environmental Planning','Regional','2025','Clean Air Tampa Bay Climate Action Plan','Regional greenhouse gas inventory and action planning.'),
 ('cover-coast.jpg','completed','Economic Development','Regional','2024','Coast to Coast Trail Economic Impact','Spending and jobs supported by the cross-state trail.'),
 ('hurricane-sat.jpg','completed','Emergency Management','Regional','2025','Debby, Helene, Milton Post-Hurricanes Session','Lessons from the 2024 season, captured with local emergency managers.'),
 ('skyline.jpg','upcoming','Resiliency Planning','Hillsborough','2027','Sea Level Rise Street View','Projected water levels rendered on real streets for 2040, 2070 and 2100.'),
 ('map.jpg','active','Maps and Data','Regional','2026','Regional GeoHub Refresh','Updated authoritative layers for all six counties.'),
]

def pcard(img, status, program, county, year, title, blurb):
    lab={'active':'Active','completed':'Completed','upcoming':'Upcoming'}[status]
    return f'<li class="pcard" data-status="{status}" data-program="{program}" data-county="{county}" data-year="{year}"><div class="thumb"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"><span class="st {status}">{lab}</span></div><div class="body"><span class="kind">{program} · {year}</span><h3><a href="#">{title}</a></h3><p style="margin:0;color:var(--ink-2);font-size:.95rem">{blurb}</p><span class="where">{county if county!="Regional" else "Region-wide"}</span></div></li>'

PROJECTS = f"""
  <div class="wrap ph">
    <p class="crumbs" style="color:var(--ink-2)"><a href="index.html" style="color:var(--teal)">Home</a> › Projects</p>
    <h1>Projects</h1>
    <p>Everything the Council has built, studied or planned for its member governments. Search by name, or narrow by status, program and county.</p>
    <ul class="status-tabs" aria-label="Filter by status">
      <li><button type="button" aria-pressed="true" data-status="all">All Projects</button></li>
      <li><button type="button" aria-pressed="false" data-status="active">Active</button></li>
      <li><button type="button" aria-pressed="false" data-status="completed">Completed</button></li>
      <li><button type="button" aria-pressed="false" data-status="upcoming">Upcoming</button></li>
    </ul>
    <div class="toolbar">
      <div><label for="ps">Search projects</label><input id="ps" type="search" placeholder="Trails, vulnerability, Clearwater…"></div>
      <div><label for="pp">Program</label><select id="pp"><option value="">All programs</option><option>Resiliency Planning</option><option>Emergency Management</option><option>Environmental Planning</option><option>Economic Development</option><option>Civic Technology</option><option>Maps and Data</option></select></div>
      <div><label for="pc">County</label><select id="pc"><option value="">All counties</option><option>Regional</option><option>Citrus</option><option>Hernando</option><option>Hillsborough</option><option>Manatee</option><option>Pasco</option><option>Pinellas</option></select></div>
      <div><label for="py">Year</label><select id="py"><option value="">All years</option><option>2027</option><option>2026</option><option>2025</option><option>2024</option></select></div>
    </div>
    <p class="count" aria-live="polite"><span id="pcount">{len(PROJECTS_DATA)}</span> projects</p>
    <ul class="pgrid" id="pgrid">{''.join(pcard(*d) for d in PROJECTS_DATA)}</ul>
    <div class="empty">No projects match those filters. Clear a filter or try a different search.</div>
  </div>
  <section class="band" aria-label="Request help" style="padding-top:3rem">
    <div class="wrap" style="display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center;border-top:1px solid var(--line);padding-top:2.5rem">
      <p style="margin:0;max-width:46em;color:var(--ink-2)">Member governments can contract directly with the Council for planning support without a procurement process. Tell us what you need.</p>
      <a class="btn btn-dark" href="services.html">Request Technical Assistance</a>
    </div>
  </section>
"""
PROJ_SCRIPT = r"""<script>
  const cards=[...document.querySelectorAll('.pcard')], q=document.getElementById('ps'), sp=document.getElementById('pp'), scn=document.getElementById('pc'), sy=document.getElementById('py'), tabs2=[...document.querySelectorAll('.status-tabs button')];
  let status='all';
  function apply(){
    const t=q.value.trim().toLowerCase(); let n=0;
    cards.forEach(c=>{ const ok=(status==='all'||c.dataset.status===status)&&(!sp.value||c.dataset.program===sp.value)&&(!scn.value||c.dataset.county===scn.value)&&(!sy.value||c.dataset.year===sy.value)&&(!t||c.textContent.toLowerCase().includes(t)); c.hidden=!ok; if(ok) n++; });
    document.getElementById('pcount').textContent=n;
  }
  tabs2.forEach(b=>b.addEventListener('click',()=>{ tabs2.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); status=b.dataset.status; apply(); }));
  [q,sp,scn,sy].forEach(el=>el.addEventListener('input',apply));
</script>"""

# ============================================================ EVENTS
EV_CSS = r"""
  .eh{padding-top:3.5rem;padding-bottom:1rem}
  .eh h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .eh p{color:var(--ink-2);max-width:44em;font-size:1.1rem;margin:.75rem 0 1.25rem}
  .ev-tabs{display:flex;gap:0;list-style:none;margin:0 0 1.5rem;padding:0;border-bottom:2px solid var(--line)}
  .ev-tabs button{background:none;border:0;border-bottom:3px solid transparent;margin-bottom:-2px;padding:.8rem 1.1rem;font:700 1.05rem var(--sans);color:var(--ink-2);cursor:pointer}
  .ev-tabs button[aria-selected="true"]{color:var(--night);border-bottom-color:var(--sun)}
  .ev-filters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0 0 1.5rem;padding:0}
  .ev-filters button{min-height:40px;padding:.3rem 1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .9rem var(--sans);cursor:pointer}
  .ev-filters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .month{font-size:1.1rem;font-weight:800;color:var(--night);margin:2rem 0 .5rem;padding-bottom:.4rem;border-bottom:1px solid var(--line)}
  .evrow{display:grid;grid-template-columns:90px 1fr auto;gap:1.5rem;align-items:start;padding:1.1rem 0;border-bottom:1px solid var(--line);position:relative}
  .evrow[hidden]{display:none}
  .evrow .d{text-align:center;background:var(--night);color:#fff;border-radius:6px;padding:.5rem .4rem;line-height:1.1}
  .evrow .d b{display:block;font-size:1.6rem;font-weight:800}
  .evrow .d span{font-size:.75rem;font-weight:700;letter-spacing:.04em}
  .evrow .d.past{background:var(--mist);color:var(--night)}
  .evrow h3{font-size:1.15rem}
  .evrow h3 a{color:var(--ink);text-decoration:none}
  .evrow h3 a::after{content:"";position:absolute;inset:0}
  .evrow:hover h3 a{text-decoration:underline}
  .evrow .meta{color:var(--ink-2);font-size:.95rem;margin:.25rem 0 0}
  .evrow .type{display:inline-block;font-size:.78rem;font-weight:700;color:var(--teal);background:var(--mist);padding:.1rem .5rem;border-radius:3px;margin-bottom:.35rem}
  .evrow .acts{display:flex;gap:.5rem;flex-wrap:wrap;justify-content:flex-end;position:relative;z-index:2}
  .evrow .acts a{font-size:.9rem;font-weight:600;color:var(--teal);text-decoration:none;border:1.5px solid var(--line);border-radius:999px;padding:.35rem .8rem}
  .evrow .acts a:hover{border-color:var(--teal)}
  .evsec[hidden]{display:none}
  @media (max-width:700px){.evrow{grid-template-columns:70px 1fr}.evrow .acts{grid-column:2;justify-content:flex-start}}
  .annual{background:var(--night);color:#fff}
  .annual h2{color:#fff}
  .annual .two{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}
  .annual article{position:relative;border-radius:8px;overflow:hidden;min-height:300px;display:flex;align-items:flex-end;background:var(--night-2)}
  .annual img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .annual article::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,0) 30%,rgba(14,34,41,.92) 100%)}
  .annual .t{position:relative;z-index:2;padding:1.5rem}
  .annual h3{font-size:1.5rem;font-weight:800}
  .annual h3 a{color:#fff;text-decoration:none}
  .annual h3 a::after{content:"";position:absolute;inset:0}
  .annual p{color:#D5E4E8;margin:.4rem 0 0}
  @media (max-width:760px){.annual .two{grid-template-columns:1fr}}
"""

def evrow(mon, day, typ, title, meta, acts, past=False):
    a=''.join(f'<a href="{h}">{t}</a>' for t,h in acts)
    return f'<li class="evrow" data-type="{typ}"><div class="d{" past" if past else ""}"><span>{mon}</span><b>{day}</b></div><div><span class="type">{typ}</span><h3><a href="#">{title}</a></h3><p class="meta">{meta}</p></div><div class="acts">{a}</div></li>'

EVENTS = f"""
  <div class="wrap eh">
    <p class="crumbs" style="color:var(--ink-2)"><a href="index.html" style="color:var(--teal)">Home</a> › <a href="news.html" style="color:var(--teal)">News and Events</a> › Events</p>
    <h1>Events and Meetings</h1>
    <p>Public meetings of the Council and its committees, workshops, and the region's annual gatherings. Past events keep their recordings and materials.</p>
    <ul class="ev-tabs" role="tablist" aria-label="Upcoming or past">
      <li role="presentation"><button type="button" role="tab" aria-selected="true" data-sec="upcoming">Upcoming</button></li>
      <li role="presentation"><button type="button" role="tab" aria-selected="false" data-sec="past">Past</button></li>
    </ul>
    <ul class="ev-filters" aria-label="Filter by type">
      <li><button type="button" aria-pressed="true" data-type="all">All</button></li><li><button type="button" aria-pressed="false" data-type="Council Meeting">Council Meetings</button></li><li><button type="button" aria-pressed="false" data-type="Committee">Committees</button></li><li><button type="button" aria-pressed="false" data-type="Work Group">Work Groups</button></li><li><button type="button" aria-pressed="false" data-type="Workshop">Workshops</button></li><li><button type="button" aria-pressed="false" data-type="Summit">Summit</button></li><li><button type="button" aria-pressed="false" data-type="Awards">Awards</button></li>
    </ul>
    <div class="evsec" id="sec-upcoming">
      <h2 class="month">December 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Dec','3','Work Group','Tampa Bay Coastal Master Plan Joint Workgroup','Thursday, 1:00 to 3:00 pm · Online',[('Join Online','#'),('Agenda','#')])}
        {evrow('Dec','10','Committee','Agency on Bay and Coastal Management','Thursday, 9:00 am to noon · Council chambers and online',[('Agenda and Materials','#'),('Join Online','#')])}
        {evrow('Dec','10','Committee','Nominating Committee','Thursday, 3:00 to 3:30 pm · Online',[('Agenda','#')])}
        {evrow('Dec','14','Committee','Executive Budget Committee','Monday, 9:00 am · Council chambers and online',[('Agenda','#')])}
        {evrow('Dec','14','Council Meeting','Council Meeting','Monday, 10:00 am · Council chambers and online · Public comment at the start',[('Agenda and Materials','#'),('Join Online','#')])}
        {evrow('Dec','15','Workshop','LEPC How-to-Comply Workshop: EPCRA E-Plan Guidance','Tuesday · Virtual workshop for facilities',[('Register','#')])}
      </ul>
      <h2 class="month">January 2027</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Jan','11','Council Meeting','Council Meeting','Monday, 10:00 am · Council chambers and online',[('Agenda posts Jan 4','#')])}
        {evrow('Jan','12','Awards','Future of the Region Awards: Nominations Open','Submit through February 27',[('Nominate','#')])}
        {evrow('Jan','21','Committee','Tampa Bay Local Emergency Planning Committee','Thursday, 10:00 am · Council chambers and online',[('Agenda','#')])}
      </ul>
      <h2 class="month">March 2027</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Mar','18','Summit','2027 Regional Resiliency Leadership Summit','Two days · Tampa · Registration open',[('Register','#'),('Call for Speakers','#')])}
      </ul>
    </div>
    <div class="evsec" id="sec-past" hidden>
      <h2 class="month">November 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Nov','18','Committee','Tampa Bay Local Emergency Planning Committee','Thursday · Council chambers and online',[('Recording','information-center.html'),('Materials','#')],True)}
        {evrow('Nov','18','Work Group','Resilient Infrastructure and Stormwater Work Group','Wednesday · Online',[('Recording','information-center.html'),('Materials','#')],True)}
        {evrow('Nov','12','Committee','Agency on Bay and Coastal Management','Thursday · Council chambers and online',[('Recording','information-center.html'),('Materials','#')],True)}
        {evrow('Nov','9','Council Meeting','Council Meeting','Monday · Council chambers and online',[('Recording','information-center.html'),('Minutes','#'),('Materials','#')],True)}
      </ul>
      <h2 class="month">October 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Oct','27','Committee','Stormwater Education and Training Committee','Tuesday · Online',[('Recording','information-center.html'),('Materials','#')],True)}
        {evrow('Oct','15','Committee','Regional Resiliency Coalition Quarterly Meeting','Thursday · Council chambers and online',[('Recording','information-center.html'),('Materials','#')],True)}
      </ul>
      <h2 class="month">Earlier in 2026</h2>
      <ul style="list-style:none;margin:0;padding:0">
        {evrow('Jun','5','Awards','32nd Future of the Region Awards','Luncheon · Tampa',[('Winners','#'),('Photos','#')],True)}
        {evrow('Apr','8','Workshop','Project Phoenix 2.0 Hurricane Simulation Exercise','Regional exercise for emergency managers',[('Recording','information-center.html'),('Report','#')],True)}
        {evrow('Mar','19','Summit','2026 Regional Resiliency Leadership Summit','Two days · St. Petersburg',[('Session Recordings','information-center.html'),('Presentations','#'),('Photos','#')],True)}
      </ul>
    </div>
  </div>
  <section class="band annual" aria-labelledby="annual-h">
    <div class="wrap">
      <div class="sec-head"><h2 id="annual-h">Annual Events</h2></div>
      <div class="two">
        <article><img src="img/summit.jpg" alt="" width="1000" height="667"><div class="t"><h3><a href="#">Regional Resiliency Leadership Summit</a></h3><p>Every spring. Two days with the people planning Tampa Bay's response to flooding, heat and storms. Past summits, recordings and presentations.</p></div></article>
        <article><img src="img/summit-collage.jpg" alt="" width="700" height="438"><div class="t"><h3><a href="#">Future of the Region Awards</a></h3><p>Every June since 1993. Recognizing projects that make the region better. Nominations, past winners and the awards luncheon.</p></div></article>
      </div>
    </div>
  </section>
"""
EV_SCRIPT = r"""<script>
  const secTabs=[...document.querySelectorAll('.ev-tabs button')], secs={upcoming:document.getElementById('sec-upcoming'),past:document.getElementById('sec-past')};
  secTabs.forEach(b=>b.addEventListener('click',()=>{ secTabs.forEach(x=>x.setAttribute('aria-selected',String(x===b))); Object.entries(secs).forEach(([k,el])=>el.hidden=k!==b.dataset.sec); }));
  const tf=[...document.querySelectorAll('.ev-filters button')];
  tf.forEach(b=>b.addEventListener('click',()=>{ tf.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); const t=b.dataset.type; document.querySelectorAll('.evrow').forEach(r=>r.hidden=!(t==='all'||r.dataset.type===t)); document.querySelectorAll('.month').forEach(m=>{ const list=m.nextElementSibling; m.hidden=![...list.children].some(r=>!r.hidden); }); }));
</script>"""

# ============================================================ ORGANIZATION
ORG_CSS = r"""
  .oh{padding-top:3.5rem;padding-bottom:2rem}
  .oh h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .oh p{color:var(--ink-2);max-width:46em;font-size:1.1rem;margin:.75rem 0 0}
  .chart{display:grid;gap:1rem}
  .node{border:1.5px solid var(--line);border-radius:8px;padding:1.25rem 1.4rem;background:#fff;position:relative}
  .node.gov{background:var(--night);color:#fff;border-color:var(--night)}
  .node.gov h2,.node.gov h3{color:#fff}
  .node h2{font-size:1.4rem}
  .node h3{font-size:1.15rem;color:var(--night)}
  .node p{margin:.4rem 0 0;color:var(--ink-2);font-size:.97rem}
  .node.gov p{color:#D5E4E8}
  .node .who{font-size:.92rem;margin-top:.6rem}
  .node .who b{font-weight:700}
  .node a.more{display:inline-block;margin-top:.6rem;font-weight:600}
  .node.gov a{color:#fff}
  .connector{height:28px;width:2px;background:var(--line);margin:0 auto}
  .tier{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
  .tier.two{grid-template-columns:repeat(2,1fr);max-width:900px;margin:0 auto;width:100%}
  @media (max-width:860px){.tier,.tier.two{grid-template-columns:1fr}}
  .officers{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1rem}
  .officers div{background:rgba(255,255,255,.08);border-radius:6px;padding:.8rem 1rem}
  .officers b{display:block;color:#fff}
  .officers span{font-size:.9rem;color:#C9D9DE}
  @media (max-width:640px){.officers{grid-template-columns:1fr}}
  .committees{background:var(--mist)}
  .cgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
  .cgrid a{display:block;background:#fff;border:1px solid var(--line);border-radius:8px;padding:1.1rem 1.2rem;text-decoration:none;color:var(--ink);min-height:120px}
  .cgrid a:hover{border-color:var(--teal)}
  .cgrid strong{display:block;color:var(--night);font-size:1.05rem;margin-bottom:.3rem}
  .cgrid span{color:var(--ink-2);font-size:.92rem}
  @media (max-width:860px){.cgrid{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.cgrid{grid-template-columns:1fr}}
"""

def node(title, text, who=None, link=None, cls=''):
    w=f'<p class="who"><b>{who[0]}</b><br>{who[1]}</p>' if who else ''
    l=f'<a class="more" href="{link[1]}">{link[0]}</a>' if link else ''
    return f'<div class="node {cls}"><h3>{title}</h3><p>{text}</p>{w}{l}</div>'

ORG = f"""
  <div class="wrap oh">
    <p class="crumbs" style="color:var(--ink-2)"><a href="index.html" style="color:var(--teal)">Home</a> › About › Organization</p>
    <h1>How the Council Is Organized</h1>
    <p>The Council is a public body governed by its member counties and cities. Elected and appointed members set policy. A professional staff, led by the Executive Director, carries it out through six program areas.</p>
  </div>
  <div class="wrap">
    <div class="chart">
      <div class="node gov">
        <h2>The Council</h2>
        <p>The governing body: elected officials appointed by each member county and city, plus citizen members appointed by the Governor of Florida. Meets monthly, in public. Approves the budget, work program and regional policy.</p>
        <div class="officers"><div><b>Chair</b><span>Elected annually by the members</span></div><div><b>Vice Chair</b><span>Elected annually by the members</span></div><div><b>Secretary / Treasurer</b><span>Elected annually by the members</span></div></div>
        <a class="more" href="members.html">Meet the Council Members</a>
      </div>
      <div class="connector" aria-hidden="true"></div>
      <div class="tier two">
        {node('Executive Committee','Officers and past chairs. Sets agendas and handles business between Council meetings.',None,('Members and Meetings','#'))}
        {node('Executive Budget Committee','Reviews the annual budget and audits before they reach the full Council.',None,('Materials','#'))}
      </div>
      <div class="connector" aria-hidden="true"></div>
      {node('Executive Director','Appointed by the Council. Leads staff, manages the budget and represents the Council with member governments, the state and federal partners.',('Wren Krahl, CP-PHR','Executive Director'),('Office of the Executive Director','#'))}
      <div class="connector" aria-hidden="true"></div>
      {node('Planning and Deputy Executive Director','Oversees the program areas, technical assistance to member governments, and the agency work program.',('Cara Woods Serra, AICP, CFM','Planning Director and Deputy Executive Director'),None)}
      <div class="connector" aria-hidden="true"></div>
      <div class="tier">
        {node('Resiliency and Emergency Management','Regional Resiliency Coalition, vulnerability assessments, hurricane planning, the LEPC and disaster recovery.',('Amy Bidwell','Manager of Resiliency and Emergency Management'),('Program Page','#'))}
        {node('Environmental Planning','Agency on Bay and Coastal Management, stormwater education, Clean Air Tampa Bay, the Coastal Master Plan.',('Program Lead','Name to be confirmed'),('Program Page','#'))}
        {node('Economic Development','The Economic Development District, the regional economic strategy, and economic and fiscal impact analysis.',('Program Lead','Name to be confirmed'),('Program Page','#'))}
        {node('Civic Technology and GIS','Visualization, 3D and augmented reality, StoryMaps, the GeoHub and open data.',('Program Lead','Name to be confirmed'),('Program Page','#'))}
        {node('Communications and Public Information','News, newsletters, the website, public records and civil rights compliance.',('Maria Robles','Communications and Civil Rights Coordinator'),('Media Contacts','#'))}
        {node('Administration and Finance','Budget, grants administration, procurement, human resources and the Council chambers.',('Program Lead','Name to be confirmed'),('Requests for Proposals','#'))}
      </div>
    </div>
    <p style="margin:1.5rem 0 0"><a class="btn btn-outline" href="#">Full Staff Directory</a></p>
  </div>

  <section class="band committees" aria-labelledby="com-h" style="margin-top:3rem">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="com-h">Boards, Committees and Coalitions</h2><p>Standing bodies the Council convenes or staffs. Each has its own members, meeting schedule and materials.</p></div></div>
      <ul class="cgrid">
        <li><a href="#"><strong>Agency on Bay and Coastal Management</strong><span>Natural resources committee for Tampa Bay. Monthly.</span></a></li>
        <li><a href="#"><strong>Tampa Bay Regional Resiliency Coalition</strong><span>Local governments working on sea level rise and climate adaptation. Quarterly, plus work groups.</span></a></li>
        <li><a href="#"><strong>Tampa Bay Local Emergency Planning Committee</strong><span>Hazardous materials planning and training under federal law. Quarterly.</span></a></li>
        <li><a href="#"><strong>Stormwater Education and Training Committee</strong><span>Public education on stormwater and water quality. Quarterly.</span></a></li>
        <li><a href="#"><strong>Courtney Campbell Scenic Highway Corridor Advisory Committee</strong><span>Stewardship of the scenic causeway between Tampa and Clearwater.</span></a></li>
        <li><a href="#"><strong>Nominating Committee</strong><span>Recommends officers to the Council each December.</span></a></li>
      </ul>
    </div>
  </section>
"""

NOTE_PROJ = 'Concept B, Projects page: modeled on nasa.gov/missions. Filters and search work on the sample set; one upcoming project is illustrative.'
NOTE_EV = 'Concept B, Events page: modeled on nasa.gov/events with upcoming and past tabs. Dates are from the live calendar; some past-event details are placeholders.'
NOTE_ORG = 'Concept B, Organization page: modeled on nasa.gov/organization. Structure and names marked "to be confirmed" need staff review.'
PROJ_SUB = [('Projects','projects.html',True),('Technical Assistance','#',False),('Reports and Plans','information-center.html',False),('Maps and Apps','tools.html',False),('Request Help','#',False)]
EV_SUB = [('News Releases','news.html',False),('In the News','in-the-news.html',False),('Events Calendar','events.html',True),('How to Attend','attend.html',False),('Meeting Recordings','information-center.html',False),('Resiliency Summit','#',False),('Future of the Region Awards','#',False),('Media Resources','#',False),('Subscribe','#',False)]
ORG_SUB = [('Who We Are','about.html',False),('What Guides Us','guides.html',False),('Our Members','members.html',False),('Leadership','leadership.html',False),('Organization','organization.html',True),('Services','services.html',False),('Get Involved','get-involved.html',False),('Contact','#',False)]
(OUT/'projects.html').write_text(page('Projects | TBRPC Concept B', NOTE_PROJ, PROJ_CSS, PROJECTS+PROJ_SCRIPT, '', PROJ_SUB))
(OUT/'events.html').write_text(page('Events and Meetings | TBRPC Concept B', NOTE_EV, EV_CSS, EVENTS+EV_SCRIPT, 'news', EV_SUB))
(OUT/'organization.html').write_text(page('Organization | TBRPC Concept B', NOTE_ORG, ORG_CSS, ORG, '', ORG_SUB))
print('built projects + events + organization')



# ============================================================ SHARED ABOUT SUBNAV
ABOUT_SUB = [('Who We Are','about.html'),('What Guides Us','guides.html'),('Our Members','members.html'),('Membership Benefits','membership.html'),('Leadership','leadership.html'),('Organization','organization.html'),('Services','services.html'),('Meeting Space','meeting-space.html'),('Get Involved','get-involved.html')]
def about_sub(cur):
    return [(t,h,t==cur) for t,h in ABOUT_SUB]
EXT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def crumbs(*parts):
    inner=' › '.join(f'<a href="{h}" style="color:var(--teal)">{t}</a>' if h else t for t,h in parts)
    return f'<p class="crumbs" style="color:var(--ink-2)">{inner}</p>'
PAGE_HEAD_CSS = r"""
  .ph2{padding-top:3.5rem;padding-bottom:1.5rem}
  .ph2 h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .ph2 p{color:var(--ink-2);max-width:46em;font-size:1.1rem;margin:.75rem 0 0}
"""
def page_head(title, lede, *crumb):
    return f'<div class="wrap ph2">{crumbs(("Home","index.html"),*crumb)}<h1>{title}</h1><p>{lede}</p></div>'

# ============================================================ OUR MEMBERS
MEM_CSS = PAGE_HEAD_CSS + r"""
  .mh{padding-top:3.5rem;padding-bottom:1.5rem;display:grid;grid-template-columns:1.2fr 1fr;gap:3rem;align-items:center}
  .mh h1{color:var(--night);font-size:clamp(2.4rem,5vw,4rem)}
  .mh p{color:var(--ink-2);max-width:40em;font-size:1.1rem;margin:.75rem 0 0}
  .mh img{border-radius:8px;width:100%}
  .facts{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin:1.5rem 0 0;list-style:none;padding:0}
  .facts li{border-top:3px solid var(--sun);padding-top:.6rem}
  .facts b{display:block;font-size:2rem;font-weight:700;color:var(--night);line-height:1.1;letter-spacing:-.02em}
  .facts span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:860px){.mh{grid-template-columns:1fr}}
  .mtools{display:flex;gap:.75rem;flex-wrap:wrap;align-items:center;margin:1.5rem 0 0}
  .mtools input{min-height:48px;min-width:280px;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit}
  .jump{display:flex;gap:.4rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .jump a{display:inline-block;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;color:var(--night);text-decoration:none;font-weight:600;font-size:.92rem}
  .jump a:hover{border-color:var(--night)}
  .county{border-top:1px solid var(--line);padding:2.5rem 0}
  .county[hidden]{display:none}
  .county .head{display:grid;grid-template-columns:1fr auto;gap:1rem;align-items:start;margin-bottom:1.5rem}
  .county h2{font-size:1.8rem}
  .county .seat{color:var(--ink-2);margin:.25rem 0 0}
  .county .head a{font-weight:600;white-space:nowrap;display:inline-flex;align-items:center;gap:.4rem}
  .county .head svg{width:14px;height:14px}
  .cgrid2{display:grid;grid-template-columns:1fr 1.4fr;gap:2.5rem}
  .reps{list-style:none;margin:0;padding:0}
  .reps li{display:grid;grid-template-columns:52px 1fr;gap:.9rem;align-items:center;padding:.6rem 0;border-bottom:1px solid var(--line)}
  .reps .av{width:52px;height:52px;border-radius:50%;background:var(--mist);color:var(--teal);display:grid;place-items:center;font-weight:800;font-size:1rem}
  .reps b{display:block;color:var(--night)}
  .reps span{font-size:.9rem;color:var(--ink-2)}
  .reps .gov{font-size:.72rem;font-weight:700;color:var(--ink);background:var(--sun);padding:.1rem .45rem;border-radius:3px;margin-left:.4rem;vertical-align:middle}
  h3.sub{font-size:.95rem;font-weight:700;color:var(--ink-2);margin:0 0 .6rem}
  .cities{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:.5rem .75rem}
  .cities a{display:flex;justify-content:space-between;align-items:center;gap:.5rem;padding:.6rem .8rem;border:1px solid var(--line);border-radius:6px;text-decoration:none;color:var(--ink);font-weight:500;font-size:.95rem}
  .cities a:hover{border-color:var(--teal);color:var(--teal)}
  .cities svg{width:14px;height:14px;flex:none;color:var(--teal-light)}
  .cities li[hidden]{display:none}
  @media (max-width:860px){.cgrid2{grid-template-columns:1fr}}
  @media (max-width:540px){.cities{grid-template-columns:1fr}.facts{grid-template-columns:1fr}}
  .appointees{background:var(--night);color:#fff}
  .appointees h2{color:#fff}
  .appointees p{color:#D5E4E8;max-width:46em}
  .appointees .reps li{border-bottom-color:rgba(255,255,255,.18)}
  .appointees .reps b{color:#fff}
  .appointees .reps span{color:#C9D9DE}
  .appointees .reps .av{background:#1F3A45;color:#fff}
  .appointees .reps{columns:2;column-gap:3rem}
  .appointees .reps li{break-inside:avoid}
  @media (max-width:760px){.appointees .reps{columns:1}}
  .join-band{padding:3rem 0}
  .join-band .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center;border-top:1px solid var(--line);padding-top:2.5rem}
"""
COUNTIES = [
 ('citrus','Citrus County','Inverness',[('County Commissioner','Citrus County')],['Crystal River','Inverness']),
 ('hernando','Hernando County','Brooksville',[('County Commissioner','Hernando County'),('City Council Member','City of Brooksville')],['Brooksville','Weeki Wachee']),
 ('hillsborough','Hillsborough County','Tampa',[('County Commissioner','Hillsborough County'),('County Commissioner','Hillsborough County'),('City Council Member','City of Tampa'),('City Commissioner','City of Plant City'),('City Council Member','City of Temple Terrace')],['Tampa','Plant City','Temple Terrace']),
 ('manatee','Manatee County','Bradenton',[('County Commissioner','Manatee County'),('City Council Member','City of Bradenton')],['Anna Maria','Bradenton','Bradenton Beach','Holmes Beach','Longboat Key','Palmetto']),
 ('pasco','Pasco County','Dade City',[('County Commissioner','Pasco County'),('City Council Member','City of New Port Richey')],['Dade City','New Port Richey','Port Richey','San Antonio','St. Leo','Zephyrhills']),
 ('pinellas','Pinellas County','Clearwater',[('County Commissioner','Pinellas County'),('County Commissioner','Pinellas County'),('City Council Member','City of St. Petersburg'),('City Council Member','City of Clearwater'),('City Commissioner','City of Largo'),('City Council Member','City of Pinellas Park')],['Belleair','Belleair Beach','Belleair Bluffs','Clearwater','Dunedin','Gulfport','Indian Rocks Beach','Kenneth City','Largo','Madeira Beach','Oldsmar','Pinellas Park','Redington Beach','Safety Harbor','Seminole','South Pasadena','St. Pete Beach','St. Petersburg','Tarpon Springs','Treasure Island']),
]
def county_block(key, name, seat, reps, cities):
    ini=''.join(w[0] for w in name.split()[:2])
    items=[]
    for title,org in reps:
        if org=='appointee':
            items.append(f'<li><span class="av" aria-hidden="true">{ini}</span><div><b>Name to be confirmed<span class="gov">Governor’s appointee</span></b><span>{title}</span></div></li>')
        else:
            items.append(f'<li><span class="av" aria-hidden="true">{ini}</span><div><b>Name to be confirmed</b><span>{title}, {org}</span></div></li>')
    rl=''.join(items)
    cl=''.join(f'<li data-name="{c.lower()}"><a href="#">{c}{EXT}</a></li>' for c in cities)
    return (f'<section class="county" id="{key}" data-county aria-labelledby="{key}-h"><div class="wrap">'
            f'<div class="head"><div><h2 id="{key}-h">{name}</h2><p class="seat">County seat: {seat}</p></div><a href="#">{name} website {EXT}</a></div>'
            f'<div class="cgrid2"><div><h3 class="sub">Representatives on the Council</h3><ul class="reps">{rl}</ul></div>'
            f'<div><h3 class="sub">Member cities and towns</h3><ul class="cities">{cl}</ul></div></div></div></section>')
JUMPS=''.join(f'<li><a href="#{k}">{n.replace(" County","")}</a></li>' for k,n,*_ in COUNTIES)
APPTS=''.join(f'<li><span class="av" aria-hidden="true">GA</span><div><b>Name to be confirmed</b><span>Gubernatorial appointee · Term ends {y}</span></div></li>' for y in (2027,2028,2029))
MEMBERS = f"""
  <div class="wrap mh">
    <div>
      {crumbs(("Home","index.html"),("About",None),("Our Members",None))}
      <h1>Our Members</h1>
      <p>The Council belongs to its member governments: six counties and 23 municipalities, whose elected officials sit on the Council, plus three citizen members appointed by the Governor and three ex officio members from state agencies. City list below is illustrative until the roster is confirmed.</p>
      <ul class="facts"><li><b>6</b><span>Member counties</span></li><li><b>23</b><span>Member municipalities</span></li><li><b>3 + 3</b><span>Gubernatorial appointees and ex officio members</span></li></ul>
    </div>
    <img src="img/map.jpg" alt="Map of the Tampa Bay region showing Citrus, Hernando, Pasco, Hillsborough, Pinellas and Manatee counties" width="1200" height="453">
  </div>
  <div class="wrap"><div class="mtools"><label class="visually-hidden" for="ms">Find a member government</label><input id="ms" type="search" placeholder="Find a city or county"><ul class="jump" aria-label="Jump to county">{JUMPS}</ul></div></div>
  <div style="margin-top:1.5rem">{''.join(county_block(*c) for c in COUNTIES)}</div>
  <section class="band appointees" aria-labelledby="gov-h">
    <div class="wrap">
      <div class="sec-head"><div><h2 id="gov-h">Gubernatorial Appointees</h2><p>Three citizen members appointed by the Governor of Florida to represent the public at large.</p></div><a href="get-involved.html" style="color:#fff">How to Apply</a></div>
      <ul class="reps">{APPTS}</ul>
    </div>
  </section>
  <section class="join-band" aria-label="Membership">
    <div class="wrap">
      <p style="margin:0;max-width:46em;color:var(--ink-2)">Cities and towns in the six counties can join the Council by resolution of their governing body. Members receive technical assistance at member rates and a seat at the regional table.</p>
      <a class="btn btn-dark" href="membership.html">Membership Benefits</a>
    </div>
  </section>
"""
MEM_SCRIPT = r"""<script>
  const ms=document.getElementById('ms');
  ms.addEventListener('input',()=>{ const t=ms.value.trim().toLowerCase();
    document.querySelectorAll('[data-county]').forEach(c=>{ const cname=c.querySelector('h2').textContent.toLowerCase(); let any=false;
      c.querySelectorAll('.cities li').forEach(li=>{ const ok=!t||li.dataset.name.includes(t)||cname.includes(t); li.hidden=!ok; if(ok) any=true; });
      c.hidden=!(any||cname.includes(t)||!t); }); });
</script>"""
(OUT/'members.html').write_text(page('Our Members | TBRPC Concept B', 'Concept B, Our Members page: modeled on ABAG’s member directory. Representative names and the city membership roster are placeholders to be confirmed with staff.', MEM_CSS, MEMBERS+MEM_SCRIPT, '', about_sub('Our Members')))

# ============================================================ WHAT GUIDES US
GUIDE_CSS = PAGE_HEAD_CSS + r"""
  .mvv{display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem;list-style:none;margin:0;padding:0}
  .mvv li{background:var(--night);color:#fff;border-radius:8px;padding:1.6rem}
  .mvv h2{color:#fff;font-size:1.1rem;margin-bottom:.6rem}
  .mvv p{margin:0;color:#D5E4E8;font-size:1.02rem;line-height:1.55}
  .mvv li:first-child{background:var(--sun)}
  .mvv li:first-child h2,.mvv li:first-child p{color:var(--ink)}
  @media (max-width:860px){.mvv{grid-template-columns:1fr}}
  .values{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.25rem}
  .values li{border-top:3px solid var(--sun);padding-top:.75rem}
  .values b{display:block;color:var(--night);font-size:1.05rem;margin-bottom:.25rem}
  .values span{color:var(--ink-2);font-size:.95rem}
  @media (max-width:860px){.values{grid-template-columns:1fr 1fr}}
  .docs{background:var(--mist)}
  .doclist{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .doc{position:relative;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden;display:flex;flex-direction:column}
  .doc .cover{aspect-ratio:16/9;background:var(--night)}
  .doc .cover img{width:100%;height:100%;object-fit:cover}
  .doc .body{padding:1rem 1.1rem 1.2rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
  .doc .kind{color:var(--teal)}
  .doc h3{font-size:1.05rem}
  .doc h3 a{color:var(--ink);text-decoration:none}
  .doc h3 a::after{content:"";position:absolute;inset:0}
  .doc:hover{border-color:var(--teal)}
  .doc:hover h3 a{text-decoration:underline}
  .doc p{margin:0;color:var(--ink-2);font-size:.93rem}
  .doc .meta{margin-top:auto;padding-top:.6rem;font-size:.85rem;color:var(--ink-2)}
  @media (max-width:900px){.doclist{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.doclist{grid-template-columns:1fr}}
  .law{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .law ul{list-style:none;margin:0;padding:0}
  .law li{border-bottom:1px solid var(--line);padding:.7rem 0}
  .law li a{display:flex;justify-content:space-between;gap:1rem;color:var(--ink);text-decoration:none;font-weight:500}
  .law li a:hover{color:var(--teal);text-decoration:underline}
  .law svg{width:16px;height:16px;flex:none;color:var(--teal)}
  @media (max-width:760px){.law{grid-template-columns:1fr}}
"""
def doc(img, kind, title, text, meta):
    return f'<li class="doc"><div class="cover"><img src="img/{img}" alt="" width="700" height="438" loading="lazy"></div><div class="body"><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><p>{text}</p><span class="meta">{meta}</span></div></li>'
GUIDES = f"""
  {page_head('What Guides Us',"The Council's work is shaped by Florida law, by the plans its members adopt, and by a small set of commitments about how it operates. This page collects them in one place.",("About",None),("What Guides Us",None))}
  <section class="band" style="padding-top:0" aria-label="Mission, vision and role"><div class="wrap">
    <ul class="mvv">
      <li><h2>Our Mission</h2><p>To serve our citizens and member governments by providing a forum to foster communication, coordination, and collaboration in identifying and addressing issues and needs regionally.</p></li>
      <li><h2>Our Vision</h2><p>To establish ourselves as the foremost leader in regional collaboration, dedicated to igniting local actions that expand opportunities and enhance quality of life in the Tampa Bay region. We achieve this through creative problem-solving, innovative service delivery, and value-driven support for our local government members.</p></li>
      <li><h2>Our Role</h2><p>One of Florida's ten regional planning councils, created under Chapter 186 of the Florida Statutes and governed by the region's local governments since 1962.</p></li>
    </ul>
    <p style="margin:1rem 0 0;font-size:.9rem;color:var(--ink-2)">From the 2025–2029 Initiatives Plan, adopted April 14, 2025.</p>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="val-h"><div class="wrap">
    <div class="sec-head"><h2 id="val-h">How We Work</h2></div>
    <ul class="values">
      <li><b>Regional first</b><span>Problems that cross county lines get solved across county lines.</span></li>
      <li><b>Member-driven</b><span>Elected officials set the direction. Staff carry it out.</span></li>
      <li><b>Open by default</b><span>Public meetings, public records, public data.</span></li>
      <li><b>Evidence over opinion</b><span>Decisions rest on data, maps and analysis the whole region can see.</span></li>
    </ul>
  </div></section>
  <section class="band docs" aria-labelledby="docs-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="docs-h">Guiding Documents</h2><p>The plans and policies the Council has adopted. Each links to the current version in the Information Center.</p></div></div>
    <ul class="doclist">
      {doc('cover-initiatives.jpg','Strategic Plan','TBRPC Initiatives Plan 2025–2029','The five-year roadmap: priorities, programs and measures of success.','Adopted April 2025')}
      {doc('cover-region.jpg','Statutory Plan','Strategic Regional Policy Plan','The long-range plan required of every regional planning council under Chapter 186.','Current edition')}
      {doc('skyline.jpg','Economic Strategy','Comprehensive Economic Development Strategy','The region’s federally recognized economic plan, updated every five years.','January 2026')}
      {doc('cover-ready.jpg','Resiliency','Regional Resiliency Action Plan','Shared goals and actions for sea level rise, flooding and heat, adopted by Coalition members.','Second edition')}
      {doc('phoenix.jpg','Emergency Planning','Hazardous Materials Emergency Plan','The LEPC’s plan for hazardous materials incidents across the region.','July 2025')}
      {doc('council.jpg','Governance','Bylaws and Interlocal Agreement','How the Council is constituted, who its members are and how it makes decisions.','Amended 2024')}
      {doc('datacenter.jpg','Budget','Annual Budget and Work Program','What the Council will do this fiscal year and how it is funded.','FY 2026–2027')}
      {doc('img9079.jpg','Accountability','Annual Report','What the Council accomplished last year, in one document.','2025')}
      {doc('pines.jpg','Policy','Public Participation and Non-Discrimination Plans','How the public can take part, and the Council’s Title VI and civil rights commitments.','Updated 2026')}
    </ul>
  </div></section>
  <section class="band" aria-labelledby="law-h"><div class="wrap law">
    <div><h2 id="law-h">The Law Behind the Council</h2><p style="color:var(--ink-2);margin-top:.75rem">Regional planning councils are creatures of state law. These are the statutes that define what the Council must do and how it must do it.</p></div>
    <ul>
      <li><a href="#">Chapter 186, Florida Statutes: State and Regional Planning {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 286, Florida Statutes: Public Meetings (Sunshine Law) {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 119, Florida Statutes: Public Records {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 252, Florida Statutes: Emergency Management {SVG_ARROW}</a></li>
      <li><a href="#">Chapter 380, Florida Statutes: Developments of Regional Impact {SVG_ARROW}</a></li>
      <li><a href="#">Emergency Planning and Community Right-to-Know Act (EPCRA) {SVG_ARROW}</a></li>
      <li><a href="#">Public Works and Economic Development Act: Economic Development Districts {SVG_ARROW}</a></li>
    </ul>
  </div></section>
"""
(OUT/'guides.html').write_text(page('What Guides Us | TBRPC Concept B', 'Concept B, What Guides Us page: modeled on tbep.org/about-tbep/what-guides-us. Mission, vision and document list to be confirmed against adopted versions.', GUIDE_CSS, GUIDES, '', about_sub('What Guides Us')))

# ============================================================ LEADERSHIP
LEAD_CSS = PAGE_HEAD_CSS + r"""
  .lfilters{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:0;padding:0}
  .lfilters button{min-height:44px;padding:.4rem 1.1rem;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--ink);font:600 .95rem var(--sans);cursor:pointer}
  .lfilters button[aria-pressed="true"]{background:var(--night);color:#fff;border-color:var(--night)}
  .people{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1.5rem 1.25rem}
  .person{position:relative}
  .person[hidden]{display:none}
  .person .photo{aspect-ratio:1;border-radius:8px;background:var(--mist);display:grid;place-items:center;color:var(--teal);font-weight:800;font-size:2.2rem;overflow:hidden}
  .person .role{display:block;font-size:.78rem;font-weight:700;color:var(--teal);letter-spacing:.04em;text-transform:uppercase;margin-top:.7rem}
  .person h3{font-size:1.05rem;margin-top:.2rem}
  .person h3 a{color:var(--ink);text-decoration:none}
  .person h3 a::after{content:"";position:absolute;inset:0}
  .person:hover h3 a{text-decoration:underline}
  .person .org{display:block;color:var(--ink-2);font-size:.92rem;margin-top:.2rem}
  .officers-band{background:var(--mist);padding:2.5rem 0}
  .officers-band .person .photo{background:#fff}
  @media (max-width:900px){.people{grid-template-columns:repeat(3,1fr)}}
  @media (max-width:560px){.people{grid-template-columns:1fr 1fr}}
"""
def person(role, name, org, county, kind):
    return f'<li class="person" data-county="{county}" data-kind="{kind}"><div class="photo"><span aria-hidden="true">?</span></div><span class="role">{role}</span><h3><a href="#">{name}</a></h3><span class="org">{org}</span></li>'
LEADERS = [('Chair','Name to be confirmed','County Commissioner, Hillsborough County','Hillsborough','elected'),('Vice Chair','Name to be confirmed','City Council Member, City of St. Petersburg','Pinellas','elected'),('Secretary / Treasurer','Name to be confirmed','County Commissioner, Pasco County','Pasco','elected'),('Executive Director','Wren Krahl, CP-PHR','Tampa Bay Regional Planning Council','Staff','staff')]
MEMBERS_LIST = []
for key,name,seat,reps,cities in COUNTIES:
    cn=name.replace(' County','')
    for title,org in reps:
        MEMBERS_LIST.append(('Council Member','Name to be confirmed', f'Citizen Member, {name}' if org=='appointee' else f'{title}, {org}', cn, 'appointee' if org=='appointee' else 'elected'))
MEMBERS_LIST += [('Council Member','Name to be confirmed','Gubernatorial Appointee','Regional','appointee')]*3 + [('Ex Officio','Name to be confirmed','Southwest Florida Water Management District','Regional','exofficio'),('Ex Officio','Name to be confirmed','Florida Department of Transportation, District 7','Regional','exofficio'),('Ex Officio','Name to be confirmed','Florida Department of Environmental Protection','Regional','exofficio')]
CFILT=''.join(f'<li><button type="button" aria-pressed="false" data-f="county:{c}">{c}</button></li>' for c in ['Citrus','Hernando','Hillsborough','Manatee','Pasco','Pinellas'])
LEADERSHIP = f"""
  {page_head('Leadership',"The Council's officers, members and executive leadership. Members are elected officials appointed by their county or city, citizen members appointed by the Governor, and ex officio representatives of state agencies.",("About",None),("Leadership",None))}
  <section class="officers-band" aria-labelledby="off-h"><div class="wrap">
    <div class="sec-head"><h2 id="off-h">Officers and Executive Director</h2></div>
    <ul class="people">{''.join(person(*l) for l in LEADERS)}</ul>
  </div></section>
  <section class="band" aria-labelledby="mem-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="mem-h">Council Members</h2><p>Filter by county or by how a member was appointed.</p></div></div>
    <ul class="lfilters" aria-label="Filter members"><li><button type="button" aria-pressed="true" data-f="all">All</button></li>{CFILT}<li><button type="button" aria-pressed="false" data-f="kind:elected">Elected Officials</button></li><li><button type="button" aria-pressed="false" data-f="kind:appointee">Governor’s Appointees</button></li><li><button type="button" aria-pressed="false" data-f="kind:exofficio">Ex Officio</button></li></ul>
    <ul class="people" id="mgrid" style="margin-top:1.5rem">{''.join(person(*m) for m in MEMBERS_LIST)}</ul>
    <p style="margin:2rem 0 0"><a class="btn btn-outline" href="members.html">See Members by County</a> <a class="btn btn-outline" href="organization.html" style="margin-left:.5rem">How the Council Is Organized</a></p>
  </div></section>
"""
LEAD_SCRIPT = r"""<script>
  const lf=[...document.querySelectorAll('.lfilters button')];
  lf.forEach(b=>b.addEventListener('click',()=>{ lf.forEach(x=>x.setAttribute('aria-pressed',String(x===b))); const [k,v]=b.dataset.f.split(':'); document.querySelectorAll('#mgrid .person').forEach(p=>{ p.hidden=!(k==='all'||p.dataset[k]===v); }); }));
</script>"""
(OUT/'leadership.html').write_text(page('Leadership | TBRPC Concept B', 'Concept B, Leadership page: modeled on tampabay.org/leadership. All names are placeholders; photos to be supplied.', LEAD_CSS, LEADERSHIP+LEAD_SCRIPT, '', about_sub('Leadership')))

# ============================================================ IN THE NEWS
ITN_CSS = PAGE_HEAD_CSS + r"""
  .ifilters{display:flex;gap:.75rem;flex-wrap:wrap;align-items:center;margin:1.5rem 0 0}
  .ifilters select,.ifilters input{min-height:44px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .ifilters input{min-width:260px}
  .year{font-size:1.2rem;font-weight:800;color:var(--night);margin:2.5rem 0 .25rem;padding-bottom:.4rem;border-bottom:2px solid var(--night)}
  .clips{list-style:none;margin:0;padding:0}
  .clip{display:grid;grid-template-columns:110px 1fr 200px;gap:1.5rem;align-items:start;padding:1rem 0;border-bottom:1px solid var(--line)}
  .clip[hidden]{display:none}
  .clip time{font-size:.92rem;color:var(--ink-2);padding-top:.15rem}
  .clip h3{font-size:1.08rem}
  .clip h3 a{color:var(--ink);text-decoration:none}
  .clip h3 a:hover{text-decoration:underline}
  .clip .sum{margin:.25rem 0 0;color:var(--ink-2);font-size:.95rem}
  .clip .outlet{font-weight:600;color:var(--night);display:flex;align-items:center;gap:.4rem;justify-content:flex-end;text-align:right}
  .clip .outlet svg{width:14px;height:14px;color:var(--teal-light);flex:none}
  .clip .tag{display:inline-block;font-size:.75rem;font-weight:700;color:var(--teal);background:var(--mist);padding:.1rem .45rem;border-radius:3px;margin-top:.4rem}
  @media (max-width:700px){.clip{grid-template-columns:1fr}.clip .outlet{justify-content:flex-start;text-align:left}}
  .media-cta{background:var(--mist);padding:2.5rem 0;margin-top:3rem}
  .media-cta .wrap{display:flex;justify-content:space-between;gap:2rem;flex-wrap:wrap;align-items:center}
"""
CLIPS = [
 ('2026-11-24','Tampa Bay Times','Regional planning council wins national award for data center guidance','Coverage of the NADO Impact Award for the Data Center Resource Hub.','Awards'),
 ('2026-11-20','WUSF','Registration opens for 2027 Tampa Bay resiliency summit','Interview with Council staff about the summit agenda.','Resiliency'),
 ('2026-10-14','Bay News 9','Study: Tampa Bay’s tree canopy is shrinking in its fastest-growing suburbs','The regional canopy report, with maps.','Environment'),
 ('2026-10-13','Tampa Bay Business Journal','What the dengue outbreak taught Tampa Bay emergency managers','Debrief findings and recommendations.','Emergency Management'),
 ('2026-09-30','St. Pete Catalyst','Clearwater’s downtown plan, now in augmented reality','The 3D flythrough and on-site AR model.','Civic Technology'),
 ('2026-08-07','Florida Politics','Tampa Bay planners launch hub to help cities weigh data center proposals','Launch of the Data Center Resource Hub.','Economic Development'),
 ('2026-06-06','Tampa Bay Times','Future of the Region Awards honor 20 projects across six counties','Coverage of the 32nd awards luncheon.','Awards'),
 ('2026-04-09','WFLA','Hurricane simulation puts Tampa Bay officials through a Category 4 landfall','Project Phoenix 2.0 exercise.','Emergency Management'),
 ('2026-03-20','WUSF','At resiliency summit, Tampa Bay leaders compare notes after a brutal hurricane season','2026 summit coverage.','Resiliency'),
 ('2025-12-11','Tampa Bay Times','Hernando County gets its first sea level rise vulnerability assessment','County vulnerability assessment release.','Resiliency'),
 ('2025-07-11','Bay News 9','New hazardous materials plan covers 800 facilities across Tampa Bay','The LEPC’s updated emergency plan.','Emergency Management'),
 ('2025-04-18','Tampa Bay Business Journal','Regional planning council sets five-year priorities','Adoption of the Initiatives Plan 2025–2029.','Council'),
]
import datetime as _dt
def clip(d, outlet, title, summary, tag):
    dt=_dt.date.fromisoformat(d).strftime('%b %d, %Y').replace(' 0',' ')
    return f'<li class="clip" data-year="{d[:4]}" data-tag="{tag}"><time datetime="{d}">{dt}</time><div><h3><a href="#">{title}</a></h3><p class="sum">{summary}</p><span class="tag">{tag}</span></div><span class="outlet">{outlet} {EXT}</span></li>'
def year_groups():
    out=''; cur=None
    for c in CLIPS:
        y=c[0][:4]
        if y!=cur:
            if cur: out+='</ul>'
            out+=f'<h2 class="year">{y}</h2><ul class="clips">'; cur=y
        out+=clip(*c)
    return out+'</ul>'
ITN = f"""
  {page_head('In the News',"Coverage of the Council's work by newspapers, broadcasters and trade press. Links go to the outlet's site. For our own announcements, see <a href='news.html'>News Releases</a>.",("News and Events","news.html"),("In the News",None))}
  <div class="wrap"><div class="ifilters" style="margin-top:0">
    <label class="visually-hidden" for="iy">Year</label><select id="iy"><option value="">All years</option><option>2026</option><option>2025</option></select>
    <label class="visually-hidden" for="it">Topic</label><select id="it"><option value="">All topics</option><option>Awards</option><option>Resiliency</option><option>Environment</option><option>Emergency Management</option><option>Civic Technology</option><option>Economic Development</option><option>Council</option></select>
    <label class="visually-hidden" for="iq">Search coverage</label><input id="iq" type="search" placeholder="Search headlines or outlets">
  </div></div>
  <div class="wrap">{year_groups()}</div>
  <section class="media-cta" aria-label="Media contact"><div class="wrap">
    <div><h2 style="font-size:1.4rem">Working on a Story?</h2><p style="margin:.4rem 0 0;color:var(--ink-2)">Our communications team can connect you with staff, data and images.</p></div>
    <a class="btn btn-dark" href="#">Media Contacts and Resources</a>
  </div></section>
"""
ITN_SCRIPT = r"""<script>
  const iy=document.getElementById('iy'), it=document.getElementById('it'), iq=document.getElementById('iq');
  function fi(){ const t=iq.value.trim().toLowerCase(); document.querySelectorAll('.clip').forEach(c=>{ c.hidden=!((!iy.value||c.dataset.year===iy.value)&&(!it.value||c.dataset.tag===it.value)&&(!t||c.textContent.toLowerCase().includes(t))); }); document.querySelectorAll('.year').forEach(h=>{ h.hidden=![...h.nextElementSibling.children].some(c=>!c.hidden); }); }
  [iy,it,iq].forEach(el=>el.addEventListener('input',fi));
</script>"""
ITN_SUB = [('News Releases','news.html',False),('In the News','in-the-news.html',True),('Council Newsletter','#',False),('Events Calendar','events.html',False),('Meeting Recordings','information-center.html',False),('Resiliency Summit','#',False),('Future of the Region Awards','#',False),('Media Resources','#',False),('Subscribe','#',False)]
(OUT/'in-the-news.html').write_text(page('In the News | TBRPC Concept B', 'Concept B, In the News page: modeled on tbep.org/in-the-news. Headlines, outlets and dates are illustrative placeholders.', ITN_CSS, ITN+ITN_SCRIPT, 'news', ITN_SUB))

# ============================================================ HOW TO ATTEND A MEETING
ATT_CSS = PAGE_HEAD_CSS + r"""
  .layout{display:grid;grid-template-columns:260px minmax(0,1fr);gap:4rem;align-items:start}
  .onpage{position:sticky;top:100px}
  .onpage h2{font-size:.85rem;font-weight:700;color:var(--ink-2);letter-spacing:.04em;text-transform:uppercase;margin-bottom:.5rem}
  .onpage ul{list-style:none;margin:0;padding:0;border-left:2px solid var(--line)}
  .onpage a{display:block;padding-top:.45rem;padding-bottom:.45rem 1rem;color:var(--ink);text-decoration:none;font-weight:500;margin-left:-2px;border-left:2px solid transparent}
  .onpage a:hover,.onpage a[aria-current="true"]{border-left-color:var(--sun);color:var(--night);font-weight:700}
  .content h2{font-size:1.6rem;margin:0 0 .75rem;scroll-margin-top:110px}
  .content section{padding:0 0 2.5rem;margin-bottom:2.5rem;border-bottom:1px solid var(--line)}
  .content section:last-child{border-bottom:0}
  .content p,.content li{max-width:62ch}
  .content ul{padding-left:1.2rem}
  .content li{margin:.35rem 0}
  .callout{background:var(--mist);border-left:4px solid var(--sun);padding:1rem 1.25rem;border-radius:0 8px 8px 0;margin:1rem 0;max-width:62ch}
  .callout b{display:block;color:var(--night);margin-bottom:.25rem}
  .next{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;margin-top:1rem;list-style:none;padding:0}
  .next li{background:#fff;border:1px solid var(--line);border-radius:8px;padding:1rem 1.1rem;max-width:none}
  .next b{display:block;color:var(--night)}
  .next span{color:var(--ink-2);font-size:.92rem}
  .steps{list-style:none;counter-reset:s;padding:0;margin:0}
  .steps li{counter-increment:s;display:grid;grid-template-columns:40px 1fr;gap:1rem;padding:.75rem 0;border-bottom:1px solid var(--line);max-width:none}
  .steps li::before{content:counter(s);width:36px;height:36px;border-radius:50%;background:var(--night);color:#fff;display:grid;place-items:center;font-weight:800}
  .steps b{display:block;color:var(--night)}
  .rules{list-style:none;padding:0;margin:0;display:grid;gap:.5rem}
  .rules li{display:grid;grid-template-columns:28px 1fr;gap:.75rem;align-items:start;max-width:none}
  .rules svg{width:24px;height:24px;color:var(--teal)}
  @media (max-width:860px){.layout{grid-template-columns:1fr}.onpage{position:static}.next{grid-template-columns:1fr}}
"""
CHECK='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/></svg>'
RULES=[("Speak only when recognized by the Chair, and from the podium or the online queue."),("Address the issue, not the person. Personal attacks, profanity and threats are out of order."),("Signs and props are welcome in the lobby but not in the chambers, so everyone can see."),("Applause and outbursts delay the meeting. The Chair may recess or clear the room if order cannot be kept."),("Meetings are recorded. By speaking, you consent to appearing in the public recording.")]
ATTEND = f"""
  {page_head('How to Attend a Meeting',"Every meeting of the Council and its committees is open to the public under Florida's Sunshine Law. Here is where they are, how to join in person or online, how to speak, and what to expect.",("Council and Committees",None),("How to Attend a Meeting",None))}
  <div class="wrap layout">
    <nav class="onpage" aria-label="On this page"><h2>On This Page</h2><ul>
      <li><a href="#when">When and Where</a></li><li><a href="#person">Attend in Person</a></li><li><a href="#online">Attend Online</a></li><li><a href="#comment">Public Comment</a></li><li><a href="#rules">Rules and Decorum</a></li><li><a href="#access">Accessibility and Language</a></li><li><a href="#materials">Agendas, Minutes and Recordings</a></li><li><a href="#records">Public Records</a></li>
    </ul></nav>
    <div class="content">
      <section id="when-s" aria-labelledby="when"><h2 id="when">When and Where</h2>
        <p>The Council meets on the second Monday of each month at 10:00 am. Committees and coalitions keep their own schedules. All meetings are held at the Council offices and streamed online.</p>
        <div class="callout"><b>Council Chambers</b>4000 Gateway Centre Blvd., Suite 100, Pinellas Park, Florida 33782. Free parking in front of the building.</div>
        <ul class="next"><li><b>Dec 10 · 9:00 am</b><span>Agency on Bay and Coastal Management</span></li><li><b>Dec 14 · 10:00 am</b><span>Council Meeting</span></li><li><b>Jan 11 · 10:00 am</b><span>Council Meeting</span></li></ul>
        <p style="margin-top:1rem"><a href="events.html">Full calendar of meetings</a></p></section>
      <section id="person-s" aria-labelledby="person"><h2 id="person">Attend in Person</h2>
        <ol class="steps">
          <li><div><b>Arrive a few minutes early.</b>Doors open 30 minutes before the meeting. No registration or ID is required.</div></li>
          <li><div><b>Sign in at the lobby.</b>Sign-in is optional, but it helps us keep attendance records and follow up with you.</div></li>
          <li><div><b>Pick up an agenda.</b>Printed agendas are at the door. The full packet is online a week ahead.</div></li>
          <li><div><b>Fill out a speaker card if you want to comment.</b>Hand it to the clerk before the meeting starts.</div></li>
        </ol></section>
      <section id="online-s" aria-labelledby="online"><h2 id="online">Attend Online</h2>
        <p>Meetings stream live and the join link is on each event page. You can watch without registering. To speak during public comment online, register through the link on the event page at least one hour before the meeting so the clerk can call on you.</p>
        <p>If the stream fails, the meeting continues in person. Recordings are posted in the <a href="information-center.html">Regional Information Center</a> within two business days.</p></section>
      <section id="comment-s" aria-labelledby="comment"><h2 id="comment">Public Comment</h2>
        <p>The Council takes public comment near the start of every meeting on any item within its authority, and again before voting on individual agenda items.</p>
        <ul><li>Each speaker has three minutes. The Chair may adjust the time when many people wish to speak.</li><li>State your name and, if you wish, the city or organization you represent.</li><li>Written comments can be emailed to the clerk until noon the day before the meeting and are entered into the record.</li><li>Comments are directed to the Chair, not to individual members or staff.</li></ul></section>
      <section id="rules-s" aria-labelledby="rules"><h2 id="rules">Rules and Decorum</h2>
        <p>Meetings run under the Council's bylaws and Robert's Rules of Order. A few expectations keep them productive for everyone.</p>
        <ul class="rules">{''.join(f'<li>{CHECK}<span>{r}</span></li>' for r in RULES)}</ul>
        <p style="margin-top:1rem;font-size:.9rem;color:var(--ink-2)">Rules to be confirmed against the adopted bylaws and public participation plan.</p></section>
      <section id="access-s" aria-labelledby="access"><h2 id="access">Accessibility and Language</h2>
        <p>The Council chambers are wheelchair accessible, with accessible parking and restrooms. Assistive listening devices are available at the clerk's desk.</p>
        <div class="callout"><b>Need an accommodation?</b>Contact the Council at least three business days before the meeting for sign language interpretation, materials in alternative formats or other accommodations under the Americans with Disabilities Act. Call 727-570-5151 or email info@tbrpc.org. Florida Relay: 711.</div>
        <p>Spanish interpretation is available on request with the same notice. Agendas can be translated through the language selector on this site.</p></section>
      <section id="materials-s" aria-labelledby="materials"><h2 id="materials">Agendas, Minutes and Recordings</h2>
        <ul><li><b>Agendas and packets</b> post at least seven days before each meeting in the <a href="#">Meeting Materials Library</a>.</li><li><b>Minutes</b> are approved at the following meeting and posted the same week.</li><li><b>Recordings</b> post within two business days in the <a href="information-center.html">Regional Information Center</a>, with captions.</li></ul></section>
      <section id="records-s" aria-labelledby="records"><h2 id="records">Public Records</h2>
        <p>The Council's records are public under Chapter 119, Florida Statutes. Most are online. For anything else, submit a request to the Records Custodian; there is no fee for routine requests, and extensive requests are charged at the statutory rate.</p>
        <p><a class="btn btn-outline" href="#">Request a Public Record</a></p></section>
    </div>
  </div>
"""
ATT_SCRIPT = r"""<script>
  const links=[...document.querySelectorAll('.onpage a')], secs=links.map(a=>document.getElementById(a.getAttribute('href').slice(1)+'-s'));
  const io=new IntersectionObserver(es=>{ es.forEach(e=>{ if(e.isIntersecting){ const i=secs.indexOf(e.target); links.forEach((l,j)=>l.toggleAttribute('aria-current',j===i)); } }); },{rootMargin:'-20% 0px -70% 0px'});
  secs.forEach(s=>s&&io.observe(s));
</script>"""
ATT_SUB = [('Council and Committees','#',False),('How to Attend','attend.html',True),('Events Calendar','events.html',False),('Agendas and Materials','#',False),('Meeting Recordings','information-center.html',False),('Our Members','members.html',False),('Leadership','leadership.html',False)]
(OUT/'attend.html').write_text(page('How to Attend a Meeting | TBRPC Concept B', 'Concept B, How to Attend a Meeting: modeled on suncoasttpa.org/how-to-attend-a-meeting. Times, notice periods and rules are drafts to be confirmed against the bylaws.', ATT_CSS, ATTEND+ATT_SCRIPT, '', ATT_SUB))
print('built members + guides + leadership + in-the-news + attend')

# ============================================================ MEETING SPACE
MS_CSS = PAGE_HEAD_CSS + r"""
  .gallery{display:grid;grid-template-columns:2fr 1fr;grid-template-rows:1fr 1fr;gap:.75rem;margin-top:1.5rem}
  .gallery img{width:100%;height:100%;object-fit:cover;border-radius:8px}
  .gallery img:first-child{grid-row:1/3}
  @media (max-width:760px){.gallery{grid-template-columns:1fr;grid-template-rows:auto}.gallery img:first-child{grid-row:auto}}
  .specs{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;list-style:none;margin:2rem 0 0;padding:0}
  .specs li{border-top:3px solid var(--sun);padding-top:.6rem}
  .specs b{display:block;font-size:1.6rem;font-weight:700;color:var(--night);line-height:1.1}
  .specs span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:760px){.specs{grid-template-columns:1fr 1fr}}
  .incl{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .incl ul{list-style:none;margin:0;padding:0}
  .incl li{display:grid;grid-template-columns:24px 1fr;gap:.6rem;padding:.45rem 0;align-items:start}
  .incl svg{width:22px;height:22px;color:var(--teal)}
  @media (max-width:760px){.incl{grid-template-columns:1fr}}
  .rates{width:100%;border-collapse:collapse;margin-top:1rem;font-size:.97rem}
  .rates th,.rates td{text-align:left;padding:.7rem .5rem;border-bottom:1px solid var(--line)}
  .rates th{font-size:.85rem;color:var(--ink-2);font-weight:700}
  .rates td:last-child,.rates th:last-child{text-align:right}
  .form-band{background:var(--mist)}
  .reqform{display:grid;grid-template-columns:1fr 1fr;gap:1rem 1.25rem;max-width:860px}
  .reqform .full{grid-column:1/-1}
  .reqform label{display:block;font-weight:600;font-size:.95rem;margin-bottom:.3rem;color:var(--night)}
  .reqform input,.reqform select,.reqform textarea{width:100%;min-height:48px;padding:.6rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff;color:var(--ink)}
  .reqform textarea{min-height:120px}
  .reqform input:focus,.reqform select:focus,.reqform textarea:focus{outline:none;box-shadow:var(--focus)}
  .reqform fieldset{border:0;padding:0;margin:0;grid-column:1/-1}
  .reqform legend{font-weight:600;margin-bottom:.4rem;color:var(--night)}
  .chk{display:grid;grid-template-columns:repeat(3,1fr);gap:.4rem 1rem}
  .chk label{display:flex;gap:.5rem;align-items:center;font-weight:500;margin:0}
  .chk input{width:20px;height:20px;min-height:0;margin:0}
  .hint{font-size:.85rem;color:var(--ink-2);margin:.25rem 0 0}
  .ok{display:none;background:var(--night);color:#fff;padding:1.25rem 1.5rem;border-radius:8px;max-width:860px}
  .ok[data-show="true"]{display:block}
  @media (max-width:640px){.reqform{grid-template-columns:1fr}.chk{grid-template-columns:1fr}}
"""
INCL=['Seating for up to 75, in theater, classroom, boardroom or banquet layouts','Two 85-inch displays and a projector with HDMI and wireless casting','Hybrid meeting system with ceiling microphones and a room camera, ready for Teams or Zoom','Podium with microphone and a wireless handheld','High-speed Wi-Fi for all attendees','Catering prep area with refrigerator and counter space','Free parking directly in front of the building','Staff on site to set up and troubleshoot']
MEETING = f"""
  {page_head('Reserve the Council Chambers','A professional meeting room in Pinellas Park, built for public meetings and hybrid events. Available to member governments, public agencies and nonprofits at low cost, and to other organizations at a standard rate.',("About",None),("Meeting Space",None))}
  <div class="wrap">
    <div class="gallery"><img src="img/summit.jpg" alt="The Council chambers set up with round tables for a large meeting" width="1000" height="667"><img src="img/council.jpg" alt="A group photo in the Council chambers" width="900" height="594"><img src="img/img9079.jpg" alt="A staffed information table with displays" width="700" height="462"></div>
    <ul class="specs"><li><b>75</b><span>Seats, theater style</span></li><li><b>40</b><span>Seats, classroom style</span></li><li><b>24</b><span>Seats, boardroom style</span></li><li><b>1,800</b><span>Square feet (to be confirmed)</span></li></ul>
  </div>
  <section class="band" aria-labelledby="incl-h"><div class="wrap incl">
    <div><h2 id="incl-h">What's Included</h2><p style="color:var(--ink-2);margin-top:.75rem">Everything a public meeting or workshop needs is in the room. Bring your agenda.</p></div>
    <ul>{''.join(f'<li>{CHECK}<span>{i}</span></li>' for i in INCL)}</ul>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="rates-h"><div class="wrap" style="max-width:860px;margin-left:var(--gutter)">
    <h2 id="rates-h">Rates and Availability</h2>
    <table class="rates"><thead><tr><th>Who</th><th>Half day (up to 4 hrs)</th><th>Full day</th></tr></thead><tbody>
      <tr><td>Member governments and Council committees</td><td>No charge</td><td>No charge</td></tr>
      <tr><td>Public agencies and nonprofits</td><td>$150</td><td>$250</td></tr>
      <tr><td>Businesses and other organizations</td><td>$300</td><td>$500</td></tr>
    </tbody></table>
    <p class="hint">Rates shown are placeholders for the prototype. Available weekdays 8:00 am to 5:00 pm; evenings and weekends by arrangement. Council and committee meetings take priority on their scheduled dates.</p>
  </div></section>
  <section class="band form-band" aria-labelledby="form-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="form-h">Request a Reservation</h2><p>Tell us about your meeting and we will confirm availability within two business days. Nothing is booked until you hear from us.</p></div></div>
    <form class="reqform" id="msform" novalidate>
      <div><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
      <div><label for="f-org">Organization</label><input id="f-org" name="org" autocomplete="organization" required></div>
      <div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
      <div><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
      <div><label for="f-type">Organization type</label><select id="f-type" name="type"><option>Member government</option><option>Public agency</option><option>Nonprofit</option><option>Business or other</option></select></div>
      <div><label for="f-att">Expected attendance</label><input id="f-att" name="attendance" type="number" min="1" max="75"></div>
      <div><label for="f-date">Preferred date</label><input id="f-date" name="date" type="date" required></div>
      <div><label for="f-time">Time</label><select id="f-time" name="time"><option>Morning (8 am to noon)</option><option>Afternoon (1 to 5 pm)</option><option>Full day</option><option>Evening (by arrangement)</option></select></div>
      <div><label for="f-alt">Alternate date</label><input id="f-alt" name="alt" type="date"></div>
      <div><label for="f-layout">Room layout</label><select id="f-layout" name="layout"><option>Theater</option><option>Classroom</option><option>Boardroom</option><option>Banquet rounds</option><option>Not sure yet</option></select></div>
      <fieldset><legend>What will you need?</legend><div class="chk">
        <label><input type="checkbox" name="need" value="hybrid">Hybrid streaming</label><label><input type="checkbox" name="need" value="display">Displays and projector</label><label><input type="checkbox" name="need" value="podium">Podium and microphones</label><label><input type="checkbox" name="need" value="catering">Catering prep area</label><label><input type="checkbox" name="need" value="recording">Meeting recording</label><label><input type="checkbox" name="need" value="access">Accessibility accommodations</label>
      </div></fieldset>
      <div class="full"><label for="f-about">Tell us about the meeting</label><textarea id="f-about" name="about" placeholder="Purpose, agenda, whether it is open to the public, anything else we should know"></textarea></div>
      <div class="full"><button class="btn btn-dark" type="submit">Send Reservation Request</button><p class="hint">We reply within two business days. By submitting, you agree to the room use guidelines, which we will send with your confirmation.</p></div>
    </form>
    <div class="ok" id="msok" role="status" aria-live="polite"><b>Request received.</b> We will check the calendar and email you within two business days. If you need an answer sooner, call 727-570-5151.</div>
  </div></section>
"""
MS_SCRIPT = r"""<script>
  const f=document.getElementById('msform'); f.addEventListener('submit',e=>{ e.preventDefault(); if(!f.reportValidity()) return; f.hidden=true; document.getElementById('msok').dataset.show='true'; document.getElementById('msok').focus(); });
</script>"""
(OUT/'meeting-space.html').write_text(page('Reserve the Council Chambers | TBRPC Concept B', 'Concept B, Meeting Space page: modeled on migcom.com/meeting-space. Capacity, equipment and rates are placeholders; the form is a working prototype that would connect to Gravity Forms.', MS_CSS, MEETING+MS_SCRIPT, '', about_sub('Meeting Space')))

# ============================================================ MEMBERSHIP BENEFITS
MB_CSS = PAGE_HEAD_CSS + r"""
  .benefits{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .benefits li{background:var(--mist);border-radius:8px;padding:1.4rem 1.5rem}
  .benefits .ic{width:44px;height:44px;border-radius:50%;background:var(--night);color:var(--sun);display:grid;place-items:center;margin-bottom:.9rem}
  .benefits .ic svg{width:22px;height:22px}
  .benefits h3{font-size:1.1rem;color:var(--night)}
  .benefits p{margin:.4rem 0 0;color:var(--ink-2);font-size:.95rem}
  @media (max-width:900px){.benefits{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.benefits{grid-template-columns:1fr}}
  .dues{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:start}
  .dues table{width:100%;border-collapse:collapse;font-size:.97rem}
  .dues th,.dues td{text-align:left;padding:.65rem .5rem;border-bottom:1px solid var(--line)}
  .dues th{font-size:.85rem;color:var(--ink-2)}
  .dues td:last-child{text-align:right;font-weight:600}
  @media (max-width:760px){.dues{grid-template-columns:1fr}}
  .quote{background:var(--night);color:#fff}
  .quote blockquote{margin:0;font-size:clamp(1.3rem,2.2vw,1.8rem);font-weight:600;line-height:1.4;max-width:30em;letter-spacing:-.01em}
  .quote cite{display:block;font-style:normal;color:#C9D9DE;margin-top:1rem;font-size:1rem}
  .steps2{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;grid-template-columns:repeat(3,1fr);gap:1.25rem}
  .steps2 li{counter-increment:s;border-top:3px solid var(--sun);padding-top:.75rem}
  .steps2 li::before{content:"Step " counter(s);display:block;font-size:.8rem;font-weight:700;color:var(--teal);letter-spacing:.04em;text-transform:uppercase}
  .steps2 b{display:block;color:var(--night);font-size:1.05rem;margin:.25rem 0}
  .steps2 span{color:var(--ink-2);font-size:.95rem}
  @media (max-width:760px){.steps2{grid-template-columns:1fr}}
"""
IC=lambda d: f'<span class="ic" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg></span>'
BENEFITS=[
 ('<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6"/>','A Seat at the Regional Table','Your elected representative votes on the regional policy plan, the budget and every position the Council takes with the state and federal government.'),
 ('<path d="M4 20l5-6 4 3 7-9M15 8h5v5"/>','Technical Assistance at Member Rates','Planning, GIS, economic analysis, grant writing and visualization from Council staff, without a procurement process. Members pay cost; non-members pay market rates.'),
 ('<path d="M12 3l9 17H3zM12 10v4M12 17v.5"/>','Emergency and Resiliency Planning','Vulnerability assessments, hazard mitigation support, Project Phoenix exercises and a seat in the Regional Resiliency Coalition and the LEPC.'),
 ('<path d="M5 20V10M12 20V4M19 20v-8M3 20h18"/>','Data, Maps and Vital Signs','Authoritative regional GIS layers, the GeoHub, the Vital Signs indicators and custom data pulls for grant applications and comprehensive plan updates.'),
 ('<path d="M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0zM12 8v4l3 2"/>','Grant Eligibility and Support','The Council is the region’s Economic Development District, which unlocks federal EDA funding, and it administers stormwater education grants and disaster recovery grant coordination.'),
 ('<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>','Training, Events and Recognition','Member pricing for the Regional Resiliency Summit, free workshops, and eligibility for the Future of the Region Awards.'),
 ('<path d="M4 4h16v12H5.2L4 17.2zM8 9h8M8 12h5"/>','Legislative Voice','Council staff track state and federal legislation that affects local governments and coordinate a shared regional position.'),
 ('<path d="M3 5h18v14H3zM3 10h18M8 5v14"/>','Meeting Space','Use of the Council chambers for public meetings and hybrid events at no charge.'),
 ('<path d="M12 2l3 7h7l-5.5 4 2 7-6.5-4.5L5.5 20l2-7L2 9h7z"/>','Shared Projects','Pool resources with neighboring governments on studies no single city could fund alone: trails, tree canopy, coastal plans, data center guidance.'),
]
MEMBERSHIP = f"""
  {page_head('Membership Benefits',"Counties in the Tampa Bay region are members by statute. Cities and towns join by choice, by resolution of their governing body. Here is what membership delivers.",("About",None),("Membership Benefits",None))}
  <section class="band" style="padding-top:1rem" aria-label="Benefits"><div class="wrap">
    <ul class="benefits">{''.join(f'<li>{IC(d)}<h3>{t}</h3><p>{p}</p></li>' for d,t,p in BENEFITS)}</ul>
  </div></section>
  <section class="band quote" aria-label="Member perspective"><div class="wrap">
    <blockquote>“For a city our size, the Council is our planning department for anything that crosses the county line.”<cite>Placeholder quote. To be replaced with a member official’s own words.</cite></blockquote>
  </div></section>
  <section class="band" aria-labelledby="dues-h"><div class="wrap dues">
    <div><h2 id="dues-h">Dues</h2><p style="color:var(--ink-2);margin-top:.75rem">Dues are set each year by the Council and are based on population, so small towns pay little. Dues fund the Council's core operations; most project work is grant-funded.</p><p class="hint" style="font-size:.9rem;color:var(--ink-2)">Figures below are placeholders for the prototype.</p></div>
    <table><thead><tr><th>Member</th><th>Basis</th><th>FY 2027</th></tr></thead><tbody>
      <tr><td>Counties</td><td>Per capita assessment</td><td>$0.30 per resident</td></tr>
      <tr><td>Cities over 50,000</td><td>Flat</td><td>$5,000</td></tr>
      <tr><td>Cities 10,000 to 50,000</td><td>Flat</td><td>$2,500</td></tr>
      <tr><td>Cities and towns under 10,000</td><td>Flat</td><td>$1,000</td></tr>
    </tbody></table>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="join-h"><div class="wrap">
    <div class="sec-head"><h2 id="join-h">How to Join</h2></div>
    <ol class="steps2">
      <li><b>Talk to us.</b><span>The Executive Director will meet with your council or commission to walk through benefits, dues and the appointment process.</span></li>
      <li><b>Adopt a resolution.</b><span>Your governing body adopts a resolution to join and names its representative and an alternate. We provide a model resolution.</span></li>
      <li><b>Take your seat.</b><span>Your representative is seated at the next Council meeting and your staff get access to member services the same week.</span></li>
    </ol>
    <p style="margin-top:2rem"><a class="btn btn-dark" href="#">Request a Membership Conversation</a> <a class="btn btn-outline" href="members.html" style="margin-left:.5rem">See Current Members</a></p>
  </div></section>
"""
(OUT/'membership.html').write_text(page('Membership Benefits | TBRPC Concept B', 'Concept B, Membership Benefits page: modeled on centralina.org/about/centralina-membership. Dues figures and the quote are placeholders.', MB_CSS, MEMBERSHIP, '', about_sub('Membership Benefits')))

# ============================================================ SERVICES
SV_CSS = PAGE_HEAD_CSS + r"""
  .svc-jump{display:flex;gap:.4rem;flex-wrap:wrap;list-style:none;margin:1.5rem 0 0;padding:0}
  .svc-jump a{display:inline-block;padding:.5rem .9rem;border:1.5px solid var(--line);border-radius:999px;color:var(--night);text-decoration:none;font-weight:600;font-size:.92rem}
  .svc-jump a:hover{border-color:var(--night)}
  .svc-cat{padding:2.5rem 0;border-top:1px solid var(--line)}
  .svc-cat .wrap{display:grid;grid-template-columns:300px minmax(0,1fr);gap:3rem;align-items:start}
  .svc-cat h2{font-size:1.6rem;scroll-margin-top:110px}
  .svc-cat .lead{color:var(--ink-2);margin:.5rem 0 1rem}
  .svc-cat .lead-img{border-radius:8px;width:100%;aspect-ratio:4/3;object-fit:cover}
  .svc-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:1rem}
  .svc-list li{border:1px solid var(--line);border-radius:8px;padding:1rem 1.1rem}
  .svc-list b{display:block;color:var(--night);margin-bottom:.25rem}
  .svc-list span{color:var(--ink-2);font-size:.93rem}
  .svc-list .tools{display:block;margin-top:.5rem;font-size:.8rem;color:var(--teal);font-weight:600}
  @media (max-width:860px){.svc-cat .wrap{grid-template-columns:1fr}}
  @media (max-width:560px){.svc-list{grid-template-columns:1fr}}
  .how{background:var(--night);color:#fff}
  .how h2{color:#fff}
  .how .wrap{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .how p{color:#D5E4E8}
  .how ol{color:#fff;padding-left:1.2rem}
  .how li{margin:.5rem 0}
  @media (max-width:760px){.how .wrap{grid-template-columns:1fr}}
"""
SERVICES_DATA = [
 ('planning','Planning and Policy','resiliency.jpg','Long-range and comprehensive planning support for cities and counties, from policy drafting to public workshops.',[
   ('Comprehensive plan amendments and reviews','Drafting, data support and the state-required regional review of local plan amendments.',''),
   ('Policy and plan development','Resiliency plans, adaptation plans, waterfront and corridor plans, special area studies.',''),
   ('Local mitigation strategy updates','Facilitation and documentation for county LMS working groups.',''),
   ('Community Rating System support','Cycle visit preparation and recertification documentation for NFIP communities.',''),
   ('Public engagement and facilitation','Workshops, charrettes, surveys and stakeholder coordination, in person and online.',''),
   ('Developments of Regional Impact records','Historical DRI files and guidance on where to find current state records.','')]),
 ('analysis','Data, Analysis and Modeling','skyline.jpg','Numbers that stand up in a grant application, a council chamber or a courtroom.',[
   ('Economic and fiscal impact analysis','Jobs, output and tax revenue for projects, events, trails and policies.','REMI PI+, IMPLAN'),
   ('Hazard vulnerability assessments','Statewide Resilient Florida standard assessments of critical assets.','ArcGIS, NOAA SLR'),
   ('Greenhouse gas inventories and forecasts','Community and government operations inventories for climate action plans.','ICLEI ClearPath'),
   ('Demographic and market studies','Population, housing and employment analysis for plans and grants.','Census API, BLS'),
   ('Scenario planning and 3D modeling','Alternative futures, build-out and sea level rise scenarios, modeled and visualized.','SketchUp, Unreal Engine'),
   ('Regional indicators','Custom indicator sets drawn from the Vital Signs data pipeline.','')]),
 ('gis','GIS and Mapping','map.jpg','Authoritative regional data and the maps that make it useful.',[
   ('GIS data analysis and mapping','Custom maps and spatial analysis for any planning question.','ArcGIS Pro, ArcGIS Online'),
   ('Web map and application development','Interactive maps, dashboards and StoryMaps for public use.','ArcGIS Online, StoryMaps'),
   ('Regional GeoHub','Shared, maintained layers for all six counties, free to member governments.',''),
   ('Data collection and field mapping','Mobile data capture for inventories, canopy studies and condition surveys.','')]),
 ('viz','Visualization and Civic Technology','clearwater.jpg','Show the plan before it is built, and the storm before it hits.',[
   ('3D flythroughs and renderings','Photorealistic models of proposed projects and districts.','Unreal Engine, Twinmotion'),
   ('Augmented reality','On-site AR so residents see a plan at full scale on the street.',''),
   ('Project Phoenix hurricane simulation','A scenario exercise built from real storm data for emergency managers.',''),
   ('Video and animation','Project films, explainers and animated maps for public outreach.','Premiere Pro, After Effects'),
   ('Graphic design and branding','Reports, plan documents, logos and campaign materials.','InDesign, Illustrator')]),
 ('em','Emergency Management Support','phoenix.jpg','A whole-community, all-hazards partner to county emergency managers since 1978.',[
   ('Hazardous materials planning','The LEPC’s plans, EPCRA compliance workshops and facility outreach.',''),
   ('Disaster recovery grant coordination','Help identifying, applying for and administering post-disaster funding.',''),
   ('Training and exercises','Tabletop and full-scale exercises, including Project Phoenix.',''),
   ('Post-disaster debriefs and reports','Structured lessons-learned sessions and the reports that come out of them.','')]),
 ('grants','Grants, Funding and Coordination','datacenter.jpg','Finding the money and the partners to get regional work done.',[
   ('Grant research and writing','Federal and state opportunities matched to member priorities, with application support.',''),
   ('Economic Development District services','CEDS alignment letters and EDA eligibility for member projects.',''),
   ('Stormwater education funding','Annual grants for public education on water quality.',''),
   ('Regional coordination and convening','Work groups, coalitions and interlocal agreements facilitated by Council staff.',''),
   ('Meeting space','The Council chambers for public meetings and hybrid events.','')]),
]
def svc_cat(key,title,img,lead,items):
    lis=''.join(f'<li><b>{n}</b><span>{d}</span>{f"<span class=\"tools\">{t}</span>" if t else ""}</li>' for n,d,t in items)
    return f'<section class="svc-cat" id="{key}" aria-labelledby="{key}-h"><div class="wrap"><div><h2 id="{key}-h">{title}</h2><p class="lead">{lead}</p><img class="lead-img" src="img/{img}" alt="" width="700" height="438" loading="lazy"></div><ul class="svc-list">{lis}</ul></div></section>'
SERVICES = f"""
  {page_head('Services','Everything the Council does for its member governments, partners and the public, on one page. Members can contract directly with the Council for any of these without a procurement process.',("What We Do",None),("Services",None))}
  <div class="wrap"><ul class="svc-jump" aria-label="Jump to a category">{''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,*_ in SERVICES_DATA)}</ul></div>
  <div style="margin-top:2rem">{''.join(svc_cat(*c) for c in SERVICES_DATA)}</div>
  <section class="band how" aria-labelledby="how-h"><div class="wrap">
    <div><h2 id="how-h">How to Request Help</h2><p style="margin-top:.75rem">Member governments and public agencies can contract directly with the Council. There is no procurement process, and most projects start within a month.</p><ol><li>Tell us what you need, in a sentence or a page.</li><li>We scope it with you and send a cost estimate at member rates.</li><li>Your governing body or manager approves a short work order.</li><li>Council staff join your team until it is done.</li></ol></div>
    <div><a class="btn btn-sun" href="#" style="font-size:1.05rem">Request Technical Assistance</a><p style="margin-top:1rem;font-size:.95rem">Or call Cara Woods Serra, Planning Director, at 727-570-5151 ext. 28.</p></div>
  </div></section>
"""
SV_SUB = [('All Services','services.html',True),('Resiliency Planning','#',False),('Emergency Management','#',False),('Environmental Planning','#',False),('Economic Development','#',False),('Civic Technology','tools.html',False),('Maps and Data','#',False),('Projects','projects.html',False)]
(OUT/'services.html').write_text(page('Services | TBRPC Concept B', 'Concept B, Services page: modeled on centralina.org/services. Service list drawn from the live Services page; tools and process details to be confirmed.', SV_CSS, SERVICES, '', SV_SUB))
print('built meeting-space + membership + services')

# ============================================================ VITAL SIGNS
VS_CSS = r"""
  body{background:var(--night);color:#fff}
  h2{color:#fff}
  a{color:#fff}
  .vh{padding-top:3.5rem;padding-bottom:1.5rem;display:grid;grid-template-columns:1.3fr 1fr;gap:3rem;align-items:end}
  .vh h1{font-size:clamp(2.4rem,5vw,4rem)}
  .vh p{color:#C9D9DE;max-width:40em;font-size:1.1rem;margin:.75rem 0 0}
  .vh .how{background:var(--night-2);border-radius:8px;padding:1.1rem 1.3rem;font-size:.95rem;color:#D5E4E8}
  .vh .how b{display:block;color:#fff;margin-bottom:.3rem}
  @media (max-width:860px){.vh{grid-template-columns:1fr}}
  .areas{display:flex;gap:.5rem;flex-wrap:wrap;list-style:none;margin:1.5rem 0 0;padding:0}
  .areas a{display:inline-block;padding:.5rem 1rem;border:1.5px solid rgba(255,255,255,.4);border-radius:999px;color:#fff;text-decoration:none;font-weight:600;font-size:.92rem}
  .areas a:hover{border-color:#fff}
  .area{padding-top:2.5rem;padding-bottom:1rem;border-top:1px solid rgba(255,255,255,.12)}
  .area h2{font-size:1.6rem;scroll-margin-top:110px}
  .area .sec-head p{color:#B9CDD3}
  .area .src-note{font-size:.85rem;color:#8EA6AE;margin:.75rem 0 0}
  .area .src-note a{color:var(--teal-pale)}
  .tiles{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
  .tile-s{background:var(--night-2);border-radius:8px;padding:1.1rem 1.2rem 1rem;display:flex;flex-direction:column;gap:.2rem;min-height:190px}
  .tile-s .lbl{font-size:.9rem;color:#C9D9DE}
  .tile-s .val{font-size:2rem;font-weight:700;line-height:1.1;letter-spacing:-.02em;color:#fff}
  .tile-s .val small{font-size:.95rem;font-weight:500;color:#C9D9DE;margin-left:.25rem;letter-spacing:0}
  .tile-s .delta{font-size:.85rem;color:#C9D9DE;display:flex;align-items:center;gap:.35rem}
  .tile-s .delta svg{width:12px;height:12px}
  .tile-s svg.spark{width:100%;height:36px;margin-top:auto}
  .tile-s .src{font-size:.75rem;color:#8EA6AE}
  .tile-s .src a{color:#A9CBD1}
  @media (max-width:1000px){.tiles{grid-template-columns:repeat(2,1fr)}}
  @media (max-width:540px){.tiles{grid-template-columns:1fr}}
  .pipeline{background:var(--night-2);border-radius:12px;padding:2rem;margin-top:3rem}
  .pipeline ol{list-style:none;padding:0;margin:1rem 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;counter-reset:p}
  .pipeline li{counter-increment:p;border-top:2px solid var(--sun);padding-top:.6rem;font-size:.95rem;color:#D5E4E8}
  .pipeline li::before{content:counter(p);display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--sun);color:var(--ink);font-weight:800;font-size:.8rem;margin-right:.5rem}
  .pipeline li b{color:#fff}
  @media (max-width:760px){.pipeline ol{grid-template-columns:1fr}}
  .ceds{display:grid;grid-template-columns:1fr 1fr;gap:3rem;margin-top:3rem}
  .ceds ul{list-style:none;margin:0;padding:0}
  .ceds li{border-bottom:1px solid rgba(255,255,255,.15);padding:.7rem 0;display:grid;grid-template-columns:1fr auto;gap:1rem;font-size:.97rem}
  .ceds li span{color:#A9CBD1;font-size:.88rem}
  .ceds p{color:#C9D9DE}
  @media (max-width:760px){.ceds{grid-template-columns:1fr}}
"""
def tile2(label, value, unit, d, dtext, pts, src, href='#'):
    return tile(label, value, unit, d, dtext, pts, f'Source: <a href="{href}">{src}</a>')
AREAS = [
 ('economy','Economy and Competitiveness','How the region performs against its peers, drawn from the Tampa Bay Partnership’s State of the Region benchmarking and federal sources.',
  [tile2('Regional GDP','$245','B','up','+3.1% vs 2024',[178,184,190,187,196,205,214,221,228,234,240,245],'BEA via Tampa Bay Partnership State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Median household income','$71.4','K','up','+2.4% vs 2024, below peer median',[55.1,56.3,57.9,59.4,60.2,62.8,65.1,67.3,68.9,69.6,70.2,71.4],'Census ACS via State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Labor force participation','63.1','%','flat','Unchanged vs 2024',[61.0,61.2,61.5,61.9,60.8,61.6,62.2,62.7,62.9,63.0,63.1,63.1],'BLS LAUS via State of the Region','https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf'),
   tile2('Regional jobs','1.9','M','up','+2.1% vs 2025',[1.52,1.55,1.58,1.62,1.57,1.64,1.70,1.75,1.79,1.83,1.86,1.90],'FloridaCommerce LAUS API')],
  'Peer-region comparisons follow the <a href="https://stateoftheregion.com/wp-content/uploads/2026/02/SOR-Methodology-2026.pdf">State of the Region 2026 methodology</a> published by the Tampa Bay Partnership. Tracks CEDS Goal 1: a competitive, diversified economy.'),
 ('people','People and Housing','Who lives here and whether they can afford to stay.',
  [tile2('Regional population','3.9','M','up','+1.2% vs 2025',[3.42,3.47,3.51,3.56,3.60,3.65,3.70,3.74,3.78,3.82,3.86,3.90],'Census Bureau Population Estimates API'),
   tile2('Cost-burdened renters','54','%','up','+2 pts vs 2022',[47,47,48,48,49,50,51,52,53,53,54,54],'Census ACS 5-year via API'),
   tile2('Median home price','$385','K','down','−1.8% vs 2025',[230,245,262,278,310,365,405,398,392,390,388,385],'Florida Realtors via State of the Region'),
   tile2('Residents 65 and older','22.6','%','up','+0.4 pts vs 2025',[19.8,20.1,20.4,20.7,21.0,21.3,21.6,21.8,22.0,22.2,22.4,22.6],'Census ACS 1-year via API')],
  'Tracks CEDS Goal 3: housing and quality of life that keep talent in the region.'),
 ('environment','Environment and Water','The health of the bay, the air and the canopy.',
  [tile2('Tampa Bay seagrass','30.1','K acres','down','−6% vs 2022 survey',[25.1,26.3,28.0,29.6,32.9,40.6,41.7,40.6,39.0,34.3,32.0,30.1],'SWFWMD seagrass mapping'),
   tile2('Days above 90°F, Tampa','118','days','up','+11 vs 30-year average',[92,97,101,99,104,108,106,112,115,111,116,118],'NWS Tampa Bay via NOAA API'),
   tile2('Tree canopy, urban core','29','%','down','−2 pts vs 2016',[33,33,32,32,32,31,31,30,30,30,29,29],'TBRPC Regional Tree Canopy Study'),
   tile2('Ozone exceedance days','3','days','down','−2 vs 2024',[9,8,7,8,6,5,6,4,5,4,5,3],'EPA AirNow API')],
  'Tracks CEDS Goal 4 and the Regional Resiliency Action Plan’s natural systems goal.'),
 ('resilience','Resilience and Disaster Recovery','Exposure to storms and sea level rise, and how recovery money is moving after the 2024 season.',
  [tile2('Sea level trend, St. Petersburg','+3.0','mm/yr','up','Rising; +9 in since 1947',[2.3,2.4,2.4,2.5,2.6,2.6,2.7,2.8,2.8,2.9,2.9,3.0],'NOAA Tides and Currents API'),
   tile2('FEMA Public Assistance obligated','$1.42','B','up','Debby, Helene and Milton, six counties',[0,0.05,0.18,0.31,0.47,0.62,0.78,0.94,1.08,1.21,1.33,1.42],'OpenFEMA API'),
   tile2('Households approved for Individual Assistance','212','K','flat','Closed for 2024 declarations',[0,40,95,140,170,188,199,205,209,211,212,212],'OpenFEMA API'),
   tile2('Properties in the 1% floodplain','418','K','up','+6K after 2025 map updates',[388,390,392,395,398,401,404,407,410,412,415,418],'FEMA NFHL via GeoHub')],
  'Tracks the Regional Resiliency Action Plan and the CEDS resilience chapter. Recovery figures update as FEMA obligations post.'),
 ('transport','Transportation and Infrastructure','How people and goods move, and what it costs them.',
  [tile2('Mean commute time','28.4','min','up','+0.6 min vs 2024',[26.1,26.4,26.8,27.0,24.9,25.8,26.9,27.4,27.7,27.9,28.1,28.4],'Census ACS via API'),
   tile2('Transit ridership','18.2','M trips','up','+4% vs 2025',[22.1,21.8,21.0,19.4,11.2,13.6,15.0,16.1,16.9,17.4,17.7,18.2],'FTA National Transit Database'),
   tile2('Traffic fatalities','412','','down','−3% vs 2024',[355,362,370,385,402,431,448,440,429,424,420,412],'FDOT Signal Four Analytics'),
   tile2('Port Tampa Bay tonnage','35.1','M tons','up','+2% vs 2024',[37.0,36.5,35.2,34.8,32.1,33.0,33.8,34.2,34.6,34.5,34.8,35.1],'Port Tampa Bay annual report')],
  'Tracks CEDS Goal 2: infrastructure that supports growth.'),
]
def area(key,title,desc,tiles,note):
    return f'<section class="area" id="{key}" aria-labelledby="{key}-h"><div class="wrap"><div class="sec-head"><div><h2 id="{key}-h">{title}</h2><p>{desc}</p></div><a href="#">Explore {title.split(" and ")[0]} Indicators</a></div><ul class="tiles">{"".join(tiles)}</ul><p class="src-note">{note}</p></div></section>'
VITAL = f"""
  <div class="wrap vh">
    <div>
      <p class="crumbs"><a href="index.html">Home</a> › <a href="information-center.html">Regional Information Center</a> › Vital Signs</p>
      <h1>Regional Vital Signs</h1>
      <p>One picture of the Tampa Bay region across the economy, people, environment, resilience and transportation. Every number is pulled automatically from its source, and every tile says where it came from.</p>
      <ul class="areas" aria-label="Jump to an area">{''.join(f'<li><a href="#{k}">{t}</a></li>' for k,t,*_ in AREAS)}</ul>
    </div>
    <div class="how"><b>Illustrative values</b>The numbers on this prototype are placeholders shaped like the real ones. The indicator set, sources and refresh schedule will be chosen with staff and aligned to the 2026 CEDS update.</div>
  </div>
  {''.join(area(*a) for a in AREAS)}
  <div class="wrap">
    <div class="pipeline">
      <h2 style="font-size:1.4rem">How Vital Signs Stays Current Without Anyone Maintaining It</h2>
      <p style="color:#C9D9DE;margin:.5rem 0 0;max-width:60em">Modeled on the Metropolitan Transportation Commission’s Vital Signs. Staff choose indicators once; the site does the rest.</p>
      <ol>
        <li><b>Source APIs.</b> Census, BLS, BEA, NOAA, OpenFEMA, EPA AirNow, FloridaCommerce and partner datasets such as the Tampa Bay Partnership’s State of the Region.</li>
        <li><b>Scheduled fetch.</b> A WordPress job pulls each indicator on its own cadence (monthly, quarterly, annual) and stores the series with its metadata.</li>
        <li><b>Metadata on every tile.</b> Source, endpoint, methodology link, last refresh and caveats travel with the number, so citing it is one click.</li>
        <li><b>Charts render from stored data.</b> If a source is down, the last good value shows with its date. Nothing goes blank and nothing needs hand-editing.</li>
      </ol>
    </div>
    <div class="ceds">
      <div><h2 style="font-size:1.4rem">Tied to the CEDS</h2><p style="margin-top:.5rem">The Comprehensive Economic Development Strategy sets five-year goals and has to report progress to the U.S. Economic Development Administration every year. Vital Signs is that report, live. Each CEDS goal maps to a set of indicators here, so the annual update is a snapshot rather than a research project.</p><p><a href="#">Read the 2026 CEDS</a></p></div>
      <ul>
        <li>Goal 1: Competitive, diversified economy<span>Economy and Competitiveness</span></li>
        <li>Goal 2: Infrastructure that supports growth<span>Transportation and Infrastructure</span></li>
        <li>Goal 3: Housing and quality of life<span>People and Housing</span></li>
        <li>Goal 4: Natural resources and resilience<span>Environment; Resilience and Disaster Recovery</span></li>
        <li>Goal 5: Regional collaboration<span>Projects and partnerships (tracked on the Projects page)</span></li>
      </ul>
    </div>
    <p style="margin:2.5rem 0 3rem"><a class="btn btn-sun" href="#">Download All Indicators (CSV)</a> <a class="btn btn-ghost" href="#" style="margin-left:.5rem">Indicator Methodology</a></p>
  </div>
"""
(OUT/'vital-signs.html').write_text(page('Regional Vital Signs | TBRPC Concept B', 'Concept B, Regional Vital Signs: modeled on vitalsigns.mtc.ca.gov. Values are illustrative placeholders; sources shown are the intended feeds.', VS_CSS, VITAL, 'ric'))

# ============================================================ DRI
DRI_CSS = PAGE_HEAD_CSS + r"""
  .dri-grid{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:3rem;align-items:start}
  .dri-grid h2{font-size:1.5rem;margin:2rem 0 .6rem}
  .dri-grid h2:first-child{margin-top:0}
  .dri-grid p,.dri-grid li{max-width:62ch}
  .dri-grid ul{padding-left:1.2rem}
  .aside{background:var(--mist);border-radius:8px;padding:1.4rem 1.5rem;position:sticky;top:100px}
  .aside h2{font-size:1.1rem;margin:0 0 .5rem;color:var(--night)}
  .aside p{font-size:.95rem;color:var(--ink-2)}
  .aside .btn{width:100%;justify-content:center;margin-top:.5rem}
  .aside hr{border:0;border-top:1px solid var(--line);margin:1.25rem 0}
  @media (max-width:860px){.dri-grid{grid-template-columns:1fr}.aside{position:static}}
  .timeline{list-style:none;margin:0;padding:0;border-left:2px solid var(--line)}
  .timeline li{padding-top:.4rem;padding-bottom:.4rem 1.25rem;position:relative;max-width:62ch}
  .timeline li::before{content:"";position:absolute;left:-7px;top:.95rem;width:12px;height:12px;border-radius:50%;background:var(--sun)}
  .timeline b{color:var(--night);margin-right:.4rem}
  .archive{background:var(--mist)}
  .atools{display:flex;gap:.75rem;flex-wrap:wrap;margin-bottom:1rem}
  .atools input,.atools select{min-height:46px;padding:.4rem .9rem;border:1.5px solid var(--line);border-radius:8px;font:inherit;background:#fff}
  .atools input{min-width:260px}
  .atable{width:100%;border-collapse:collapse;background:#fff;border-radius:8px;overflow:hidden;font-size:.95rem}
  .atable th,.atable td{text-align:left;padding:.75rem .9rem;border-bottom:1px solid var(--line)}
  .atable th{font-size:.82rem;color:var(--ink-2);background:#F7FAFB}
  .atable tr[hidden]{display:none}
  .atable a{font-weight:600}
"""
DRIS=[('Tampa Palms','Hillsborough','1979','Built out','Mixed-use community, New Tampa'),('Westchase','Hillsborough','1986','Built out','Residential and commercial, northwest Hillsborough'),('Carillon','Pinellas','1983','Built out','Office park, St. Petersburg Gateway'),('Lakewood Ranch','Manatee','1994','Active','Master-planned community, east Manatee'),('Wiregrass Ranch','Pasco','2005','Active','Mixed-use, Wesley Chapel'),('Connerton','Pasco','2000','Active','New town, Land O’ Lakes'),('Harbor Bluffs','Pinellas','1988','Essentially built out','Residential, Largo'),('Sunlake','Pasco','2004','Active','Residential, central Pasco')]
DRI = f"""
  {page_head('Developments of Regional Impact','Large developments that affect more than one county were reviewed by the Council under Florida’s DRI program from 1973 until the Legislature retired the process. The Council still holds the records and is the first call for many questions about them.',("Resources",None),("Developments of Regional Impact",None))}
  <div class="wrap dri-grid">
    <div>
      <h2>What a DRI Is</h2>
      <p>A Development of Regional Impact is a development that, because of its character, size or location, would have a substantial effect on the health, safety or welfare of residents of more than one county. Florida defined them in Chapter 380 of the Florida Statutes in 1972. Shopping centers, office parks, large residential communities, airports and ports all qualified once they crossed size thresholds.</p>
      <h2>The Council's Role, Then and Now</h2>
      <ul class="timeline">
        <li><b>1972</b>The Environmental Land and Water Management Act creates the DRI program and gives regional planning councils the job of reviewing them.</li>
        <li><b>1973 to 2015</b>The Council reviews every DRI proposed in the region, writes the regional impact assessment, and monitors development orders and annual reports.</li>
        <li><b>2015</b>The Legislature stops requiring DRI review for new developments. Existing DRIs continue under their approved development orders.</li>
        <li><b>2018</b>Remaining state DRI review duties move to the Department of Economic Opportunity, now FloridaCommerce.</li>
        <li><b>Today</b>The Council maintains the archive of regional reports, development orders and monitoring records for DRIs in the six counties, and answers questions from local governments, attorneys, developers and residents.</li>
      </ul>
      <p style="font-size:.9rem;color:var(--ink-2)">Dates to be confirmed against the Council's records and current statute.</p>
      <h2>What You Can Still Get From Us</h2>
      <ul>
        <li>Regional impact assessments and Council recommendations for DRIs reviewed between 1973 and 2015.</li>
        <li>Copies of development orders, amendments and notices of proposed change the Council received.</li>
        <li>Annual and biennial monitoring reports filed with the Council.</li>
        <li>Maps of DRI boundaries, available in the GeoHub.</li>
        <li>Help figuring out whether a property is inside a DRI and which local government holds the current development order.</li>
      </ul>
    </div>
    <aside class="aside">
      <h2>Look Up a DRI</h2>
      <p>FloridaCommerce keeps the statewide database of DRIs, development orders and notices of proposed change.</p>
      <a class="btn btn-dark" href="https://flcom.my.salesforce-sites.com/drinew">Search the State DRI Database {EXT}</a>
      <hr>
      <h2>Request Council Records</h2>
      <p>Tell us the DRI name or address and what you need. Most archive requests are filled within five business days.</p>
      <a class="btn btn-outline" href="#">Request DRI Records</a>
    </aside>
  </div>
  <section class="band archive" aria-labelledby="arch-h" style="margin-top:3rem"><div class="wrap">
    <div class="sec-head"><div><h2 id="arch-h">DRIs in the Tampa Bay Region</h2><p>The Council's archive, searchable by name and county. Example entries shown; the full list has several hundred.</p></div></div>
    <div class="atools"><label class="visually-hidden" for="dq">Search DRIs</label><input id="dq" type="search" placeholder="Search by name"><label class="visually-hidden" for="dc">County</label><select id="dc"><option value="">All counties</option><option>Citrus</option><option>Hernando</option><option>Hillsborough</option><option>Manatee</option><option>Pasco</option><option>Pinellas</option></select></div>
    <table class="atable"><thead><tr><th>DRI</th><th>County</th><th>First approved</th><th>Status</th><th>Description</th></tr></thead><tbody>
      {''.join(f'<tr data-county="{c}"><td><a href="#">{n}</a></td><td>{c}</td><td>{y}</td><td>{st}</td><td>{d}</td></tr>' for n,c,y,st,d in DRIS)}
    </tbody></table>
    <p style="font-size:.85rem;color:var(--ink-2);margin:.75rem 0 0">Example entries drawn from well-known DRIs; details to be verified against the archive before publishing.</p>
  </div></section>
"""
DRI_SCRIPT = r"""<script>
  const dq=document.getElementById('dq'), dc=document.getElementById('dc');
  function fd(){ const t=dq.value.trim().toLowerCase(); document.querySelectorAll('.atable tbody tr').forEach(r=>{ r.hidden=!((!dc.value||r.dataset.county===dc.value)&&(!t||r.textContent.toLowerCase().includes(t))); }); }
  [dq,dc].forEach(el=>el.addEventListener('input',fd));
</script>"""
DRI_SUB = [('Regional Information Center','information-center.html',False),('Vital Signs','vital-signs.html',False),('Document Library','#',False),('Meeting Materials','#',False),('Maps and GIS Data','#',False),('DRI Records','dri.html',True),('Resource Hubs','#',False)]
(OUT/'dri.html').write_text(page('Developments of Regional Impact | TBRPC Concept B', 'Concept B, DRI page: answers the common DRI question and links to FloridaCommerce’s lookup. History dates and example DRIs to be verified.', DRI_CSS, DRI+DRI_SCRIPT, '', DRI_SUB))

# ============================================================ ABOUT (WHO WE ARE)
AB_CSS = PAGE_HEAD_CSS + r"""
  .intro-grid{display:grid;grid-template-columns:1.2fr 1fr;gap:3rem;align-items:center}
  .intro-grid img{border-radius:8px;width:100%;aspect-ratio:4/3;object-fit:cover}
  .intro-grid p{font-size:1.1rem;color:var(--ink-2);max-width:40em}
  @media (max-width:860px){.intro-grid{grid-template-columns:1fr}}
  .nums{background:var(--night);color:#fff}
  .nums ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:1.5rem}
  .nums b{display:block;font-size:2.4rem;font-weight:700;line-height:1;letter-spacing:-.02em}
  .nums span{display:block;color:#C9D9DE;margin-top:.4rem;font-size:.95rem}
  .nums li{border-top:3px solid var(--sun);padding-top:.75rem}
  @media (max-width:900px){.nums ul{grid-template-columns:repeat(2,1fr)}}
  .works{display:grid;grid-template-columns:repeat(4,1fr);gap:0;list-style:none;margin:0;padding:0}
  .works li{padding:1.25rem 1.25rem 1.25rem 0;border-top:3px solid var(--sun);position:relative}
  .works li+li{padding-left:1.25rem}
  .works li+li::before{content:"";position:absolute;left:-8px;top:-3px;width:14px;height:14px;background:var(--sun);clip-path:polygon(0 0,100% 50%,0 100%)}
  .works b{display:block;color:var(--night);font-size:1.1rem;margin-bottom:.3rem}
  .works p{margin:0;color:var(--ink-2);font-size:.95rem}
  .works a{display:inline-block;margin-top:.5rem;font-weight:600}
  @media (max-width:860px){.works{grid-template-columns:1fr 1fr}}
  @media (max-width:540px){.works{grid-template-columns:1fr}}
  .hist{background:var(--mist)}
  .hist .timeline{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 3rem}
  .hist .timeline li{display:grid;grid-template-columns:70px 1fr;gap:1rem;padding:.8rem 0;border-bottom:1px solid var(--line)}
  .hist .timeline b{color:var(--night);font-size:1.2rem;font-weight:800}
  .hist .timeline span{color:var(--ink-2)}
  @media (max-width:760px){.hist .timeline{grid-template-columns:1fr}}
  .fund{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
  .seg{display:flex;height:28px;border-radius:4px;overflow:hidden;gap:2px;margin:1rem 0 .5rem}
  .seg span{display:grid;place-items:center;color:#fff;font-size:.8rem;font-weight:700;min-width:0}
  .seg-key{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:.3rem 1rem;font-size:.92rem}
  .seg-key li{display:flex;align-items:center;gap:.5rem}
  .seg-key i{width:12px;height:12px;border-radius:2px;display:inline-block}
  @media (max-width:760px){.fund{grid-template-columns:1fr}}
  .explore-more{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
  .explore-more a{display:block;padding:1.1rem 1.2rem;border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--ink);min-height:110px}
  .explore-more a:hover{border-color:var(--teal)}
  .explore-more b{display:block;color:var(--night);margin-bottom:.25rem}
  .explore-more span{font-size:.92rem;color:var(--ink-2)}
  @media (max-width:860px){.explore-more{grid-template-columns:1fr 1fr}}
"""
HIST=[('1962','The counties and cities of Tampa Bay create the Council, one of the first regional planning agencies in Florida.'),('1972','Florida’s Environmental Land and Water Management Act assigns regional planning councils the review of Developments of Regional Impact.'),('1978','The regional emergency management program begins; the Council later becomes home to the Local Emergency Planning Committee.'),('1985','The Agency on Bay Management is instituted as the first management entity for Tampa Bay.'),('1993','The first Future of the Region Awards recognize projects that make the region better.'),('2018','The Tampa Bay Regional Resiliency Coalition forms; the first Regional Resiliency Leadership Summit follows. (Years to be confirmed.)'),('2024','Hurricanes Debby, Helene and Milton test the region; the Council coordinates recovery debriefs and grant support.'),('2025','The Council adopts its Initiatives Plan 2025–2029.')]
ABOUT = f"""
  {page_head('Who We Are','The Tampa Bay Regional Planning Council is a public agency created by, governed by and working for the counties and cities of the Tampa Bay region. It exists so the region can plan as one.',("About",None),("Who We Are",None))}
  <section class="band" style="padding-top:1rem" aria-label="Introduction"><div class="wrap intro-grid">
    <div><p>Storms, the economy, the bay and growth do not stop at county lines, so the region needs a place where its governments plan together. Since 1962 that place has been the Council. Elected officials from six counties and their cities direct its work; a staff of planners, emergency managers, economists, GIS analysts and designers carries it out.</p><p>The Council is one of Florida’s ten regional planning councils under Chapter 186, Florida Statutes, the federally designated Economic Development District for the region, and the home of the Tampa Bay Regional Resiliency Coalition, the Agency on Bay and Coastal Management and the Local Emergency Planning Committee.</p><p><a class="btn btn-dark" href="guides.html">What Guides Us</a></p></div>
    <img src="img/council.jpg" alt="Council members and staff in the Council chambers" width="900" height="594">
  </div></section>
  <section class="band nums" aria-label="By the numbers"><div class="wrap">
    <ul><li><b>6</b><span>Member counties</span></li><li><b>23</b><span>Member municipalities</span></li><li><b>1962</b><span>Year founded</span></li><li><b>3 + 3</b><span>Gubernatorial appointees and ex officio members</span></li><li><b>100+</b><span>Private-sector partners in the Regional Resiliency Coalition</span></li></ul>
  </div></section>
  <section class="band" aria-labelledby="works-h"><div class="wrap">
    <div class="sec-head"><div><h2 id="works-h">How the Council Works</h2><p>Four steps from a member’s vote to a finished project.</p></div></div>
    <ul class="works">
      <li><b>Members govern</b><p>Counties and cities appoint elected officials; the Governor appoints citizen members. Together they are the Council.</p><a href="members.html">Our Members</a></li>
      <li><b>The Council decides</b><p>Monthly public meetings set the work program, adopt plans and take regional positions. Committees do the detailed work.</p><a href="attend.html">Attend a Meeting</a></li>
      <li><b>Staff deliver</b><p>The Executive Director leads six program areas that carry out the work program and serve member requests.</p><a href="organization.html">Organization</a></li>
      <li><b>The region benefits</b><p>Plans, data, funding and projects that no single government could produce alone, shared with everyone.</p><a href="projects.html">Projects</a></li>
    </ul>
  </div></section>
  <section class="band hist" aria-labelledby="hist-h"><div class="wrap">
    <div class="sec-head"><h2 id="hist-h">Our History</h2></div>
    <ul class="timeline">{''.join(f'<li><b>{y}</b><span>{t}</span></li>' for y,t in HIST)}</ul>
  </div></section>
  <section class="band" aria-labelledby="fund-h"><div class="wrap fund">
    <div><h2 id="fund-h">How We Are Funded</h2><p style="color:var(--ink-2);margin-top:.75rem">Member dues cover the Council’s core operations. Most of its project work is paid for by federal and state grants and by contracts with member governments and partners, so the region gets far more planning than dues alone would buy.</p><p style="font-size:.9rem;color:var(--ink-2)">Shares shown are illustrative; see the adopted budget for actual figures.</p><p><a href="#">Annual Budget and Work Program</a></p></div>
    <div><div class="seg" role="img" aria-label="Illustrative funding shares: federal and state grants 58 percent, contracts 24 percent, member dues 15 percent, other 3 percent"><span style="flex:58;background:#185568">58%</span><span style="flex:24;background:#5C9DA5">24%</span><span style="flex:15;background:#E3A538;color:#15262C">15%</span><span style="flex:3;background:#9FB6BD"></span></div><ul class="seg-key"><li><i style="background:#185568"></i>Federal and state grants</li><li><i style="background:#5C9DA5"></i>Member and partner contracts</li><li><i style="background:#E3A538"></i>Member dues</li><li><i style="background:#9FB6BD"></i>Other (3%)</li></ul></div>
  </div></section>
  <section class="band" style="padding-top:0" aria-labelledby="more-h"><div class="wrap">
    <div class="sec-head"><h2 id="more-h">Learn More</h2></div>
    <ul class="explore-more">
      <li><a href="leadership.html"><b>Leadership</b><span>Officers, members and the Executive Director.</span></a></li>
      <li><a href="membership.html"><b>Membership Benefits</b><span>What member governments receive.</span></a></li>
      <li><a href="services.html"><b>Services</b><span>Everything the Council can do for you.</span></a></li>
      <li><a href="get-involved.html"><b>Get Involved</b><span>Meetings, committees, awards and careers.</span></a></li>
    </ul>
  </div></section>
"""
ABOUT_SUB2 = [(t,h,t=='Who We Are') for t,h in ABOUT_SUB]
ABOUT_SUB2[0]=('Who We Are','about.html',True)
(OUT/'about.html').write_text(page('Who We Are | TBRPC Concept B', 'Concept B, About page: modeled on naco.org/page/about-naco and leadership-governance. Numbers, history dates and funding shares are placeholders to confirm.', AB_CSS, ABOUT, '', ABOUT_SUB2))
print('built vital-signs + dri + about')
