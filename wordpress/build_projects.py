#!/usr/bin/env python3
"""Projects page for tbrpc.org: one Elementor HTML widget.

Reads the site's own blog posts in the "Recent Projects" category through the WordPress REST API
(/wp-json/wp/v2/posts), so a project staff publish as a post in that category appears on its own.
Program comes from the post's "... Projects" tags, year from the post date, county from place names
in the title and excerpt.

Writes:
  dist/projects.html                        paste into an HTML widget on the Projects page
  ../concepts/b-explore/wp-projects/index.html  standalone preview

Page setup: same as the Document Library (no-banner Single Page template, container Full Width, padding 0).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

CFG = {
    'category': 123,                          # Recent Projects
    # Status: [label, tag slug, badge class]. A post tagged with one of these slugs shows under that tab and gets a badge
    # (none for Completed). Posts with no status tag count as Completed, so finished work needs no tag.
    # Staff create the tags once (Posts > Tags) with exactly these slugs; untagged projects get no badge.
    'status': [['Upcoming', 'upcoming-project', 'upcoming'], ['In Progress', 'active-project', 'active'],
               ['Ongoing', 'ongoing-project', 'ongoing'], ['Completed', 'completed-project', '']],
    # Program tags, in the order a card picks its label (the first one a post has wins)
    'programs': [
        ['Resiliency Planning', [423, 96]],
        ['Emergency Management', [421, 99]],
        ['Environmental Planning', [422, 97]],
        ['Economic Development', [420, 98]],
        ['Data & Technology', [461, 433, 'data-technology-projects']],   # Civic Technology Projects, GIS, or Data & Technology Projects
    ],
    # County tags: staff add these to a post to set its Area. They override the place-name guess below.
    # 'Region-Wide' puts the project under every county and labels the card "Tampa Bay Region".
    'county_tags': {'Citrus': 'citrus', 'Hernando': 'hernando', 'Hillsborough': 'hillsborough',
                    'Manatee': 'manatee', 'Pasco': 'pasco', 'Pinellas': 'pinellas'},
    'region_tag': 'region-wide',
    # Work done for clients outside the six counties: card says "Outside the Region", its own Area filter option
    'outside_tag': 'outside-region',
    # Fallback for posts with no county tag: place names in the title and start of the excerpt.
    # Three or more counties, or none, means Multiple Counties
    'counties': {
        'Citrus': ['citrus'], 'Hernando': ['hernando', 'brooksville'], 'Hillsborough': ['hillsborough'],
        'Manatee': ['manatee', 'bradenton'], 'Pasco': ['pasco', 'port richey', 'suncoast parkway'],
        'Pinellas': ['pinellas', 'clearwater', 'largo', 'st. petersburg', 'dunedin'],
    },
}

LEDE = ('The Council has served the Tampa Bay region since 1962. This page highlights studies, plans, and tools from recent years. '
        'Search by name, or narrow by program, area, and year. For older reports, search the '
        '<a href="/document-library/">Document Library</a>.')

CSS = r'''
#tbx-proj{--n:#0E2229;--hd:#18596B;--t:#18596B;--ink:#1F2D33;--ink2:#4A5A60;--line:#D6E1E4;--sun:#E59642;--soft:#F3F7F8;
  --sans:"Public Sans","Helvetica Neue",Arial,sans-serif;--serif:"Merriweather",Georgia,serif;--px:20px;
  font-family:var(--sans);color:var(--ink);font-size:16px;line-height:1.5;max-width:1221px;margin:0 auto;
  padding:clamp(2rem,3.5vw,3.125rem) var(--px) clamp(3rem,6vw,5rem);box-sizing:border-box;text-align:left}
@media(min-width:1300px){#tbx-proj{--px:0px}}
.elementor-widget-html #tbx-proj{max-width:none}
@media(min-width:768px){.elementor-widget-html #tbx-proj{--px:5vw}}
@media(min-width:1240px){.elementor-widget-html #tbx-proj{--px:0px}}
#tbx-proj *,#tbx-proj *::before,#tbx-proj *::after{box-sizing:border-box}
#tbx-proj .pj-crumbs ol{display:flex;flex-wrap:wrap;align-items:center;list-style:none;margin:0 0 1.25rem!important;padding:0!important;font-size:.9rem;color:var(--ink2)}
#tbx-proj .pj-crumbs li{margin:0!important;padding:0!important;display:flex;align-items:center;line-height:1.5}
#tbx-proj .pj-crumbs li+li::before{content:"\203A";margin:0 .55rem;opacity:.7;font-size:1.15em;line-height:1}
#tbx-proj .pj-crumbs a{color:var(--n);text-decoration:underline;text-underline-offset:3px}
#tbx-proj h1{font:900 clamp(34px,4.2vw,54px)/1.05 var(--serif)!important;color:var(--hd)!important;margin:0 0 .9rem!important;padding:0!important;letter-spacing:normal;border:0}
#tbx-proj .pj-lede{font-size:1.1rem;line-height:1.6;color:var(--ink2);margin:0 0 1.75rem!important;max-width:none}
#tbx-proj .pj-lede a{color:var(--t);text-decoration:underline;text-underline-offset:2px}
#tbx-proj .pj-filters{display:grid;grid-template-columns:minmax(0,1.6fr) repeat(3,minmax(0,1fr));gap:.9rem;align-items:end;margin:0 0 1.1rem}
#tbx-proj label{display:block;font:700 .82rem/1.3 var(--sans);color:var(--ink);margin:0 0 .4rem}
#tbx-proj input,#tbx-proj select{width:100%;height:42px;padding:0 .85rem;border:1.5px solid #C9D5D9;border-radius:8px;background-color:#fff;font:500 .95rem var(--sans);color:var(--ink);box-shadow:none;margin:0}
#tbx-proj .pj-q{position:relative}
#tbx-proj .pj-q input{padding-left:2.4rem}
#tbx-proj .pj-q svg{position:absolute;left:.85rem;bottom:13px;width:16px;height:16px;color:var(--ink2);pointer-events:none}
#tbx-proj select{-webkit-appearance:none;appearance:none;padding-right:2.3rem;line-height:39px;cursor:pointer;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 12 12'%3E%3Cpath d='M2.5 4.5L6 8l3.5-3.5' fill='none' stroke='%231F2D33' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right .85rem center;background-size:12px;transition:none}
#tbx-proj select:hover{border-color:#9DB4BA}
#tbx-proj input:focus,#tbx-proj select:focus{border-color:var(--t);outline:3px solid rgba(24,89,107,.18);outline-offset:0}
#tbx-proj .pj-bar{display:flex;align-items:center;justify-content:space-between;gap:1rem;margin:0 0 1rem;font-size:.92rem;color:var(--ink2)}
#tbx-proj .pj-bar button{background:none!important;border:0;padding:0;text-transform:none!important;letter-spacing:0!important;font:600 .9rem var(--sans);color:var(--t);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
#tbx-proj .pj-bar button[hidden]{display:none}
#tbx-proj .pj-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1.1rem;list-style:none;margin:0;padding:0}
#tbx-proj .pj-grid>li{margin:0;padding:0;min-width:0}
#tbx-proj .pj-card{display:flex;flex-direction:column;height:100%;border:1px solid var(--line);border-radius:10px;overflow:hidden;background:#fff;color:inherit!important;text-decoration:none!important;transition:box-shadow .15s,border-color .15s,transform .15s}
#tbx-proj .pj-card:hover,#tbx-proj .pj-card:focus-visible{border-color:#B8CCD1;box-shadow:0 6px 18px rgba(14,34,41,.10);transform:translateY(-2px)}
#tbx-proj .pj-card:focus-visible{outline:3px solid var(--sun);outline-offset:2px}
#tbx-proj .pj-img{position:relative;aspect-ratio:16/9;background:var(--soft);overflow:hidden}
#tbx-proj .pj-st{position:absolute;top:.6rem;left:.6rem;padding:.22rem .5rem;border-radius:5px;font:800 .66rem/1.2 var(--sans);letter-spacing:.07em;text-transform:uppercase;background:#fff;color:var(--n);box-shadow:0 1px 3px rgba(14,34,41,.25)}
#tbx-proj .pj-st-active{background:#E59642;color:#0E2229}
#tbx-proj .pj-st-upcoming{background:#18596B;color:#fff}
#tbx-proj .pj-st-ongoing{background:#fff;color:#18596B}
#tbx-proj .pj-tabs{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1.25rem}
#tbx-proj .pj-tabs button{min-height:40px;padding:0 1.1rem;border:1.5px solid #C9D5D9;border-radius:999px;background:#fff;font:600 .92rem var(--sans);color:var(--n);cursor:pointer;text-transform:none;letter-spacing:0}
#tbx-proj .pj-tabs button:hover{border-color:var(--n)}
#tbx-proj .pj-tabs button[aria-pressed="true"]{background:var(--n);border-color:var(--n);color:#fff}
#tbx-proj .pj-img img{width:100%;height:100%;object-fit:cover;display:block;margin:0;border:0;border-radius:0}
#tbx-proj .pj-body{display:flex;flex-direction:column;gap:.3rem;padding:.75rem .9rem .8rem;flex:1}
#tbx-proj .pj-k{font:700 .7rem/1.3 var(--sans);letter-spacing:.06em;text-transform:uppercase;color:var(--t)}
#tbx-proj .pj-card h2{font:700 .98rem/1.3 var(--sans)!important;color:var(--n)!important;margin:0!important;padding:0!important;letter-spacing:normal;text-transform:none}
#tbx-proj .pj-ex{font-size:.85rem;line-height:1.45;color:var(--ink2);margin:0;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
#tbx-proj .pj-co{margin-top:auto;padding-top:.35rem;font-size:.8rem;color:var(--ink2);display:flex;align-items:center;gap:.35rem}
#tbx-proj .pj-co svg{width:12px;height:12px;flex:none;color:var(--sun)}
#tbx-proj .pj-empty{padding:2.5rem 1rem;text-align:center;color:var(--ink2);border:1px dashed var(--line);border-radius:10px}
#tbx-proj .pj-skel .pj-card{border-color:#E7EEF0}
#tbx-proj .pj-skel .pj-img,#tbx-proj .pj-skel i{background:linear-gradient(90deg,#EEF3F4 25%,#F7FAFB 50%,#EEF3F4 75%);background-size:200% 100%;animation:pjs 1.2s infinite}
#tbx-proj .pj-skel i{display:block;height:.8rem;border-radius:4px;margin:.35rem 0}
@keyframes pjs{to{background-position:-200% 0}}
#tbx-proj .pj-more{display:flex;justify-content:center;margin:2rem 0}
#tbx-proj .pj-more:not([hidden])+.pj-cta{margin-top:0}  /* same space above and below Show More */
#tbx-proj [hidden]{display:none!important}
#tbx-proj .pj-more button{text-transform:none!important;letter-spacing:0!important;min-height:42px;padding:0 1.4rem;border:1.5px solid var(--n);border-radius:999px;background:#fff;font:700 .95rem var(--sans);color:var(--n);cursor:pointer}
#tbx-proj .pj-more button:hover{background:var(--n);color:#fff}
#tbx-proj .pj-cta{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1.25rem 2rem;margin:2.75rem 0 0;padding:2rem 2.25rem;border-radius:12px;background:#EEF4F5}
#tbx-proj .pj-cta h2{font:900 clamp(1.4rem,2.2vw,1.75rem)/1.2 var(--serif)!important;color:var(--hd,#18596B)!important;margin:0 0 .75rem!important;padding:0!important}
#tbx-proj .pj-cta>div{flex:1 1 520px;min-width:0}
#tbx-proj .pj-cta p{margin:0;color:var(--ink);font-size:1rem;line-height:1.6;max-width:none}
#tbx-proj .pj-cta a{display:inline-flex;align-items:center;gap:.5rem;min-height:44px;padding:0 1.3rem;border-radius:999px;background:#E3A538;color:#0E2229!important;font:700 .95rem var(--sans);text-decoration:none!important;white-space:nowrap}
#tbx-proj .pj-cta a:hover{background:#EDB650}  /* same yellow as the menu's Request Assistance button */
#tbx-proj .vh{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(max-width:1180px){#tbx-proj .pj-grid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:900px){#tbx-proj .pj-filters{grid-template-columns:repeat(3,minmax(0,1fr))}#tbx-proj .pj-q{grid-column:1/-1}#tbx-proj .pj-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){#tbx-proj .pj-filters{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}#tbx-proj .pj-filters>div:nth-child(2){grid-column:1/-1}#tbx-proj .pj-grid{grid-template-columns:minmax(0,1fr)}
  #tbx-proj .pj-card{flex-direction:row}#tbx-proj .pj-img{flex:0 0 38%;aspect-ratio:auto;min-height:100%}#tbx-proj .pj-body{padding:.7rem .8rem}
  #tbx-proj .pj-ex{display:none}#tbx-proj h1{font-size:34px!important}}
'''

PIN = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M6 11s4-3.6 4-6.6A4 4 0 0 0 2 4.4C2 7.4 6 11 6 11z" fill="currentColor"/><circle cx="6" cy="4.5" r="1.4" fill="#fff"/></svg>'

JS = r'''
(function(){
var R=document.getElementById('tbx-proj'); if(!R||R.dataset.on) return; R.dataset.on=1;
var C=JSON.parse(R.getAttribute('data-cfg')), KEY='tbx-proj-v7', PAGE=24, shown=PAGE;
var wpApi=document.querySelector('link[rel="https://api.w.org/"]');
var API=wpApi?wpApi.href.replace(/\/?$/,'/')+'wp/v2/':'https://tbrpc.org/wp-json/wp/v2/';
var $=function(s){ return R.querySelector(s); };
var tabs=$('.pj-tabs'), stat='', q=$('#pj-q'), sp=$('#pj-prog'), sc=$('#pj-county'), sy=$('#pj-year'), grid=$('.pj-grid'), count=$('.pj-count'), clr=$('.pj-clear'), more=$('.pj-more');
var PIN=R.getAttribute('data-pin');
function txt(h){ var d=document.createElement('textarea'); d.innerHTML=String(h||'').replace(/<[^>]+>/g,' '); return d.value.replace(/\s+/g,' ').trim(); }
function county(s){ s=s.toLowerCase(); var hit=Object.keys(C.counties).filter(function(k){ return C.counties[k].some(function(w){ return s.indexOf(w)>-1; }); }); return hit.length&&hit.length<3?hit:['Multiple Counties']; }
function shape(posts,media,ST){
  return posts.map(function(p){
    var t=txt(p.title.rendered), ex=txt(p.excerpt.rendered).replace(/\s*(\[(…|&hellip;|\.\.\.)\]|Read More.*)$/i,'');
    var progs=C.programs.filter(function(g){ return g[1].some(function(id){ if(typeof id==='string') id=ST[id]; return id&&p.tags.indexOf(id)>-1; }); }).map(function(g){ return g[0]; });
    var m=media[p.featured_media];
    var st='', sb=''; C.status.forEach(function(x){ if(!st&&ST[x[1]]&&p.tags.indexOf(ST[x[1]])>-1){ st=x[0]; sb=x[2]; } }); if(!st) st='Completed';
    var has=function(sl){ return ST[sl]&&p.tags.indexOf(ST[sl])>-1; }, co, cl;
    var tagged=Object.keys(C.county_tags).filter(function(k){ return has(C.county_tags[k]); });
    if(has(C.outside_tag)){ co=['Outside the Region']; cl='Outside the Region'; }
    else if(has(C.region_tag)){ co=Object.keys(C.county_tags); cl='Tampa Bay Region'; }
    else if(tagged.length){ co=tagged; cl=tagged.length>4?'Multiple Counties':tagged.join(', '); }
    else { co=county(t+' '+ex.slice(0,240)); cl=co.join(', '); }
    /* the post date is the start year; a project still in progress or ongoing counts in every year since, through this year */
    var y0=+p.date.slice(0,4), now=new Date().getFullYear(), cur=sb==='active'||sb==='ongoing', ys=[];
    for(var yy=y0;yy<=(cur?Math.max(now,y0):y0);yy++) ys.push(String(yy));
    return {t:t,u:p.link,y:cur?y0+' to Present':String(y0),ys:ys,ex:ex,pr:progs,co:co,cl:cl,img:m||'',st:st,sb:sb};
  });
}
/* No cookies: the data is public, and a logged-in cookie makes WP Engine skip its cache. */
function get(u){ return fetch(u,{credentials:'omit'}).then(function(r){ if(!r.ok) throw r.status; return r.json(); }); }
function load(early){
  var ST={}, tags=get(API+'tags?per_page=30&_fields=id,slug&slug='+C.status.map(function(x){ return x[1]; }).concat(Object.keys(C.county_tags).map(function(k){ return C.county_tags[k]; }),[C.region_tag,C.outside_tag],C.programs.reduce(function(a,g){ return a.concat(g[1].filter(function(x){ return typeof x==='string'; })); },[])).join(',')).then(function(ts){ ts.forEach(function(t){ ST[t.slug]=t.id; }); }).catch(function(){});
  return Promise.all([get(API+'posts?categories='+C.category+'&per_page=100&_fields=id,date,title,link,excerpt,tags,featured_media'),tags]).then(function(r){ var posts=r[0];
    var ids=posts.map(function(p){ return p.featured_media; }).filter(Boolean);
    if(!ids.length) return shape(posts,{},ST);
    if(early) early(shape(posts,{},ST)); /* show cards now; images fill in when the media list arrives */
    return get(API+'media?per_page=100&include='+ids.join(',')+'&_fields=id,source_url,media_details').then(function(ms){
      var M={}; ms.forEach(function(m){ var s=(m.media_details&&m.media_details.sizes)||{}; M[m.id]=(s.medium_large||s.large||s.full||{}).source_url||m.source_url; });
      return shape(posts,M,ST); });
  });
}
var D=[];
function opts(sel,vals,all){ var cur=sel.value, h='<option value="">'+all+'</option>'+vals.map(function(v){ return '<option>'+v.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</option>'; }).join('');
  /* only rebuild a list that changed: rebuilding closes a dropdown someone has open */ if(sel.dataset.h===h) return; sel.dataset.h=h; sel.innerHTML=h; if(vals.indexOf(cur)>-1) sel.value=cur; }
function esc(s){ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;'); }
function card(d){
  return '<li><a class="pj-card" href="'+esc(d.u)+'"><div class="pj-img">'+(d.img?'<img src="'+esc(d.img)+'" alt="" loading="lazy" decoding="async">':'')+(d.sb?'<span class="pj-st pj-st-'+d.sb+'">'+esc(d.st)+'</span>':'')+'</div>'+
    '<div class="pj-body"><span class="pj-k">'+esc((d.pr[0]||'Project')+' · '+d.y)+'</span><h2>'+esc(d.t)+'</h2>'+
    '<span class="pj-co">'+PIN+esc(d.cl)+'</span></div></a></li>';
}
function state(){ return {status:stat,q:q.value.trim(),program:sp.value,county:sc.value,year:sy.value}; }
function render(push){
  var S=state(), words=S.q.toLowerCase().split(/\s+/).filter(Boolean);
  var L=D.filter(function(d){
    if(S.status&&d.st!==S.status) return false;
    if(S.program&&d.pr.indexOf(S.program)<0) return false;
    if(S.county&&d.co.indexOf(S.county)<0) return false;
    if(S.year&&d.ys.indexOf(S.year)<0) return false;
    if(words.length){ var h=(d.t+' '+d.ex+' '+d.st+' '+d.pr.join(' ')+' '+d.co.join(' ')).toLowerCase(); if(!words.every(function(w){ return h.indexOf(w)>-1; })) return false; }
    return true; });
  count.textContent=L.length+(L.length===1?' project':' projects');
  clr.hidden=!(S.status||S.q||S.program||S.county||S.year);
  grid.innerHTML=L.length?L.slice(0,shown).map(card).join(''):'';
  var e=$('.pj-empty'); if(e) e.hidden=!!L.length;
  more.hidden=L.length<=shown; if(!more.hidden) more.querySelector('button').textContent='Show '+Math.min(PAGE,L.length-shown)+' More';
  if(push!==false){ var u=new URL(location.href); ['status','q','program','county','year'].forEach(function(k){ if(S[k]) u.searchParams.set(k,S[k]); else u.searchParams.delete(k); }); history.replaceState(null,'',u); }
}
function boot(data){
  var ae=document.activeElement; if(ae&&ae.tagName==='SELECT'&&R.contains(ae)){ ae.addEventListener('blur',function(){ boot(data); },{once:true}); return; }
  D=data;
  var P=C.programs.map(function(g){ return g[0]; }).filter(function(n){ return D.some(function(d){ return d.pr.indexOf(n)>-1; }); });
  var CO=['Multiple Counties'].concat(Object.keys(C.counties),['Outside the Region']).filter(function(n){ return D.some(function(d){ return d.co.indexOf(n)>-1; }); });
  var Y=D.reduce(function(a,d){ return a.concat(d.ys); },[]).filter(function(v,i,a){ return a.indexOf(v)===i; }).sort().reverse();
  opts(sp,P,'All Programs'); opts(sc,CO,'All Areas'); opts(sy,Y,'All Years');
  var U=new URLSearchParams(location.search); q.value=U.get('q')||q.value; [['program',sp],['county',sc],['year',sy]].forEach(function(x){ var v=U.get(x[0]); if(v&&[].some.call(x[1].options,function(o){ return o.value===v; })) x[1].value=v; });
  /* Status tabs appear only once some project is not Completed */
  var SS=C.status.map(function(x){ return x[0]; }).filter(function(n){ return D.some(function(d){ return d.st===n; }); });
  var us=U.get('status'); stat=SS.indexOf(us)>-1?us:(SS.indexOf(stat)>-1?stat:'');
  tabs.hidden=SS.length<2; tabs.innerHTML=[''].concat(SS).map(function(n){ return '<button type="button" data-s="'+esc(n)+'" aria-pressed="'+(n===stat)+'">'+(n||'All')+'</button>'; }).join('');
  render(false);
}
var cache=null; try{ cache=JSON.parse(localStorage.getItem(KEY)||'null'); }catch(e){}
if(cache&&cache.d) boot(cache.d);
load(cache?null:function(d){ boot(d); }).then(function(d){ var changed=!cache||JSON.stringify(d)!==JSON.stringify(cache.d); try{ localStorage.setItem(KEY,JSON.stringify({t:Date.now(),d:d})); }catch(e){} if(changed) boot(d); })
  .catch(function(){ if(!cache){ grid.innerHTML=''; count.textContent=''; var e=$('.pj-empty'); e.hidden=false; e.innerHTML='Projects could not be loaded. <a href="/category/recent-projects/">See recent projects</a>.'; } });
var tm; q.addEventListener('input',function(){ clearTimeout(tm); tm=setTimeout(function(){ shown=PAGE; render(); },150); });
[sp,sc,sy].forEach(function(s){ s.addEventListener('change',function(){ shown=PAGE; render(); }); });
tabs.addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return; stat=b.dataset.s; [].forEach.call(tabs.children,function(x){ x.setAttribute('aria-pressed',x===b); }); shown=PAGE; render(); });
clr.addEventListener('click',function(){ q.value=''; stat=''; [].forEach.call(tabs.children,function(x,i){ x.setAttribute('aria-pressed',!i); }); sp.value=sc.value=sy.value=''; shown=PAGE; render(); q.focus(); });
more.querySelector('button').addEventListener('click',function(){ shown+=PAGE; render(false); });
})();
'''


def page():
    skel = ''.join('<li class="pj-skel"><div class="pj-card"><div class="pj-img"></div><div class="pj-body"><i style="width:45%"></i><i></i><i style="width:70%"></i></div></div></li>' for _ in range(8))
    sel = lambda i, lab, all_: f'<div><label for="{i}">{lab}</label><select id="{i}"><option value="">{all_}</option></select></div>'
    return f'''<div id="tbx-proj" data-cfg="{json.dumps(CFG).replace('"', '&quot;')}" data-pin="{PIN.replace('"', '&quot;')}">
<nav class="pj-crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Recent Projects</li></ol></nav>
<h1>Recent Projects</h1>
<p class="pj-lede">{LEDE}</p>
<div class="pj-tabs" role="group" aria-label="Status" hidden></div>
<div class="pj-filters" role="search">
<div class="pj-q"><label for="pj-q">Search</label><input id="pj-q" type="search" placeholder="Search by project name or topic" autocomplete="off"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.2"/><path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></div>
{sel("pj-prog", "Program", "All Programs")}{sel("pj-county", "Area", "All Areas")}{sel("pj-year", "Year", "All Years")}
</div>
<div class="pj-bar"><span class="pj-count" aria-live="polite">Loading projects...</span><button type="button" class="pj-clear" hidden>Clear Filters</button></div>
<ul class="pj-grid">{skel}</ul>
<p class="pj-empty" hidden>No projects match. Try fewer words or clear the filters.</p>
<div class="pj-more" hidden><button type="button">Show More</button></div>
<aside class="pj-cta"><div><h2>Bring This Kind of Work to Your Community</h2><p>Council staff help local governments, agencies, and community partners with planning, data and mapping, funding searches, and bringing the right partners together. Tell us what you're working on, and we'll help you find the next step.</p></div><a href="/about/services/request-assistance/">Request Assistance <span aria-hidden="true">&rarr;</span></a></aside>
</div>'''


def main():
    body = (f'<!-- TBRPC Projects page: generated by wordpress/build_projects.py, do not edit by hand -->\n'
            f'<style>{CSS.strip()}</style>\n{page()}\n<script>{JS.strip()}</script>\n')
    os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
    open(os.path.join(HERE, 'dist', 'projects.html'), 'w').write(body)
    prev = os.path.join(ROOT, 'concepts', 'b-explore', 'wp-projects')
    os.makedirs(prev, exist_ok=True)
    open(os.path.join(prev, 'index.html'), 'w').write(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Recent Projects (preview)</title><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:wght@400;500;600;700;800&display=swap">'
        '<style>body{margin:0}</style></head><body>\n' + body + '</body></html>\n')
    print('built dist/projects.html')


if __name__ == '__main__':
    main()
