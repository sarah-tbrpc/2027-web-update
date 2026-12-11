#!/usr/bin/env python3
"""Single Project template: one HTML widget that lays out every Recent Projects post.

Put dist/project-template.html in one HTML widget ABOVE the Post Content widget in the Elementor
"Single Project" theme template (Display Conditions: Posts in category Recent Projects). Delete the
template's other widgets (title, breadcrumbs, post navigation, related posts): this widget draws them.

Staff never touch the template. They write the post in the WordPress editor and the widget formats it:
  * Featured image and post title       -> the banner
  * Tags (status, program, county)      -> the status badge, breadcrumb, and the Status / Program / Area rows
  * First paragraph                     -> the large summary line
  * Buttons block                       -> the round buttons under the summary
  * Quote block                         -> the highlighted award / callout line
  * Headings, paragraphs, lists, images -> the main column, in the site's styles
  * A heading "Project Details" and everything after it -> the sidebar:
        a list of "Label: value" lines  -> detail rows (Area: overrides the tag-based area)
        a list of links                 -> download rows with a file icon
        any other heading or paragraph  -> sidebar text (e.g. Contact)
Posts that still carry the older pasted block (#tbx-post) keep that layout; only the banner and the
footer parts are added.

Previous / next and Related Projects come from the Recent Projects category through the WordPress REST API.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

CFG = {
    'api': 'https://tbrpc.org/wp-json/wp/v2/',
    'category': 123,
    'projects': '/projects/',
    'library': '/document-library/',
    'request': '/about/services/request-assistance/',
    # "For Members" box under Project Details: a "For Members" section in the post replaces this text; otherwise the first program's text is used
    'why': {
        'Resiliency Planning': 'Member governments can use this work in their own comprehensive plans, vulnerability assessments, and grant applications. Council staff can help adapt the methods and data for your community.',
        'Emergency Management': 'Member governments can build on these plans, guides, and exercises in their own emergency programs. Council staff can help tailor the work to your agency.',
        'Environmental Planning': 'Member governments can use these findings to guide local decisions on water quality, habitat, and stormwater. Council staff can help apply the data to your community.',
        'Economic Development': 'Member governments can use this analysis to support local economic development and funding requests. Council staff can run similar studies for your community.',
        'Data & Technology': 'Member governments can get maps, 3D models, and visualization tools like these for their own projects. Council staff can scope similar work for your community.',
        '': 'Member governments can build on this work in their own communities. Council staff can help scope similar work for you.',
    },
    'services': '/about/services/',
    # [label, tag slug, badge class]; a post with none of these is Completed
    'status': [['Upcoming', 'upcoming-project', 'upcoming'], ['In Progress', 'active-project', 'active'],
               ['Ongoing', 'ongoing-project', 'ongoing'], ['Completed', 'completed-project', 'done']],
    # [name, tag slugs, tag ids, program page]; order matches the site menu
    'programs': [
        ['Resiliency Planning', ['resiliency-planning-projects', 'resiliency-planning'], [423, 96], '/about/services/resiliency-planning/'],
        ['Emergency Management', ['emergency-preparedness-projects', 'emergency-preparedness'], [421, 99], '/about/services/emergency-management/'],
        ['Environmental Planning', ['environmental-planning-projects', 'environmental-planning'], [422, 97], '/about/services/environmental-planning/'],
        ['Economic Development', ['economic-development-projects', 'economic-development'], [420, 98], '/about/services/economic-development/'],
        ['Data & Technology', ['data-technology-projects', 'civic-technology-projects', 'gis'], [479, 461, 433], '/about/services/civic-technology/'],
    ],
    'counties': {'Citrus': 'citrus', 'Hernando': 'hernando', 'Hillsborough': 'hillsborough', 'Manatee': 'manatee',
                 'Pasco': 'pasco', 'Pinellas': 'pinellas'},
    'region_tag': 'region-wide',
    'outside_tag': 'outside-region',
    # posts built as full pages keep their own full-width layout (no sidebar, no restyling)
    'wide_tag': 'full-width-layout',
    'wide_widgets': '.elementor-widget-n-tabs,.elementor-widget-flip-box,.elementor-widget-image-box,.elementor-widget-icon-box,.elementor-widget-toggle,h1',
    # "More from <program>" mixes every kind of post that shares the program tags, labeled by category
    'types': {'123': 'Project', '144': 'Press Release', '440': 'Award', '124': 'Event', '150': 'News', '95': 'Update'},
    'skip_categories': [147, 1],   # Newsletters, Uncategorized
    # tag ids, for the cards (the REST API gives ids, not slugs)
    'ids': {'status': {'467': ['In Progress', 'active'], '468': ['Ongoing', 'ongoing']},
            'counties': {'Citrus': 474, 'Hernando': 477, 'Hillsborough': 471, 'Manatee': 473, 'Pasco': 469, 'Pinellas': 470},
            'region': 472, 'outside': 476},
}

CSS = r"""
#tbx-single{--n:#0E2229;--hd:#18596B;--t:#18596B;--ink:#1F2D33;--ink2:#4A5A60;--line:#D6E1E4;--sun:#E59642;--soft:#F3F7F8;
  --sans:"Public Sans","Helvetica Neue",Arial,sans-serif;--serif:"Merriweather",Georgia,serif;--px:20px;
  font-family:var(--sans);color:var(--ink);font-size:17px;line-height:1.6;text-align:left}
