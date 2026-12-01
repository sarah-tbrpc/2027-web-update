#!/usr/bin/env python3
"""Builds the Concept B prototype pages from shared header, menu and footer."""
import pathlib

OUT = pathlib.Path(__file__).parent

CSS = r'''
  :root{
    --night:#0E2229; --night-2:#163440; --teal:#185568; --teal-light:#5C9DA5; --teal-pale:#A9CBD1;
    --sun:#E3A538; --sun-deep:#C98A1E; --ink:#15262C; --ink-2:#4A5C62; --line:#D7E2E5; --paper:#FFFFFF; --mist:#F1F6F7;
    --sans:"Public Sans","Helvetica Neue",Arial,sans-serif;
    --max:1280px; --gutter:clamp(20px,4vw,56px); --radius:8px;
    --focus:0 0 0 3px #fff,0 0 0 6px var(--sun);
  }
  *,*::before,*::after{box-sizing:border-box}
  @media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
  body{margin:0;font-family:var(--sans);font-size:1.0625rem;line-height:1.6;color:var(--ink);background:var(--paper)}
  img{max-width:100%;height:auto;display:block}
  a{color:var(--teal);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1.5px}
  :focus-visible{outline:none;box-shadow:var(--focus);border-radius:4px}
  h1,h2,h3{margin:0;line-height:1.1;letter-spacing:-.015em;text-wrap:balance}
  h1{font-size:clamp(2.4rem,5.4vw,4.4rem);font-weight:800;color:#fff}
  h2{font-size:clamp(1.7rem,3vw,2.5rem);font-weight:800;color:var(--night)}
  h3{font-size:1.2rem;font-weight:700;line-height:1.3}
  p{margin:0 0 1em}
  .wrap{max-width:var(--max);margin:0 auto;padding:0 var(--gutter)}
  .skip{position:absolute;left:var(--gutter);top:-100px;background:var(--sun);color:var(--ink);padding:.75rem 1rem;z-index:200;font-weight:700;text-decoration:none}
  .skip:focus{top:12px}
  .btn{display:inline-flex;align-items:center;gap:.5rem;min-height:48px;padding:.65rem 1.3rem;font:700 1rem/1.2 var(--sans);text-decoration:none;border-radius:999px;border:2px solid transparent;cursor:pointer}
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
  .bar{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:1rem;min-height:76px}
  .bar-left{display:flex;align-items:center;gap:.75rem}
  .bar-right{display:flex;align-items:center;justify-content:flex-end;gap:.25rem}
  .logo{display:flex;align-items:center;justify-self:center}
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
  .search input:focus{outline:none}
  .search:focus-within{box-shadow:var(--focus)}
  .search button{width:40px;height:40px;border:0;background:transparent;color:#fff;border-radius:50%;display:grid;place-items:center;cursor:pointer}
  .search button:hover{background:rgba(255,255,255,.12)}
  .search svg{width:20px;height:20px}
  .top-links{display:flex;gap:.25rem;position:relative}
  .top-links a,.top-links button{color:#fff;text-decoration:none;font:600 1rem var(--sans);padding:.75rem .85rem;border-radius:999px;background:none;border:0;cursor:pointer;display:inline-flex;align-items:center;gap:.4rem;white-space:nowrap}
  .top-links a:hover,.top-links button:hover,.top-links button[aria-expanded="true"]{background:rgba(255,255,255,.12)}
  .top-links a[aria-current="page"]{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:2px}
  .top-links svg{width:12px;height:12px}
  .drop{position:absolute;right:0;top:calc(100% + 8px);background:var(--night);color:#fff;border-radius:var(--radius);min-width:300px;padding:1.25rem 1.5rem 1.5rem;display:none;box-shadow:0 14px 34px rgba(0,0,0,.4);border:1px solid rgba(255,255,255,.12)}
  .drop[data-open="true"]{display:block}
  .drop .drop-title{display:flex;align-items:center;gap:.6rem;font-size:1.3rem;font-weight:800;color:#fff;margin-bottom:.75rem;text-decoration:none;letter-spacing:-.01em}
  .drop .drop-title:hover{color:var(--sun)}
  .drop .arrow{width:24px;height:24px;border-radius:50%;background:var(--sun);color:var(--ink);display:inline-grid;place-items:center;flex:none}
  .drop .arrow svg{width:12px;height:12px}
  .drop ul{list-style:none;margin:0;padding:0}
  .drop li a{display:block;color:#fff;font-weight:500;padding:.45rem 0;text-decoration:none}
  .drop li a:hover{text-decoration:underline;text-decoration-color:var(--sun)}
  @media (max-width:1100px){.search input{width:120px}}
  @media (max-width:900px){.bar{grid-template-columns:auto 1fr auto}.bar-left{order:0}.logo{order:1}.top-links{display:none}.search{order:2;padding:0;background:transparent;border:0;justify-self:end}.search input{display:none}}

  .dd{position:relative}
  .top-links button[aria-current="page"],.top-links button[aria-current="page"]:hover{text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:2px}
  .subnav{background:var(--night-2);border-top:1px solid rgba(255,255,255,.1)}
  .subnav ul{list-style:none;margin:0;padding:0 var(--gutter);display:flex;justify-content:center;gap:.25rem;overflow-x:auto;scrollbar-width:none}
  .subnav a{display:block;color:#fff;text-decoration:none;font-weight:700;font-size:.95rem;padding:.9rem .8rem;white-space:nowrap;border-bottom:3px solid transparent}
  .subnav a:hover{color:var(--sun)}
  .subnav a[aria-current="page"]{border-bottom-color:var(--sun)}
  @media (max-width:900px){.subnav ul{justify-content:flex-start}}

  /* ---------- Explore menu ---------- */
  .mega{display:none;background:var(--night);color:#fff;border-top:1px solid rgba(255,255,255,.12);position:absolute;left:0;right:0;top:100%;max-height:calc(100vh - 76px);overflow:auto;box-shadow:0 30px 60px rgba(0,0,0,.45)}
  .mega[data-open="true"]{display:block}
  .mega .wrap{display:grid;grid-template-columns:250px minmax(0,1fr);gap:3rem;padding-top:2rem;padding-bottom:2.5rem}
  .sections{list-style:none;margin:0;padding:0;border-right:1px solid rgba(255,255,255,.18)}
  .sections button,.sections a{display:block;width:100%;text-align:left;background:none;border:0;color:#fff;font:500 1.05rem/1.3 var(--sans);padding:.55rem 1rem .55rem 0;cursor:pointer;text-decoration:none}
  .sections button[aria-selected="true"],.sections button:hover,.sections a:hover{color:var(--sun)}
  .sections button[aria-selected="true"]{font-weight:700;text-decoration:underline;text-decoration-color:var(--sun);text-underline-offset:6px;text-decoration-thickness:2px}
  .sections .lang{margin-top:.75rem;padding-top:.75rem;border-top:1px solid rgba(255,255,255,.18)}
  .panel{display:none}
  .panel[data-active="true"]{display:block}
  .back{display:none}
  .label{font-size:.8rem;font-weight:700;color:var(--teal-pale);margin:0 0 1rem;letter-spacing:.04em;text-transform:uppercase}
  .panel-grid{display:grid;grid-template-columns:minmax(0,1fr) 400px;gap:4rem;align-items:start}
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

  /* ---------- Footer ---------- */
  footer{background:#071820;color:#C7D7DC;font-size:.95rem}
  footer a{color:#fff}
  footer .wrap{padding-top:3rem;padding-bottom:2rem}
  .foot-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:2.5rem}
  footer h2{font-size:1rem;font-weight:700;color:#fff;margin-bottom:.75rem;letter-spacing:0}
  footer ul{list-style:none;margin:0;padding:0}
  footer li{padding:.25rem 0}
  footer address{font-style:normal;line-height:1.6}
  .legal{border-top:1px solid #1F3A45;margin-top:2.5rem;padding-top:1.25rem;font-size:.85rem;color:#9FB6BD;line-height:1.55}
  @media (max-width:900px){.foot-grid{grid-template-columns:1fr 1fr}}
  @media (max-width:560px){.foot-grid{grid-template-columns:1fr}}

  /* ---------- Shared page pieces ---------- */
  .page-hero{position:relative;min-height:min(52vh,460px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .page-hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
  .page-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.2) 0%,rgba(14,34,41,.9) 100%)}
  .page-hero .wrap{position:relative;z-index:2;padding-top:5rem;padding-bottom:2.5rem;width:100%}
  .page-hero h1{font-size:clamp(2.2rem,4.5vw,3.6rem)}
  .page-hero p{font-size:clamp(1.05rem,1.4vw,1.25rem);max-width:40em;color:#E6EEF0;margin:1rem 0 0}
  .crumbs{font-size:.9rem;color:#C7D7DC;margin-bottom:.75rem}
  .crumbs a{color:#fff}
  .scroller{display:flex;gap:1rem;overflow-x:auto;scroll-snap-type:x mandatory;padding:.25rem 0 1rem;scrollbar-width:thin;scrollbar-color:var(--teal-light) transparent}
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
 ('council','Council and Committees',['Meeting Calendar','Agendas and Meeting Materials','Meeting Recordings','Council Members and Leadership','Agency on Bay and Coastal Management','Regional Resiliency Coalition','Local Emergency Planning Committee','Stormwater Education and Training Committee','Courtney Campbell Scenic Highway'],
  [('council.jpg','Meeting','Council Meeting: Monday, December 14 at 10:00 am','Agenda posted December 7'),('img9079.jpg','Award','TBRPC Honored With 2026 Impact Award From NADO','November 23, 2026')]),
 ('resources','Resources',['Regional Information Center','Document Library','Meeting Materials Library','Hurricane Resource Hub','Disaster Recovery Hub','Red Tide Resource Hub','Resilient Shorelines Resource Hub','Data Center Resource Hub','Bay Soundings'],
  [('cover-baysoundings.jpg','Magazine','Bay Soundings: News From the Tampa Bay Estuary','Quarterly'),('cover-initiatives.jpg','Plan','TBRPC Initiatives Plan 2025–2029','April 17, 2025')]),
 ('about','About TBRPC',['Who We Are','Council Members and Leadership','Staff Directory','Get Involved','Careers','Requests for Proposals','Reserve the Council Chambers','Accessibility Statement','Contact'],
  [('plant-park.jpg','About','Who We Are and What We Do for the Region','Since 1962'),('summit-collage.jpg','Event','Future of the Region Awards: Nominations Open in January','Annual')]),
]

def subnav(items):
    lis=''.join(f'<li><a href="{h}"{" aria-current=\"page\"" if c else ""}>{t}</a></li>' for t,h,c in items)
    return f'<nav class="subnav" aria-label="Section"><ul>{lis}</ul></nav>'

def feat_item(img, kind, title, meta):
    return f'<li><img src="img/{img}" alt="" width="700" height="438"><div><span class="kind">{kind}</span><h3><a href="#">{title}</a></h3><span class="meta">{meta}</span></div></li>'

def panel(key, title, links, feats):
    lis = ''.join(f'<li><a href="#">{l}{SVG_ARROW}</a></li>' for l in links)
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
  <div class="wrap bar">
    <div class="bar-left">
      <button class="explore" type="button" aria-expanded="false" aria-controls="mega">Explore <span class="plus" aria-hidden="true"></span></button>
      <form class="search" role="search" onsubmit="event.preventDefault()">
        <label class="visually-hidden" for="q">Search the site</label>
        <input id="q" type="search" placeholder="Search">
        <button type="submit" aria-label="Search"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button>
      </form>
    </div>
    <a class="logo" href="index.html" aria-label="Tampa Bay Regional Planning Council home"><img src="logo-horizontal-white.png" alt="" width="720" height="126"></a>
    <nav class="top-links bar-right" aria-label="Quick links">
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-news"{cur('news')}>News and Events {SVG_CHEV}</button>
      <div class="drop" id="drop-news"><a class="drop-title" href="news.html">News and Events <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="news.html">News Releases</a></li><li><a href="#">Council Newsletter</a></li><li><a href="#">Events and Meetings Calendar</a></li><li><a href="information-center.html">Meeting Recordings</a></li><li><a href="#">Regional Resiliency Summit</a></li><li><a href="#">Future of the Region Awards</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="#">Subscribe to Email Updates</a></li></ul></div></div>
      <div class="dd"><button type="button" aria-expanded="false" aria-controls="drop-tools"{cur('tools')}>Planning Tools {SVG_CHEV}</button>
      <div class="drop" id="drop-tools"><a class="drop-title" href="tools.html">Planning Tools <span class="arrow">{SVG_ARROW}</span></a><ul><li><a href="tools.html">Maps and Apps</a></li><li><a href="tools.html">3D and Augmented Reality</a></li><li><a href="tools.html">StoryMaps</a></li><li><a href="tools.html">Dashboards and Data</a></li><li><a href="tools.html">Videos</a></li><li><a href="tools.html">Photo Library</a></li></ul></div></div>
      <a href="information-center.html"{cur('ric')}>Information Center</a>
    </nav>
  </div>
  <nav class="mega" id="mega" aria-label="Explore">
    <div class="wrap">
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

FOOTER = '''<footer>
  <div class="wrap">
    <div class="foot-grid">
      <div><img src="logo-horizontal-white.png" alt="Tampa Bay Regional Planning Council" width="260" height="46" style="width:260px"><address style="margin-top:1rem">4000 Gateway Centre Blvd., Suite 100<br>Pinellas Park, Florida 33782<br>727-570-5151<br><a href="#">info@tbrpc.org</a></address></div>
      <div><h2>About</h2><ul><li><a href="#">Who We Are</a></li><li><a href="#">Council Members</a></li><li><a href="#">Staff Directory</a></li><li><a href="get-involved.html">Get Involved</a></li><li><a href="#">Careers</a></li><li><a href="#">Requests for Proposals</a></li></ul></div>
      <div><h2>Visit</h2><ul><li><a href="#">Meeting Calendar</a></li><li><a href="information-center.html">Regional Information Center</a></li><li><a href="#">Document Library</a></li><li><a href="#">Open Data and Maps</a></li><li><a href="#">Reserve the Council Chambers</a></li><li><a href="#">Public Records Requests</a></li></ul></div>
      <div><h2>Follow</h2><ul><li><a href="#">Email Updates</a></li><li><a href="#">LinkedIn</a></li><li><a href="#">Facebook</a></li><li><a href="#">YouTube</a></li><li><a href="#">Instagram</a></li></ul></div>
    </div>
    <div class="legal">
      <p><a href="#">Accessibility Statement</a> · <a href="#">Non-Discrimination and Civil Rights</a> · <a href="#">Privacy</a> · <a href="#">Sitemap</a></p>
      <p>Under Florida law, email addresses are public records. If you do not want your email address released in response to a public records request, do not send electronic mail to this entity. Instead, contact this office by phone or in writing.</p>
      <p>© 2026 Tampa Bay Regional Planning Council.</p>
    </div>
  </div>
