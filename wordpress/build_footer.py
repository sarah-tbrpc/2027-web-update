#!/usr/bin/env python3
"""Builds the white footer for the live WordPress site as one pasted block.

Reads footer.json, writes dist/footer.html (for an Elementor HTML widget) and a
preview page at concepts/b-explore/wp-footer/index.html. No other files needed.
"""
import base64, html, json, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
CONCEPT = os.path.join(HERE, '..', 'concepts', 'b-explore')
F = json.load(open(os.path.join(HERE, 'footer.json'), encoding='utf-8'))
MISSING = []

def t(s): return html.escape(re.sub(r'\band\b', '&', s))           # site style: "&" in titles
def link(pair, embed, cls='', inner=None):
    label, url = pair
    if not url:
        if label not in MISSING: MISSING.append(label)
        if embed: return ''                                          # never ship a dead link to the live site
        url = '#'
    ext = url.startswith('http')
    attrs = f' class="{cls}"' if cls else ''
    attrs += ' target="_blank" rel="noopener"' if ext else ''
    return f'<a href="{html.escape(url)}"{attrs}>{inner if inner is not None else t(label)}</a>'

ICONS = {
 'Facebook': '<svg viewBox="0.1 1.15 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.5 0-4.1 1.5-4.1 4.2v2.3H7.4V14h2.8v8h3.3z"/></svg>',
 'Instagram': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="16.8" cy="7.2" r="1.15" fill="currentColor" stroke="none"/></svg>',
 'LinkedIn': '<svg viewBox="0.15 0.25 24 24" fill="currentColor" aria-hidden="true"><path d="M6.5 8.5H3.6V21h2.9V8.5zM5 3.5a1.7 1.7 0 100 3.4 1.7 1.7 0 000-3.4zM21 13.3c0-3.3-1.8-5-4.3-5-1.9 0-2.8 1-3.3 1.8V8.5H10.5V21h2.9v-6.2c0-1.6.3-3.2 2.3-3.2s2.3 1.9 2.3 3.3V21H21v-7.7z"/></svg>',
 'YouTube': '<svg viewBox="-1 -1 26 26" fill="currentColor" aria-hidden="true"><path d="M22.5 7.2a2.8 2.8 0 00-2-2C18.8 4.8 12 4.8 12 4.8s-6.8 0-8.5.4a2.8 2.8 0 00-2 2A29 29 0 001 12a29 29 0 00.5 4.8 2.8 2.8 0 002 2c1.7.4 8.5.4 8.5.4s6.8 0 8.5-.4a2.8 2.8 0 002-2A29 29 0 0023 12a29 29 0 00-.5-4.8zM9.8 15.3V8.7l5.7 3.3-5.7 3.3z"/></svg>',
}
ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8.5 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def logo(embed):
    if F.get('logo_url'): return html.escape(F['logo_url'])
    if not embed: return '../logo-horizontal-color.png'
    return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(CONCEPT, 'logo-horizontal-color.png'), 'rb').read()).decode()

def bay(embed):
    B = F.get('bay_soundings')
    if not B or not B.get('url'): return ''
    src = html.escape(B['logo_url']) if B.get('logo_url') else ('data:image/png;base64,' + base64.b64encode(open(os.path.join(CONCEPT, 'logo-bay-soundings.png'), 'rb').read()).decode() if embed else '../logo-bay-soundings.png')
    return f'<a class="tbf-bay" href="{html.escape(B["url"])}" target="_blank" rel="noopener"><img src="{src}" alt="{html.escape(B["alt"])}" width="480" height="116"></a>'