@media(min-width:768px){#tbx-single{--px:5vw}}
#tbx-single *,#tbx-single *::before,#tbx-single *::after{box-sizing:border-box}
#tbx-single [hidden]{display:none!important}
#tbx-single .sg-in{max-width:calc(1221px + 2*var(--px));margin:0 auto;padding:0 var(--px)}
/* links in the post's own content keep the site's link style (no added underline); only the sidebar's links are restyled */
#tbx-single .sg-aside a{color:var(--t);text-decoration:underline;text-underline-offset:3px}
#tbx-single .sg-aside a:hover{color:var(--n)}
#tbx-single a:focus-visible,#tbx-single button:focus-visible{outline:3px solid var(--sun);outline-offset:2px;border-radius:3px}
/* banner */
#tbx-single .sg-hero{position:relative;display:flex;align-items:flex-end;min-height:420px;background:linear-gradient(180deg,#185568 0%,#0E2229 100%);color:#fff;overflow:hidden}
#tbx-single .sg-bg{position:absolute;inset:0;background-size:cover;background-position:center}
#tbx-single .sg-hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#185568 0%,rgba(24,85,104,.5) 16%,rgba(22,70,86,.22) 42%,rgba(14,34,41,.55) 70%,rgba(14,34,41,.85) 100%)} /* starts at the header color, so the header blends into the banner */
#tbx-single .sg-hero .sg-in{position:relative;z-index:1;width:100%;padding-top:3rem;padding-bottom:clamp(1.75rem,3.5vw,3rem)}
#tbx-single .sg-crumbs{display:flex;flex-wrap:wrap;align-items:center;gap:.2rem .5rem;margin:0 0 .9rem;font:700 .78rem/1.3 var(--sans);letter-spacing:.08em;text-transform:uppercase}
#tbx-single .sg-crumbs a{color:#fff;opacity:.85;text-decoration:none}
#tbx-single .sg-crumbs a:hover{opacity:1;text-decoration:underline;color:#fff}
#tbx-single .sg-crumbs span{opacity:.55}
#tbx-single .sg-hero h1{margin:0;max-width:1221px;font:900 clamp(1.75rem,3.6vw,3rem)/1.12 var(--serif)!important;color:#fff!important;letter-spacing:normal;text-transform:none;text-wrap:pretty;text-shadow:0 1px 12px rgba(0,0,0,.25)}
#tbx-single .sg-meta{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem .9rem;margin:1rem 0 0;font-size:.95rem;color:rgba(255,255,255,.92)}
#tbx-single .sg-st{display:inline-block;padding:.25rem .6rem;border-radius:5px;font:800 .7rem/1.2 var(--sans);letter-spacing:.07em;text-transform:uppercase;background:#fff;color:var(--n);border:1px solid #fff}
#tbx-single .sg-st.active{background:#E59642;border-color:#E59642}
#tbx-single .sg-st.upcoming{background:#18596B;color:#fff;border-color:#fff}
#tbx-single .sg-st.ongoing{background:transparent;color:#fff;border-color:#fff}
#tbx-single .sg-aside .sg-st.ongoing{color:var(--hd);border-color:var(--hd)}
#tbx-single .sg-aside .sg-st.done,#tbx-single .sg-aside .sg-st.upcoming{border-color:var(--line)}
@media(max-width:767px){#tbx-single .sg-hero{min-height:300px}}
/* body */
#tbx-single .sg-body{padding:clamp(2rem,3.5vw,3.125rem) 0 clamp(2.5rem,5vw,4rem)}
#tbx-single .sg-grid{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(2rem,4vw,4rem);align-items:start}
#tbx-single.no-aside .sg-grid,#tbx-single.legacy .sg-grid{grid-template-columns:minmax(0,1fr)}
#tbx-single .sg-main>.elementor-widget-theme-post-content{margin:0!important;padding:0!important;width:100%!important;max-width:none!important}
#tbx-single .sg-main .elementor-widget-container{margin:0;padding:0}
#tbx-single .sg-main .e-con,#tbx-single .sg-main .e-con-inner{padding-left:0;padding-right:0}
#tbx-single .sg-main h2,#tbx-single .sg-main h3,#tbx-single .sg-main h4,#tbx-single .sg-main .elementor-heading-title{font-family:var(--serif)!important;font-weight:900!important;color:var(--hd)!important;letter-spacing:normal!important;text-transform:none!important;line-height:1.25!important;margin:2.25rem 0 .8rem!important}
#tbx-single .sg-main h2,#tbx-single .sg-main h2.elementor-heading-title{font-size:clamp(1.4rem,2.2vw,1.75rem)!important}
#tbx-single .sg-main h3,#tbx-single .sg-main h4,#tbx-single .sg-main h3.elementor-heading-title,#tbx-single .sg-main h4.elementor-heading-title{font-size:1.2rem!important}
#tbx-single .sg-main p,#tbx-single .sg-main li{font-size:17px;line-height:1.65;color:var(--ink)}
#tbx-single .sg-main p{margin:0 0 1rem}
#tbx-single .sg-main .sg-lede{font-size:1.2rem;line-height:1.6;color:var(--n);margin:0 0 1.5rem}
#tbx-single .sg-main ul:not(.elementor-icon-list-items){list-style:none;margin:0 0 1.5rem;padding:0}
#tbx-single .sg-main ul:not(.elementor-icon-list-items)>li{position:relative;padding:0 0 0 1.4rem;margin:0 0 .7rem}
#tbx-single .sg-main ul:not(.elementor-icon-list-items):not(.sg-res)>li::before{content:"";position:absolute;left:0;top:.62em;width:.55rem;height:.55rem;border-radius:50%;background:var(--sun)}
#tbx-single .sg-main ol{margin:0 0 1.5rem;padding:0 0 0 1.4rem}
#tbx-single .sg-main ol li{margin:0 0 .7rem;padding-left:.2rem}
#tbx-single .sg-main ol li::marker{color:var(--hd);font-weight:800}
#tbx-single .sg-main blockquote{display:flex;gap:.75rem;align-items:flex-start;margin:0 0 2rem;padding:.9rem 1.1rem;background:var(--soft);border:0;border-left:4px solid var(--sun);border-radius:6px;font-style:normal}
#tbx-single .sg-main blockquote::before{content:"";flex:none;width:22px;height:22px;margin-top:.15rem;background:var(--sun);-webkit-mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='9' r='6' fill='none' stroke='black' stroke-width='2'/%3E%3Cpath d='M8.5 14L7 22l5-3 5 3-1.5-8' fill='none' stroke='black' stroke-width='2' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat;mask:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Ccircle cx='12' cy='9' r='6' fill='none' stroke='black' stroke-width='2'/%3E%3Cpath d='M8.5 14L7 22l5-3 5 3-1.5-8' fill='none' stroke='black' stroke-width='2' stroke-linejoin='round'/%3E%3C/svg%3E") center/contain no-repeat}
#tbx-single .sg-main blockquote p{margin:0;font-weight:600;color:var(--n);font-size:1rem}
#tbx-single .sg-main blockquote cite{display:block;font-size:.85rem;color:var(--ink2);font-style:normal}
#tbx-single .sg-main .elementor-button{text-align:left}
#tbx-single .sg-main .elementor-button-content-wrapper{justify-content:flex-start}
#tbx-single .sg-main img{max-width:100%;height:auto;border-radius:8px}
#tbx-single .sg-main figure{margin:0 0 1.5rem}
#tbx-single .sg-main .wp-block-gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
#tbx-single .sg-main .wp-block-gallery figure{margin:0}
#tbx-single .sg-main .wp-block-gallery img{display:block;width:100%;height:auto;border-radius:8px}
#tbx-single .sg-main figcaption{font-size:.88rem;color:var(--ink2);margin-top:.4rem;text-align:left}
@media(max-width:600px){#tbx-single .sg-main .wp-block-gallery{grid-template-columns:1fr}}
#tbx-single .sg-main figcaption{font-size:.85rem;color:var(--ink2);margin-top:.4rem}
#tbx-single .sg-main iframe{max-width:100%}
#tbx-single .sg-main .wp-block-embed__wrapper{position:relative;aspect-ratio:16/9}
#tbx-single .sg-main .wp-block-embed__wrapper iframe{position:absolute;inset:0;width:100%;height:100%;border:0;border-radius:8px}
#tbx-single .sg-main table{width:100%;border-collapse:collapse;margin:0 0 1.5rem;font-size:.95rem}
#tbx-single .sg-main th,#tbx-single .sg-main td{border-bottom:1px solid var(--line);padding:.55rem .6rem;text-align:left;vertical-align:top}
#tbx-single .sg-main th{color:var(--n);font-weight:800}
#tbx-single .sg-main .wp-block-buttons{display:flex;flex-wrap:wrap;gap:.75rem;margin:0 0 2.5rem}
#tbx-single .sg-main .wp-block-button{margin:0}
#tbx-single .sg-main .wp-block-button__link,#tbx-single .sg-btn{display:inline-flex;align-items:center;gap:.5rem;min-height:46px;padding:.6rem 1.25rem;border-radius:999px;font:700 .95rem/1.2 var(--sans);text-decoration:none!important;background:var(--n);color:#fff!important;border:2px solid var(--n)}
#tbx-single .sg-main .wp-block-button__link:hover,#tbx-single .sg-btn:hover{background:var(--hd);border-color:var(--hd)}
#tbx-single .sg-main .wp-block-button+.wp-block-button .wp-block-button__link,#tbx-single .sg-main .is-style-outline .wp-block-button__link{background:#fff;color:var(--n)!important}
#tbx-single .sg-main .wp-block-button+.wp-block-button .wp-block-button__link:hover{background:var(--soft)}
#tbx-single .sg-main>.elementor-widget-theme-post-content>.elementor-widget-container>:first-child,#tbx-single .sg-main .sg-first{margin-top:0!important}
#tbx-single .sg-res{list-style:none!important;margin:.75rem 0 1.5rem!important;padding:0!important}
#tbx-single .sg-res li{border-top:1px solid var(--line);margin:0!important;padding:0!important}
#tbx-single .sg-res li:last-child{border-bottom:1px solid var(--line)}
#tbx-single .sg-res li::before,#tbx-single .sg-res li::marker{content:none}
#tbx-single .sg-res a,#tbx-single .sg-res li>span{display:flex;align-items:center;gap:.75rem;padding:.65rem 0;color:var(--n);text-decoration:none}
#tbx-single .sg-res a{font-weight:600}
#tbx-single .sg-res a:hover .t{text-decoration:underline}
#tbx-single .sg-res .t{flex:1}
#tbx-single .sg-res small{font-size:.82rem;font-weight:400;color:var(--ink2);max-width:40%;text-align:right}
@media(max-width:600px){#tbx-single .sg-res a{flex-wrap:wrap;row-gap:.2rem}#tbx-single .sg-res .t{flex:1 1 80%}#tbx-single .sg-res small{order:3;flex-basis:100%;max-width:none;text-align:left}}
#tbx-single .sg-res svg{width:14px;height:14px;flex:none;color:var(--hd)}
#tbx-single .cs-p{font-weight:600;color:var(--ink2);letter-spacing:0;text-transform:none}
#tbx-single .wp-block-button__link .tbd{color:#0E2229}
#tbx-single .tbd{background:#FFF1B8;color:inherit;box-shadow:0 0 0 2px #FFF1B8;border-radius:2px}
/* sidebar */
#tbx-single .sg-aside{font-size:.95rem;line-height:1.5}
#tbx-single .sg-box{background:var(--soft);border-radius:10px;padding:1.4rem 1.5rem;overflow:hidden}
#tbx-single .sg-box+.sg-box{margin-top:1.25rem}
#tbx-single .sg-aside h2,#tbx-single .sg-aside h3,#tbx-single .sg-aside h4,#tbx-single .sg-aside .elementor-heading-title{font:900 1.1rem/1.3 var(--serif)!important;color:var(--hd)!important;letter-spacing:normal!important;text-transform:none!important;margin:1.6rem 0 .75rem!important;padding-top:1.4rem;border-top:1px solid var(--line)}
#tbx-single .sg-box>h2:first-child{margin-top:0!important;padding-top:0;border-top:0}
#tbx-single .sg-aside{overflow:hidden}
/* Project Details: same look as the concept site's project pages (label | value rows) */
#tbx-single .sg-box>h2.sg-ah{display:inline-block;margin:0 0 1.25rem!important;padding:0 0 4px!important;border:0;border-bottom:3px solid #E59642;font-size:1.45rem!important;line-height:1.1!important;color:var(--hd)!important}
#tbx-single .sg-aside dl.sg-dlist{display:grid;grid-template-columns:auto minmax(0,1fr);align-items:baseline;gap:.8rem 1.1rem;margin:0}
#tbx-single .sg-aside dl.sg-dlist>div{display:contents}
#tbx-single .sg-aside dl.sg-dlist dt{font:400 .95rem/1.45 var(--sans);letter-spacing:0;text-transform:none;color:var(--ink2);margin:0}
#tbx-single .sg-aside dl.sg-dlist dd{font-size:.95rem;line-height:1.35}
#tbx-single .sg-aside dl.sg-dlist .sg-st{display:inline;padding:0;border-radius:0;font:600 .95rem/1.35 var(--sans);letter-spacing:0;text-transform:none;background:none;color:var(--n);border:0}
#tbx-single .sg-aside dl.sg-dlist .sg-st::before{content:"";display:inline-block;width:.55em;height:.55em;border-radius:50%;background:var(--hd);margin-right:.45em;vertical-align:.08em}
#tbx-single .sg-aside dl.sg-dlist .sg-st.active::before,#tbx-single .sg-aside dl.sg-dlist .sg-st.ongoing::before,#tbx-single .sg-aside dl.sg-dlist .sg-st.upcoming::before{background:#E3A538}
#tbx-single .sg-go{list-style:none;margin:1.3rem 0 0!important;padding:1.1rem 0 0!important;border-top:1px solid var(--line)}
#tbx-single .sg-go li{margin:0 0 .45rem!important}
#tbx-single .sg-aside .sg-go a{display:inline-flex;align-items:center;gap:.4rem;font-weight:700;text-decoration:none;color:var(--n)}
#tbx-single .sg-aside .sg-go a:hover{text-decoration:underline}
#tbx-single .sg-go svg{width:14px;height:14px;flex:none;color:#E3A538}
#tbx-single .sg-ask{margin:1.3rem 0 0!important;padding-top:1.1rem;border-top:1px solid var(--line);font-size:.92rem;color:var(--ink2)!important}
#tbx-single .sg-ask+.sg-req{margin-top:.7rem}
#tbx-single .sg-share{display:flex;align-items:center;gap:.5rem;margin-top:1rem;font-size:.8rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--ink2)}
#tbx-single .sg-share a,#tbx-single .sg-share button{display:inline-grid;place-items:center;width:34px;height:34px;padding:0;border-radius:50%;border:1.5px solid var(--line);background:#fff;color:var(--n)!important;cursor:pointer;text-decoration:none!important}
#tbx-single .sg-share a:hover,#tbx-single .sg-share button:hover{border-color:var(--n)}
#tbx-single .sg-share svg{width:15px;height:15px}
#tbx-single .sg-share .ok{font-size:.75rem;letter-spacing:0;text-transform:none;font-weight:600;color:var(--hd)}
#tbx-single .sg-aside dl{display:grid;gap:.75rem;margin:0}
#tbx-single .sg-aside dt{font:800 .72rem/1.2 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);margin:0 0 .2rem}
#tbx-single .sg-aside dd{margin:0;color:var(--n);font-weight:600}
#tbx-single .sg-aside p{margin:0 0 .75rem;color:var(--n)}
#tbx-single .sg-aside ul{list-style:none;margin:0 0 .75rem;padding:0}
#tbx-single .sg-aside ul li{margin:0 0 .4rem}
#tbx-single .sg-aside img{max-width:100%;height:auto;border-radius:6px}
#tbx-single .sg-aside .sg-who b,#tbx-single .sg-aside .sg-who strong{color:var(--n);font-weight:800}
#tbx-single .sg-dl li{border-top:1px solid var(--line);margin:0!important}
#tbx-single .sg-dl li:last-child{border-bottom:1px solid var(--line)}
#tbx-single .sg-dl a{display:grid;grid-template-columns:28px minmax(0,1fr);gap:.1rem .7rem;padding:.75rem 0;text-decoration:none;color:var(--n)}
#tbx-single .sg-dl svg{grid-row:1/span 2;width:24px;height:24px;color:var(--hd);margin-top:.1rem}
#tbx-single .sg-dl b{font-size:.95rem;line-height:1.35}
#tbx-single .sg-dl a:hover b{text-decoration:underline}
#tbx-single .sg-dl span{font-size:.82rem;color:var(--ink2)}
#tbx-single .sg-pg{display:block}#tbx-single .sg-pg+.sg-pg{margin-top:.15rem}
#tbx-single .sg-why p{margin:0 0 .75rem;color:var(--ink)}
#tbx-single .sg-why .sg-mb{font-weight:600;font-size:.92rem}
#tbx-single .sg-req{display:flex;align-items:center;justify-content:center;text-align:center;min-height:48px;padding-top:0!important;padding-bottom:0!important;line-height:1.2!important;width:100%;margin-top:1.25rem;background:#E3A538!important;border-color:#E3A538!important;color:#0E2229!important}
#tbx-single .sg-req:hover{background:#EDB650!important;border-color:#EDB650!important}
/* older posts with the pasted block */
#tbx-single.legacy #tbx-post{padding:0;max-width:none}
/* previous / next */
#tbx-single .sg-pn{border-top:1px solid var(--line)}
#tbx-single .sg-pn .sg-in{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem;padding-top:1.5rem;padding-bottom:1.5rem}
#tbx-single .sg-pn a{display:block;text-decoration:none;color:var(--n);max-width:28rem}
#tbx-single .sg-pn a.nx{justify-self:end;text-align:right}
#tbx-single .sg-pn small{display:flex;align-items:center;gap:.35rem;font:800 .72rem/1 var(--sans);letter-spacing:.08em;text-transform:uppercase;color:var(--ink2);margin-bottom:.3rem}
#tbx-single .sg-pn a.nx small{justify-content:flex-end}
#tbx-single .sg-pn small svg{width:10px;height:10px;flex:none;color:var(--sun);position:relative;top:-1px}
#tbx-single .sg-pn b{font:900 1rem/1.35 var(--serif)}
#tbx-single .sg-pn a:hover b{text-decoration:underline}
/* related projects: same cards as the Projects page */
#tbx-single .sg-more{background:var(--soft);padding:clamp(2.5rem,5vw,4rem) 0}
#tbx-single .sg-more h2{display:inline-block;font:900 clamp(22px,2.2vw,28px)/1.2 var(--serif)!important;color:var(--hd)!important;letter-spacing:normal;text-transform:none;padding:0 0 4px!important;line-height:1.1!important;border-bottom:4px solid #E59642;margin:0 0 2.5rem!important}
#tbx-single .sg-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1.1rem}
#tbx-single .sg-card{display:flex;flex-direction:column;height:100%;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff;color:inherit!important;text-decoration:none!important;transition:box-shadow .15s,border-color .15s,transform .15s}
#tbx-single .sg-card:hover,#tbx-single .sg-card:focus-visible{border-color:#B8CCD1;box-shadow:0 6px 18px rgba(14,34,41,.10);transform:translateY(-2px)}
#tbx-single .sg-card .im{position:relative;aspect-ratio:16/9;background:var(--soft);overflow:hidden}
#tbx-single .sg-card .im img{width:100%;height:100%;object-fit:cover;display:block;margin:0;border:0;border-radius:0}
#tbx-single .sg-card .cs{position:absolute;top:.6rem;left:.6rem;padding:.22rem .5rem;border-radius:5px;font:800 .66rem/1.2 var(--sans);letter-spacing:.07em;text-transform:uppercase;background:#fff;color:var(--n);box-shadow:0 1px 3px rgba(14,34,41,.25)}
#tbx-single .sg-card .cs.active{background:#E59642;color:#0E2229}
#tbx-single .sg-card .cs.ongoing{color:#18596B}
#tbx-single .sg-card .tx{display:flex;flex-direction:column;gap:.3rem;padding:.75rem .9rem .8rem;flex:1}
#tbx-single .sg-card .k{font:700 .7rem/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--t)}
#tbx-single .sg-card b{font:700 1.02rem/1.3 var(--sans);color:var(--n)}
#tbx-single .sg-card .co{margin-top:auto;padding-top:.35rem;font-size:.8rem;color:var(--ink2);display:flex;align-items:center;gap:.35rem}
#tbx-single .sg-card .co svg{width:12px;height:12px;flex:none;color:var(--sun)}
#tbx-single .sg-all-w{display:flex;justify-content:center;margin:2.5rem 0 0}
#tbx-single .sg-more{padding-top:3.5rem!important;padding-bottom:3.5rem!important}  /* same space at the top and bottom of the band */  /* same space above and below the Explore button, as on the Projects page */
#tbx-single .sg-all{display:inline-flex;align-items:center;min-height:42px;padding:0 1.4rem;border:1.5px solid var(--n);border-radius:999px;background:#fff;font:700 .95rem var(--sans);color:var(--n)!important;text-decoration:none!important}
#tbx-single .sg-all:hover{background:var(--n);color:#fff!important}
@media(max-width:980px){#tbx-single .sg-grid{grid-template-columns:minmax(0,1fr)}#tbx-single .sg-aside{position:static}#tbx-single .sg-cards{grid-template-columns:1fr 1fr}}
@media(max-width:600px){#tbx-single .sg-cards{grid-template-columns:1fr}#tbx-single .sg-card{flex-direction:row}#tbx-single .sg-card .im{flex:0 0 38%;aspect-ratio:auto;min-height:100%}#tbx-single .sg-card .tx{padding:.7rem .8rem}#tbx-single .sg-pn .sg-in{grid-template-columns:1fr}#tbx-single .sg-pn a.nx{justify-self:start;text-align:left}
  #tbx-single .sg-main .wp-block-button,#tbx-single .sg-main .wp-block-button__link{width:100%;justify-content:center}}
"""

JS = r"""
(function(){
var C=__CFG__, R=document.getElementById('tbx-single'), me=document.currentScript;
var wrap=(me&&me.closest('[data-elementor-type="single-post"]'))||document.body;
var cls=' '+(wrap.className||'')+' '+document.body.className+' ';
var has=function(s){ return cls.indexOf(' tag-'+s+' ')>-1; };
var esc=function(s){ return String(s).replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); };
var meta=function(p){ var m=document.querySelector('meta[property="'+p+'"]'); return m?m.content:''; };
var editor=document.body.classList.contains('elementor-editor-active')||/[?&]elementor-preview=/.test(location.search)||!!(window.elementorFrontend&&elementorFrontend.isEditMode&&elementorFrontend.isEditMode());
var pid=(document.body.className.match(/(?:^|\s)postid-(\d+)/)||[])[1];

/* what the tags say */
var st=C.status.filter(function(s){ return has(s[1]); })[0]||C.status[C.status.length-1];
var progs=C.programs.filter(function(p){ return p[1].some(has); });
var counties=Object.keys(C.counties).filter(function(k){ return has(C.counties[k]); });
var area=has(C.outside_tag)?'Outside the Region':has(C.region_tag)?'Tampa Bay Region':counties.length>4?'Multiple Counties':counties.join(', ');
var title=meta('og:title')||document.title.replace(/\s[-–|]\s[^-–|]*$/,'');
var img=meta('og:image');
var progLink=function(p){ return '<a href="'+p[3]+'">'+esc(p[0])+'</a>'; };
var badge='<span class="sg-st '+st[2]+'">'+esc(st[0])+'</span>';

/* banner, body shell, previous/next, more projects */
R.innerHTML='<header class="sg-hero">'+(img?'<div class="sg-bg" style="background-image:url(\''+esc(img)+'\')"></div>':'')+
  '<div class="sg-in"><nav class="sg-crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="'+C.projects+'">Projects</a>'+
  (progs[0]?'<span aria-hidden="true">/</span><a href="'+C.projects+'?program='+encodeURIComponent(progs[0][0])+'">'+esc(progs[0][0])+'</a>':'')+'</nav>'+
  '<h1>'+esc(title)+'</h1><p class="sg-meta">'+badge+(area?'<span>'+esc(area)+'</span>':'')+'</p></div></header>'+
  '<div class="sg-body"><div class="sg-in"><div class="sg-grid"><div class="sg-main"></div><aside class="sg-aside" aria-label="Project details"></aside></div></div></div>'+
  '<nav class="sg-pn" aria-label="More projects" hidden><div class="sg-in"></div></nav>'+
  '<section class="sg-more" hidden><div class="sg-in"><h2>More Projects</h2><div class="sg-cards"></div><div class="sg-all-w"><a class="sg-all" href="'+C.projects+'">See All Projects</a></div></div></section>';
var main=R.querySelector('.sg-main'), aside=R.querySelector('.sg-aside'), PN=R.querySelector('.sg-pn'), MORE=R.querySelector('.sg-more');

var DL='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 2v6h6M13 11v7M9.5 14.5L13 18l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
var BL='h1,h2,h3,h4,h5,h6,p,ul,ol,figure,blockquote,table,iframe,img,.wp-block-buttons,.wp-block-embed,.wp-block-image,.wp-block-file,.wp-block-gallery,.elementor-widget-image,.elementor-widget-video,.elementor-widget-button,.elementor-widget-image-gallery,.elementor-widget-image-carousel';
var isHead=function(e){ return /^H[1-6]$/.test(e.tagName); };
var txt=function(e){ return (e.textContent||'').replace(/\s+/g,' ').trim(); };

function details(rows){
  /* tag-based rows first; a staff row with the same label replaces it */
  var auto=[['Status',badge]];
  if(progs.length) auto.push([progs.length>1?'Programs':'Program',progs.map(function(p){ return '<span class="sg-pg">'+progLink(p)+'</span>'; }).join('')]);
  if(area) auto.push(['Area',esc(area)]);
  rows.forEach(function(r){ if(/^(timeline|years?)$/i.test(r[0])) r[0]='Timeframe'; var i=-1; auto.forEach(function(a,j){ if(a[0].toLowerCase().replace(/s$/,'')===r[0].toLowerCase().replace(/s$/,'')) i=j; }); if(i>-1) auto[i]=r; else auto.push(r); });
  return '<h2 class="sg-ah">Project Details</h2><dl class="sg-dlist">'+auto.map(function(r){ return '<div><dt>'+esc(r[0])+'</dt><dd>'+r[1]+'</dd></div>'; }).join('')+'</dl>';
}
function rowOf(li){
  /* "Label: value" -> [label, value html]; the label may be bold */
  var m=txt(li).match(/^([^:]{2,32}):\s*(.+)$/); if(!m||/^https?$/i.test(m[1])) return null;
  var c=li.cloneNode(true), need=m[1].length+1, w=document.createTreeWalker(c,NodeFilter.SHOW_TEXT), n, rm=[];
  while(need>0&&(n=w.nextNode())){ var s=n.nodeValue.replace(/^\s+/,''); if(!s){ continue; } var k=Math.min(need,s.length); n.nodeValue=s.slice(k); need-=k; }
  [].slice.call(c.querySelectorAll('b,strong')).forEach(function(b){ if(!txt(b)) b.remove(); });
  return [m[1].trim(),c.innerHTML.replace(/^(\s|&nbsp;|<br\s*\/?>)+/,'').trim()];
}
function sidebar(blocks, mainBlocks){
  var rows=[], rest=[], lastHead='', lastHeadEl=null, files=[], why=[];
  blocks.forEach(function(b){
    if(isHead(b)){ lastHead=txt(b); lastHeadEl=b;
      if(/^for members:?$/i.test(lastHead)){ b.remove(); return; }
      rest.push(b); return; }
    /* a "For Members" section fills the box under Project Details */
    if(/^for members:?$/i.test(lastHead)){ why.push(b); b.remove(); return; }
    if(b.tagName==='UL'||b.tagName==='OL'){
      var lis=[].slice.call(b.children), rs=lis.map(rowOf);
      if(rs.length&&rs.every(Boolean)&&!rest.some(isHead)){ rows=rows.concat(rs); b.remove(); return; }
      /* a list of links (Downloads) joins the Deliverables & Resources list in the main column */
      if(lis.length&&lis.every(function(li){ return li.querySelector('a'); })){
        lis.forEach(function(li){ var a=li.querySelector('a'), name=txt(a), note=txt(li).replace(name,'').replace(/^[\s–—\-·,:|]+/,'');
          if(!note&&/\.pdf(\?|$)/i.test(a.href)) note='PDF';
          files.push({t:name,h:a.href,n:note,x:!!a.target}); });
        b.remove(); if(lastHeadEl&&rest[rest.length-1]===lastHeadEl){ rest.pop(); lastHeadEl.remove(); } return;
      }
    }
    if(b.tagName==='P'&&/contact|question/i.test(lastHead)) b.className='sg-who';
    rest.push(b);
  });
  resources(mainBlocks||[], files);
  aside.innerHTML='<div class="sg-box sg-det">'+details(rows)+'</div>';
  var box=aside.firstChild;
  rest.forEach(function(b){ box.appendChild(b); });
  var AR='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  if(progs[0]){ var go=document.createElement('ul'); go.className='sg-go';
    go.innerHTML='<li><a href="'+C.projects+'?program='+encodeURIComponent(progs[0][0])+'">'+AR+'More '+esc(progs[0][0])+' Projects</a></li>'+
      '<li><a href="'+C.library+'?program='+encodeURIComponent(progs[0][0])+'">'+AR+'Related Reports and Documents</a></li>';
    box.appendChild(go); }
  var sh=document.createElement('div'); sh.className='sg-share'; var url=location.href.split(/[?#]/)[0];
  sh.innerHTML='<span>Share</span><button type="button" aria-label="Copy link to this project"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6.5 9.5l3-3M7 4.5l1.2-1.2a2.5 2.5 0 013.5 3.5L10.5 8M9 11.5l-1.2 1.2a2.5 2.5 0 01-3.5-3.5L5.5 8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>'+
    '<a href="mailto:?subject='+encodeURIComponent(title)+'&body='+encodeURIComponent(url)+'" aria-label="Email this project"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M2 4h12v8H2zM2 4l6 5 6-5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/></svg></a>'+
    '<a href="https://www.linkedin.com/sharing/share-offsite/?url='+encodeURIComponent(url)+'" target="_blank" rel="noopener" aria-label="Share on LinkedIn"><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 6v6.5M3.5 3.6v.1M6.5 12.5V9a2 2 0 014 0v3.5M6.5 6v6.5" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg></a><span class="ok" aria-live="polite"></span>';
  sh.querySelector('button').onclick=function(){ var ok=sh.querySelector('.ok'); (navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(function(){ ok.textContent='Link copied'; },function(){ ok.textContent=url; }); };
  box.appendChild(sh);
  /* For Members: the post's own text, or the first program's */
  var wb=document.createElement('div'); wb.className='sg-box sg-why';
  wb.innerHTML='<h2 class="sg-ah">For Members</h2>'+(why.length?'':'<p>'+esc(C.why[progs[0]?progs[0][0]:'']||C.why[''])+'</p>');
  why.forEach(function(b){ wb.appendChild(b); });
  wb.insertAdjacentHTML('beforeend','<a class="sg-mb" href="'+C.services+'">Member Services</a>');
  wb.insertAdjacentHTML('beforeend','<a class="sg-btn sg-req" href="'+C.request+'">Request Similar Work</a>');
  aside.appendChild(wb);
}
/* Deliverables & Resources: one list in the main column. Each deliverable links to its matching file;
   files that match no deliverable follow it. */
var STOP={};'the a an of and for to in on at by with read view open download watch visit see our its this full final report study plan page website site pdf'.split(' ').forEach(function(w){ STOP[w]=1; });
var toks=function(t){ return (t.toLowerCase().match(/[a-z0-9]+/g)||[]).filter(function(w){ return !STOP[w]; }); };
function resources(mb, files){
  var hi=-1; mb.forEach(function(e,i){ if(hi<0&&isHead(e)&&/deliver|resources/i.test(txt(e))) hi=i; });
  var list=hi>-1&&mb[hi+1]&&/^(UL|OL)$/.test(mb[hi+1].tagName)?mb[hi+1]:null;
  if(!list&&!files.length) return;
  var ARW='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var rows=[], used={};
  (list?[].slice.call(list.children):[]).forEach(function(li){
    var a=li.querySelector('a'), t=txt(li);
    if(a){ rows.push({t:t,h:a.href,x:!!a.target}); return; }
    var dt=toks(t), best=-1, bs=0;
    files.forEach(function(f,i){ if(used[i]) return; var ft=toks(f.t); if(!ft.length||!dt.length) return;
      var n=ft.filter(function(w){ return dt.indexOf(w)>-1; }).length/Math.min(ft.length,dt.length); if(n>bs){ bs=n; best=i; } });
    if(best>-1&&bs>=.6){ used[best]=1; rows.push({t:t,h:files[best].h,n:files[best].n,x:files[best].x}); } else rows.push({t:t});
  });
  /* a generic file name ("Read the Report") goes on the first unlinked deliverable that is the main document */
  files.forEach(function(f,i){ if(used[i]||toks(f.t).length) return;
    for(var k=0;k<rows.length;k++) if(!rows[k].h&&/\b(report|study|plan|strategy|analysis|assessment)\b/i.test(rows[k].t)){ rows[k].h=f.h; rows[k].n=f.n; rows[k].x=f.x; used[i]=1; break; } });
  files.forEach(function(f,i){ if(!used[i]&&(toks(f.t).length||!rows.some(function(r){ return r.h; }))) rows.push(f); });
  var ul=document.createElement('ul'); ul.className='sg-res';
  ul.innerHTML=rows.map(function(r){ return r.h?'<li><a href="'+esc(r.h)+'"'+(r.x?' target="_blank" rel="noopener"':'')+'><span class="t">'+esc(r.t)+'</span>'+(r.n?'<small>'+esc(r.n)+'</small>':'')+ARW+'</a></li>':'<li><span><span class="t">'+esc(r.t)+'</span></span></li>'; }).join('');
  if(list){ mb[hi].textContent='Deliverables & Resources'; list.parentNode.replaceChild(ul,list); }
  else { var last=mb[mb.length-1], h=document.createElement('h2'); h.className='wp-block-heading'; h.textContent='Deliverables & Resources';
    if(last){ last.parentNode.insertBefore(ul,last.nextSibling); last.parentNode.insertBefore(h,ul); } }
}

var READY, ready=new Promise(function(r){ READY=r; });
/* the REST results fill rows that layout() builds, so they wait for it */
function layout(){ try{ layout0(); } finally { READY(); } }
function layout0(){
  var pc=wrap.querySelector('.elementor-widget-theme-post-content');
  if(!pc||editor){ aside.innerHTML='<div class="sg-box">'+details([])+'</div>'; return; }
  /* the banner shows the title: hide a first heading in the content that only repeats it */
  var norm=function(x){ return x.toLowerCase().replace(/&/g,'and').replace(/[^a-z0-9]+/g,' ').trim(); }, fh=pc.querySelector('h1,h2,h3');
  if(fh&&norm(txt(fh))===norm(title)){ var hw=fh.closest('.elementor-widget-heading')||fh; hw.style.display='none'; hw.setAttribute('data-sg-dup',''); }
  /* full-page posts (tabs, flip boxes, their own big headings) keep their own full-width layout:
     the content stays where it is, and previous/next and Related Projects move below it */
  if(!pc.querySelector('#tbx-post')&&(has(C.wide_tag)||[].some.call(pc.querySelectorAll(C.wide_widgets),function(e){ return !e.closest('[data-sg-dup]'); }))){
    var top=pc; while(top.parentElement&&top.parentElement!==wrap) top=top.parentElement;
    var w=document.createElement('div'); w.id='tbx-single-tail'; w.className='wide';
    w.appendChild(PN); w.appendChild(MORE);
    top.parentNode.insertBefore(w,top.nextSibling); R.querySelector('.sg-body').remove(); R.classList.add('wide'); return;
  }
  var box=pc.parentElement; main.appendChild(pc);
  /* hide the now-empty container the Post Content widget came from */
  while(box&&box!==wrap&&!box.querySelector('.elementor-widget')){ if(/\be-con\b|elementor-section|elementor-column/.test(box.className)) box.style.display='none'; box=box.parentElement; }
  if(pc.querySelector('#tbx-post')){ R.classList.add('legacy'); aside.remove(); return; }
  var all=[].slice.call(pc.querySelectorAll(BL)).filter(function(e){ var p=e.parentElement.closest(BL); return !p||!pc.contains(p); });
  all=all.filter(function(e){ if(e.tagName==='P'&&!txt(e)&&!e.querySelector('img,iframe,a')){ e.remove(); return false; } return true; });
  if(all[0]){ all[0].classList.add('sg-first'); if(all[0].tagName==='P') all[0].classList.add('sg-lede'); }
  var cut=-1; all.forEach(function(e,i){ if(cut<0&&isHead(e)&&/^project details:?$/i.test(txt(e))) cut=i; });
  if(cut>-1){ all[cut].remove(); sidebar(all.slice(cut+1), all.slice(0,cut)); } else sidebar([], all);
  /* signed-in staff see any [placeholder] text left from the starter highlighted in yellow */
  if(document.body.classList.contains('logged-in')) [pc,aside].forEach(function(root){
    var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT), n, hits=[]; while((n=w.nextNode())) if(/\[[^\]]+\]/.test(n.nodeValue)) hits.push(n);
    hits.forEach(function(t){ var sp=document.createElement('span'); sp.innerHTML=esc(t.nodeValue).replace(/\[[^\]]+\]/g,function(m){ return '<mark class="tbd">'+m+'</mark>'; }); t.parentNode.replaceChild(sp,t); });
    /* a bracketed note that runs over several lines (like the tagging checklist) */
    [].forEach.call(root.querySelectorAll('p,li'),function(e){ var x=txt(e); if(/^\[/.test(x)&&/\]$/.test(x)&&!e.querySelector('mark')) e.classList.add('tbd'); });
  });
}
if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',layout); else layout();

/* previous / next and more projects */
var get=function(u){ return fetch(C.api+u,{credentials:'omit'}).then(function(r){ if(!r.ok) throw r.status; return r.json(); }); };
/* no og:image in the page: take the featured image from the REST API */
if(!img&&pid) get('posts/'+pid+'?_fields=featured_media').then(function(p){ return p.featured_media&&get('media/'+p.featured_media+'?_fields=source_url,media_details'); }).then(function(m){
  if(!m) return; var s=m.media_details&&m.media_details.sizes||{}, u=(s['2048x2048']||s['1536x1536']||s.large||{}).source_url||m.source_url;
  var bg=document.createElement('div'); bg.className='sg-bg'; bg.style.backgroundImage="url('"+u+"')"; var h=R.querySelector('.sg-hero'); h.insertBefore(bg,h.firstChild); }).catch(function(){});
var strip=function(h){ var d=document.createElement('div'); d.innerHTML=h; return d.textContent; };
get('posts?categories='+C.category+'&per_page=100&_fields=id,date,modified,link,title,tags,featured_media').then(function(ps){ return ready.then(function(){ return ps; }); }).then(function(ps){
  ps.sort(function(a,b){ return b.date.localeCompare(a.date); });
  var i=-1; ps.forEach(function(p,j){ if(String(p.id)===pid) i=j; });
  var dl=aside.querySelector('.sg-dlist');
  if(i>-1&&dl&&![].some.call(dl.querySelectorAll('dt'),function(d){ return /timeline|timeframe|year/i.test(d.textContent); })){
    /* the post date is the start year; a project still in progress or ongoing runs "to Present" */
    var cur=st[2]==='active'||st[2]==='ongoing', yr=document.createElement('div');
    yr.innerHTML='<dt>Timeframe</dt><dd>'+ps[i].date.slice(0,4)+(cur?' to Present':'')+'</dd>'; var at=[].filter.call(dl.children,function(r){ return /^(Status|Programs?|Area|Type)$/.test(txt(r.querySelector('dt')||r)); }).pop(); if(at) dl.insertBefore(yr,at.nextSibling); else dl.appendChild(yr); }
  /* current projects (upcoming, in progress, ongoing): show when the post was last updated */
  if(i>-1&&dl&&st[2]!=='done'&&ps[i].modified){ var lu=document.createElement('div');
    lu.innerHTML='<dt>Last Updated</dt><dd>'+new Date(ps[i].modified).toLocaleDateString('en-US',{month:'long',day:'numeric',year:'numeric'})+'</dd>'; dl.appendChild(lu); }
  var older=i>-1?ps[i+1]:null, newer=i>0?ps[i-1]:null, pn=PN;
  if(older||newer){ pn.querySelector('.sg-in').innerHTML=(older?'<a class="pv" href="'+older.link+'"><small><svg viewBox="0 0 10 10" aria-hidden="true"><path d="M6.5 1.5L3 5l3.5 3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>Previous Project</small><b>'+esc(strip(older.title.rendered))+'</b></a>':'<span></span>')+
    (newer?'<a class="nx" href="'+newer.link+'"><small>Next Project<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M3.5 1.5L7 5 3.5 8.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></small><b>'+esc(strip(newer.title.rendered))+'</b></a>':''); pn.hidden=false; }
  /* More from <program>: newest posts of any kind with the same program tags; projects fill any gap */
  var ids=progs.reduce(function(a,p){ return a.concat(p[2]); },[]), others=ps.filter(function(p){ return String(p.id)!==pid; });
  var multi=progs.length>1;
  var rel=ids.length?get('posts?tags='+ids.join(',')+'&categories_exclude='+C.skip_categories.join(',')+'&per_page='+(multi?30:6)+'&_fields=id,date,link,title,tags,featured_media,categories'+(pid?'&exclude='+pid:'')).catch(function(){ return []; }):Promise.resolve([]);
  return rel.then(function(rs){
  /* a project in more than one program: posts sharing the most programs first, then a shared county, then the newest */
  var shared=function(p){ return progs.filter(function(g){ return g[2].some(function(t){ return p.tags.indexOf(t)>-1; }); }); };
  var cty=function(p){ return Object.keys(C.ids.counties).filter(function(k){ return counties.indexOf(k)>-1&&p.tags.indexOf(C.ids.counties[k])>-1; }).length; };
  if(multi) rs.sort(function(a,b){ return (shared(b).length-shared(a).length)||(cty(b)-cty(a))||b.date.localeCompare(a.date); });
  var pick=rs.slice(0,3); others.forEach(function(p){ if(pick.length<3&&!pick.some(function(q){ return q.id===p.id; })) pick.push(p); });
  if(!pick.length) return;
  if(multi){ MORE.querySelector('h2').textContent='Related Projects & News'; }
  else if(progs[0]){ MORE.querySelector('h2').textContent='More from '+progs[0][0]; var al=MORE.querySelector('.sg-all'); al.href=progs[0][3]; al.textContent='Explore '+progs[0][0]; }
  var mids=pick.map(function(p){ return p.featured_media; }).filter(Boolean);
  return (mids.length?get('media?include='+mids.join(',')+'&per_page=10&_fields=id,source_url,media_details'):Promise.resolve([])).catch(function(){ return []; }).then(function(ms){
    var M={}; ms.forEach(function(m){ var s=m.media_details&&m.media_details.sizes||{}; M[m.id]=(s.medium_large||s.large||{}).source_url||m.source_url; });
    var I=C.ids, PIN='<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 11s4-3.6 4-6.6A4 4 0 0 0 2 4.4C2 7.4 6 11 6 11z" fill="currentColor"/><circle cx="6" cy="4.5" r="1.4" fill="#fff"/></svg>';
    MORE.querySelector('.sg-cards').innerHTML=pick.map(function(p){
      var cats=(p.categories||[C.category]).map(String), proj=cats.indexOf(String(C.category))>-1;
      var type=proj?'Project':(cats.map(function(c){ return C.types[c]; }).filter(Boolean)[0]||'News');
      var sb=null, ar='';
      if(proj){ p.tags.forEach(function(t){ if(I.status[t]) sb=I.status[t]; });
        var cs=Object.keys(I.counties).filter(function(k){ return p.tags.indexOf(I.counties[k])>-1; });
        ar=p.tags.indexOf(I.outside)>-1?'Outside the Region':p.tags.indexOf(I.region)>-1?'Tampa Bay Region':cs.length>4?'Multiple Counties':cs.join(', '); }
      var d=new Date(p.date), when=proj?p.date.slice(0,4):d.toLocaleDateString('en-US',{month:'long',year:'numeric'});
      return '<a class="sg-card" href="'+p.link+'"><span class="im">'+(M[p.featured_media]?'<img src="'+esc(M[p.featured_media])+'" alt="" loading="lazy" decoding="async">':'')+
        (sb?'<span class="cs '+sb[1]+'">'+esc(sb[0])+'</span>':'')+'</span><span class="tx"><span class="k">'+esc(type+' · '+when)+(multi&&shared(p)[0]?' <span class="cs-p">· '+esc(shared(p)[0][0])+'</span>':'')+'</span>'+
        '<b>'+esc(strip(p.title.rendered))+'</b>'+(ar?'<span class="co">'+PIN+esc(ar)+'</span>':'')+'</span></a>';
    }).join('');
    MORE.hidden=false;
  });
  });
}).catch(function(){});
})();
"""


def css():
    """The variables, base rules, and previous/next + Related Projects rules also cover #tbx-single-tail,
    which holds those two parts below the content on full-width posts."""
    out = []
    shared = False
    for line in CSS.strip().split('\n'):
        if line.startswith('/* previous / next'):
            shared = True
        if line.startswith('@media(max-width:980px)'):
            shared = False
        base = line.startswith('#tbx-single{') or line.startswith('#tbx-single *') or line.startswith('#tbx-single [hidden]') \
            or line.startswith('#tbx-single .sg-in') or line.startswith('#tbx-single a') or line.startswith('@media(min-width:768px){#tbx-single{')
        if (shared or base) and not line.startswith('/*'):
            line = re.sub(r'#tbx-single(?=[ {:.,\[*])([^,{]*)', lambda m: '#tbx-single' + m.group(1) + ',#tbx-single-tail' + m.group(1), line)
        out.append(line)
    tail = '@media(max-width:980px){#tbx-single-tail .sg-cards{grid-template-columns:1fr 1fr}}\n' \
           '@media(max-width:600px){#tbx-single-tail .sg-cards{grid-template-columns:1fr}#tbx-single-tail .sg-card{flex-direction:row}#tbx-single-tail .sg-card .im{flex:0 0 38%;aspect-ratio:auto;min-height:100%}' \
           '#tbx-single-tail .sg-card .tx{padding:.7rem .8rem}#tbx-single-tail .sg-pn .sg-in{grid-template-columns:1fr}#tbx-single-tail .sg-pn a.nx{justify-self:start;text-align:left}}'
    return '\n'.join(out) + '\n' + tail


def widget():
    js = JS.replace('__CFG__', json.dumps(CFG, separators=(',', ':')))
    return ('<!-- TBRPC Single Project template: generated by wordpress/build_project_template.py. '
            'Place above the Post Content widget. -->\n'
            f'<style>{css()}</style>\n<div id="tbx-single"></div>\n<script>{js.strip()}</script>\n')


def main():
    w = widget()
    open(os.path.join(HERE, 'dist', 'project-template.html'), 'w').write(w)
    print(f'built dist/project-template.html {len(w)} bytes')
    return w


if __name__ == '__main__':
    main()
