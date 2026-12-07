"""Export the live Document Library (Document Library Pro on tbrpc.org) to content/library.json.

Pulls every entry from the public WordPress REST API, then sorts each one into the
library concept's facets: kind (document or meeting materials), type, programs,
committees, and, for meeting materials, the meeting and its date.

Run from the repo root:  python3 -I content/library_export.py
"""
import html, json, pathlib, re, urllib.request, datetime as dt

API = 'https://tbrpc.org/wp-json/wp/v2/'
OUT = pathlib.Path(__file__).parent / 'library.json'


def get(path):
    req = urllib.request.Request(API + path, headers={'User-Agent': 'tbrpc-concept-export'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def all_docs():
    out, page = [], 1
    while True:
        batch = get(f'dlp_document?per_page=100&page={page}&_fields=id,date,modified,link,title,doc_categories,doc_tags')
        if not isinstance(batch, list) or not batch:
            break
        out += batch
        if len(batch) < 100:
            break
        page += 1
    return out


# Live doc tags split into two facets
PROGRAM_TAGS = {
    'Economic Development': 'Economic Development',
    'Emergency Preparedness': 'Emergency Management',
    'Environmental Planning': 'Environmental Planning',
    'Resiliency Planning': 'Resiliency Planning',
    'Technical Assistance': 'Technical Assistance',
    'Stormwater Funding': 'Environmental Planning',
    'Clean Air Tampa Bay': 'Environmental Planning',
}
COMMITTEE_TAGS = {
    'Tampa Bay Regional Planning Council': 'Council',
    'Agency on Bay and Coastal Management': 'Agency on Bay and Coastal Management',
    'Tampa Bay Local Emergency Planning Committee': 'Local Emergency Planning Committee',
    'Tampa Bay Regional Resiliency Coalition': 'Regional Resiliency Coalition',
    'Tampa Bay Regional Resiliency Coalition Work Groups': 'Regional Resiliency Coalition',
    'Stormwater Committee': 'Stormwater Education and Training Committee',
    'Courtney Campbell': 'Courtney Campbell Scenic Highway',
    'Comprehensive Economic Development Strategy Committee': 'CEDS Committee',
    'Clean Air Tampa Bay': 'Clean Air Tampa Bay',
}
COMMITTEE_PROGRAM = {
    'Agency on Bay and Coastal Management': 'Environmental Planning',
    'Local Emergency Planning Committee': 'Emergency Management',
    'Regional Resiliency Coalition': 'Resiliency Planning',
    'Stormwater Education and Training Committee': 'Environmental Planning',
    'CEDS Committee': 'Economic Development',
    'Courtney Campbell Scenic Highway': 'Environmental Planning',
}
# Meeting titles name the committee even when the entry has no tag
TITLE_COMMITTEE = [
    (r'\bABCM\b|Bay and Coastal', 'Agency on Bay and Coastal Management'),
    (r'\bLEPC\b|\bHMEP\b|Emergency Planning', 'Local Emergency Planning Committee'),
    (r'Resiliency Coalition|Coalition|Work ?Group|\bWG\b|RISWG|Sustainability and Resiliency Network', 'Regional Resiliency Coalition'),
    (r'Stormwater', 'Stormwater Education and Training Committee'),
    (r'Courtney Campbell|Scenic Highway|\bCAC\b', 'Courtney Campbell Scenic Highway'),
    (r'\bCEDS\b', 'CEDS Committee'),
    (r'Clean Air', 'Clean Air Tampa Bay'),
    (r'\bTBRPC\b|Council Meeting|Executive Budget|Nominating', 'Council'),
]

# Document type, first match wins
TYPES = [
    ('Governance and Membership', r'Annual Report|Roster|Policies|About the LEPC|Bylaws'),
    ('Funding and Grants', r'Funding|Funded|NOFO|\bRFP\b|Application'),
    ('Reports and Studies', r'Analysis|Study|Report|Assessment|Impacts?\b|Profile|White Paper|Debrief|Survey|Projections|Valuation'),
    ('Plans and Strategies', r'\bPlan\b|Strategy|\bCEDS\b|Strategic|Guidebook|Ordinance'),
    ('Guides and Toolkits', r'Guide|Toolkit|Template|Evacuate or Stay|Materials|Presentation|Resources|Hub$'),
    ('Reports and Studies', r'.'),
]
MEETINGISH = r'Meeting|Agenda|Webinar|Summit|Forum|Session|Committee|Workshop|\bWG\b|Work ?Group|Network'

# Superseded editions: older title -> newer title
SUPERSEDED = {
    'TBRPC Initiatives Plan 2019-2024': 'TBRPC Initiatives Plan 2025-2029',
    'TBRPC Strategic Policy Plan': 'TBRPC Initiatives Plan 2025-2029',
    'TBRPC Regulatory Plan, 2022-2023': 'TBRPC Regulatory Plan, 2024-2025',
    'TBRPC Regulatory Plan, 2023-2024': 'TBRPC Regulatory Plan, 2024-2025',
    'FY2026 Stormwater Education Funding Application Materials': 'FY2027 Stormwater Education Funding Application Materials',
    'LEPC HAZMAT Plan': '2025 Hazardous Materials Emergency Plan',
    '2023 Hazardous Materials Emergency Plan': '2025 Hazardous Materials Emergency Plan',
    'FY2025 Stormwater Education Application': 'FY2027 Stormwater Education Funding Application Materials',
    'FY2024 Stormwater Education Application': 'FY2027 Stormwater Education Funding Application Materials',
    'FY2025 Stormwater Funding NOFO': 'FY2027 Stormwater Education Funding Application Materials',
    'Stormwater Funding RFP 2024': 'FY2027 Stormwater Education Funding Application Materials',
}

MONTHS = 'January|February|March|April|May|June|July|August|September|October|November|December'


def clean(t):
    t = html.unescape(t).replace('–', '-').replace('—', '-')
    t = re.sub(r'\s+', ' ', t).strip()
    t = re.sub(r',? TBRPC,? (\d{4})$', r', \1', t)   # "White Paper TBRPC, 2026" -> "White Paper, 2026"
    t = re.sub(r',? TBRPC$', '', t)
    return t


def meeting_date(title):
    m = re.search(rf'({MONTHS})\.? (\d{{1,2}}),? (\d{{4}})', title)
    if not m:
        return None
    try:
        return dt.datetime.strptime(f'{m.group(1)} {m.group(2)} {m.group(3)}', '%B %d %Y').date().isoformat()
    except ValueError:
        return None


def main():
    tags = {t['id']: html.unescape(t['name']) for t in get('doc_tags?per_page=100&_fields=id,name')}
    cats = {t['id']: html.unescape(t['name']) for t in get('doc_categories?per_page=100&_fields=id,name')}
    rows = []
    for d in all_docs():
        title = clean(d['title']['rendered'])
        tnames = [tags.get(t, '') for t in d['doc_tags']]
        cnames = [cats.get(c) for c in d['doc_categories']]
        # Entries filed only under Meeting Materials count as meetings when the title says so;
        # plans, reports, and funding notices filed there are treated as documents
        kind = 'meeting' if ('Meeting Materials' in cnames and 'Document Library' not in cnames
                             and (meeting_date(title) or re.search(MEETINGISH, title, re.I))) else 'document'
        committees = sorted({COMMITTEE_TAGS[t] for t in tnames if t in COMMITTEE_TAGS})
        if not committees:
            for pat, name in TITLE_COMMITTEE:
                if re.search(pat, title, re.I):
                    committees = [name]
                    break
        programs = {PROGRAM_TAGS[t] for t in tnames if t in PROGRAM_TAGS}
        programs |= {COMMITTEE_PROGRAM[c] for c in committees if c in COMMITTEE_PROGRAM}
        row = {
            'title': title,
            'date': d['date'][:10],
            'link': d['link'],
            'kind': kind,
            'programs': sorted(programs),
            'committees': committees,
        }
        if kind == 'meeting':
            row['type'] = 'Meeting Materials'
            md = meeting_date(title)
            if md:
                row['meeting_date'] = md
        else:
            row['type'] = next(name for name, pat in TYPES if re.search(pat, title, re.I))
            if title in SUPERSEDED:
                row['newer'] = SUPERSEDED[title]
        rows.append(row)
    rows.sort(key=lambda r: (r.get('meeting_date') or r['date']), reverse=True)
    OUT.write_text(json.dumps({'source': 'https://tbrpc.org/document-library/ (WordPress REST API, dlp_document)',
                               'exported': dt.date.today().isoformat(), 'documents': rows}, indent=1, ensure_ascii=False))
    from collections import Counter
    print(len(rows), 'entries;', Counter(r['type'] for r in rows))


if __name__ == '__main__':
    main()