def markup(embed):
    socials = ''.join(f'<a href="{html.escape(u)}" target="_blank" rel="noopener" aria-label="{html.escape(n)}">{ICONS[n]}</a>' for n, u in F['socials'] if u)
    follow = ''.join(f'<li>{x}</li>' for x in (link(p, embed) for p in F['follow_links']) if x)
    links = ''.join(x for x in (link(p, embed) for p in F['links']) if x)
    join = link(F['join'], embed, 'tbf-join', f'{t(F["join"][0])} <span class="tbf-arrow">{ARROW}</span>') if F.get('join') else ''
    about = '<span class="tbf-row">' + ''.join(x for x in (link(p, embed) for p in F['about_links']) if x) + '</span>'
    year = datetime.date.today().year
    return f'''<footer class="tbf">
  <div class="tbf-wrap">
    <div class="tbf-top">
      <div class="tbf-id">
        <a class="tbf-logo" href="{html.escape(F["home_url"])}"><img src="{logo(embed)}" alt="Tampa Bay Regional Planning Council" width="900" height="157"></a>
        <p class="tbf-contact"><a href="mailto:{html.escape(F["email"])}">{html.escape(F["email"])}</a><span class="tbf-bar" aria-hidden="true"></span><a href="tel:+1{re.sub(r"[^0-9]", "", F["phone"])}">{html.escape(F["phone"])}</a></p>
        <p class="tbf-addr"><a href="{html.escape(F["address"][1])}" target="_blank" rel="noopener">{html.escape(F["address"][0])}</a></p>
        <p class="tbf-mission">{about}</p>
        {join}
      </div>
      <div class="tbf-follow">
        <h2>{t(F["follow_title"])}</h2>
        <div class="tbf-socials">{socials}</div>
        {bay(embed)}
        <ul>{follow}</ul>
      </div>
    </div>
    <div class="tbf-bottom">
      <nav class="tbf-links" aria-label="Footer">{links}</nav>
      <div class="tbf-meta"><span class="tbf-updated" hidden>Page Last Updated:<b></b></span><span>Page Editor:<b>{html.escape(F["page_editor"])}</b></span><span>Public Records Custodian:<b>{html.escape(F["official"])}</b></span></div>
      <p class="tbf-legal">{html.escape(F["legal"])} © <span class="tbf-year">{year}</span> Tampa Bay Regional Planning Council.</p>
    </div>
  </div>
</footer>'''