</footer>'''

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
<link href="https://fonts.googleapis.com/css2?family=Public+Sans:ital,wght@0,400;0,500;0,600;0,700;0,800;1,400&display=swap" rel="stylesheet">
<style>{CSS}{body_css}</style>
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<div class="concept-note"><div class="wrap">{note}</div></div>
{header(current, subnav_items)}
<main id="main">
{body}
</main>
{FOOTER}
{SCRIPT}
</body>
</html>'''

# ============================================================ HOME
HOME_CSS = r'''
  .hero{position:relative;min-height:min(78vh,720px);display:flex;align-items:flex-end;color:#fff;background:var(--night)}
  .hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 40%}
  .hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,34,41,.15) 0%,rgba(14,34,41,.25) 45%,rgba(14,34,41,.88) 100%)}
  .hero .wrap{position:relative;z-index:2;padding-top:6rem;padding-bottom:3rem;width:100%}
  .hero p{font-size:clamp(1.1rem,1.5vw,1.3rem);max-width:38em;color:#E6EEF0;margin:1.25rem 0 1.5rem}
  .hero .cta{display:flex;gap:.75rem;flex-wrap:wrap}
  .credit{position:absolute;right:var(--gutter);bottom:.6rem;font-size:.75rem;color:#B9CDD3;z-index:2}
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
    <div class="wrap">
      <h1 id="hero-h">One Region.<br>Six Counties.<br>A Plan for What Comes Next.</h1>
      <p>The Tampa Bay Regional Planning Council brings local governments together to prepare for storms and sea level rise, grow the economy, protect the bay, and plan the region's future as one.</p>
      <div class="cta"><a class="btn btn-sun" href="#topics">Explore Our Work</a><a class="btn btn-ghost" href="#meet-h">Upcoming Meetings</a></div>
    </div>
    <span class="credit">Sunshine Skyway Bridge</span>
  </section>

  <section class="featured" aria-label="Featured">
    <div class="wrap">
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
  .ric-head{padding:3.5rem 0 1.5rem}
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
  .row{padding:2.25rem 0 .5rem}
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
  .req{border-top:1px solid rgba(255,255,255,.15);margin-top:3rem;padding:2.5rem 0 3.5rem}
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
RIC = f'''
  <div class="wrap ric-head">
    <p class="crumbs"><a href="index.html">Home</a> › Regional Information Center</p>
    <h1>Regional Information Center</h1>
    <p>Meeting recordings, reports, maps and resource hubs from across the Council's work, organized by topic. Everything here is public.</p>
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
  .intro{padding:3rem 0 1rem}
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
        {way('council.jpg','Attend a Council Meeting','Council meets the second Monday of the month in Pinellas Park and online. No registration needed.')}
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
        <div class="cta"><a class="btn btn-sun" href="#">Apply for a Gubernatorial Appointment</a><a class="btn btn-ghost" href="#">Meet the Current Members</a></div>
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
  .tools-head{padding:3.5rem 0 2rem;display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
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
NEWS_SUB = [('News Releases','news.html',True),('Council Newsletter','#',False),('Events Calendar','#',False),('Meeting Recordings','information-center.html',False),('Resiliency Summit','#',False),('Future of the Region Awards','#',False),('Media Resources','#',False),('Subscribe','#',False)]
TOOLS_SUB = [('Maps and Apps','tools.html',True),('3D and Augmented Reality','#',False),('StoryMaps','#',False),('Dashboards and Data','#',False),('Videos','#',False),('Photo Library','#',False)]
(OUT/'news.html').write_text(page('News and Events | TBRPC Concept B', NOTE_NEWS, NEWS_CSS, NEWS, 'news', NEWS_SUB))
(OUT/'tools.html').write_text(page('Planning Tools and Visualizations | TBRPC Concept B', NOTE_TOOLS, TOOLS_CSS, TOOLS, 'tools', TOOLS_SUB))
print('built news + tools')

