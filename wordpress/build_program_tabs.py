#!/usr/bin/env python3
"""Program tabs for tbrpc.org: one HTML widget for the bottom of the program page banner.

Paste dist/program-tabs.html into an Elementor HTML widget placed as the LAST item inside the banner
container of the program Single Page template (48822). It can also go in the single post template (48740),
because a few program pages are posts (Clean Air, Coastal Master Plan, Military Review, Data Centers).

The widget reads the page address, finds the program that page belongs to, and shows that program's tabs
with the current one marked. On any page that is not in a program it removes itself, so it is safe in a
template that every page or post uses. Edit PROGRAMS below to change tabs, then rerun this script.
"""
import html, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
S = '/about/services/'

# [program name, overview address, [[tab label, address], ...]]
# A page listed under two programs shows the tabs of the program whose address it sits under, else the first.
PROGRAMS = [
    ['Resiliency Planning', S + 'resiliency-planning/', [
        ['Coalition', S + 'resiliency-planning/coalition/'],
        ['Work Groups', S + 'resiliency-planning/coalition-work-groups/'],
        ['Action Plan', S + 'resiliency-planning/rrap/'],
        ['Summit', '/events/summit/'],
        ['Vulnerability Assessments', S + 'emergency-management/hazard-mitigation/'],
        ['Clean Air', '/cleanairtb/'],
        ['Military Review', '/macdill-mirr/'],
        ['Coastal Master Plan', '/tbcmp/']]],
    ['Emergency Management', S + 'emergency-management/', [
        ['Preparedness & Recovery', S + 'emergency-management/disaster-preparedness-and-recovery/'],
        ['Hazard Mitigation', S + 'emergency-management/hazard-mitigation/'],
        ['LEPC', S + 'emergency-management/lepc/'],
        ['Project Phoenix', 'https://phoenix.tbrpc.org/']]],
    ['Environmental Planning', S + 'environmental-planning/', [
        ['ABCM', S + 'environmental-planning/abcm/'],
        ['Stormwater Funding', S + 'environmental-planning/stormwater-funding/'],
        ['Stormwater Committee', S + 'environmental-planning/stormwater-management-committee/'],
        ['Clean Air', '/cleanairtb/'],
        ['Coastal Master Plan', '/tbcmp/']]],
    ['Economic Development', S + 'economic-development/', [
        ['Economic Development District', S + 'economic-development/edd/'],
        ['Impact Analysis', S + 'economic-development/economic-modeling/'],
        ['Business Continuity', S + 'emergency-management/disaster-preparedness-and-recovery/']]],
    # Data & Technology has no overview page on the live site yet (None = no Overview tab).
    # Once /about/services/data-and-technology/ exists, put its address in place of None.
    ['Data & Technology', None, [
        ['Civic Technology', S + 'civic-technology/'],
        ['Design Visualization', S + 'civic-technology/planning-and-design-visualization/'],
        ['GIS', S + 'geographic-information-systems/'],
        ['GeoHub', 'https://opendata-tbrpc.hub.arcgis.com/'],
        ['Resilience Roadmap', 'https://experience.arcgis.com/experience/bd1b62f37341453989382516e866dd20'],
        ['Data Center Hub', '/data-centers/']]],
]

CSS = '''
.tbx-ptabs{--teal:#185568;--sun:#E59642;--night:#0E2229;width:100%;margin-top:auto;position:relative;font-family:"Public Sans",system-ui,sans-serif}
.tbx-ptabs ul{list-style:none!important;margin:0!important;padding:0!important;display:flex;gap:.35rem;align-items:flex-end;overflow-x:auto;scrollbar-width:none;overscroll-behavior-x:contain}
.tbx-ptabs ul::-webkit-scrollbar{display:none}
.tbx-ptabs li{flex:none;margin:0!important;padding:0!important;list-style:none!important}
.tbx-ptabs li::before,.tbx-ptabs li::marker{content:none!important}
.tbx-ptabs a{display:flex;align-items:center;gap:.35rem;padding:.8rem 1.1rem;background:rgba(24,85,104,.92);color:#fff!important;text-decoration:none!important;font-weight:700;font-size:.93rem;line-height:1.25;border-radius:6px 6px 0 0;white-space:nowrap;border-top:3px solid transparent;transition:background .15s}
.tbx-ptabs a:hover{background:#1F6A80;text-decoration:underline!important;text-decoration-color:var(--sun)!important;text-underline-offset:4px}
.tbx-ptabs a:focus-visible{outline:2px solid #fff;outline-offset:-4px}
.tbx-ptabs a[aria-current="page"]{background:#fff;color:var(--night)!important;border-top-color:var(--sun)}
.tbx-ptabs a[aria-current="page"]:hover{text-decoration:none!important}
.tbx-ptabs a svg{width:11px;height:11px;flex:none;opacity:.8}
.tbx-ptabs.fr ul{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 48px),transparent)}
@media (max-width:767px){.tbx-ptabs a{padding:.7rem .95rem;font-size:.88rem}}
'''