# Scoped under #tbx-footer and written to hold up against the theme's own link, list, and heading styles.
CSS = '''#tbx-footer{--sans:"Public Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;--serif:"Merriweather",Georgia,serif;--ink:#084051;--sun:#E1B032;--line:#D9E3E6;font-weight:400;font-style:normal;letter-spacing:normal;text-transform:none;text-align:left}
#tbx-footer *,#tbx-footer *::before,#tbx-footer *::after{box-sizing:border-box}
#tbx-footer .tbf{background:#fff;color:#3D5560;font:400 1rem/1.6 var(--sans);border:0;margin:0;padding:0}
#tbx-footer .tbf-wrap{max-width:1680px;margin:0 auto;padding:3rem clamp(1.25rem,5vw,4.5rem) 1.75rem}
#tbx-footer a{color:var(--ink);text-decoration:none;font-weight:600;letter-spacing:normal;text-transform:none;box-shadow:none;background:none}
#tbx-footer a:hover,#tbx-footer a:focus-visible{color:var(--ink);text-decoration:underline;text-decoration-color:var(--sun);text-decoration-thickness:2px;text-underline-offset:5px}
#tbx-footer a:focus-visible,#tbx-footer .tbf-socials a:focus-visible{outline:2px solid var(--ink);outline-offset:3px;border-radius:3px}
#tbx-footer ul,#tbx-footer li{list-style:none;margin:0;padding:0;font-size:inherit;line-height:inherit}
#tbx-footer p{margin:0;padding:0;font:inherit;color:inherit}
#tbx-footer{margin:0;padding:0}
.elementor-widget-html:has(#tbx-footer),.elementor-widget-html:has(#tbx-footer)>.elementor-widget-container{margin:0!important;padding:0!important}
.e-con:has(>.elementor-widget-html #tbx-footer),.e-con:has(>.e-con-inner>.elementor-widget-html #tbx-footer){--padding-top:0px;--padding-bottom:0px;--padding-left:0px;--padding-right:0px;--margin-top:0px;--margin-bottom:0px;--gap:0px;--row-gap:0px;--min-height:0px;--border-top-width:0px;--border-bottom-width:0px}
#tbx-footer img{display:block;max-width:100%;height:auto;border:0;border-radius:0;box-shadow:none}
#tbx-footer .tbf-top{display:flex;align-items:flex-start;justify-content:space-between;gap:2.5rem 4rem}
#tbx-footer .tbf-id{flex:0 1 44rem;min-width:0}
#tbx-footer .tbf-logo{display:inline-block;margin:0 0 1.4rem}
#tbx-footer .tbf-logo img{width:min(360px,100%)}
#tbx-footer .tbf-contact{display:flex;flex-wrap:wrap;align-items:center;gap:.1rem .6rem;font-size:.95rem}
#tbx-footer .tbf-contact .tbf-bar{display:inline-block;width:2px;height:1.05em;margin:0 .25rem;background:#E59641}
#tbx-footer .tbf-addr{margin-top:.25rem;font-size:.95rem}
#tbx-footer .tbf-contact a,#tbx-footer .tbf-addr a{font-weight:500}
/* Links in a row with dividers between them. A divider that would start a wrapped line falls outside the row and is clipped away. */
#tbx-footer .tbf-mission{margin:calc(1.35rem - 4px) 0 -4px -4px;padding:4px 0 4px 4px;overflow:hidden}
#tbx-footer .tbf-row{display:flex;flex-wrap:wrap;margin-left:-1.6rem;row-gap:.45rem}
#tbx-footer .tbf-row a{position:relative;margin-left:1.6rem;white-space:nowrap}
#tbx-footer .tbf-row a::before{content:"";position:absolute;left:-.85rem;top:50%;width:2px;height:1.05em;margin-top:-.52em;background:#E59641}
#tbx-footer .tbf-join{display:inline-flex;align-items:center;gap:.55rem;margin-top:.9rem;font-weight:800;font-size:1.15rem}
#tbx-footer .tbf-join:hover{text-decoration:none}
#tbx-footer .tbf-arrow{width:24px;height:24px;border-radius:50%;background:linear-gradient(100deg,#E59641 0%,#E1B032 100%);color:#fff;display:inline-grid;place-items:center;transition:transform .18s ease}
#tbx-footer .tbf-join:hover .tbf-arrow{transform:translateX(3px)}
#tbx-footer .tbf-arrow svg{width:12px;height:12px;display:block}
#tbx-footer .tbf-follow{flex:none}
#tbx-footer .tbf-follow h2{margin:.35rem 0 .85rem;padding:0;font:700 1.15rem/1.25 var(--serif);color:var(--ink);letter-spacing:normal;text-transform:none}
#tbx-footer .tbf-socials{display:flex;gap:.6rem;margin:0 0 1.1rem}
#tbx-footer .tbf-socials a{width:42px;height:42px;border-radius:50%;background:var(--ink);color:#fff;display:inline-grid;place-items:center;transition:background-color .18s ease,transform .18s ease}
#tbx-footer .tbf-socials a:hover{background:#E59641;color:#fff;transform:translateY(-2px);text-decoration:none}
#tbx-footer .tbf-socials svg{width:23px;height:23px;display:block}
#tbx-footer .tbf-bay{display:block;width:calc(168px + 1.8rem);margin:.2rem 0 .7rem;transition:opacity .18s ease}
#tbx-footer .tbf-bay:hover{opacity:.8}
#tbx-footer .tbf-bay img{width:100%}
#tbx-footer .tbf-follow li{padding:.3rem 0}
#tbx-footer .tbf-bottom{border-top:1px solid var(--line);margin-top:2.5rem;padding-top:1.35rem}
#tbx-footer .tbf-links{display:flex;flex-wrap:wrap;gap:.4rem 1.6rem}
#tbx-footer .tbf-links a{font-weight:500;font-size:.9rem}
#tbx-footer .tbf-meta{display:flex;flex-wrap:wrap;gap:.25rem 2.5rem;margin-top:1rem;color:#5B727B;font-size:.9rem}
#tbx-footer .tbf-meta [hidden]{display:none}
#tbx-footer .tbf-meta b{color:var(--ink);font-weight:600;margin-left:.35rem}
#tbx-footer .tbf-legal{margin-top:1.2rem;font-size:.82rem;line-height:1.55;color:#5B727B}
@media (max-width:800px){#tbx-footer .tbf-top{flex-direction:column;gap:2rem}#tbx-footer .tbf-id{flex:none}#tbx-footer .tbf-wrap{padding-top:2.5rem}#tbx-footer .tbf-links{gap:.6rem 1.5rem}#tbx-footer .tbf-meta{flex-direction:column;gap:.3rem}}
@media (prefers-reduced-motion:reduce){#tbx-footer .tbf-arrow,#tbx-footer .tbf-socials a{transition:none}#tbx-footer .tbf-join:hover .tbf-arrow,#tbx-footer .tbf-socials a:hover{transform:none}}
'''

