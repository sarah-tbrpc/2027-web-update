#!/usr/bin/env python3
"""Recent Projects posts: draft content in the Single Project template's format.

Fill in an entry in project_posts.json and run this script. dist/posts/<slug>.html is plain post content
(first paragraph, buttons, headings, lists, then a "Project Details" heading whose section becomes the
sidebar). Paste it into the WordPress Code editor, or one Text Editor widget in an Elementor post.
The layout itself comes from dist/project-template.html (build_project_template.py).
Text in [square brackets] is a placeholder: it shows yellow in the preview and the script lists it.

Previews (live header and footer, template applied) go to concepts/b-explore/wp-project-post/<slug>.html.
"""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
S = '/about/services/'
PROGRAM_URL = {
    'Resiliency Planning': S + 'resiliency-planning/',
    'Emergency Management': S + 'emergency-management/',
    'Environmental Planning': S + 'environmental-planning/',
    'Economic Development': S + 'economic-development/',
    'Data & Technology': S + 'civic-technology/',
}
REQUEST = S + 'request-assistance/'
STATUS_CLASS = {'Upcoming': 'upcoming', 'In Progress': 'active', 'Ongoing': 'ongoing', 'Completed': 'done'}

I_DL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 2h9l5 5v15H6z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M14 2v6h6M13 11v7M9.5 14.5L13 18l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h10M9 4l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_EXT = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M6 3H3v10h10v-3M9 3h4v4M13 3L7 9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
I_AWARD = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="9" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8.5 14L7 22l5-3 5 3-1.5-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'


def t(s):
    """Escape text and mark [placeholders]."""
    return re.sub(r'\[([^\]]+)\]', r'<span class="tbd">[\1]</span>', html.escape(s, quote=False))


def ext(href):
    return href.startswith('http') and 'tbrpc.org/' not in href.split('?')[0][:30]


def a(text, href, cls=''):
    tgt = ' target="_blank" rel="noopener"' if ext(href) else ''
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} href="{html.escape(href)}"{tgt}>{text}</a>'


def body(d, mark=True):
    """Post content in the Single Project template's format (see build_project_template.py).
    Paste into the WordPress editor (Code editor) or one Text Editor widget. Status, program, and county
    come from the post's tags, so they are not written here."""
    T = t if mark else (lambda s: html.escape(s, quote=False))
    out = [f'<p>{T(d["summary"])}</p>']
    dls = d.get('downloads') or []
    btns = []
    if dls and d.get('download_button', True):
        btns.append((d.get('download_label', 'Download the Report'), dls[0][1]))
    btns += [tuple(x) for x in (d.get('links') or [])][:2 - len(btns)]
    if btns:
        out.append('<div class="wp-block-buttons">' + ''.join(
            f'<div class="wp-block-button"><a class="wp-block-button__link" href="{html.escape(h)}"'
            + (' target="_blank" rel="noopener"' if ext(h) else '') + f'>{T(x)}</a></div>' for x, h in btns) + '</div>')
    if d.get('video'):
        # a YouTube link on its own line inside an embed block: WordPress turns it into a player
        out.append('<figure class="wp-block-embed is-type-video is-provider-youtube wp-block-embed-youtube wp-embed-aspect-16-9 wp-has-aspect-ratio">'
                   f'<div class="wp-block-embed__wrapper">\n{html.escape(d["video"])}\n</div></figure>')
    if d.get('recognition'):
        out.append(f'<blockquote><p>{T(d["recognition"])}</p></blockquote>')
    if d.get('overview'):
        out.append('<h2>About the Project</h2>' + ''.join(f'<p>{T(p)}</p>' for p in d['overview']))
    if d.get('findings'):
        out.append(f'<h2>{T(d.get("findings_heading", "Key Findings"))}</h2><ul>' + ''.join(f'<li>{T(x)}</li>' for x in d['findings']) + '</ul>')
    if d.get('gallery'):
        if d.get('gallery_heading'): out.append(f'<h3>{T(d["gallery_heading"])}</h3>')
        out.append('<figure class="wp-block-gallery has-nested-images columns-3 is-cropped">' + ''.join(
            f'<figure class="wp-block-image"><a href="{html.escape(src)}"><img src="{html.escape(src)}" alt="{html.escape(alt)}"></a>'
            f'<figcaption class="wp-element-caption">{T(cap)}</figcaption></figure>' for cap, src, alt in d['gallery']) + '</figure>')
    # Deliverables & Resources: each deliverable linked to its file or page when it has one, then other files
    items = [(x, None) if isinstance(x, str) else tuple(x) for x in d.get('deliverables') or []]
    lis = [f'<li>{a(T(x), h) if h else T(x)}</li>' for x, h in items]
    lis += [f'<li>{a(T(n), h)} {T(m)}</li>'.replace(' </li>', '</li>') for n, h, m in (d.get('downloads') or [])]
    if lis:
        out.append('<h2>Deliverables &amp; Resources</h2><ul>' + ''.join(lis) + '</ul>')
    rows = []
    if d.get('area'): rows.append(('Area', T(d['area'])))
    if d.get('type'): rows.append(('Type', T(d['type'])))
    if d.get('timeline'): rows.append(('Timeframe', T(d['timeline'])))
    if d.get('partners'): rows.append(('Partners', '<br>'.join(T(x) if isinstance(x, str) else a(T(x[0]), x[1]) for x in d['partners'])))
    if d.get('funding'): rows.append(('Funding', T(d['funding'])))
    out.append('<h2>Project Details</h2><ul>' + ''.join(f'<li><strong>{k}:</strong> {v}</li>' for k, v in rows) + '</ul>')
    if d.get('contact'):
        name, title, email, phone = d['contact']
        out.append(f'<h2>Questions?</h2><p><strong>{T(name)}</strong><br>{T(title)}<br>'
                   f'<a href="mailto:{html.escape(email)}">{T(email)}</a><br>{T(phone)}</p>')
    if d.get('why'):
        out.append(f'<h2>For Members</h2><p>{T(d["why"])}</p>')
    return '\n'.join(out)