EXT = '<svg viewBox="0 0 12 12" aria-hidden="true"><path d="M4.5 2H2v8h8V7.5M7 2h3v3M10 2L5.5 6.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'

JS = r'''
(function(){
  var me=document.currentScript, nav=me.previousElementSibling, P=JSON.parse(nav.getAttribute('data-programs'));
  var norm=function(u){ try{ var x=new URL(u,location.href); return x.origin===location.origin?(x.pathname.replace(/\/+$/,'')||'/').toLowerCase():null; }catch(e){ return null; } };
  var edit=document.body.classList.contains('elementor-editor-active')||/[?&]elementor-preview=/.test(location.search);
  var here=norm(location.href), pick=null, best=-1;
  P.forEach(function(p,i){ var tabs=(p[1]?[['Overview',p[1]]]:[]).concat(p[2]), hit=tabs.some(function(t){ return norm(t[1])===here; }); if(!hit) return;
    var home=p[1]?norm(p[1]):null, score=(home&&(here===home||here.indexOf(home+'/')===0))?2:1; if(score>best){ best=score; pick=p; } });
  if(!pick&&edit) pick=P[0];   /* in the Elementor editor, show a sample so the widget can be placed */
  var box=nav.closest('.elementor-widget')||nav;
  if(!pick){ box.style.display='none'; return; }
  nav.setAttribute('aria-label',pick[0]+' sections');
  var ul=nav.querySelector('ul'), ext=nav.getAttribute('data-ext'), cur=null;
  (pick[1]?[['Overview',pick[1]]]:[]).concat(pick[2]).forEach(function(t){ var li=document.createElement('li'), a=document.createElement('a'); a.href=t[1]; a.textContent=t[0];
    if(norm(t[1])===null){ a.target='_blank'; a.rel='noopener'; a.insertAdjacentHTML('beforeend',ext); a.setAttribute('aria-label',t[0]+' (opens in a new tab)'); }
    else if(norm(t[1])===here&&!edit){ a.setAttribute('aria-current','page'); cur=a; }
    li.appendChild(a); ul.appendChild(li); });
  if(edit&&!cur){ cur=ul.querySelector('a'); cur.setAttribute('aria-current','page'); }
  nav.hidden=false;
  var fade=function(){ nav.classList.toggle('fr',ul.scrollLeft+ul.clientWidth<ul.scrollWidth-4); };
  if(cur&&cur.offsetLeft+cur.offsetWidth>ul.clientWidth) ul.scrollLeft=cur.offsetLeft-24;
  fade(); ul.addEventListener('scroll',fade,{passive:true}); addEventListener('resize',fade);
  /* keep the tabs where they were on screen when moving between tabs, so the page doesn't jump back to the top */
  var K='tbx-ptabs-y';
  try{ var y=sessionStorage.getItem(K); if(y!==null){ sessionStorage.removeItem(K); var go=function(){ window.scrollTo({top:Math.max(0,nav.getBoundingClientRect().top+scrollY-parseFloat(y)),behavior:'instant'}); };
    if('scrollRestoration' in history) history.scrollRestoration='manual'; go(); addEventListener('load',go); } }catch(e){}
  ul.addEventListener('click',function(e){ var a=e.target.closest('a'); if(!a||a.target||e.metaKey||e.ctrlKey||e.shiftKey) return;
    try{ var top=nav.getBoundingClientRect().top; if(top>0&&top<innerHeight) sessionStorage.setItem(K,String(top)); }catch(x){} });
})();
'''


def main():
    data = html.escape(json.dumps(PROGRAMS, ensure_ascii=False, separators=(',', ':')))
    out = (f'<!-- TBRPC program tabs: generated by wordpress/build_program_tabs.py, do not edit by hand -->\n'
           f'<style>{CSS.strip()}</style>\n'
           f'<nav class="tbx-ptabs" aria-label="Program sections" data-programs="{data}" data-ext="{html.escape(EXT)}" hidden><ul></ul></nav>'
           f'<script>{JS.strip()}</script>\n')
    os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
    with open(os.path.join(HERE, 'dist', 'program-tabs.html'), 'w') as f:
        f.write(out)
    print('built dist/program-tabs.html', len(out), 'bytes;', sum(len(p[2]) + 1 for p in PROGRAMS), 'tabs in', len(PROGRAMS), 'programs')


if __name__ == '__main__':
    main()