# Fills in the year and, on the live site, the date this page or post was last changed (read from WordPress).
JS = r'''(function(){ var R=document.getElementById('tbx-footer'); if(!R) return;
  var y=R.querySelector('.tbf-year'); if(y) y.textContent=new Date().getFullYear();
  var u=R.querySelector('.tbf-updated'); if(!u) return;
  function show(d){ var dt=new Date(d); if(isNaN(dt)) return; u.querySelector('b').textContent=dt.toLocaleDateString('en-US',{month:'short',day:'2-digit',year:'numeric'}); u.hidden=false; }
  if(R.hasAttribute('data-preview')){ show(R.getAttribute('data-preview')); return; }
  var c=document.body.className, m=c.match(/\bpage-id-(\d+)\b/), kind='pages';
  if(!m){ m=c.match(/\bpostid-(\d+)\b/); kind=/\bsingle-tribe_events\b/.test(c)?'':'posts'; }
  if(!m||!kind) return;
  fetch('/wp-json/wp/v2/'+kind+'/'+m[1]+'?_fields=modified',{credentials:'same-origin'}).then(function(r){ return r.ok?r.json():null; }).then(function(j){ if(j&&j.modified) show(j.modified); }).catch(function(){});
})();'''

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@700;900&family=Public+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

def block(embed):
    pv = '' if embed else f' data-preview="{datetime.date.today().isoformat()}T12:00:00"'
    return f'<!-- TBRPC footer: generated by wordpress/build_footer.py, do not edit by hand -->\n{FONTS}\n<style>\n{CSS}</style>\n<div id="tbx-footer"{pv}>\n{markup(embed)}\n</div>\n<script>\n{JS}\n</script>\n'

if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'dist'), exist_ok=True)
    open(os.path.join(HERE, 'dist', 'footer.html'), 'w', encoding='utf-8').write(block(True))
    body = block(False)
    miss = ('<p><b>Still need a live address</b> (shown here, left out of the live code until they have one): ' + ', '.join(t(m) for m in MISSING) + '.</p>') if MISSING else '<p>Every link has an address.</p>'
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Footer Preview | TBRPC</title>
<style>body{{margin:0;font:400 1rem/1.6 "Public Sans",system-ui,sans-serif;color:#22343B;background:#fff}}.note{{max-width:60rem;margin:0 auto;padding:3rem clamp(1.25rem,5vw,4.5rem) 5rem}}.note h1{{font:700 1.6rem/1.25 Merriweather,Georgia,serif;color:#084051;margin:0 0 .75rem}}.note a{{color:#084051}}</style></head><body>
<div class="note"><h1>Footer preview for the live site</h1><p>This is the new white footer on its own. On the live site, "Page Last Updated" is read from WordPress for each page. <a href="../wp-header/">See the header preview.</a></p>{miss}</div>
{body}</body></html>'''
    open(os.path.join(CONCEPT, 'wp-footer', 'index.html'), 'w', encoding='utf-8').write(page)
    print('built footer; links still needing an address:', len(MISSING), MISSING)
