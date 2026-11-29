# -*- coding: utf-8 -*-
# نموذج «شريحة تضارب المصالح»: شريحتان بالتخطيط نفسه (فاتحة ثم داكنة): بطاقتا مصالح الشركة والمصالح الشخصية حول مثلث تحذير
# وميزان، وبطاقة المخاطر المحتملة، ولوحة سفلية بأربعة إجراءات وحلول.
KEY = 'sl-conflict-of-interest-slide-template-powerpoint'
TITLE = {'ar': 'شريحة تضارب المصالح', 'en': 'Conflict of Interest Slide Template'}
COMMENT = ('نموذج «شريحة تضارب المصالح»: بطاقة زرقاء (مصالح الشركة) وبطاقة برتقالية (المصالح الشخصية) بترويسة متدرجة وأيقونة دائرية، '
           'مثلث تحذير أحمر في المنتصف وميزان رمادي وأسهم (تُعكس في العربية)، بطاقة المخاطر المحتملة، ولوحة إجراءات سفلية بأربعة أعمدة. '
           'الشريحة الثانية النسخة الداكنة عبر متغيّرات الألوان على .s2.')
VARS = ('--ink: #000000; --ink-2: #404040; --accent: #3F78C2; --bg: #FFFFFF; --panel: #F2F2F2; --blue: #3F78C2; --blue-2: #2E5DA3; '
        '--orange: #EE8A26; --orange-2: #D46E17; --sky: #82A9DD; --chip: #D6DCE5; --chip-ink: #7F7F7F; --tab: #A6A6A6; --rule: #BFBFBF; '
        '--risk-ic: #82A9DD; --chk-b: #3A68A8;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">',
         'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .frame h1, .frame h2, .frame p, .frame ul { margin: 0; padding: 0; }
  /* النسخة الداكنة: الشريحة الثانية */
  .frame.s2 { --bg: #0F2340; --ink: #FFFFFF; --ink-2: #FFFFFF; --panel: #163259; --chip: #2E4A70; --chip-ink: #FFFFFF; --tab: #163259; --rule: #4A6184; --risk-ic: #1D4D8C; background: var(--bg); }
  .ttl { position: absolute; top: 38px; inset-inline-start: 64px; font-size: 42px; font-weight: 400; line-height: 1.3; color: var(--ink); letter-spacing: -0.3px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 500; font-size: 42px; top: 34px; letter-spacing: 0; }
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; z-index: 1; }
  html[dir="rtl"] .deco { transform: scaleX(-1); }
  /* بطاقتا المصالح */
  .ic-card { position: absolute; top: 155px; width: 285px; height: 292px; border-radius: 22px; background: var(--panel); }
  .ic-card .hd { height: 88px; border-radius: 22px 22px 0 0; display: grid; place-items: center; padding-top: 30px; color: #fff; font-size: 22.5px; font-weight: 700; }
  html[lang="ar"] .ic-card .hd { font-size: 24px; }
  .cb { inset-inline-start: 64px; } .cb .hd { background: linear-gradient(180deg, #4381CB, #2F5FA6); }
  .cp { inset-inline-start: 627px; width: 284px; } .cp .hd { background: linear-gradient(180deg, #F2952F, #D46E17); }
  .bub { position: absolute; top: -50px; inset-inline-start: 96px; width: 92px; height: 92px; border-radius: 50%; display: grid; place-items: center; }
  .bub svg { width: 56px; height: 56px; }
  .cb .bub { background: #DCE6F2; color: #4C8BD8; } .cp .bub { top: -53px; inset-inline-start: 96px; background: #FCE8D6; color: #E27A1E; }
  .ic-card ul { list-style: none; margin: 25px 0 0; padding-inline-start: 29px; }
  .ic-card li { display: flex; align-items: center; gap: 10px; height: 39px; font-size: 18px; color: var(--ink-2); }
  html[lang="ar"] .ic-card li { font-size: 19px; }
  .ic-card li i { flex: none; width: 22px; height: 22px; border-radius: 50%; display: grid; place-items: center; color: #fff; }
  .ic-card li i svg { width: 13px; height: 13px; }
  .cb li i { background: var(--chk-b); } .cp li i { background: #E6862A; }
  .cb .acc, .cp .acc, .rk .acc { position: absolute; top: 288px; height: 8px; border-radius: 4px; }
  .cb .acc { inset-inline-start: 56px; width: 173px; background: var(--blue); }
  .cp .acc { inset-inline-start: 63px; width: 172px; background: var(--orange); }
  /* المثلث */
  .tri { position: absolute; z-index: 2; top: 155px; inset-inline-start: 407px; width: 164px; height: 148px; color: #fff; text-align: center; }
  .tri b { position: absolute; top: 25px; inset-inline: 0; font-size: 50px; font-weight: 700; line-height: 1; }
  .tri span { position: absolute; top: 85px; inset-inline: 0; font-size: 19px; font-weight: 700; line-height: 25px; }
  html[lang="ar"] .tri span { font-size: 20px; top: 92px; }
  /* المخاطر */
  .rk { position: absolute; top: 105px; inset-inline-start: 932px; width: 283px; height: 342px; border-radius: 22px; background: var(--panel); }
  .rk h2 { position: absolute; top: 22px; inset-inline: 0; text-align: center; font-size: 22.5px; font-weight: 700; color: var(--ink); letter-spacing: -0.2px; }
  html[lang="ar"] .rk h2 { font-size: 24px; }
  .rk hr { position: absolute; top: 63px; inset-inline-start: 20px; width: 243px; margin: 0; border: 0; border-top: 1px solid var(--rule); }
  .rk .it { position: absolute; inset-inline-start: 21px; display: flex; align-items: center; gap: 18px; }
  .rk .it i { flex: none; width: 54px; height: 54px; border-radius: 50%; background: var(--risk-ic); color: #fff; display: grid; place-items: center; }
  .rk .it i svg { width: 30px; height: 30px; }
  .rk .it p { font-size: 17.5px; line-height: 23px; color: var(--ink-2); }
  html[lang="ar"] .rk .it p { font-size: 18.5px; line-height: 24px; }
  .rk .r1 { top: 84px; } .rk .r2 { top: 157px; } .rk .r3 { top: 229px; }
  .rk .acc { inset-inline-start: 56px; width: 172px; top: 338px; background: #7EAAE2; }
  /* لوحة الإجراءات */
  .kp { position: absolute; top: 490px; inset-inline-start: 65px; width: 1150px; height: 181px; border-radius: 22px; background: var(--panel); }
  .tab { position: absolute; top: 467px; inset-inline-start: 470px; width: 374px; height: 47px; border-radius: 8px; background: var(--tab); color: #fff; display: grid; place-items: center; font-size: 17.5px; font-weight: 700; }
  html[lang="ar"] .tab { font-size: 19px; }
  .col { position: absolute; top: 532px; width: 280px; text-align: center; }
  .col i { display: grid; place-items: center; width: 68px; height: 68px; margin: 0 auto; border-radius: 50%; background: var(--chip); color: var(--chip-ink); }
  .col i svg { width: 36px; height: 36px; }
  .col p { margin-top: 20px; font-size: 20px; color: var(--ink-2); letter-spacing: -0.1px; }
  html[lang="ar"] .col p { font-size: 21px; font-weight: 500; margin-top: 18px; }
  .s1 .col p { color: #404040; }
  .k1 { inset-inline-start: 66px; } .k2 { inset-inline-start: 355px; } .k3 { inset-inline-start: 648px; } .k4 { inset-inline-start: 934px; }
  .k3 i { transform: translateX(4px); }
  .sep { position: absolute; top: 531px; height: 110px; border-inline-start: 2px dotted #C9CED6; }
  .s2 .sep { border-color: #4A6184; }"""

I = {
    'bld': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 3h5v19H8z"/><path d="M14 6.5h5v15.5h-5z"/><path d="M3 12.5h4.3V22H3z"/><path d="M8.5 15.5h4v6.5h-4z" opacity=".7"/>'
           '<g fill="#fff"><rect x="9" y="5" width="1.1" height="1.3"/><rect x="11" y="5" width="1.1" height="1.3"/><rect x="9" y="8" width="1.1" height="1.3"/><rect x="11" y="8" width="1.1" height="1.3"/><rect x="9" y="11" width="1.1" height="1.3"/><rect x="11" y="11" width="1.1" height="1.3"/>'
           '<rect x="15" y="8.5" width="1.1" height="1.3"/><rect x="17" y="8.5" width="1.1" height="1.3"/><rect x="15" y="11.5" width="1.1" height="1.3"/><rect x="17" y="11.5" width="1.1" height="1.3"/><rect x="15" y="14.5" width="1.1" height="1.3"/><rect x="17" y="14.5" width="1.1" height="1.3"/><rect x="15" y="17.5" width="1.1" height="1.3"/><rect x="17" y="17.5" width="1.1" height="1.3"/>'
           '<rect x="4" y="14.5" width="1" height="1.3"/><rect x="5.7" y="14.5" width="1" height="1.3"/><rect x="4" y="17.5" width="1" height="1.3"/><rect x="5.7" y="17.5" width="1" height="1.3"/></g></svg>',
    'gift': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 6.5h7.5l-1.6 15.5h-7.2z"/><path d="M13.6 4.5l4.2-3.5.8.9-3.6 3.1" /><circle cx="7" cy="15.5" r="5"/><path d="M7 10.5c0-2 .9-3.3 2.6-3.8l.4.9C8.7 8 8.1 9 8.1 10.5z"/>'
            '<path d="M14.5 13.5l2 2.2 4.2-5" fill="none" stroke="#fff" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 12.6l1.6 1.7 4.8-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" opacity="0"/></svg>',
    'chk': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12.5l5 5L19.5 7"/></svg>',
    'dumb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="1" y="9" width="2.2" height="6" rx=".8"/><rect x="3.8" y="6" width="3.2" height="12" rx="1"/><rect x="7.5" y="10.8" width="9" height="2.4"/><rect x="17" y="6" width="3.2" height="12" rx="1"/><rect x="20.8" y="9" width="2.2" height="6" rx=".8"/></svg>',
    'shld': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5l9 3.5v6c0 5.7-3.8 10-9 11.5C6.8 21 3 16.7 3 11V5z"/><path d="M12 4l6.6 2.6V11c0 4.3-2.7 7.6-6.6 8.9C8.1 18.6 5.4 15.3 5.4 11V6.6z" fill="none" stroke="#fff" stroke-width="1"/>'
            '<path d="M8.3 11.6l2.7 2.7 5-5.2" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'gavel': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.5 2.5l6.8 6.8-2.4 2.4L6.1 4.9z"/><path d="M12.6 1.2l5.6 5.6-1.4 1.4L11.2 2.6z"/><path d="M3.4 9l5.6 5.6-1.4 1.4L2 10.4z"/><path d="M11.4 12.2l1.7-1.7 7.2 7.2a1.2 1.2 0 0 1-1.7 1.7z"/><rect x="2" y="20" width="10" height="2.5" rx=".5"/></svg>',
    'layers': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 3l10 5.2-10 5.2L2 8.2z"/><path d="M4.3 11.4L12 15.4l7.7-4 2.3 1.2-10 5.2-10-5.2z"/><path d="M4.3 15L12 19l7.7-4 2.3 1.2L12 21.4 2 16.2z" opacity=".55"/></svg>',
    'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 2.5h11l3 3v16H5z"/><path d="M8 7h8M8 10h8M8 13h8M8 16h3.5"/><path d="M13.5 16.5l2 2M15.5 16.5l-2 2"/></svg>',
    'mega': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 11.5l13-6.5 2.8 9.6L5.4 16z"/><path d="M5.5 16.4l3-.4 1.5 4.3-2.6.7z"/><path d="M19.5 6.5l2-1.6M20.5 10.5l2.3.2M19.3 3.8l.6-2.2" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>',
    'mon': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="2" y="3.5" width="20" height="13.5" rx="1.2"/><path d="M12 17v3.5M7.5 21h9"/></svg>',
}

# طبقة الزخارف: الأسهم المتقطعة والكتلية وسهما الميزان والميزان والمثلث (إحداثيات الشريحة؛ تُعكس كلها في العربية)
DECO = ('<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true"><defs>'
        '<linearGradient id="§G§tr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E4612E"/><stop offset="1" stop-color="#8E2C12"/></linearGradient>'
        '<linearGradient id="§G§ab" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3F78C2" stop-opacity=".05"/><stop offset="1" stop-color="#3F78C2"/></linearGradient>'
        '<linearGradient id="§G§ao" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#EE8A26" stop-opacity=".05"/><stop offset="1" stop-color="#EE8A26"/></linearGradient>'
        '<radialGradient id="§G§sh" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="§SHC§" stop-opacity=".9"/><stop offset="1" stop-color="§SHC§" stop-opacity="0"/></radialGradient></defs>'
        '<path d="M277 140H463" stroke="#4A7FC4" stroke-width="1.3" stroke-dasharray="4 3"/><polygon points="471,140 462,135.5 462,144.5" fill="#4A7FC4"/>'
        '<path d="M702 140H517" stroke="#EE8A26" stroke-width="1.3" stroke-dasharray="4 3"/><polygon points="508,140 517,135.5 517,144.5" fill="#EE8A26"/>'
        '<path d="M349 223H384V215L407 234L384 253V245H349Z" fill="url(#§G§ab)"/>'
        '<path d="M627 223H593V215L570 234L593 253V245H627Z" fill="url(#§G§ao)"/>'
        '<path d="M489 158C484 158 481 160 478 165L411 279C406 288 412 301 423 301H555C566 301 572 288 567 279L500 165C497 160 494 158 489 158Z" fill="url(#§G§tr)"/>'
        '<path d="M488 310V345" stroke="§DASH§" stroke-width="3" stroke-dasharray="7 5"/>'
        '<ellipse cx="489" cy="436" rx="125" ry="12" fill="url(#§G§sh)"/>'
        '<path d="M425 385H330" stroke="#3F78C2" stroke-width="2"/><polygon points="321,385 331,380 331,390" fill="#3F78C2"/>'
        '<path d="M551 385H645" stroke="#EE8A26" stroke-width="2"/><polygon points="654,385 644,380 644,390" fill="#EE8A26"/>'
        # الميزان
        '<g fill="#8C8C8C"><path d="M484 358h9l3 63h-15z"/><rect x="470" y="420" width="37" height="4"/><rect x="465" y="424" width="47" height="4"/><rect x="461" y="428" width="55" height="5"/>'
        '<path d="M445 372L533 349l1 3.5-88 23z"/><circle cx="489" cy="357" r="6.5"/><circle cx="489" cy="357" r="2.5" fill="#fff"/>'
        '<path d="M437 401h37c-2 8-9 12-18.5 12S439 409 437 401z"/><path d="M503 381h37c-2 8-9 12-18.5 12S505 389 503 381z"/></g>'
        '<g stroke="#8C8C8C" stroke-width="1.2" fill="none"><path d="M455.5 373L438 401M455.5 373L473 401M521.5 354L504 381M521.5 354L539 381"/></g>'
        '</svg>')



def slide(g, shc, dash):
    deco = DECO.replace('§G§', g).replace('§SHC§', shc).replace('§DASH§', dash)
    li = lambda keys, cls: ''.join('<li><i>%s</i>§%s§</li>' % (I['chk'], k) for k in keys)
    return ('\n    <h1 class="ttl">§TTL§</h1>\n    ' + deco
            + '\n    <div class="ic-card cb"><span class="bub">' + I['bld'] + '</span><h2 class="hd">§CO§</h2><ul>' + li(['D1', 'D2', 'D3'], 'b') + '</ul><span class="acc"></span></div>'
            + '\n    <div class="ic-card cp"><span class="bub">' + I['gift'] + '</span><h2 class="hd">§PE§</h2><ul>' + li(['E1', 'E2', 'E3'], 'o') + '</ul><span class="acc"></span></div>'
            + '\n    <div class="tri"><b>!</b><span>§TRI1§<br>§TRI2§</span></div>'
            + '\n    <div class="rk"><h2>§RISK§</h2><hr>'
            + ''.join('<div class="it r%d"><i>%s</i><p>§R%dA§<br>§R%dB§</p></div>' % (n, I[ic], n, n) for n, ic in ((1, 'dumb'), (2, 'shld'), (3, 'gavel')))
            + '<span class="acc"></span></div>'
            + '\n    <div class="kp"></div><p class="tab">§KEY§</p>'
            + ''.join('<span class="sep" style="inset-inline-start:%dpx"></span>' % x for x in (352, 641, 929))
            + ''.join('\n    <div class="col k%d"><i>%s</i><p>§K%d§</p></div>' % (n, I[ic], n) for n, ic in ((1, 'layers'), (2, 'doc'), (3, 'mega'), (4, 'mon')))
            + '\n  ')


SLIDES = [slide('l', '#B8B8B8', '#C8C8C8'), slide('d', '#050E1C', '#FFFFFF')]

STR = {
    'ar': {'TTL': 'قالب شريحة تضارب المصالح', 'CO': 'مصالح الشركة', 'PE': 'المصالح الشخصية',
           'D1': 'الواجب', 'D2': 'المسؤولية', 'D3': 'السياسة', 'E1': 'المكسب المالي', 'E2': 'الهدايا والمزايا', 'E3': 'العلاقات',
           'TRI1': 'مصالح', 'TRI2': 'الشركة', 'RISK': 'المخاطر المحتملة',
           'R1A': 'قرار', 'R1B': 'متحيّز', 'R2A': 'غياب', 'R2B': 'النزاهة', 'R3A': 'مشكلات قانونية', 'R3B': 'وأخلاقية',
           'KEY': 'الإجراءات الرئيسية والحلول', 'K1': 'الشفافية', 'K2': 'السياسات والقواعد', 'K3': 'الإفصاح', 'K4': 'المراقبة'},
    'en': {'TTL': 'Conflict of Interest Slide Template', 'CO': 'Company\'s Interests', 'PE': 'Personal Interests',
           'D1': 'Duty', 'D2': 'Responsibility', 'D3': 'Policy', 'E1': 'Financial Gain', 'E2': 'Gifts &amp; Benefits', 'E3': 'Relationships',
           'TRI1': 'Company’s', 'TRI2': 'Interests', 'RISK': 'POTENTIAL RISKS',
           'R1A': 'Biased', 'R1B': 'Decision', 'R2A': 'Lack of', 'R2B': 'Integrity', 'R3A': 'Legal &amp; Ethical', 'R3B': 'Issues',
           'KEY': 'KEY ACTION &amp; SOLUTIONS', 'K1': 'TRANSPARENCY', 'K2': 'POLICY &amp; RULES', 'K3': 'DISCLOSURE', 'K4': 'MONITORING'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '⚖️',
    'name': 'تضارب المصالح', 'nameEn': 'Conflict of Interest',
    'description': 'شريحتان (فاتحة وداكنة) لتضارب مصالح الشركة والمصالح الشخصية مع المخاطر المحتملة والإجراءات والحلول',
    'descriptionEn': 'Two slides (light and dark): company vs personal interests, potential risks, and key actions and solutions',
    'sections': [
        {'title': 'تضارب المصالح (فاتح)', 'titleEn': 'Conflict of Interest (Light)'},
        {'title': 'تضارب المصالح (داكن)', 'titleEn': 'Conflict of Interest (Dark)'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص فقط؛ الشريحتان بالتخطيط نفسه والثانية نسختها الداكنة عبر متغيّرات الألوان على .s2، وتبقى البطاقات والمثلث والميزان والأعمدة الأربعة بعددها.',
}
