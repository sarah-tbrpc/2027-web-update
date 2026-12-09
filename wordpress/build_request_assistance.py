#!/usr/bin/env python3
"""Request Technical Assistance page for tbrpc.org (Gravity Forms + two Elementor HTML widgets).

Writes:
  dist/request-assistance-form.json   import in Forms > Import/Export > Import Forms
  dist/request-assistance-top.html    HTML widget above the form: breadcrumb, title, intro, and the form's styling
  dist/request-assistance-side.html   HTML widget beside the form: How It Works card and links

Page layout in Elementor (no banner, like the Document Library):
  [ HTML widget: request-assistance-top.html                        ]
  [ Shortcode widget: [gravityform id="N" title="false" description="false" ajax="true"] | HTML widget: request-assistance-side.html ]
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

LEDE = ('Member governments and public agencies can contract directly with the Council for planning support, '
        'with a simpler process than a typical procurement. Submit a request below, and Council staff will contact you to discuss your project.')
NOTE = 'Nonprofits and businesses can also contract with the Council at standard rates using this form.'
CONFIRM = ('<h2>Thank You. We Have Your Request.</h2><p>Council staff will contact you to discuss '
           'your project. A copy of your request has been sent to {Email:4}.</p>')
HELP = ['Planning or policy', 'Economic or fiscal analysis', 'Vulnerability assessment', 'GIS or mapping',
        '3D, AR, or visualization', 'Grant writing', 'Emergency exercise', 'Public engagement', 'Not sure yet']
WHEN = ['Exploring, no deadline', 'Within 3 months', 'Within 1 month', 'Urgent']
BUDGET = ['Not sure', 'Under $10,000', '$10,000 to $50,000', '$50,000 to $150,000', 'Over $150,000']
STEPS = [('You describe the need.', 'A sentence or a page.'),
         ('We scope the project.', 'A short call, then a written estimate at member rates.'),
         ('You approve the estimate.', 'Your manager or board signs off.'),
         ('We get started.', 'We set the schedule together.')]
LINKS = [('All Services', '/about/services/'), ('Recent Projects', '/projects/')]


def field(id, type, label, span=12, required=False, **kw):
    f = {'type': type, 'id': id, 'label': label, 'adminLabel': '', 'isRequired': required, 'size': 'large',
         'errorMessage': '', 'visibility': 'visible', 'inputs': None, 'formId': 0, 'description': '',
         'allowsPrepopulate': False, 'inputMask': False, 'inputMaskValue': '', 'inputType': '', 'labelPlacement': '',
         'descriptionPlacement': '', 'subLabelPlacement': '', 'placeholder': '', 'cssClass': '', 'inputName': '',
         'noDuplicates': False, 'defaultValue': '', 'choices': '', 'conditionalLogic': '', 'productField': '',
         'layoutGridColumnSpan': span, 'enableEnhancedUI': 0, 'fields': ''}
    f.update(kw)
    return f


def choices(items, selected=None):
    return [{'text': t, 'value': t, 'isSelected': t == selected, 'price': ''} for t in items]


def form():
    fields = [
        field(1, 'text', 'Your name', 6, True),
        field(2, 'text', 'Title', 6),
        field(3, 'text', 'Government, Agency, or Organization', 6, True),
        field(4, 'email', 'Email', 6, True),
        field(5, 'phone', 'Phone', 6, phoneFormat='standard'),
        field(6, 'select', 'When do you need it?', 6, choices=choices(WHEN, WHEN[0])),
        field(7, 'checkbox', 'What kind of help?', 12, cssClass='tbx-ra-help',
              choices=choices(HELP), inputs=[{'id': f'7.{i + 1}', 'label': t, 'name': ''} for i, t in enumerate(HELP)]),
        field(8, 'textarea', 'Tell us about the project', 12, True,
              placeholder='What decision are you trying to make and what would help you make it?'),
        field(9, 'select', 'Budget range (optional)', 6, choices=choices(BUDGET, BUDGET[0])),
        field(10, 'text', 'Funding source (optional)', 6, placeholder='General fund, grant, CDBG-DR...'),
    ]
    staff = {'id': 'tbxrastaff0001', 'name': 'Staff: New Request', 'isActive': True, 'event': 'form_submission',
             'toType': 'email', 'to': '{admin_email}', 'bcc': '', 'from': '{admin_email}', 'fromName': 'TBRPC Website',
             'replyTo': '{Email:4}', 'subject': 'Assistance Request: {Organization:3}',
             'message': '{all_fields}', 'disableAutoformat': False, 'routing': None}
    requester = {'id': 'tbxrareply0001', 'name': 'Requester: Copy of Request', 'isActive': True,
                 'event': 'form_submission', 'toType': 'field', 'toField': '4', 'to': '4', 'bcc': '',
                 'from': '{admin_email}', 'fromName': 'Tampa Bay Regional Planning Council', 'replyTo': '',
                 'subject': 'We Received Your Request for Assistance',
                 'message': '<p>Thank you for contacting the Tampa Bay Regional Planning Council. Council staff will contact you '
                            'to discuss your project.</p><p>Here is a copy of your request:</p>{all_fields}',
                 'disableAutoformat': False, 'routing': None}
    conf = {'id': 'tbxraconf0001', 'name': 'Default Confirmation', 'isDefault': True, 'type': 'message',
            'message': CONFIRM, 'url': '', 'pageId': '', 'queryString': '', 'disableAutoformat': False}
    f = {'title': 'Request Technical Assistance', 'description': '', 'labelPlacement': 'top_label',
         'descriptionPlacement': 'below', 'subLabelPlacement': 'below', 'cssClass': 'tbx-ra',
         'button': {'type': 'text', 'text': 'Send Request', 'imageUrl': '', 'conditionalLogic': None},
         'fields': fields, 'version': '2.8.0', 'id': 0, 'is_active': '1', 'is_trash': '0',
         'markupVersion': 2, 'requiredIndicator': 'text', 'customRequiredIndicator': '(Required)',
         'validationSummary': True, 'enableHoneypot': True, 'enableAnimation': False, 'save': {'enabled': False},
         'limitEntries': False, 'scheduleForm': False, 'requireLogin': False,
         'notifications': {staff['id']: staff, requester['id']: requester},
         'confirmations': {conf['id']: conf}}
    return {'0': f, 'version': '2.8.0'}


CSS = '''
.tbx-ra-top{--n:#0E2229;--hd:#18596B;--ink:#1F2D33;--ink2:#4A5A60;--sun:#E59642;font-family:"Public Sans",system-ui,sans-serif;color:var(--ink);max-width:1221px;margin:0 auto;padding-top:clamp(2rem,3.5vw,3.125rem)}
.tbx-ra-top nav ol{display:flex;flex-wrap:wrap;align-items:center;list-style:none;margin:0 0 1.25rem!important;padding:0!important;font-size:.9rem;color:var(--ink2)}
.tbx-ra-top nav li{margin:0!important;padding:0!important;display:flex;align-items:center;line-height:1.5}
.tbx-ra-top nav li+li::before{content:"\\203A";margin:0 .55rem;opacity:.7;font-size:1.15em;line-height:1}
.tbx-ra-top nav a{color:var(--n);text-decoration:underline;text-underline-offset:3px}
.tbx-ra-top h1{font:900 clamp(34px,4.2vw,54px)/1.05 "Merriweather",Georgia,serif!important;color:var(--hd)!important;margin:0 0 .9rem!important;padding:0!important;letter-spacing:normal}
.tbx-ra-top p{font-size:1.1rem;line-height:1.6;color:var(--ink2);max-width:none!important;margin:0 0 2rem}

/* Gravity Forms: the form's CSS class is tbx-ra, so its wrapper is .tbx-ra_wrapper */
.tbx-ra_wrapper{--n:#0E2229;--t:#18596B;--line:#C9D5D9;--ink:#1F2D33;--ink2:#4A5A60;font-family:"Public Sans",system-ui,sans-serif!important;color:var(--ink)}
.tbx-ra_wrapper .gform_fields{display:grid!important;grid-template-columns:repeat(12,minmax(0,1fr))!important;row-gap:1.5rem!important;column-gap:1.5rem!important;list-style:none;margin:0!important;padding:0!important}
.tbx-ra_wrapper .gfield{grid-column:span 12;margin:0!important;padding:0!important;border:0!important;min-width:0}
.tbx-ra_wrapper .gfield--width-half{grid-column:span 6}
.tbx-ra_wrapper fieldset.gfield{border:0!important;padding:0!important;margin:0!important}
.tbx-ra_wrapper .gform_validation_container,.tbx-ra_wrapper .gfield--type-honeypot,.tbx-ra_wrapper .gform_hidden{display:none!important;position:absolute!important;left:-9000px!important}
.tbx-ra_wrapper .gfield_required{margin:0 0 0 .35rem!important;padding:0!important;font-style:normal!important;font-weight:500!important;font-size:.8rem!important;color:var(--ink2)!important}
.tbx-ra_wrapper .gfield_description{font-size:.85rem;color:var(--ink2);margin-top:.35rem}
@media (max-width:640px){.tbx-ra_wrapper .gfield--width-half{grid-column:span 12}}
@media (max-width:767px){.tbx-ra-top{padding-left:20px;padding-right:20px}.tbx-ra_wrapper{padding-left:20px!important;padding-right:20px!important;margin-bottom:2.5rem!important}}
.tbx-ra_wrapper .gfield_label,.tbx-ra_wrapper legend.gfield_label{gap:0!important;column-gap:0!important;font:700 .92rem/1.3 "Public Sans",system-ui,sans-serif!important;color:var(--ink)!important;margin:0 0 .45rem!important;padding:0!important}
.tbx-ra_wrapper .gfield_required{font-weight:500;color:var(--ink2)!important;font-size:.8rem}
/* Validation: a calm summary and short red text under each field, not boxed blocks */
.tbx-ra_wrapper .gform_validation_errors{margin:0 0 1.75rem!important;padding:1rem 1.25rem!important;border:1px solid #C0392B!important;border-left-width:4px!important;border-radius:8px!important;background:#FDF3F2!important;box-shadow:none!important}
.tbx-ra_wrapper .gform_validation_errors>h2,.tbx-ra_wrapper .gform_submission_error{font:700 1rem/1.4 var(--sans,"Public Sans",sans-serif)!important;color:#A52A1E!important;margin:0!important;padding:0!important;display:flex!important;gap:.5rem;align-items:center}
.tbx-ra_wrapper .gform_validation_errors .gform-icon,.tbx-ra_wrapper .gform_validation_errors>h2 .gform-icon{position:static!important;inset:auto!important;transform:none!important;font-size:1.1rem!important;width:auto!important;height:auto!important;border:0!important;background:none!important;color:#A52A1E!important;flex:0 0 auto;margin:0!important}
.tbx-ra_wrapper .gform_validation_errors:focus{outline:none!important}
.tbx-ra_wrapper .gform_validation_errors>ol{margin:.5rem 0 0 1.4rem!important;padding:0!important;list-style:disc!important}
.tbx-ra_wrapper .gform_validation_errors>ol li{font:400 .9rem/1.5 var(--sans,"Public Sans",sans-serif)!important;color:#A52A1E!important;margin:0!important;padding:0!important}
.tbx-ra_wrapper .gform_validation_errors>ol a{color:inherit!important;text-decoration:underline!important}
.tbx-ra_wrapper .gfield_validation_message,.tbx-ra_wrapper .validation_message{background:none!important;border:0!important;padding:.4rem 0 0!important;margin:0!important;font:500 .875rem/1.4 var(--sans,"Public Sans",sans-serif)!important;color:#A52A1E!important}
.tbx-ra_wrapper .gfield_error input:not([type=radio]):not([type=checkbox]),.tbx-ra_wrapper .gfield_error textarea,.tbx-ra_wrapper .gfield_error select{border-color:#C0392B!important}
.tbx-ra_wrapper .gfield_error legend,.tbx-ra_wrapper .gfield_error label.gfield_label{color:inherit!important}
/* Confirmation after sending */
.tbx-ra_wrapper.gform_confirmation_wrapper,.gform_confirmation_wrapper.tbx-ra_wrapper{margin-bottom:clamp(3rem,6vw,5rem)}
.tbx-ra_wrapper .gform_confirmation_message{padding:1.5rem 1.75rem;border:1px solid var(--line,#D6E1E4);border-left:4px solid var(--t,#18596B);border-radius:12px;background:#F3F7F8;font:400 1.05rem/1.6 var(--sans,"Public Sans",sans-serif);color:var(--ink,#1F2D33)}
.tbx-ra_wrapper .gform_confirmation_message h2{font:700 clamp(1.35rem,2.2vw,1.6rem)/1.25 var(--serif,"Merriweather",Georgia,serif)!important;color:var(--hd,#18596B)!important;margin:0 0 .5rem!important;padding:0!important}
.tbx-ra_wrapper .gform_confirmation_message p{margin:0!important;max-width:none!important}
.tbx-ra_wrapper input[type=text],.tbx-ra_wrapper input[type=email],.tbx-ra_wrapper input[type=tel],.tbx-ra_wrapper select,.tbx-ra_wrapper textarea{width:100%!important;min-height:46px;padding:.6rem .85rem!important;border:1.5px solid var(--line)!important;border-radius:8px!important;background-color:#fff!important;font:500 1rem "Public Sans",system-ui,sans-serif!important;color:var(--ink)!important;box-shadow:none!important}
.tbx-ra_wrapper textarea{min-height:120px;height:120px!important;line-height:1.5}
.tbx-ra_wrapper input:focus,.tbx-ra_wrapper select:focus,.tbx-ra_wrapper textarea:focus{border-color:var(--t)!important;outline:3px solid rgba(24,89,107,.18)!important;outline-offset:0}
.tbx-ra_wrapper ::placeholder{color:#7A8A90!important;opacity:1}
.tbx-ra_wrapper .tbx-ra-help .gfield_checkbox{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:repeat(6,auto);grid-auto-flow:column;gap:.75rem 1.5rem}
.tbx-ra_wrapper .gchoice{display:flex!important;align-items:center;gap:0!important;margin:0!important}
.tbx-ra_wrapper .gchoice input[type=checkbox]{width:20px!important;height:20px!important;margin:0 .6rem 0 0!important;accent-color:var(--t);flex:none}
.tbx-ra_wrapper fieldset.gfield>legend.gfield_label{float:left;width:100%;margin-bottom:.6rem!important}
.tbx-ra_wrapper fieldset.gfield>legend+*{clear:both}
.tbx-ra_wrapper .ginput_container_checkbox{padding-bottom:.35rem}
.tbx-ra_wrapper .gfield_radio{display:flex!important;flex-direction:row!important;flex-wrap:wrap!important;justify-content:flex-start!important;align-items:center!important;gap:.6rem 2rem;min-height:46px}
.tbx-ra_wrapper .gfield_radio .gchoice{width:auto!important;flex:none}
.tbx-ra_wrapper .gchoice input[type=radio]{width:20px!important;height:20px!important;margin:0 .6rem 0 0!important;accent-color:var(--t);flex:none}
.tbx-ra_wrapper .gchoice label{font:500 .95rem/1.3 "Public Sans",system-ui,sans-serif!important;color:var(--ink)!important;margin:0!important;max-width:none!important}
.tbx-ra_wrapper .ginput_container_consent{display:flex!important;align-items:flex-start;gap:.6rem}
.tbx-ra_wrapper .ginput_container_consent input[type=checkbox]{width:20px!important;height:20px!important;margin:.15rem 0 0!important;flex:none;accent-color:var(--t)}
.tbx-ra_wrapper .ginput_container_consent label{font:400 .95rem/1.45 "Public Sans",system-ui,sans-serif!important;color:var(--ink2)!important;margin:0!important;padding:0!important;max-width:none!important}
.tbx-ra_wrapper{margin-bottom:clamp(3rem,6vw,5rem)!important}
.tbx-ra_wrapper .gform_footer{margin:1.75rem 0 0!important;padding:0!important}
.tbx-ra_wrapper .gform_button,.tbx-ra_wrapper input[type=submit]{display:inline-flex;align-items:center;min-height:46px;padding:0 1.5rem!important;border:0!important;border-radius:999px!important;background:var(--n)!important;color:#fff!important;font:700 1rem "Public Sans",system-ui,sans-serif!important;text-transform:none!important;letter-spacing:0!important;cursor:pointer;box-shadow:none!important}
.tbx-ra_wrapper .gform_button:hover{background:var(--t)!important}
.tbx-ra_wrapper .gform_validation_errors{border-radius:8px!important}
.tbx-ra_wrapper .gform_confirmation_message h2{font:800 1.5rem/1.3 "Merriweather",Georgia,serif;color:var(--t);margin:0 0 .5rem}
@media (max-width:767px){.tbx-ra_wrapper .tbx-ra-help .gfield_checkbox{grid-template-columns:minmax(0,1fr);grid-template-rows:none;grid-auto-flow:row}}
'''

SIDE_CSS = '''
.tbx-ra-side{--n:#0E2229;--t:#18596B;--ink:#1F2D33;--ink2:#4A5A60;font-family:"Public Sans",system-ui,sans-serif;background:#EEF4F5;border-radius:10px;padding:1.4rem 1.4rem 1.5rem;color:var(--ink)}
.tbx-ra-side h2{font:800 1.5rem/1.25 "Merriweather",Georgia,serif!important;color:var(--n)!important;margin:0 0 1.15rem!important;padding:0!important;text-transform:none!important}
.tbx-ra-side ol{list-style:none;margin:0 0 1.25rem;padding:0;counter-reset:s}
.tbx-ra-side li{counter-increment:s;display:grid;grid-template-columns:28px minmax(0,1fr);gap:.75rem;padding:.85rem 0;border-top:1px solid #D3E0E3;margin:0}
.tbx-ra-side li:first-child{border-top:0;padding-top:0}
.tbx-ra-side li::before{content:counter(s);display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--n);color:#fff;font:700 .85rem/1 "Public Sans",system-ui,sans-serif}
.tbx-ra-side b{display:block;font:700 1rem/1.35 "Public Sans",system-ui,sans-serif;color:var(--n);margin-bottom:.15rem}
.tbx-ra-side span{display:block;color:var(--ink2);font-size:.9rem;line-height:1.45}
.tbx-ra-side .lk{display:grid;gap:.6rem}
.tbx-ra-side .lk a{display:flex;justify-content:center;align-items:center;min-height:42px;border:1.5px solid var(--n);border-radius:999px;color:var(--n)!important;font:700 .95rem/1.2 "Public Sans",system-ui,sans-serif;text-decoration:none!important;background:#fff}
.tbx-ra-side .lk a:hover{background:var(--n);color:#fff!important}
/* Tablets: Elementor's boxed width drops its side margins below 1240px; stack the form and card and add page margins */
@media (max-width:1239px){.e-con-inner:has(.tbx-ra-side),.e-con:has(>.e-con .tbx-ra-side){display:flex!important;flex-direction:column!important;flex-wrap:nowrap!important}
.e-con:has(>.elementor-widget .tbx-ra-side),.e-con:has(>.elementor-widget .tbx-ra_wrapper){width:100%!important;max-width:100%!important;flex:0 0 auto!important}
}
@media (min-width:768px) and (max-width:1239px){.tbx-ra-top{padding-left:5vw;padding-right:5vw}.tbx-ra_wrapper{padding-left:5vw!important;padding-right:5vw!important;margin-bottom:2.5rem!important}.tbx-ra-side{margin:0 5vw 3.5rem}}
@media (max-width:767px){.tbx-ra-side{margin:0 20px 3rem}}
.tbx-ra-side .note{margin:1.1rem 0 0;font-size:.85rem;color:var(--ink2);line-height:1.45}
'''


def main():
    d = os.path.join(HERE, 'dist'); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'request-assistance-form.json'), 'w') as f:
        json.dump(form(), f, indent=1, ensure_ascii=False)
    top = (f'<!-- TBRPC Request Technical Assistance: top. Generated by wordpress/build_request_assistance.py -->\n'
           f'<style>{CSS.strip()}</style>\n<div class="tbx-ra-top">'
           f'<nav aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/about/services/">Services</a></li>'
           f'<li aria-current="page">Request Assistance</li></ol></nav>'
           f'<h1>Request Assistance</h1><p>{LEDE}</p></div>\n')
    steps = ''.join(f'<li><div><b>{a}</b><span>{b}</span></div></li>' for a, b in STEPS)
    links = ''.join(f'<a href="{u}">{t}</a>' for t, u in LINKS)
    side = (f'<!-- TBRPC Request Technical Assistance: How It Works card. Generated by wordpress/build_request_assistance.py -->\n'
            f'<style>{SIDE_CSS.strip()}</style>\n<aside class="tbx-ra-side" aria-labelledby="tbx-ra-how">'
            f'<h2 id="tbx-ra-how">How It Works</h2><ol>{steps}</ol><div class="lk">{links}</div><p class="note">{NOTE}</p></aside>\n')
    for n, s in [('request-assistance-top.html', top), ('request-assistance-side.html', side)]:
        with open(os.path.join(d, n), 'w') as f:
            f.write(s)
    print('built request-assistance-form.json, request-assistance-top.html, request-assistance-side.html')


if __name__ == '__main__':
    main()