SLUGS = {'Upcoming': 'upcoming-project', 'In Progress': 'active-project', 'Ongoing': 'ongoing-project', 'Completed': 'completed-project'}


def preview(d, content, body_class=''):
    """Live header, a mock of the Single Project template page (meta tags, post classes, the template
    widget, then the Post Content widget), and the live footer."""
    # WordPress turns a YouTube link on its own line into a player; do the same here
    content = re.sub(r'(<div class="wp-block-embed__wrapper">)\s*https://www\.youtube\.com/watch\?v=([\w-]{11})\s*(</div>)',
                     r'\1<iframe src="https://www.youtube-nocookie.com/embed/\2" title="Video" allowfullscreen></iframe>\3', content)
    import build_project_template as bt
    head = open(os.path.join(HERE, 'dist', 'header-global.html')).read()
    foot = open(os.path.join(HERE, 'dist', 'footer.html')).read()
    # the post's live tags (preview_tags), else tags implied by status and programs
    tags = d.get('preview_tags') or [SLUGS.get(d.get('status', 'Completed'), 'completed-project')] + [
        g[1][0] for p in d.get('programs') or [] for g in bt.CFG['programs'] if g[0] == p]
    pid = d.get('post_id', 0)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(d["title"])} - Tampa Bay Regional Planning Council</title>'
            f'<meta property="og:title" content="{html.escape(d["title"])}"><meta property="og:image" content="{html.escape(d.get("image", ""))}">'
            f'<style>body{{margin:0}}</style></head><body class="single single-post postid-{pid} {body_class}">\n{head}\n'
            f'<div data-elementor-type="single-post" class="elementor post category-recent-projects {" ".join("tag-" + x for x in tags)}">\n'
            f'<div class="e-con"><div class="elementor-widget elementor-widget-html">{bt.widget()}</div></div>\n'
            f'<div class="e-con"><div class="elementor-widget elementor-widget-theme-post-content"><div class="elementor-widget-container">\n{content}\n</div></div></div>\n'
            f'</div>\n{foot}</body></html>\n')


def main():
    data = json.load(open(os.path.join(HERE, 'project_posts.json')))
    out = os.path.join(HERE, 'dist', 'posts'); os.makedirs(out, exist_ok=True)
    prev = os.path.join(ROOT, 'concepts', 'b-explore', 'wp-project-post'); os.makedirs(prev, exist_ok=True)
    for slug, d in data.items():
        if slug.startswith('_'): continue
        open(os.path.join(out, slug + '.html'), 'w').write(body(d, mark=False) + '\n')
        open(os.path.join(prev, slug + '.html'), 'w').write(preview(d, body(d)))
        strs = []
        def walk(x):
            if isinstance(x, str): strs.append(x)
            elif isinstance(x, list): [walk(y) for y in x]
            elif isinstance(x, dict): [walk(y) for y in x.values()]
        walk(d)
        todo = sorted({m for x in strs for m in re.findall(r'\[([^\]]+)\]', x)})
        print(f'built dist/posts/{slug}.html' + (f'  ** {len(todo)} placeholder(s) to fill: ' + '; '.join(todo) if todo else ''))


def starter():
    """Preview of the blank starter (project-post-starter.html), shown as a signed-in staff member sees it."""
    content = open(os.path.join(HERE, 'project-post-starter.html')).read()
    d = {'title': '[Project Title]', 'image': '', 'status': 'In Progress', 'programs': ['Resiliency Planning'], 'post_id': 0,
         'preview_tags': ['active-project', 'resiliency-planning-projects', 'pinellas']}
    prev = os.path.join(ROOT, 'concepts', 'b-explore', 'wp-project-post', 'starter.html')
    open(prev, 'w').write(preview(d, content, 'logged-in'))
    print('built wp-project-post/starter.html')


if __name__ == '__main__':
    main()
    starter()
