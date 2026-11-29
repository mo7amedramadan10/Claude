# -*- coding: utf-8 -*-
# نموذج «خطة التسويق»: 33 شريحة بهوية زرقاء داكنة (غلاف بأقواس، فواصل أقسام بخلفية متدرجة وبطاقة شفافة،
# جداول وشبكات مرقّمة، رسوم بيانية SVG تُرسم من كتل chart-data، ولوحتا متابعة).
KEY = 'sl-marketing-plan'
TITLE = {'ar': 'خطة التسويق', 'en': 'Marketing Plan'}
COMMENT = 'نموذج «خطة التسويق»: 33 شريحة بهوية زرقاء؛ الفواصل .sec، الشرائط العلوية .hband، الرسوم في svg.ov تُرسم بـ JS من كتل chart-data.'
VARS = ('--ink:#1A1A1A; --navy:#1B2A6B; --navy-2:#02145C; --navy-3:#010D37; --blue:#2B46B7; --blue-2:#335BFB; '
        '--blue-3:#6B80DD; --blue-4:#A4B3EA; --lav:#EBEDFA; --soft:#F5F5F5; --dash:#E3E4E8; --mut:#7F7F7F; '
        '--accent:#2B46B7; --bg:#FFFFFF;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}
A = '/templates/freeform/sl-marketing-plan/assets/'

# أيقونة التصفيق المشتركة أسفل عدة شرائح
CLAP = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'
        '<path d="M6.3 10.4l5-5a1.3 1.3 0 0 1 1.9 1.8l-3.3 3.3.6.6 4.6-4.6a1.3 1.3 0 0 1 1.9 1.9l-4.6 4.6.6.6 3.9-3.9a1.3 1.3 0 0 1 1.9 1.9l-3.9 3.9.6.6 2.8-2.8a1.3 1.3 0 0 1 1.9 1.9l-5.6 5.6a5.4 5.4 0 0 1-7.6 0L6.6 17a5.4 5.4 0 0 1-1-6.2l1.2-2.6a1.2 1.2 0 0 1 2.2.9z"/>'
        '<path d="M4.1 12.2l.9-1.7c-.9 2-.6 4.4 1 6l1.5 1.5c.4.4.9.8 1.4 1.1a5.3 5.3 0 0 1-3.6-1.5L3.9 16a3.7 3.7 0 0 1 .2-3.8z" opacity=".9"/>'
        '<path d="M14.2 1.2l.9.3-.7 2.2-.9-.3zM17.6 2.4l.8.6-1.4 1.8-.8-.6zM19.9 5.3l.4.9-2 .9-.4-.9z"/></svg>')


def foot(top, start, width, icon_top=None, icon_start=None, size=48, key='FOOT'):
    """تذييل بأيقونة التصفيق ونص توضيحي."""
    it = icon_top if icon_top is not None else top - 6
    ist = icon_start if icon_start is not None else start - 80
    return ('<span class="clap" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">%s</span>'
            '<p class="foot" style="top:%dpx;inset-inline-start:%dpx;width:%dpx">§%s§</p>' % (it, ist, size, size, CLAP, top, start, width, key))


def pill(n, top, start, cls='', end=False):
    side = 'inset-inline-end' if end else 'inset-inline-start'
    return '<span class="pill%s" style="top:%dpx;%s:%dpx">%s</span>' % (cls, top, side, start, n)


STYLE = """  .frame p, .frame h1, .frame h2, .frame h3, .frame ul { margin: 0; }
  .frame > * { position: absolute; }
  .ttl { top: 47px; inset-inline-start: 68px; font-size: 54px; font-weight: 400; line-height: 1.15; color: var(--navy); letter-spacing: -0.3px; white-space: nowrap; }
  .ttl.c { inset-inline-start: 0; width: 1280px; text-align: center; }
  .ttl.w { color: #fff; }
  html[lang="ar"] .ttl { font-weight: 500; letter-spacing: 0; }
  .lead { top: 60px; inset-inline-start: 746px; width: 380px; font-size: 19px; line-height: 25px; color: var(--mut); }
  .pill { width: 64px; height: 28px; border-radius: 14px; background: var(--navy-2); color: #fff; font-size: 17px; line-height: 28px; text-align: center; }
  .pill.b { background: var(--blue); }
  .clap { width: 48px; height: 52px; color: var(--blue); }
  .clap svg { width: 100%; height: 100%; }
  html[dir="rtl"] .clap svg { transform: scaleX(-1); }
  .foot { font-size: 19px; line-height: 25px; color: var(--mut); }
  .gray { color: var(--mut); }
  .ov { inset: 0; width: 1280px; height: 720px; pointer-events: none; overflow: visible; }
  .ov { direction: ltr; }
  .ov text { font-family: var(--font); }
  .flipx { }
  html[dir="rtl"] .flipx { transform: scaleX(-1); }
  /* الشريط العلوي المتدرج */
  .hband { top: 0; inset-inline-start: 0; width: 1280px; background: linear-gradient(90deg, #2741AF 0%, #1B3395 6%, #12267F 12.5%, #051864 19%, #0A1F70 25%, #162D8A 31%, #233CA3 37.5%, #2944AF 44%, #243996 50%, #1C2E7A 56%, #162568 62.5%, #0F2163 69%, #091A60 75%, #03155D 81%, #091A60 88%, #0F2065 100%); }
  html[dir="rtl"] .hband, html[dir="rtl"] .secbg { transform: scaleX(-1); }
  /* فواصل الأقسام */
  .secbg { inset: 0; background: linear-gradient(100deg, #2A45B6 0%, #1C3399 7%, #0E2378 15%, #041662 24%, #10257D 32%, #2741AA 44%, #213792 55%, #182A70 64%, #0F2066 74%, #07185F 84%, #04165E 92%, #0C1D62 100%); }
  .secbg::after { content: ""; position: absolute; inset: 0; background: linear-gradient(180deg, rgb(255 255 255 / .03), rgb(0 0 0 / .05)); }
  .seccard { top: 67px; inset-inline-start: 67px; width: 1147px; height: 588px; border-radius: 30px; border: 2px solid rgb(60 86 200 / .55); background: rgb(2 16 80 / .22); }
  .secnum { top: 120px; inset-inline-start: 164px; font-size: 80px; font-weight: 400; line-height: 1.2; color: #fff; letter-spacing: -1px; }
  .seclines { top: 284px; inset-inline-start: 168px; width: 1000px; font-size: 51px; line-height: 81px; color: #fff; font-weight: 400; letter-spacing: -1.2px; }
  .sech { top: 288px; inset-inline-start: 168px; width: 980px; font-size: 50px; line-height: 1.25; color: #fff; letter-spacing: -0.5px; }
  .secul { top: 375px; inset-inline-start: 168px; width: 1000px; list-style: none; padding: 0; font-size: 31px; line-height: 56px; color: #D3D9F5; letter-spacing: -0.3px; }
  .secul li { padding-inline-start: 58px; position: relative; }
  .secul li::before { content: ""; position: absolute; inset-inline-start: 12px; top: 26px; width: 7px; height: 7px; border-radius: 50%; background: #D3D9F5; }
  .secsub { top: 380px; inset-inline-start: 176px; width: 620px; font-size: 31px; line-height: 41px; color: #D3D9F5; letter-spacing: -0.3px; }
  html[lang="ar"] .secnum, html[lang="ar"] .seclines, html[lang="ar"] .sech, html[lang="ar"] .secul, html[lang="ar"] .secsub { translate: 0 8px; }
  html[lang="ar"] .seclines, html[lang="ar"] .sech, html[lang="ar"] .secul, html[lang="ar"] .secsub { letter-spacing: 0; }
  .s22 .seclines, .s27 .seclines { line-height: 70px; top: 292px; }
  /* 1: الغلاف */
  .s1 .arcs { top: 0; inset-inline-end: 0; width: 740px; height: 720px; object-fit: cover; }
  html[dir="rtl"] .s1 .arcs { transform: scaleX(-1); }
  .s1 .logo { top: 72px; inset-inline-start: 92px; display: flex; align-items: center; gap: 26px; }
  .s1 .logo svg { width: 54px; height: 60px; }
  .s1 .logo span { font-size: 17px; line-height: 23px; letter-spacing: 3px; color: #222; width: 200px; }
  html[lang="ar"] .s1 .logo span { letter-spacing: 0; font-size: 18px; }
  .s1 .cv { top: 258px; inset-inline-start: 86px; font-size: 99px; line-height: 108px; font-weight: 800; color: #0A1543; letter-spacing: -3.5px; }
  .s1 .cv .l1, .s1 .cv .l2 { display: flex; align-items: center; }
  .s1 .cv .l2 { gap: 32px; }
  .s1 .cv em { font-style: normal; font-weight: 400; font-size: 32px; line-height: 40px; letter-spacing: 3px; color: #6880C8; }
  html[lang="ar"] .s1 .cv { letter-spacing: 0; font-size: 96px; line-height: 112px; top: 240px; }
  html[lang="ar"] .s1 .cv em { letter-spacing: 0; font-size: 34px; }
  .s1 .rule { top: 499px; inset-inline-start: 92px; width: 518px; height: 3px; background: linear-gradient(90deg, #2B46B7, #000); }
  html[dir="rtl"] .s1 .rule { background: linear-gradient(270deg, #2B46B7, #000); }
  .s1 .cvp { top: 537px; inset-inline-start: 89px; width: 390px; font-size: 19.5px; line-height: 25px; color: var(--mut); }
  /* 2: المحتويات */
  .s2 .band { top: 0; inset-inline-start: 0; width: 1280px; height: 155px; background: var(--soft); }
  .s2 .ttl { color: var(--navy-2); }
  .s2 .ph { top: 155px; inset-inline-start: 0; width: 1280px; height: 510px; object-fit: cover; }
  html[dir="rtl"] .s2 .ph { transform: scaleX(-1); }
  .s2 .bl { top: 665px; inset-inline-start: 0; width: 283px; height: 55px; background: var(--soft); }
  .s2 .panel { top: 227px; inset-inline-start: 283px; width: 997px; height: 493px; background: #fff; }
  .s2 .ti { width: 290px; }
  .s2 .ti b { display: block; font-size: 60px; line-height: 70px; font-weight: 400; color: var(--blue); letter-spacing: -1px; }
  .s2 .ti h3 { font-size: 24.5px; line-height: 34px; font-weight: 400; color: #222; margin-top: 4px; }
  .s2 .ti p { font-size: 20px; line-height: 28px; color: var(--mut); margin-top: 4px; }
  .s2 .rl { top: 470px; inset-inline-start: 324px; width: 898px; height: 1.5px; background: #333; }
  /* 4: السوق الإجمالية */
  .s4 .ttl { line-height: 62px; top: 52px; }
  .s4 .h { top: 264px; inset-inline-start: 67px; font-size: 25px; line-height: 32px; color: var(--navy); font-weight: 400; }
  .s4 .p { top: 302px; inset-inline-start: 67px; width: 215px; font-size: 19.5px; line-height: 25.5px; color: var(--mut); }
  .s4 .big { top: 577px; inset-inline-start: 64px; font-size: 70px; line-height: 80px; font-weight: 700; color: #2444A9; letter-spacing: -1px; }
  .s4 .bigl { top: 653px; inset-inline-start: 67px; font-size: 20px; line-height: 26px; color: var(--mut); }
  .s4 .circ { top: 215px; inset-inline-start: 362px; width: 428px; height: 430px; }
  .s4 .cl { inset-inline-start: 373px; width: 400px; text-align: center; color: #fff; }
  .s4 .cl b { display: block; font-size: 26px; line-height: 32px; font-weight: 700; }
  .s4 .cl span { display: block; font-size: 18px; line-height: 24px; color: #E8EAF3; }
  .s4 .cl.c4 span { font-size: 21px; line-height: 25px; color: #fff; }
  .s4 .ph { top: 0; inset-inline-end: 0; width: 449px; height: 297px; object-fit: cover; }
  .s4 .side { top: 297px; inset-inline-end: 0; width: 449px; height: 423px; background: var(--soft); }
  .s4 .row { inset-inline-start: 869px; width: 380px; }
  .s4 .row .lb { position: absolute; top: 10px; inset-inline-start: 2px; font-size: 20px; line-height: 26px; color: #111; }
  .s4 .row .v { position: absolute; top: 4px; inset-inline-end: 10px; font-size: 26px; line-height: 32px; color: var(--blue); }
  .s4 .row .tr { position: absolute; top: 46px; inset-inline-start: 0; width: 379px; height: 8px; border-radius: 4px; background: #CBD2EE; }
  .s4 .row .fl { position: absolute; inset-block: 0; inset-inline-start: 0; border-radius: 4px; background: var(--blue); }
  /* 5: المنتجات والخدمات */
  .s5 .cell { width: 387px; height: 204px; }
  .s5 .cell h3 { position: absolute; top: 78px; inset-inline-start: 45px; font-size: 25px; line-height: 32px; font-weight: 400; color: #111; }
  .s5 .cell p { position: absolute; top: 122px; inset-inline-start: 45px; width: 300px; font-size: 20px; line-height: 25.5px; color: var(--mut); }
  .s5 .cell .pill { position: absolute; top: 19px; inset-inline-start: 42px; }
  .s5 .cell.g { background: var(--soft); } .s5 .cell.bl { background: var(--blue); } .s5 .cell.nv { background: var(--navy-2); }
  .s5 .cell.bl h3, .s5 .cell.nv h3 { color: #fff; }
  .s5 .cell.bl p, .s5 .cell.nv p { color: #CDD3EF; }
  /* 6: عرض البيع الفريد */
  .s6 .ph { top: 42px; inset-inline-start: 36px; width: 401px; height: 634px; border-radius: 30px; object-fit: cover; }
  html[dir="rtl"] .s6 .ph { transform: scaleX(-1); }
  .s6 .card0 { top: 413px; inset-inline-start: 0; width: 417px; height: 307px; background: var(--soft); border-start-end-radius: 30px; }
  .s6 .ttl { top: 458px; line-height: 63px; white-space: normal; width: 340px; }
  .s6 .u { inset-inline-start: 458px; width: 787px; height: 200px; border-radius: 24px; }
  .s6 .u.a { background: linear-gradient(100deg, #E4E6EC 0%, #EFF0F4 35%, #FAFAFB 70%, #fff 95%); }
  .s6 .u.b { background: linear-gradient(260deg, #E4E6EC 0%, #EFF0F4 35%, #FAFAFB 70%, #fff 95%); }
  html[dir="rtl"] .s6 .u.a { background: linear-gradient(260deg, #E4E6EC 0%, #EFF0F4 35%, #FAFAFB 70%, #fff 95%); }
  html[dir="rtl"] .s6 .u.b { background: linear-gradient(100deg, #E4E6EC 0%, #EFF0F4 35%, #FAFAFB 70%, #fff 95%); }
  .s6 .u .n { position: absolute; top: 18px; inset-inline-start: 50px; font-size: 150px; line-height: 170px; color: var(--blue); font-weight: 300; }
  .s6 .u h3 { position: absolute; top: 50px; inset-inline-start: 175px; width: 160px; font-size: 24px; line-height: 32px; font-weight: 400; color: #111; text-transform: uppercase; }
  .s6 .u p { position: absolute; top: 58px; inset-inline-start: 441px; width: 320px; font-size: 19.5px; line-height: 25.5px; color: var(--mut); }
  /* 8، 17، 26: الجداول */
  .tbl { border-collapse: separate; border-spacing: 2px 2px; table-layout: fixed; font-size: 20px; color: #444; }
  .tbl th { font-size: 21px; text-align: start; font-weight: 700; color: var(--navy); padding: 0 12px; text-transform: uppercase; }
  .tbl td { padding: 0 12px; text-align: start; }
  .tbl tbody tr:nth-child(odd) td { background: var(--soft); }
  .tbl td.b { font-weight: 700; color: #333; text-transform: uppercase; }
  /* 9: أنسوف */
  .s9 .side { top: 0; inset-inline-end: 0; width: 526px; height: 720px; background: var(--soft); }
  .s9 .ttl { top: 52px; inset-inline-start: 826px; font-size: 60px; line-height: 64px; white-space: normal; width: 420px; }
  .s9 .lead { top: 271px; inset-inline-start: 826px; width: 380px; }
  .s9 .cell { width: 310px; height: 246px; }
  .s9 .cell.g { background: var(--soft); } .s9 .cell.l { background: var(--lav); }
  .s9 .cell .pill { position: absolute; top: 25px; inset-inline-start: 42px; }
  .s9 .cell h3 { position: absolute; top: 91px; inset-inline-start: 44px; font-size: 22.5px; line-height: 30px; font-weight: 400; color: #222; }
  .s9 .cell p { position: absolute; top: 134px; inset-inline-start: 44px; width: 250px; font-size: 19.5px; line-height: 25.5px; color: #666; }
  .s9 .axp { top: 42px; inset-inline-start: 96px; width: 620px; text-align: center; font-size: 24px; line-height: 32px; color: var(--navy); }
  .s9 .axm { top: 330px; inset-inline-start: 0; width: 120px; text-align: center; font-size: 24px; line-height: 30px; color: var(--navy); transform: rotate(-90deg); }
  .s9 .it { inset-inline-start: 824px; width: 400px; }
  .s9 .it .pill { position: absolute; top: 2px; inset-inline-start: 0; }
  .s9 .it p { position: absolute; top: -4px; inset-inline-start: 84px; width: 280px; font-size: 19.5px; line-height: 25.5px; color: var(--mut); }
  /* 10: المزيج السباعي */
  .s10 .pc { border-radius: 26px; background: linear-gradient(150deg, #E2E4EA 0%, #EEEFF3 30%, #FAFAFB 62%, #fff 85%); }
  html[dir="rtl"] .s10 .pc { background: linear-gradient(210deg, #E2E4EA 0%, #EEEFF3 30%, #FAFAFB 62%, #fff 85%); }
  .s10 .pc.r { background: linear-gradient(330deg, #E2E4EA 0%, #EEEFF3 25%, #FAFAFB 55%, #fff 80%); }
  html[dir="rtl"] .s10 .pc.r { background: linear-gradient(30deg, #E2E4EA 0%, #EEEFF3 25%, #FAFAFB 55%, #fff 80%); }
  .s10 .pc h3 { position: absolute; top: 26px; inset-inline-start: 26px; font-size: 24px; line-height: 32px; font-weight: 400; color: #111; white-space: nowrap; }
  .s10 .pc h3 b { font-weight: 400; color: var(--blue); font-size: 29px; margin-inline-end: 14px; }
  .s10 .pc ul { position: absolute; top: 86px; inset-inline-start: 26px; list-style: none; padding: 0; font-size: 19.5px; line-height: 33.6px; color: var(--mut); }
  .s10 .pc li { padding-inline-start: 31px; position: relative; white-space: nowrap; }
  .s10 .pc li::before { content: ""; position: absolute; inset-inline-start: 3px; top: 15px; width: 5px; height: 5px; border-radius: 50%; background: var(--mut); }
  html[lang="ar"] .s10 .pc h3 { font-size: 23px; }
"""

ARC_LOGO = ('<svg viewBox="0 0 54 60" aria-hidden="true"><path d="M10 10C20 4 36 3 46 8c6 3 5 15 4 25-1 10-3 19-10 21-10 3-26 3-33-1C2 50 3 36 3 27S4 13 10 10z" '
            'fill="none" stroke="#3359EE" stroke-width="8" stroke-linejoin="round"/></svg>')


def section(num, body):
    return ('<div class="secbg"></div><div class="seccard"></div><p class="secnum">%s</p>%s' % (num, body))


def s_toc():
    out = ['<div class="band"></div><h1 class="ttl">§TOC_T§</h1><p class="lead">§LEAD§</p>',
           '<img class="ph" src="%stoc-photo.jpg" alt="§ALT_TOC§">' % A,
           '<div class="bl"></div><div class="panel"></div><div class="rl"></div>']
    for i in range(6):
        top = 282 + (i // 3) * 233
        start = 356 + (i % 3) * 318
        out.append('<div class="ti" style="top:%dpx;inset-inline-start:%dpx"><b>0%d</b><h3>§MO§</h3><p>§ST§</p></div>' % (top, start, i + 1))
    return ''.join(out)


def s_tam():
    rows = ''.join('<div class="row" style="top:%dpx"><span class="lb">§%s§</span><span class="v"><bdi dir="ltr">%s</bdi></span><span class="tr"><span class="fl" style="width:%s"></span></span></div>'
                   % (342 + i * 120, k, v, w) for i, (k, v, w) in enumerate([('TM', '$300MM', '46%'), ('SAM', '$500MM', '61%'), ('TAM', '$2.5bn', '82.5%')]))
    circ = ('<svg class="circ" viewBox="362 215 428 430" aria-hidden="true">'
            '<circle cx="574" cy="429" r="213" fill="#8A93B2"/><circle cx="574" cy="475" r="167" fill="#515D8D"/>'
            '<circle cx="574" cy="522" r="120" fill="#334279"/><circle cx="574" cy="572" r="71" fill="#182768"/></svg>')
    cl = ''.join('<div class="cl %s" style="top:%dpx"><b>%s</b><span>§%s§</span></div>' % (c, t, b, k)
                 for c, t, b, k in [('c1', 234, '<bdi dir="ltr">$2.5bn</bdi>', 'TAM'), ('c2', 328, '<bdi dir="ltr">$500MM</bdi>', 'SAM'), ('c3', 431, '<bdi dir="ltr">$300MM</bdi>', 'TM')])
    return ('<h1 class="ttl">§TAM_T§</h1><h2 class="h">§ADD§</h2><p class="p">§TAM_P§</p>'
            '<p class="big"><bdi dir="ltr">$3.2bn</bdi></p><p class="bigl">§TGM§</p>' + circ + cl +
            '<div class="cl c4" style="top:546px;inset-inline-start:523px;width:100px"><span>§MP§</span></div>'
            '<img class="ph" src="%stam-team.jpg" alt="§ALT_TAM§"><div class="side"></div>' % A + rows)


def s_prod():
    cells = [('g', '', 'CP'), ('bl', '', 'SS'), ('nv', ' b', 'CB'), ('bl', '', 'CV'), ('nv', ' b', 'CS'), ('g', '', 'AS')]
    out = ['<h1 class="ttl">§PS_T§</h1><p class="lead">§LEAD§</p>']
    for i, (c, pc, k) in enumerate(cells):
        out.append('<div class="cell %s" style="top:%dpx;inset-inline-start:%dpx">%s<h3>§%s§</h3><p>§SMP2§</p></div>'
                   % (c, 180 + (i // 3) * 204, 57 + (i % 3) * 387, '<span class="pill%s">0%d</span>' % (pc, i + 1), k))
    out.append(foot(630, 163, 1000, 622, 84))
    return ''.join(out)


def s_usp():
    out = ['<img class="ph" src="%susp-presenter.jpg" alt="§ALT_USP§"><div class="card0"></div><h1 class="ttl">§USP_T§</h1>' % A]
    for i, (c, t) in enumerate([('a', 42), ('b', 261), ('a', 480)]):
        out.append('<div class="u %s" style="top:%dpx"><span class="n">%d</span><h3>§U%d§</h3><p>§SMP3§</p></div>' % (c, t, i + 1, i + 1))
    return ''.join(out)


def s_price():
    rows = [('$290', 'PP'), ('$190', 'SK'), ('$100', 'PSY'), ('$150', 'ECO'), ('$134', 'PP')]
    body = ''.join('<tr style="height:60px"><td>%d</td><td><bdi dir="ltr">%s</bdi></td><td class="b">§%s§</td><td>§ATH§</td><td>§ATH§</td></tr>' % (i + 1, p, k) for i, (p, k) in enumerate(rows))
    return ('<div class="hband" style="height:164px"></div><h1 class="ttl w">§PR_T§</h1>'
            '<table class="tbl" style="top:198px;inset-inline-start:68px;width:1129px"><colgroup><col style="width:65px"><col style="width:220px"><col style="width:390px"><col style="width:225px"><col style="width:225px"></colgroup>'
            '<thead><tr style="height:60px"><th>#</th><th>§TH_P§</th><th>§TH_S§</th><th>§TH_Q§</th><th>§TH_A§</th></tr></thead><tbody>' + body + '</tbody></table>'
            + foot(620, 158, 990, 598, 64, 70))


def s_ansoff():
    cells = [('g', 'MPN'), ('l', 'MDV'), ('l', 'PDV'), ('g', 'DIV')]
    out = ['<p class="axp">§PRODS§</p><p class="axm">§MKTS§</p>']
    for i, (c, k) in enumerate(cells):
        out.append('<div class="cell %s" style="top:%dpx;inset-inline-start:%dpx"><span class="pill">0%d</span><h3>§%s§</h3><p>§SMP4§</p></div>'
                   % (c, 102 + (i // 2) * 246, 96 + (i % 2) * 310, i + 1, k))
    out.append(foot(630, 166, 530, 622, 88, 48, 'FOOT2'))
    out.append('<div class="side"></div><h1 class="ttl">§SD_T§</h1><p class="lead">§LEAD§</p>')
    for i in range(4):
        out.append('<div class="it" style="top:%dpx"><span class="pill">0%d</span><p>§SMP2§</p></div>' % (370 + i * 84, i + 1))
    return ''.join(out)


def s_7ps():
    out = ['<h1 class="ttl">§SP_T§</h1>']
    for i in range(5):
        out.append('<div class="pc" style="top:172px;inset-inline-start:%dpx;width:228px;height:284px"><h3><b>0%d</b>§P%dT§</h3><ul>%s</ul></div>'
                   % (38 + i * 241.5, i + 1, i + 1, ''.join('<li>§P%dI%d§</li>' % (i + 1, j + 1) for j in range(4))))
    out.append('<div class="pc" style="top:458px;inset-inline-start:38px;width:600px;height:222px"><h3 style="top:30px;inset-inline-start:30px"><b>06</b>§P6T§</h3>'
               '<ul style="top:92px;inset-inline-start:30px"><li>§P6I1§</li><li>§P6I2§</li></ul></div>')
    out.append('<div class="pc r" style="top:458px;inset-inline-start:655px;width:580px;height:224px"><h3 style="top:30px;inset-inline-start:30px"><b>07</b>§P7T§</h3>'
               '<ul style="top:92px;inset-inline-start:30px"><li>§P7I1§</li><li>§P7I2§</li><li>§P7I3§</li></ul></div>')
    return ''.join(out)


def lines(keys):
    return '<p class="seclines">' + '<br>'.join('§%s§' % k for k in keys) + '</p>'


SLIDES = [
    # 1 الغلاف
    '<img class="arcs" src="%scover-arcs.jpg" alt="§ALT_ARCS§">' % A +
    '<div class="logo">' + ARC_LOGO + '<span>§LOGO§</span></div>'
    '<h1 class="cv"><span class="l1">§CV1§</span><span class="l2"><span>§CV2§</span><em>§CV3§</em></span></h1>'
    '<div class="rule"></div><p class="cvp">§CVP§</p>',
    # 2 المحتويات
    s_toc(),
    # 3 فاصل 01
    section('01', lines(['S1A', 'S1B', 'S1C'])),
    # 4 السوق الإجمالية
    s_tam(),
    # 5 المنتجات والخدمات
    s_prod(),
    # 6 عرض البيع الفريد
    s_usp(),
    # 7 فاصل 02
    section('02', lines(['S2A', 'S2B', 'S2C'])),
    # 8 استراتيجيات التسعير
    s_price(),
    # 9 خطة المبيعات والتوزيع
    s_ansoff(),
    # 10 المزيج السباعي
    s_7ps(),
    # 11 فاصل 03
    section('03', lines(['S3A', 'S3B', 'S3C'])),
]

SMP_EN = 'This is a sample text. Insert your desired text here.'
SMP_AR = 'هذا نص توضيحي. أدرج النص المطلوب هنا.'
STR = {
    'ar': {
        'LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'FOOT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أدرج النص المطلوب. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'SMP2': SMP_AR, 'SMP3': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص. هذا نص توضيحي.',
        'SMP4': 'هذا نص توضيحي. أدرج النص المطلوب.',
        'FOOT2': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف نصًا هنا.',
        'ALT_ARCS': 'أقواس زرقاء متدرجة', 'LOGO': 'شعار شركتك هنا',
        'CV1': 'خطة', 'CV2': 'التسويق', 'CV3': 'قالب عرض<br>تقديمي',
        'CVP': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'TOC_T': 'جدول المحتويات', 'ALT_TOC': 'شاب مبتسم في مكتب', 'MO': 'نظرة عامة على السوق', 'ST': 'هذا نص توضيحي.',
        'S1A': 'تحديد السوق الإجمالية المتاحة لنا.', 'S1B': 'المنتجات والخدمات.', 'S1C': 'عرض البيع الفريد لدينا.',
        'TAM_T': 'تحديد السوق<br>الإجمالية المتاحة', 'ADD': 'أضف نصًا هنا', 'TAM_P': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'TGM': 'إجمالي السوق العالمية', 'TAM': 'السوق الإجمالية المتاحة', 'SAM': 'السوق المتاحة للخدمة', 'TM': 'السوق المستهدفة',
        'MP': 'الخطة التسويقية', 'ALT_TAM': 'فريق عمل في اجتماع',
        'PS_T': 'المنتجات والخدمات', 'CP': 'المنتجات الأساسية', 'SS': 'حلول الخدمات', 'CB': 'مزايا العملاء',
        'CV': 'القيمة التنافسية', 'CS': 'الحلول المخصصة', 'AS': 'دعم ما بعد البيع',
        'USP_T': 'عرض البيع الفريد', 'ALT_USP': 'مقدم يعرض أمام جمهور',
        'U1': 'جودة متميزة في كل مرة', 'U2': 'توصيل سريع عبر الأسواق', 'U3': 'دعم موثوق كل يوم',
        'S2A': 'استراتيجيات التسعير المتاحة لنا.', 'S2B': 'خطة المبيعات والتوزيع لدينا.', 'S2C': 'المزيج التسويقي السباعي (7Ps).',
        'PR_T': 'استراتيجيات التسعير المتنوعة', 'TH_P': 'السعر (دولار)', 'TH_S': 'استراتيجية التسعير المستخدمة', 'TH_Q': 'الربع', 'TH_A': 'الوكالة',
        'PP': 'التسعير المتميز', 'SK': 'تسعير القشط', 'PSY': 'التسعير النفسي', 'ECO': 'التسعير الاقتصادي', 'ATH': 'أضف نصًا هنا',
        'PRODS': 'المنتجات', 'MKTS': 'الأسواق', 'MPN': 'اختراق السوق', 'MDV': 'تطوير السوق', 'PDV': 'تطوير المنتج', 'DIV': 'التنويع',
        'SD_T': 'خطة المبيعات والتوزيع لدينا',
        'SP_T': 'المزيج التسويقي السباعي (7Ps)',
        'P1T': 'المكان', 'P1I1': 'التجزئة', 'P1I2': 'الجملة', 'P1I3': 'الطلب البريدي', 'P1I4': 'الإنترنت',
        'P2T': 'المنتج', 'P2I1': 'التصميم', 'P2I2': 'التقنية', 'P2I3': 'الفائدة', 'P2I4': 'الملاءمة',
        'P3T': 'الدليل المادي', 'P3I1': 'أنيق', 'P3I2': 'متهالك', 'P3I3': 'الواجهة', 'P3I4': 'الراحة',
        'P4T': 'السعر', 'P4I1': 'القشط', 'P4I2': 'الاختراق', 'P4I3': 'النفسي', 'P4I4': 'التكلفة مع هامش',
        'P5T': 'الأفراد', 'P5I1': 'الموظفون', 'P5I2': 'الإدارة', 'P5I3': 'الثقافة', 'P5I4': 'خدمة العملاء',
        'P6T': 'العمليات', 'P6I1': 'وثيقة الصلة خصوصًا بقطاعات الخدمات', 'P6I2': 'كيف تُستهلك الخدمات؟',
        'P7T': 'الترويج', 'P7I1': 'العروض الخاصة', 'P7I2': 'الإعلان', 'P7I3': 'التزكيات',
        'S3A': 'الشرائح الرئيسية لسوقنا.', 'S3B': 'استهداف المنتج.', 'S3C': 'كيف نضع منتجنا في السوق.',
    },
    'en': {
        'LEAD': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'FOOT': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Insert your desired text. Insert your desired text here. This is a sample text. This is a sample text.',
        'SMP2': SMP_EN, 'SMP3': 'This is a sample text. Insert your desired text here. This is a text. This is a sample text.',
        'SMP4': 'This is a sample text. Insert your desired text.',
        'FOOT2': 'This is a sample text. Insert your desired text here. This is a sample text. This is a sample text. Add text here.',
        'ALT_ARCS': 'Blue gradient arcs', 'LOGO': 'YOUR COMPANY LOGO HERE',
        'CV1': 'MARKETING', 'CV2': 'PLAN', 'CV3': 'PRESENTATION<br>TEMPLATE',
        'CVP': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'TOC_T': 'Table of Content', 'ALT_TOC': 'Smiling young man in an office', 'MO': 'Market Overview', 'ST': 'This is a sample text.',
        'S1A': 'Defining our Total Addressable Market.', 'S1B': 'Product and Services.', 'S1C': 'Our Unique Selling Proposition.',
        'TAM_T': 'Defining out<br>Total Addressable Market', 'ADD': 'Add text here', 'TAM_P': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'TGM': 'Total Global Market', 'TAM': 'Total Addressable Market', 'SAM': 'Service Available Market', 'TM': 'Target Market',
        'MP': 'Marketing Plan', 'ALT_TAM': 'Team in a meeting',
        'PS_T': 'Products &amp; Services', 'CP': 'Core Products', 'SS': 'Service Solutions', 'CB': 'Customer Benefits',
        'CV': 'Competitive Value', 'CS': 'Custom Solutions', 'AS': 'After-Sales Support',
        'USP_T': 'Unique Selling Proposition', 'ALT_USP': 'Presenter speaking to an audience',
        'U1': 'PREMIUM QUALITY EVERY TIME', 'U2': 'FAST DELIVERY ACROSS MARKETS', 'U3': 'RELIABLE SUPPORT EVERY DAY',
        'S2A': 'Various Pricing Strategy we Can Use.', 'S2B': 'Our Sales and Distribution Plan.', 'S2C': '7Ps of Marketing.',
        'PR_T': 'Various Pricing Strategy Slide', 'TH_P': 'PRICE USD', 'TH_S': 'PRICING STRATEGY USED', 'TH_Q': 'QUARTER', 'TH_A': 'AGENCY',
        'PP': 'PREMIUM PRICING', 'SK': 'PRICE SKIMMING', 'PSY': 'PSYCHOLOGY PRICING', 'ECO': 'ECONOMY PRICING', 'ATH': 'ADD TEXT HERE',
        'PRODS': 'Products', 'MKTS': 'Markets', 'MPN': 'Market Penetration', 'MDV': 'Market Development', 'PDV': 'Product Development', 'DIV': 'Diversification',
        'SD_T': 'Our Sales and Distribution Plan',
        'SP_T': '7 Ps of Marketing',
        'P1T': 'PLACE', 'P1I1': 'Retail', 'P1I2': 'Wholesale', 'P1I3': 'Mail order', 'P1I4': 'Internet',
        'P2T': 'PRODUCT', 'P2I1': 'Design', 'P2I2': 'Technology', 'P2I3': 'Usefulness', 'P2I4': 'Convenience',
        'P3T': 'PHYSICAL', 'P3I1': 'Smart', 'P3I2': 'Run-down', 'P3I3': 'Interface', 'P3I4': 'Comfort',
        'P4T': 'PRICE', 'P4I1': 'Skimming', 'P4I2': 'Penetration', 'P4I3': 'Psychological', 'P4I4': 'Cost-Plus',
        'P5T': 'PEOPLE', 'P5I1': 'Employee', 'P5I2': 'Management', 'P5I3': 'Culture', 'P5I4': 'Customer Service',
        'P6T': 'PROCESS', 'P6I1': 'Especially relevant to service industries', 'P6I2': 'How are services consumed?',
        'P7T': 'PROMOTION', 'P7I1': 'Special Offers', 'P7I2': 'Advertising', 'P7I3': 'Endorsements',
        'S3A': 'Key Segments of Our Market.', 'S3B': 'Targeting of the Product.', 'S3C': 'How to Position our Product.',
    },
}

# ======== الجزء الثاني: الشرائح 12–33 (يُلحق أدناه) ========
STYLE += """  /* 12، 13، 25: الشبكات */
  .cell { }
  .cell.g { background: var(--soft); } .cell.l { background: var(--lav); }
  .cell .pill { position: absolute; }
  .cell h3 { position: absolute; font-size: 22.5px; line-height: 30px; font-weight: 400; color: #111; }
  .cell p { position: absolute; font-size: 19.5px; line-height: 25.5px; color: var(--mut); }
  .s12 .cell .pill { top: 30px; inset-inline-start: 48px; } .s12 .cell h3 { top: 82px; inset-inline-start: 50px; } .s12 .cell p { top: 125px; inset-inline-start: 50px; width: 440px; }
  .s25 .cell .pill { top: 39px; inset-inline-start: 42px; } .s25 .cell h3 { top: 89px; inset-inline-start: 45px; } .s25 .cell p { top: 133px; inset-inline-start: 45px; width: 260px; }
  .s13 .wf { top: 148px; inset-inline-start: 79px; width: 1122px; height: 440px; background: #fff; }
  .s13 .cell .pill { top: 31px; }
  .s13 .cell.a .pill { inset-inline-start: 48px; } .s13 .cell.b .pill { inset-inline-end: 47px; }
  .s13 .cell h3 { top: 85px; } .s13 .cell p { top: 126px; width: 330px; }
  .s13 .cell.a h3, .s13 .cell.a p { inset-inline-start: 50px; } .s13 .cell.b h3, .s13 .cell.b p { inset-inline-start: 166px; }
  .s13 .ks { top: 232px; inset-inline-start: 495px; width: 290px; height: 290px; border-radius: 50%; background: #182768; color: #fff; display: grid; place-items: center; text-align: center; font-size: 30px; line-height: 39px; }
  /* 14: التموضع */
  .s14 .axl { font-size: 21px; line-height: 28px; color: #5B6FCC; text-align: center; width: 400px; }
  .s14 .box { width: 405px; height: 205px; border-radius: 26px; background: var(--soft); border: 1.5px solid #2B3A8F; display: grid; place-items: center; font-size: 40px; color: #111; letter-spacing: -1px; }
  html[lang="ar"] .s14 .box { letter-spacing: 0; }
  /* 16: الدائرة */
  .s16 .sub { top: 143px; inset-inline-start: 0; width: 1280px; text-align: center; font-size: 19px; line-height: 26px; color: var(--blue); }
  .s16 .al { font-size: 25.5px; line-height: 30px; color: #111; white-space: nowrap; }
  .s16 .an { font-size: 30px; line-height: 34px; color: var(--blue); }
  /* 17 */
  .s17 .st { top: 130px; inset-inline-start: 68px; font-size: 30px; line-height: 40px; color: #fff; }
  .s17 .tbl td.b { color: #111; }
  /* 19: رحلة العميل */
  .s19 .lb { font-size: 19.5px; line-height: 25px; color: #333; }
  .s19 .stg { top: 628px; height: 59px; border-radius: 7px; background: var(--soft); border: 1.3px solid; display: grid; place-items: center; font-size: 25px; color: #111; }
  /* 20: نقاط التواصل */
  .s20 .ttl { line-height: 62px; top: 52px; }
  .s20 .dep { top: 261px; inset-inline-start: 82px; font-size: 19px; line-height: 26px; font-weight: 700; color: var(--navy); }
  .s20 .trow { inset-inline-start: 70px; width: 1146px; height: 43px; display: flex; gap: 2px; }
  .s20 .trow span { height: 100%; }
  .s20 .trow.o span { background: var(--soft); }
  .s20 .trow span:first-child { width: 309px; padding-inline-start: 12px; font-size: 17.5px; line-height: 43px; color: #222; white-space: nowrap; }
  .s20 .trow span:nth-child(2) { width: 353px; } .s20 .trow span:nth-child(3) { flex: 1; }
  .s20 .ch { top: 238px; width: 100px; text-align: center; font-size: 19.5px; line-height: 26px; color: #222; }
  .s20 .tp { top: 276px; width: 1.5px; background: var(--blue); }
  .s20 .tp::before, .s20 .tp::after { content: ""; position: absolute; inset-inline-start: -3.25px; width: 8px; height: 8px; border-radius: 50%; background: var(--blue); }
  .s20 .tp::before { top: -4px; } .s20 .tp::after { bottom: -4px; }
  /* 21: دورة حياة المنتج */
  .s21 .lb { font-size: 19.5px; line-height: 25px; color: #111; text-align: center; width: 200px; }
  /* 23: خيارات الإعلان */
  .s23 .ttl { line-height: 62px; top: 52px; }
  .s23 .cir { top: 370px; width: 152px; height: 152px; border-radius: 50%; color: #fff; display: grid; place-items: center; text-align: center; font-size: 20.5px; line-height: 25px; padding: 0 18px; }
  .s23 .bx { width: 299px; height: 56px; border-radius: 5px; background: var(--soft); border: 1px solid; display: grid; place-items: center; font-size: 19.5px; color: #111; text-align: center; }
  /* 26 */
  .s26 .tbl td.n { font-weight: 700; color: #111; }
  /* 28: مصفوفة المخاطر */
  .s28 .ttl { line-height: 62px; top: 52px; }
  .s28 .rc { display: grid; place-items: center; text-align: center; font-size: 18px; line-height: 22px; color: var(--mut); padding: 0 6px; }
  .s28 .rc.s { background: var(--soft); }
  .s28 .rc.k { color: #111; font-size: 21px; line-height: 25px; }
  .s28 .rc.h { background: var(--navy-2); color: #fff; font-weight: 700; font-size: 23px; }
  .s28 .rc.lk { background: #182768; color: #fff; font-weight: 700; font-size: 23px; }
  /* 31، 32: لوحات المتابعة */
  .pn { background: var(--dash); }
  .pt { font-size: 19px; line-height: 26px; color: var(--blue); white-space: nowrap; }
  .lg { font-size: 16.5px; line-height: 22px; color: var(--mut); display: flex; align-items: center; gap: 9px; white-space: nowrap; }
  .lg i { width: 18px; height: 18px; flex: none; }
  .s31 .kl { font-size: 18.5px; line-height: 24px; color: #111; }
  .s31 .kv { font-size: 20.5px; line-height: 26px; color: var(--blue); }
  .s31 .kd { background: #8A93C8; }
  .s31 .dv { font-size: 15px; color: #fff; }
  .s32 .gv { top: 655px; inset-inline-start: 120px; width: 140px; text-align: center; font-size: 16px; line-height: 22px; color: #111; }
  /* 33: الخطوات التالية */
  .s33 .ttl { color: var(--navy-2); }
  .s33 .lp { inset-inline-start: 66px; width: 345px; font-size: 18px; line-height: 22.6px; color: var(--mut); }
  .s33 .u { inset-inline-start: 527px; width: 648px; height: 137px; border-radius: 22px; }
  .s33 .u.a { background: linear-gradient(170deg, #fff 0%, #F7F7F9 40%, #E9EAEF 100%); }
  .s33 .u.a::after { content: ""; position: absolute; inset: 0; border-radius: inherit; background: linear-gradient(90deg, rgb(255 255 255 / 0) 30%, rgb(255 255 255 / .9) 100%); }
  .s33 .u.b { background: linear-gradient(170deg, #fff 0%, #F4F4F6 40%, #E6E7EC 100%); }
  .s33 .u.b::after { content: ""; position: absolute; inset: 0; border-radius: inherit; background: linear-gradient(270deg, rgb(255 255 255 / 0) 30%, rgb(255 255 255 / .95) 85%); }
  html[dir="rtl"] .s33 .u.a::after { background: linear-gradient(270deg, rgb(255 255 255 / 0) 30%, rgb(255 255 255 / .9) 100%); }
  html[dir="rtl"] .s33 .u.b::after { background: linear-gradient(90deg, rgb(255 255 255 / 0) 30%, rgb(255 255 255 / .95) 85%); }
  .s33 .u > * { position: absolute; z-index: 1; }
  .s33 .u .n { top: 6px; inset-inline-start: 52px; font-size: 118px; line-height: 130px; font-weight: 300; color: var(--blue); }
  .s33 .u h3 { top: 21px; inset-inline-start: 166px; font-size: 25.5px; line-height: 34px; font-weight: 400; color: #111; }
  .s33 .u p { top: 58px; inset-inline-start: 166px; width: 400px; font-size: 18px; line-height: 22.6px; color: var(--mut); }
"""


def grid(cols, rows, x0, y0, w, h, colors, keys, extra=''):
    out = []
    for i, k in enumerate(keys):
        r, c = divmod(i, cols)
        out.append('<div class="cell %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><span class="pill">0%d</span><h3>§%s§</h3><p>§%s§</p></div>'
                   % (colors[i], y0 + r * h, round(x0 + c * w), round(w + .6), h, i + 1, k, extra))
    return ''.join(out)


def s_keyseg():
    return ('<h1 class="ttl c">§KS_T§</h1>' + grid(2, 2, 90, 151, 550, 221, ['g', 'l', 'l', 'g'], ['GEO', 'PSYG', 'DEM', 'BEH'], 'SMP5')
            + foot(630, 169, 990, 622, 88))


def s_target():
    out = ['<div class="hband" style="height:214px"></div><h1 class="ttl c w">§TG_T§</h1><div class="wf"></div>']
    for i, (cl, side, k) in enumerate([('g', 'a', 'TS4'), ('l', 'b', 'TS2'), ('l', 'a', 'TS3'), ('g', 'b', 'TS4')]):
        r, c = divmod(i, 2)
        out.append('<div class="cell %s %s" style="top:%dpx;inset-inline-start:%dpx;width:550px;height:210px"><span class="pill">0%d</span><h3>§%s§</h3><p>§SMP6§</p></div>'
                   % (cl, side, 162 + r * 210, 90 + c * 550, i + 1, k))
    out.append('<div class="ks">§KSC§</div>')
    out.append(foot(630, 169, 990, 622, 88))
    return ''.join(out)


def s_position():
    axes = ('<svg class="ov" viewBox="0 0 1280 720" aria-hidden="true"><g stroke="#000" stroke-width="1.5" fill="#000">'
            '<line x1="640" y1="190" x2="640" y2="684"/><line x1="175" y1="436" x2="1107" y2="436"/>'
            '<path d="M640,184l-4.5,9h9z M640,690l-4.5,-9h9z M170,436l9,-4.5v9z M1112,436l-9,-4.5v9z" stroke="none"/></g></svg>')
    boxes = ''.join('<div class="box" style="top:%dpx;inset-inline-start:%dpx">§%s§</div>' % (t, s, k)
                    for t, s, k in [(212, 213, 'LUX'), (212, 664, 'PRE'), (459, 213, 'ECN'), (459, 664, 'CNV')])
    return ('<h1 class="ttl c">§PO_T§</h1><p class="axl" style="top:143px;inset-inline-start:440px">§TME§</p>' + axes + boxes +
            '<p class="axl" style="top:418px;inset-inline-start:-73px;transform:rotate(-90deg)">§TME§</p>')


def s_budget_pie():
    left = [(1, 252, 365, 388), (2, 339, 326, 348), (3, 429, 298, 320), (4, 520, 326, 348), (5, 602, 365, 388)]
    right = [(9, 252, 879, 943), (8, 368, 916, 980), (7, 484, 916, 980), (6, 602, 879, 943)]
    out = ['<h1 class="ttl c">§BP_T§</h1><p class="sub">§BP_S§ - <b><bdi dir="ltr">$150,000</bdi></b></p>',
           '<svg class="ov" id="ch-budget" viewBox="0 0 1280 720" aria-hidden="true"></svg>']
    for n, t, le, ns in left:
        out.append('<span class="al" style="top:%dpx;inset-inline-end:%dpx">§MA§ %d</span><span class="an" style="top:%dpx;inset-inline-start:%dpx">0%d</span>' % (t, 1280 - le, n, t - 2, ns, n))
    for n, t, ns, ls in right:
        out.append('<span class="an" style="top:%dpx;inset-inline-start:%dpx">0%d</span><span class="al" style="top:%dpx;inset-inline-start:%dpx">§MA§ %d</span>' % (t - 2, ns, n, t, ls, n))
    return ''.join(out)


def s_budget_tbl():
    rows = [('OM', '$40,000', '25%'), ('OFM', '$30,000', '20%'), ('SEO', '$1,000', '4%'), ('PPC', '$2,000', '8%'), ('BAN', '$3,000', '9%')]
    body = ''.join('<tr style="height:60px"><td class="b">§%s§</td><td><bdi dir="ltr">%s</bdi></td><td><bdi dir="ltr">%s</bdi></td></tr>' % r for r in rows)
    return ('<div class="hband" style="height:214px"></div><h1 class="ttl w">§BT_T§</h1><p class="st">§BT_S§</p>'
            '<table class="tbl" style="top:238px;inset-inline-start:68px;width:1132px"><colgroup><col style="width:303px"><col style="width:350px"><col style="width:475px"></colgroup>'
            '<thead><tr style="height:54px"><th>§KA§</th><th>§AU§</th><th>§PSH§</th></tr></thead><tbody>' + body + '</tbody></table>'
            + foot(642, 158, 990, 633, 80, 44))


def catmull(pts):
    d = 'M%d,%d' % pts[0]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f,%.1f %.1f,%.1f %d,%d' % (c1 + c2 + p2)
    return d


def s_journey():
    pts = [(0, 412), (46, 454), (126, 493), (193, 436), (226, 349), (265, 259), (354, 218), (417, 237), (453, 292), (480, 348), (505, 431),
           (588, 477), (661, 437), (693, 342), (786, 233), (872, 282), (923, 402), (1020, 467), (1098, 402), (1150, 330), (1209, 263), (1280, 220)]
    cols = ['#02145C'] * 5 + ['#335BFB'] * 5 + ['#2B46B7'] * 3 + ['#6B80DD'] * 3 + ['#A2B1E8'] * 4
    svg = ('<svg class="ov flipx" viewBox="0 0 1280 720" aria-hidden="true"><path d="%s" fill="none" stroke="#6B80DD" stroke-width="2" stroke-dasharray="9 6"/>' % catmull(pts)
           + ''.join('<circle cx="%d" cy="%d" r="17" fill="%s"/>' % (x, y, c) for (x, y), c in zip(pts[1:-1], cols)) + '</svg>')
    # (المفتاح، أعلى، نوع الربط، الإحداثي، العرض)
    labs = [('J1', 399, 's', 36, 120), ('J2', 521, 's', 63, 170), ('J3', 433, 's', 221, 100), ('J4', 311, 'e', 197, 80), ('J5', 222, 'e', 236, 80),
            ('J6', 163, 'c', 358, 200), ('J7', 208, 's', 450, 160), ('J8', 275, 's', 488, 110), ('J9', 331, 'e', 450, 100), ('J10', 413, 'e', 472, 70),
            ('J11', 507, 'c', 596, 200), ('J12', 429, 's', 691, 160), ('J13', 330, 's', 731, 150), ('J14', 173, 'c', 810, 200), ('J15', 268, 's', 900, 150),
            ('J16', 384, 's', 953, 130), ('J17', 502, 's', 1009, 120), ('J8', 395, 's', 1138, 110), ('J18', 273, 'c', 1135, 140), ('J19', 206, 'c', 1196, 150)]
    out = ['<h1 class="ttl c">§CJ_T§</h1>', svg]
    for k, t, a, x, w in labs:
        if a == 's':
            pos = 'inset-inline-start:%dpx' % x
        elif a == 'e':
            pos = 'inset-inline-end:%dpx' % (1280 - x)
        else:
            pos = 'inset-inline-start:%dpx;text-align:center' % (x - w / 2)
        out.append('<p class="lb" style="top:%dpx;%s;width:%dpx">§%s§</p>' % (t, pos, w, k))
    for x, w, k, c in [(51, 233, 'AW', '#1B2A6B'), (305, 213, 'CO', '#2B3A9F'), (540, 189, 'PU', '#2B46B7'), (751, 190, 'SE', '#6B80DD'), (962, 267, 'LO', '#A4B3EA')]:
        out.append('<div class="stg" style="inset-inline-start:%dpx;width:%dpx;border-color:%s">§%s§</div>' % (x, w, c, k))
    return ''.join(out)


def s_touch():
    out = ['<div class="hband" style="height:214px"></div><h1 class="ttl c w">§TP_T§</h1><p class="dep">§DEPS§</p>']
    for i in range(9):
        out.append('<div class="trow%s" style="top:%dpx"><span>§D%d§</span><span></span><span></span></div>' % (' o' if i % 2 == 0 else '', 297 + round(i * 44.7), i + 1))
    xs = [426, 533, 639, 746, 853, 959, 1066, 1173]
    ends = [380, 424, 557, 509, 424, 640, 593, 461]
    for x, e in zip(xs, ends):
        out.append('<p class="ch" style="inset-inline-start:%dpx">§ADT§</p><span class="tp" style="inset-inline-start:%dpx;height:%dpx"></span>' % (x - 50, x - 1, e - 276))
    return ''.join(out)


def s_plc():
    svg = ('<svg class="ov flipx" viewBox="0 0 1280 720" aria-hidden="true">'
           '<path d="M117,619 V600 C250,580 330,560 375,535 V619Z" fill="#02145C"/>'
           '<path d="M375,619 V535 C430,505 470,445 507,405 C560,345 600,295 639,268 V619Z" fill="#1B2A6B"/>'
           '<path d="M639,619 V268 C690,230 730,210 780,210 C830,210 870,235 899,262 V619Z" fill="#2B46B7"/>'
           '<path d="M899,619 V262 C940,300 960,320 1000,340 C1060,375 1110,400 1163,415 V619Z" fill="#6B80DD"/>'
           '<path d="M928,262 C945,258 975,262 995,258 C1040,247 1080,222 1110,214 C1135,208 1150,205 1163,203 V395 C1120,385 1060,362 1010,330 C980,312 950,285 928,268Z" fill="#E3E4E8"/>'
           '<g stroke="#000" stroke-width="3.5" fill="none"><path d="M117,196 V620 H1203"/><path d="M507,295 V619"/></g>'
           '<path d="M117,186 l-6,13 h12z M1212,620 l-13,-6 v12z" fill="#000"/></svg>')
    labs = ''.join('<p class="lb" style="top:%dpx;inset-inline-start:%dpx">§%s§</p>' % (t, x - 100, k)
                   for k, t, x in [('INT', 645, 244), ('GRO', 645, 504), ('MAT', 645, 767), ('DEC', 645, 1027), ('ESC', 254, 508), ('EXT', 275, 1091)])
    return '<h1 class="ttl c">§PL_T§</h1>' + svg + labs


def s_ads():
    L = '#1B2A6B'; Rc = '#6B80DD'
    svg = ('<svg class="ov flipx" viewBox="0 0 1280 720" aria-hidden="true" fill="none" stroke-width="1.3">'
           '<path stroke="%s" d="M552,370 V276 H426 M552,522 V616 H426 M498,361 V531 M498,361 H404 M498,531 H404 M475,446 H382"/>'
           '<path stroke="%s" d="M729,370 V276 H854 M729,522 V616 H854 M782,361 V531 M782,361 H876 M782,531 H876 M804,446 H898"/>'
           '<path fill="%s" stroke="none" d="M421,276l8,-4v8z M399,361l8,-4v8z M377,446l8,-4v8z M399,531l8,-4v8z M421,616l8,-4v8z"/>'
           '<path fill="%s" stroke="none" d="M859,276l-8,-4v8z M881,361l-8,-4v8z M903,446l-8,-4v8z M881,531l-8,-4v8z M859,616l-8,-4v8z"/>'
           '</svg>' % (L, Rc, L, Rc))
    out = ['<div class="hband" style="height:214px"></div><h1 class="ttl c w">§AD_T§</h1>', svg,
           '<div class="cir" style="inset-inline-start:475px;background:#182768">§ONM§</div><div class="cir" style="inset-inline-start:652px;background:#6B80DD">§OFM2§</div>']
    for (x, k), t in zip([(122, 'SMM'), (100, 'EMM'), (78, 'OAD'), (100, 'SEO2'), (122, 'SEM')], [248, 333, 418, 503, 588]):
        out.append('<div class="bx" style="top:%dpx;inset-inline-start:%dpx;border-color:%s">§%s§</div>' % (t, x, L, k))
    for (x, k), t in zip([(859, 'PM'), (881, 'TV'), (903, 'RAD'), (881, 'DC'), (859, 'TSH')], [248, 333, 418, 503, 588]):
        out.append('<div class="bx" style="top:%dpx;inset-inline-start:%dpx;border-color:%s">§%s§</div>' % (t, x, Rc, k))
    return ''.join(out)


def s_metrics():
    return ('<h1 class="ttl c">§KM_T§</h1>' + grid(3, 2, 89, 151, 367.3, 221, ['g', 'l', 'g', 'l', 'g', 'l'], ['BA', 'CA', 'LG', 'WT', 'CE', 'CPL'], 'SMP4')
            + foot(630, 169, 990, 622, 88))


def s_perf():
    rows = ['CAR', 'WT', 'CER', 'TNL']
    body = ''.join('<tr style="height:77px"><td class="n">§%s§</td>%s</tr>' % (k, '<td>§XX§</td>' * 5) for k in rows)
    return ('<div class="hband" style="height:151px"></div><h1 class="ttl w">§MOP_T§</h1>'
            '<table class="tbl" style="top:216px;inset-inline-start:68px;width:1132px"><colgroup><col style="width:397px"><col style="width:138px"><col style="width:154px"><col style="width:144px"><col style="width:146px"><col style="width:139px"></colgroup>'
            '<thead><tr style="height:60px"><th>§MET§</th><th>2028</th><th>2029</th><th>2030</th><th>2031</th><th>2032</th></tr></thead><tbody>' + body + '</tbody></table>'
            + foot(642, 158, 990, 633, 80, 44))


def rc(x, y, w, h, cls, txt):
    return '<div class="rc %s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"><span>%s</span></div>' % (cls, y, x, w, h, txt)


def s_risk():
    cx = [(556, 169), (727, 167), (896, 168), (1066, 168)]
    out = ['<div class="hband" style="height:214px"></div><h1 class="ttl c w">§RK_T§</h1>', rc(556, 251, 678, 67, 'h', '§IMP§')]
    for i, (x, w) in enumerate(cx):
        out.append(rc(x, 321, w, 68, 's k', '<bdi dir="ltr">%d:</bdi><br>§IM%d§' % (i, i)))
        out.append(rc(x, 391, w, 75, '', '§ID%d§' % i))
    grid_ = [['LR', 'LR', 'MR', 'HR'], ['LR', 'MR', 'MR', 'HR'], ['LR', 'MR', 'HR', 'HR']]
    for r, (y, h) in enumerate([(469, 66), (538, 66), (607, 67)]):
        out.append(rc(215, y, 169, h, 's k', '§LK%d§' % r))
        out.append(rc(386, y, 168, h, 's', '§LD%d§' % r))
        for (x, w), k in zip(cx, grid_[r]):
            out.append(rc(x, y, w, h, 's', '§%s§' % k))
    out.append(rc(45, 469, 168, 205, 'lk', '§LKH§'))
    return ''.join(out)


def s_proj():
    return ('<div class="hband" style="height:151px"></div><h1 class="ttl w">§FP_T§</h1>'
            '<svg class="ov" id="ch-proj" viewBox="0 0 1280 720" aria-hidden="true"></svg>' + foot(642, 158, 990, 633, 80, 44))


def lg(x, y, color, txt):
    sq = '<i style="background:%s"></i>' % color if color else '<i></i>'
    return '<p class="lg" style="top:%dpx;inset-inline-start:%dpx">%s%s</p>' % (y, x, sq, txt)


def s_dash():
    pn = ''.join('<div class="pn" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></div>' % b
                 for b in [(165, 36, 417, 222), (390, 36, 417, 280), (165, 458, 386, 250), (165, 849, 395, 250), (420, 458, 386, 250), (420, 849, 395, 250)])
    k = ('<span class="kd" style="top:190px;inset-inline-start:255px;width:1px;height:162px"></span>'
         '<span class="kd" style="top:273px;inset-inline-start:80px;width:349px;height:1px"></span>'
         '<p class="kl" style="top:190px;inset-inline-start:90px">§VC§</p><p class="kv" style="top:225px;inset-inline-start:90px"><bdi dir="ltr">9,999,999</bdi></p>'
         '<p class="kl" style="top:190px;inset-inline-start:299px">§CAC§</p><p class="kv" style="top:225px;inset-inline-start:299px"><bdi dir="ltr">$2.23K</bdi></p>'
         '<p class="kl" style="top:292px;inset-inline-start:90px">§ROI§</p><p class="kv" style="top:326px;inset-inline-start:90px"><bdi dir="ltr">51.23%</bdi></p>'
         '<p class="kl" style="top:292px;inset-inline-start:299px">§CAC§</p><p class="kv" style="top:326px;inset-inline-start:299px"><bdi dir="ltr">51.48%</bdi></p>')
    t = ''.join('<p class="pt" style="top:%dpx;inset-inline-start:%dpx">§%s§</p>' % v
                for v in [(404, 90, 'WV'), (189, 491, 'PH'), (189, 870, 'PH'), (443, 491, 'PH'), (443, 870, 'PH')])
    leg = ''.join(lg(491, 514 + i * 32, c, '§SMT§') for i, c in enumerate(['#02145C', '#2B46B7', '#6B80DD', '#A4B3EA']))
    return ('<h1 class="ttl c">§DB_T§</h1>' + pn + k + t + leg +
            '<svg class="ov" id="ch-dash" viewBox="0 0 1280 720" aria-hidden="true"></svg>')


def s_kpi():
    pn = ''.join('<div class="pn" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx"></div>' % b
                 for b in [(165, 36, 733, 270), (165, 775, 469, 270), (440, 36, 333, 251), (440, 374, 395, 251), (440, 775, 469, 251)])
    t = ''.join('<p class="pt" style="top:%dpx;inset-inline-start:%dpx">§%s§</p>' % v
                for v in [(181, 73, 'NC'), (188, 795, 'WL'), (450, 65, 'NL'), (450, 390, 'WL'), (450, 795, 'LS')])
    leg = ''.join(lg(620, 266 + i * 32, c, '§SMT§') for i, c in enumerate(['#02145C', '#2B46B7', '#6B80DD', '#A4B3EA']))
    leg += ''.join(lg(1061, 258 + i * 32, c, '§SMT§') for i, c in enumerate(['#02145C', '#2B46B7', '#6B80DD', '#A4B3EA']))
    leg += lg(1061, 384, None, '§SMT§')
    ev = ['#02145C', '#2B46B7', '#6B80DD', '#A4B3EA', '#020F3A', '#2B46B7', '#6B80DD']
    leg += ''.join(lg(646, 458 + i * 32 + (3 if i >= 4 else 0), c, '§EVT§ %d' % (i + 1)) for i, c in enumerate(ev))
    return ('<h1 class="ttl c">§KPI_T§</h1>' + pn + t + leg + '<p class="gv"><bdi dir="ltr">240 (70%)</bdi></p>'
            '<svg class="ov" id="ch-kpi" viewBox="0 0 1280 720" aria-hidden="true"></svg>')


def s_next():
    out = ['<h1 class="ttl">§NS_T§</h1>']
    for i, (c, t, lt) in enumerate([('a', 192, 207), ('b', 350, 377), ('a', 517, 548)]):
        out.append('<p class="lp" style="top:%dpx">§SMP3§</p>' % lt)
        out.append('<div class="u %s" style="top:%dpx"><span class="n">%d</span><h3>§REC§ 0%d</h3><p>§SMP7§</p></div>' % (c, t, i + 1, i + 1))
    return ''.join(out)


SLIDES += [
    s_keyseg(),                       # 12
    s_target(),                       # 13
    s_position(),                     # 14
    section('04', '<p class="sech">§S4H§</p><ul class="secul"><li>§S4A§</li><li>§S4B§</li></ul>'),   # 15
    s_budget_pie(),                   # 16
    s_budget_tbl(),                   # 17
    section('05', '<p class="sech">§S5H§</p><ul class="secul"><li>§S5A§</li><li>§S5B§</li><li>§S5C§</li></ul>'),   # 18
    s_journey(),                      # 19
    s_touch(),                        # 20
    s_plc(),                          # 21
    section('06', lines(['S6A', 'S6B'])),   # 22
    s_ads(),                          # 23
    section('07', '<p class="sech">§S7H§</p><p class="secsub">§S7S§</p>'),   # 24
    s_metrics(),                      # 25
    s_perf(),                         # 26
    section('08', lines(['S8A', 'S8B', 'S8C'])),   # 27
    s_risk(),                         # 28
    s_proj(),                         # 29
    section('09', '<p class="sech">§S9H§</p><ul class="secul"><li>§S9A§</li><li>§S9B§</li></ul>'),   # 30
    s_dash(),                         # 31
    s_kpi(),                          # 32
    s_next(),                         # 33
]

STR['ar'].update({
    'SMP5': 'هذا نص توضيحي. أدرج النص المطلوب. أضف نصًا هنا. هذا نص توضيحي.', 'SMP6': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص توضيحي.',
    'SMP7': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص. هذا نص توضيحي.',
    'KS_T': 'الشرائح الرئيسية', 'GEO': 'التقسيم الجغرافي', 'PSYG': 'التقسيم النفسي', 'DEM': 'التقسيم الديموغرافي', 'BEH': 'التقسيم السلوكي',
    'TG_T': 'استهداف المنتج', 'TS2': 'الشريحة المستهدفة 02', 'TS3': 'الشريحة المستهدفة 03', 'TS4': 'الشريحة المستهدفة 04', 'KSC': 'الشرائح<br>الرئيسية',
    'PO_T': 'كيف نضع منتجنا في السوق', 'TME': 'إنفاق الوقت والمال', 'LUX': 'الكماليات', 'PRE': 'الفخامة', 'ECN': 'الاقتصادي', 'CNV': 'الملاءمة',
    'S4H': 'ميزانية الأنشطة التسويقية', 'S4A': 'ميزانية الأنشطة التسويقية: مخطط دائري', 'S4B': 'ميزانية الأنشطة التسويقية: عرض جدولي',
    'BP_T': 'ميزانية الأنشطة التسويقية: مخطط دائري', 'BP_S': 'إجمالي ميزانية الأنشطة التسويقية', 'MA': 'النشاط التسويقي',
    'BT_T': 'ميزانية الأنشطة التسويقية', 'BT_S': 'عرض جدولي', 'KA': 'الأنشطة الرئيسية', 'AU': 'المبلغ (دولار)', 'PSH': 'النسبة من إجمالي الميزانية (%)',
    'OM': 'التسويق الإلكتروني', 'OFM': 'التسويق التقليدي', 'SEO': 'تحسين محركات البحث', 'PPC': 'الدفع لكل نقرة', 'BAN': 'اللافتات',
    'S5H': 'رحلة العميل', 'S5A': 'تحديد رحلة عملائنا', 'S5B': 'نقاط التواصل الرئيسية لإشراك العملاء', 'S5C': 'دورة حياة المنتج',
    'CJ_T': 'رحلة العميل', 'J1': 'العلاقات العامة', 'J2': 'الإذاعة / التلفاز / المطبوعات / الإعلانات الخارجية', 'J3': 'التسويق الشفهي', 'J4': 'الإعلانات الرقمية',
    'J5': 'الرسائل الانتشارية', 'J6': 'البحث', 'J7': 'صفحة الهبوط', 'J8': 'المدونة', 'J9': 'مواقع الأطراف الثالثة', 'J10': 'البريد المباشر',
    'J11': 'المتجر', 'J12': 'مركز الاتصال', 'J13': 'الموقع الإلكتروني', 'J14': 'الجوال', 'J15': 'المراسلة الفورية / الدردشة', 'J16': 'الرد الصوتي التفاعلي',
    'J17': 'عروض على الفاتورة', 'J18': 'البريد الإلكتروني', 'J19': 'النشرة الإخبارية',
    'AW': 'الوعي', 'CO': 'الدراسة', 'PU': 'الشراء', 'SE': 'الخدمة', 'LO': 'الولاء',
    'TP_T': 'نقاط التواصل الرئيسية<br>لإشراك العملاء', 'DEPS': 'الإدارات', 'ADT': 'أضف نصًا',
    'D1': 'التسويق / التسويق الإلكتروني', 'D2': 'التصميم / التحرير', 'D3': 'إدارة المتجر الإلكتروني', 'D4': 'إدارة العملاء', 'D5': 'إدارة المنتجات',
    'D6': 'المحاسبة', 'D7': 'الشؤون القانونية', 'D8': 'مزودو الخدمات المدفوعة', 'D9': 'مزودو الخدمات اللوجستية',
    'PL_T': 'دورة حياة المنتج', 'INT': 'التقديم', 'GRO': 'النمو', 'MAT': 'النضج', 'DEC': 'التراجع', 'ESC': 'غرف الهروب', 'EXT': 'تمديد<br>المنتج',
    'S6A': 'خيارات الإعلان', 'S6B': 'للمؤسسة',
    'AD_T': 'خيارات الإعلان<br>للمؤسسة', 'ONM': 'التسويق الإلكتروني', 'OFM2': 'التسويق التقليدي',
    'SMM': 'التسويق عبر وسائل التواصل', 'EMM': 'التسويق عبر البريد الإلكتروني', 'OAD': 'الإعلان الإلكتروني', 'SEO2': 'تحسين محركات البحث', 'SEM': 'التسويق عبر محركات البحث',
    'PM': 'الإعلام المطبوع', 'TV': 'التلفاز', 'RAD': 'الإذاعة', 'DC': 'الاتصال المباشر', 'TSH': 'المعارض التجارية',
    'S7H': 'مقاييس التسويق', 'S7S': 'تحديد المقاييس الرئيسية لقياس فاعلية الخطة التسويقية',
    'KM_T': 'الشرائح الرئيسية لسوقنا', 'BA': 'الوعي بالعلامة', 'CA': 'اكتساب العملاء', 'LG': 'توليد العملاء المحتملين', 'WT': 'زيارات الموقع',
    'CE': 'تفاعل العملاء', 'CPL': 'تكلفة العميل المحتمل',
    'MOP_T': 'قياس أدائنا', 'MET': 'المقاييس', 'CAR': 'معدل اكتساب العملاء', 'CER': 'معدل تفاعل العملاء', 'TNL': 'إجمالي العملاء المحتملين المُولَّدين', 'XX': '××',
    'S8A': 'المخاطر الرئيسية المرتبطة بالأنشطة', 'S8B': 'التسويقية والتوقعات', 'S8C': 'المستقبلية',
    'RK_T': 'المخاطر الرئيسية المرتبطة<br>بالأنشطة التسويقية', 'IMP': 'الأثر',
    'IM0': 'مقبول', 'IM1': 'محتمل', 'IM2': 'غير مقبول', 'IM3': 'لا يُحتمل',
    'ID0': 'أثر ضئيل أو معدوم', 'ID1': 'آثار ملموسة لكنها غير حرجة', 'ID2': 'أثر جسيم على مسار العمل ونتائجه', 'ID3': 'قد يؤدي إلى كوارث',
    'LKH': 'الاحتمالية', 'LK0': 'غير مرجّح', 'LK1': 'ممكن', 'LK2': 'مرجّح',
    'LD0': 'يُستبعد وقوع الخطر', 'LD1': 'يُرجّح وقوع الخطر', 'LD2': 'سيقع الخطر', 'LR': 'خطر منخفض', 'MR': 'خطر متوسط', 'HR': 'خطر مرتفع',
    'FP_T': 'التوقعات المستقبلية',
    'S9H': 'لوحة المتابعة', 'S9A': 'لوحة مقاييس التسويق الرئيسية', 'S9B': 'آثار جهودنا التسويقية',
    'DB_T': 'لوحة مقاييس التسويق الرئيسية', 'VC': 'عدد الزوار', 'CAC': 'تكلفة اكتساب العميل', 'ROI': 'العائد على الاستثمار', 'WV': 'الزوار الأسبوعيون',
    'PH': 'عنوان نائب', 'SMT': 'نص توضيحي',
    'KPI_T': 'مؤشرات أداء الجهود التسويقية', 'NC': 'اسم الحملة', 'WL': 'أسباب عدم تأهل العملاء', 'NL': 'العملاء المحتملون الجدد', 'LS': 'حالة العملاء المحتملين',
    'EVT': 'الحدث',
    'NS_T': 'الخطوات التالية', 'REC': 'التوصية',
})
STR['en'].update({
    'SMP5': 'This is a sample text. Insert your desired text. Add text here. This is a sample text.', 'SMP6': 'This is a sample text. Insert your desired text. This is a sample text.',
    'SMP7': 'This is a sample text. Insert your desired text here. This is a text. This is a sample text.',
    'KS_T': 'Key Segments', 'GEO': 'Geographic Segmentation', 'PSYG': 'Psychographic', 'DEM': 'Demographic', 'BEH': 'Behavioral',
    'TG_T': 'Targeting of the Product', 'TS2': 'Target Segment 02', 'TS3': 'Target Segment 03', 'TS4': 'Target Segment 04', 'KSC': 'Key<br>Segments',
    'PO_T': 'How to Position our Product', 'TME': 'Time &amp; Money Expenditure', 'LUX': 'Luxuries', 'PRE': 'Prestige', 'ECN': 'Economy', 'CNV': 'Convenience',
    'S4H': 'Budget for Marketing Activities', 'S4A': 'Budgeting for Marketing Activities Pie Chart', 'S4B': 'Budgeting for Marketing Activities Tabular Representation',
    'BP_T': 'Budget for Marketing Activities Pie Chart', 'BP_S': 'Total Budget for Marketing Activities', 'MA': 'Marketing Activity',
    'BT_T': 'Budget for Marketing Activities', 'BT_S': 'Tabular Representation', 'KA': 'KEY ACTIVITIES', 'AU': 'AMOUNT USD', 'PSH': 'PERCENTAGE SHARE OF TOTAL BUDGET (%)',
    'OM': 'ONLINE MARKETING', 'OFM': 'OFFLINE MARKETING', 'SEO': 'SEO', 'PPC': 'PPC', 'BAN': 'BANNERS',
    'S5H': 'Customer Journey', 'S5A': 'Identifying Our Customer Journey', 'S5B': 'Our Key Touch points for Customer Engagement', 'S5C': 'Product Lifecycle',
    'CJ_T': 'Customer Journey Slide', 'J1': 'PR', 'J2': 'Radio / TV /<br>Print / Outdoor', 'J3': 'Word of Mouth', 'J4': 'Online Ads',
    'J5': 'Viral Emails', 'J6': 'Search', 'J7': 'Landing Page', 'J8': 'Blog', 'J9': '3rd Party Sites', 'J10': 'Direct Mail',
    'J11': 'Store', 'J12': 'Call Centre', 'J13': 'Website', 'J14': 'Mobile', 'J15': 'IM / Chat', 'J16': 'CC IVR',
    'J17': 'Promotion on Invoice', 'J18': 'Email', 'J19': 'Newsletter',
    'AW': 'Awareness', 'CO': 'Consideration', 'PU': 'Purchase', 'SE': 'Service', 'LO': 'Loyalty',
    'TP_T': 'Key Touch Points for<br>Customer Engagement', 'DEPS': 'Departments', 'ADT': 'Add text',
    'D1': 'Marketing / Online Marketing', 'D2': 'Design / Editorial', 'D3': 'E-Shop Management', 'D4': 'Customer Management', 'D5': 'Product Management',
    'D6': 'Accounting', 'D7': 'Legal', 'D8': 'Paid Service Providers', 'D9': 'Logistics Service Providers',
    'PL_T': 'Product Life Cycle', 'INT': 'Introduction', 'GRO': 'Growth', 'MAT': 'Maturity', 'DEC': 'Decline', 'ESC': 'Escape Rooms', 'EXT': 'Product<br>Extension',
    'S6A': 'Advertisement Options', 'S6B': 'for the Organization',
    'AD_T': 'Advertisement Options<br>for the Organization', 'ONM': 'Online Marketing', 'OFM2': 'Offline Marketing',
    'SMM': 'Social Media Marketing', 'EMM': 'E-Mail Marketing', 'OAD': 'Online Advertisement', 'SEO2': 'Search Engine Optimization', 'SEM': 'Search Engine Marketing',
    'PM': 'Print Media', 'TV': 'Television', 'RAD': 'Radio', 'DC': 'Direct Calling', 'TSH': 'Trade Shows',
    'S7H': 'Marketing Metrics', 'S7S': 'Identifying Key Metrics for Measuring Effectiveness of Marketing Plan',
    'KM_T': 'Key Segments of our Market', 'BA': 'Brand Awareness', 'CA': 'Customer Acquisition', 'LG': 'Lead Generation', 'WT': 'Website Traffic',
    'CE': 'Customer Engagement', 'CPL': 'Cost Per Lead',
    'MOP_T': 'Measuring Our Performance', 'MET': 'METRICS', 'CAR': 'Customer Acquisition rate', 'CER': 'Customer Engagement Rate', 'TNL': 'Total Number of Leads Generated', 'XX': 'xx',
    'S8A': 'Key Risks Associated with the', 'S8B': 'Marketing Activities &amp; Projections', 'S8C': 'for the Future',
    'RK_T': 'Key Risks Associated with<br>Marketing Activities', 'IMP': 'Impact',
    'IM0': 'Acceptable', 'IM1': 'Tolerable', 'IM2': 'Unacceptable', 'IM3': 'Intolerable',
    'ID0': 'Little or No Effect', 'ID1': 'Effects are Felt but Not Critical', 'ID2': 'Serious Impact to Course of Action and Outcome', 'ID3': 'Could Result In Disasters',
    'LKH': 'Likelihood', 'LK0': 'Improbable', 'LK1': 'Possible', 'LK2': 'Probable',
    'LD0': 'Risk Unlikely to Occur', 'LD1': 'Risk Will Likely Occur', 'LD2': 'Risk Will Occur', 'LR': 'Low risk', 'MR': 'Medium Risk', 'HR': 'High risk',
    'FP_T': 'Future Projection Slide',
    'S9H': 'Dashboard', 'S9A': 'Key Marketing Metrics Dashboard', 'S9B': 'Effects of our Marketing Efforts',
    'DB_T': 'Key Marketing Metrics Dashboard', 'VC': 'Visitors Count', 'CAC': 'CAC', 'ROI': 'ROI', 'WV': 'Weekly Visitors',
    'PH': 'Placeholder', 'SMT': 'Sample text',
    'KPI_T': 'Marketing Efforts KPI', 'NC': 'Name of the campaign', 'WL': 'Why leads are not qualified', 'NL': 'New Leads', 'LS': 'Lead Status',
    'EVT': 'Event',
    'NS_T': 'Next Steps Slide', 'REC': 'Recommendation',
})

MONTHS = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          'ar': ['ينا', 'فبر', 'مار', 'أبر', 'ماي', 'يون', 'يول', 'أغس', 'سبت', 'أكت', 'نوف', 'ديس']}
JSON_BLOCKS = {
    # 16: ميزانية الأنشطة (النسب بالترتيب 1..9، ترسم عكس عقارب الساعة من القمة بالإنجليزية)
    'chart-data': {'total': 150000, 'values': [10.3, 10.3, 8.9, 9.4, 9.2, 9.2, 16.4, 13.3, 13.0],
                   'colors': ['#F6F6F6', '#E3E4E8', '#6B80DD', '#2B46B7', '#182768', '#02145C', '#192A6F', '#0E173E', '#010D37']},
    # 29: التوقعات المستقبلية
    'chart-data-2': {'labels': ['2015', '2016', '2017', '2018', '2019', '2020'], 'values': [270, 300, 350, 400, 450, 480],
                     'growth': ['21%', '27%', '33%', '38%', '43%', '47%'], 'max': 600, 'step': 100},
    # 31: لوحة مقاييس التسويق
    'chart-data-3': {
        'ar': {'weekly': {'labels': ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10'], 'values': [10, 13, 14, 24, 33, 31, 26, 28, 24, 15]},
               'trend': {'labels': MONTHS['ar'], 'values': [32, 23, 52, 42, 36, 22, 25, 35, 42, 48, 52, 44]},
               'channels': {'labels': ['اجتماعي', 'عضوي', 'إحالة', 'عرض', 'حملة', 'مدفوع', 'مباشر'], 'values': [80, 79, 78, 76, 75, 65, 60]},
               'share': {'values': [8.2, 3.2, 1.4, 1.2]},
               'multi': {'labels': MONTHS['ar'], 'series': [[148, 145, 128, 144, 149, 154, 157, 141, 157, 135, 132, 137], [52, 54, 58, 50, 54, 58, 53, 41, 47, 46, 50, 59], [40, 47, 59, 24, 50, 56, 65, 40, 47, 48, 49, 53]]}},
        'en': {'weekly': {'labels': ['1st', '2nd', '3rd', '4th', '5th', '6th', '7th', '8th', '9th', '10th'], 'values': [10, 13, 14, 24, 33, 31, 26, 28, 24, 15]},
               'trend': {'labels': MONTHS['en'], 'values': [32, 23, 52, 42, 36, 22, 25, 35, 42, 48, 52, 44]},
               'channels': {'labels': ['Social', 'Organic', 'Referral', 'Display', 'Campaign', 'Paid', 'Direct'], 'values': [80, 79, 78, 76, 75, 65, 60]},
               'share': {'values': [8.2, 3.2, 1.4, 1.2]},
               'multi': {'labels': MONTHS['en'], 'series': [[148, 145, 128, 144, 149, 154, 157, 141, 157, 135, 132, 137], [52, 54, 58, 50, 54, 58, 53, 41, 47, 46, 50, 59], [40, 47, 59, 24, 50, 56, 65, 40, 47, 48, 49, 53]]}},
    },
    # 32: مؤشرات أداء الجهود التسويقية
    'chart-data-4': {
        'ar': {'campaigns': {'labels': ['الحملة 5', 'الحملة 4', 'الحملة 3', 'الحملة 2', 'الحملة 1'], 'rows': [[4.1, 2.5, 2.0, 8.7], [2.5, 4.5, 1.9, 8.9], [3.5, 1.8, 3.0, 8.3], [4.5, 2.8, 5.0, 12.3], [4.0, 3.0, 5.0, 12.0]]},
               'status': {'labels': ['أضف اسمًا'] * 5, 'rows': [[4.5, 2.5, 2.1, 9.3], [2.3, 4.7, 2.1, 9.3], [3.2, 2.0, 3.3, 8.6], [5.0, 2.6, 5.0, 12.5], [4.5, 2.5, 5.0, 12.0]]},
               'reasons': [196, 77, 33, 29, 25], 'events': [154, 62, 21, 25, 18, 41, 39], 'gauge': {'value': 240, 'max': 300}},
        'en': {'campaigns': {'labels': ['Campaign 5', 'Campaign 4', 'Campaign 3', 'Campaign 2', 'Campaign 1'], 'rows': [[4.1, 2.5, 2.0, 8.7], [2.5, 4.5, 1.9, 8.9], [3.5, 1.8, 3.0, 8.3], [4.5, 2.8, 5.0, 12.3], [4.0, 3.0, 5.0, 12.0]]},
               'status': {'labels': ['Add Name'] * 5, 'rows': [[4.5, 2.5, 2.1, 9.3], [2.3, 4.7, 2.1, 9.3], [3.2, 2.0, 3.3, 8.6], [5.0, 2.6, 5.0, 12.5], [4.5, 2.5, 5.0, 12.0]]},
               'reasons': [196, 77, 33, 29, 25], 'events': [154, 62, 21, 25, 18, 41, 39], 'gauge': {'value': 240, 'max': 300}},
    },
}

EXTRA_SCRIPT = r"""  // ----- الرسوم البيانية (إحداثيات الإطار 1280×720؛ X() تعكس الأفقي في العربية) -----
  var NS = 'http://www.w3.org/2000/svg';
  function E(p, t, a, tx) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); if (tx != null) e.textContent = tx; p.appendChild(e); return e; }
  function X(x) { return RTL ? 1280 - x : x; }
  function AN(a) { return !RTL ? a : (a === 'start' ? 'end' : a === 'end' ? 'start' : a); }
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  // النص العربي يُرسم باتجاه rtl فتبقى المرساة كما هي (start = الحافة اليمنى)، والأرقام باتجاه ltr فتُعكس المرساة
  function T(g, x, y, s, size, fill, anchor, weight) { var ar = RTL && /[\u0600-\u06FF]/.test(s); return E(g, 'text', { x: X(x), y: y, 'font-size': size, fill: fill, direction: ar ? 'rtl' : 'ltr', 'text-anchor': ar ? (anchor || 'middle') : AN(anchor || 'middle'), 'font-weight': weight || 400 }, s); }
  function P(cx, cy, r, a) { a = a * Math.PI / 180; return X(cx + r * Math.sin(a)).toFixed(1) + ',' + (cy - r * Math.cos(a)).toFixed(1); }
  // قطاع حلقي من a0 إلى a1 بالدرجات من القمة مع عقارب الساعة (بالإنجليزية)
  function seg(cx, cy, ro, ri, a0, a1) { var L = (a1 - a0) > 180 ? 1 : 0, s = RTL ? 0 : 1; return 'M' + P(cx, cy, ro, a0) + 'A' + ro + ',' + ro + ' 0 ' + L + ' ' + s + ' ' + P(cx, cy, ro, a1) + 'L' + P(cx, cy, ri, a1) + 'A' + ri + ',' + ri + ' 0 ' + L + ' ' + (1 - s) + ' ' + P(cx, cy, ri, a0) + 'Z'; }
  function donut(g, cx, cy, ro, ri, vals, cols, start, ccw) {
    var t = vals.reduce(function (a, b) { return a + b; }, 0), a = start, mids = [];
    vals.forEach(function (v, i) { var d = v / t * 360, a0 = ccw ? a - d : a, a1 = ccw ? a : a + d; E(g, 'path', { d: seg(cx, cy, ro, ri, a0, a1), fill: cols[i], stroke: '#fff', 'stroke-width': 2 }); mids.push((a0 + a1) / 2); a = ccw ? a - d : a + d; });
    return mids;
  }
  function line(g, pts, color, w) { E(g, 'polyline', { points: pts.map(function (p) { return X(p[0]).toFixed(1) + ',' + p[1].toFixed(1); }).join(' '), fill: 'none', stroke: color, 'stroke-width': w, 'stroke-linejoin': 'round' }); }
  var BL = ['#02145C', '#182768', '#2B46B7', '#6B80DD'];
  // 16: ميزانية الأنشطة
  (function () { var d = J('chart-data'), g = document.getElementById('ch-budget'); donut(g, 648, 446, 212, 100, d.values, d.colors, 362.7, true); })();
  // 29: التوقعات (أعمدة + خط اتجاه خطي على المحور نفسه)
  (function () {
    var d = J('chart-data-2'), g = document.getElementById('ch-proj'), y0 = 574, u = 367 / d.max, n = d.values.length, x0 = 108, w = 1089 / n;
    for (var v = 0; v <= d.max; v += d.step) { var y = y0 - v * u; E(g, 'line', { x1: X(x0), x2: X(1197), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }); T(g, 92, y + 5, String(v), 15, '#555', 'end'); }
    var sx = 0, sy = 0, sxy = 0, sxx = 0;
    d.values.forEach(function (v, i) { sx += i; sy += v; sxy += i * v; sxx += i * i; });
    var b = (n * sxy - sx * sy) / (n * sxx - sx * sx), a = (sy - b * sx) / n;
    d.values.forEach(function (v, i) {
      var cx = x0 + (i + .5) * w, top = y0 - v * u;
      E(g, 'rect', { x: X(cx) - 72, y: top, width: 144, height: v * u, fill: '#02145C' });
      T(g, cx, (top + y0) / 2 + 9, String(v), 20, '#fff');
      T(g, cx, 603, d.labels[i], 15, '#555');
      T(g, cx, top - 41, d.growth[i], 20, '#3355E8', 'middle', 700);
      E(g, 'line', { x1: X(cx + w / 2), x2: X(cx + w / 2), y1: y0, y2: y0 + 6, stroke: '#D9D9D9' });
    });
    var c0 = x0 + w / 2, c1 = x0 + (n - .5) * w, t0 = y0 - a * u, t1 = y0 - (a + b * (n - 1)) * u;
    line(g, [[c0, t0], [c1, t1]], '#3355E8', 1.6);
    E(g, 'circle', { cx: X(c0), cy: t0, r: 4, fill: '#3355E8' }); E(g, 'circle', { cx: X(c1), cy: t1, r: 4, fill: '#3355E8' });
  })();
  // 31: لوحة مقاييس التسويق
  (function () {
    var d = J('chart-data-3'), g = document.getElementById('ch-dash'), i;
    // الزوار الأسبوعيون (مساحة)
    var wk = d.weekly, pts = [];
    for (var v = 0; v <= 35; v += 5) T(g, 101, 622 - v * 4.49, String(v), 12, '#333', 'end');
    wk.values.forEach(function (v, i) { var x = 115 + i * 33; pts.push([x, 618 - v * 4.49]); T(g, x, 641, wk.labels[i], 12, '#333'); });
    E(g, 'path', { d: 'M' + X(115) + ',618 L' + pts.map(function (p) { return X(p[0]) + ',' + p[1].toFixed(1); }).join(' L') + ' L' + X(412) + ',618Z', fill: '#02145C' });
    // الاتجاه الشهري (خط)
    var tr = d.trend; pts = [];
    for (v = 0; v <= 60; v += 10) T(g, 513, 386 - v * 2.35, v + '%', 11, '#333', 'end');
    E(g, 'line', { x1: X(525), x2: X(802), y1: 382, y2: 382, stroke: '#BFC3CE' });
    tr.values.forEach(function (v, i) { var x = 537 + i * 23.05; pts.push([x, 382 - v * 2.35]); T(g, x, 401, tr.labels[i], RTL ? 9 : 10.5, '#333'); });
    line(g, pts, '#02145C', 2.5); pts.forEach(function (p) { E(g, 'circle', { cx: X(p[0]), cy: p[1], r: 3.5, fill: '#3355E8' }); });
    // القنوات (أعمدة)
    var ch = d.channels;
    for (v = 0; v <= 90; v += 10) T(g, 890, 387 - v * 1.589, v + '%', 8, '#333', 'end');
    E(g, 'line', { x1: X(905), x2: X(1222), y1: 384, y2: 384, stroke: '#BFC3CE' });
    ch.values.forEach(function (v, i) { var cx = 924 + i * 46.2; E(g, 'rect', { x: X(cx) - 14, y: 384 - v * 1.589, width: 28, height: v * 1.589, fill: '#02145C' }); T(g, cx, 401, ch.labels[i], 8.5, '#333'); });
    // الحصص (حلقة)
    var sh = d.share.values, mids = donut(g, 736, 552, 87, 39, sh, ['#02145C', '#2B46B7', '#6B80DD', '#A4B3EA'], 0, false);
    sh.forEach(function (v, i) { var p = P(736, 552, 64, mids[i]).split(','); E(g, 'text', { x: p[0], y: +p[1] + 5, 'font-size': 15, fill: '#fff', 'text-anchor': 'middle' }, String(v)); });
    // سلاسل متعددة
    var mu = d.multi, lc = ['#182768', '#182768', '#2B46B7'], dc = ['#3355E8', '#182768', '#3355E8'];
    for (v = 0; v <= 200; v += 50) T(g, 890, 634 - v * 0.695, String(v), 12, '#333', 'end');
    mu.labels.forEach(function (l, i) { T(g, 912 + i * 23.4, 651, l, RTL ? 9 : 11, '#333'); });
    mu.series.forEach(function (s, k) { var q = s.map(function (v, i) { return [912 + i * 23.4, 630 - v * 0.695]; }); line(g, q, lc[k], 2.5); q.forEach(function (p) { E(g, 'circle', { cx: X(p[0]), cy: p[1], r: 3.6, fill: dc[k] }); }); });
  })();
  // 32: مؤشرات أداء الجهود التسويقية
  (function () {
    var d = J('chart-data-4'), g = document.getElementById('ch-kpi');
    function stacked(s, x0, u, y0, lx, ay) {
      s.rows.forEach(function (r, i) { var y = y0 + i * 33.75, x = x0; T(g, lx, y + 4, s.labels[i], 11.5, '#333', 'end');
        r.forEach(function (v, k) { var a = X(x), b = X(x + v * u); E(g, 'rect', { x: Math.min(a, b), y: y - 13.5, width: Math.abs(b - a), height: 27, fill: BL[k] }); x += v * u; }); });
      for (var v = 0; v <= 25; v += 5) T(g, x0 + v * u, ay, String(v), 11, '#333');
    }
    stacked(d.campaigns, 149, 16.68, 239, 136, 412);
    stacked(d.status, 863, 13.08, 506, 851, 679);
    donut(g, 901, 321, 86, 42, d.reasons, ['#02145C', '#182768', '#2B46B7', '#6B80DD', '#F5F5F5'], 0, false);
    donut(g, 489, 580, 86, 44, d.events, ['#02145C', '#182768', '#2B46B7', '#6B80DD', '#FFFFFF', '#F5F5F5', '#010D37'], 0, false);
    // المقياس: من -100° إلى +100°
    var cx = 190, cy = 622, r = 113, gv = d.gauge, ang = -100 + gv.value / gv.max * 200;
    function arc(a0, a1, col, cap) { var s = RTL ? 0 : 1, L = (a1 - a0) > 180 ? 1 : 0; E(g, 'path', { d: 'M' + P(cx, cy, r, a0) + 'A' + r + ',' + r + ' 0 ' + L + ' ' + s + ' ' + P(cx, cy, r, a1), fill: 'none', stroke: col, 'stroke-width': 27, 'stroke-linecap': cap }); }
    arc(-100, 100, '#F3F3F5', 'round'); arc(-6, 45, '#7F90F4', 'butt'); arc(45, 100, '#1B2A6B', 'round');
    var tk = [[10, -92], [40, -66], [80, -44], [120, -22], [160, 0], [200, 22], [240, 42], [280, 68], [300, 90]];
    tk.forEach(function (t, i) { var a = t[1]; E(g, 'line', { x1: P(cx, cy, 93, a).split(',')[0], y1: P(cx, cy, 93, a).split(',')[1], x2: P(cx, cy, 99, a).split(',')[0], y2: P(cx, cy, 99, a).split(',')[1], stroke: '#9AA0AE', 'stroke-width': 2 });
      var p = P(cx, cy, 80, a).split(','); E(g, 'text', { x: p[0], y: +p[1] + 4, 'font-size': 11.5, fill: '#111', 'text-anchor': 'middle', 'font-weight': i ? 400 : 700 }, String(t[0])); });
    var na = 42, tip = P(cx, cy, 82, na).split(','), b1 = P(cx, cy, 6, na - 90).split(','), b2 = P(cx, cy, 6, na + 90).split(',');
    E(g, 'polygon', { points: tip.join(',') + ' ' + b1.join(',') + ' ' + b2.join(','), fill: '#335BFB' });
    E(g, 'circle', { cx: X(cx), cy: cy, r: 17, fill: '#2B46B7' });
  })();
"""

SECTIONS2 = [
    ('الشرائح الرئيسية', 'Key Segments', False), ('استهداف المنتج', 'Targeting of the Product', False), ('تموضع المنتج', 'Product Positioning', False),
    ('القسم 04', 'Section 04', False), ('ميزانية الأنشطة: مخطط دائري', 'Budget Pie Chart', True), ('ميزانية الأنشطة: جدول', 'Budget Table', True),
    ('القسم 05', 'Section 05', False), ('رحلة العميل', 'Customer Journey', False), ('نقاط التواصل الرئيسية', 'Key Touch Points', False),
    ('دورة حياة المنتج', 'Product Life Cycle', False), ('القسم 06', 'Section 06', False), ('خيارات الإعلان', 'Advertisement Options', False),
    ('القسم 07', 'Section 07', False), ('مقاييس التسويق الرئيسية', 'Key Marketing Metrics', False), ('قياس الأداء', 'Measuring Our Performance', True),
    ('القسم 08', 'Section 08', False), ('مصفوفة المخاطر', 'Key Risks Matrix', False), ('التوقعات المستقبلية', 'Future Projection', True),
    ('القسم 09', 'Section 09', False), ('لوحة مقاييس التسويق', 'Key Marketing Metrics Dashboard', True), ('مؤشرات أداء الجهود التسويقية', 'Marketing Efforts KPI', True),
    ('الخطوات التالية', 'Next Steps', False),
]

SECTIONS = [
    ('الغلاف', 'Cover', False), ('جدول المحتويات', 'Table of Content', False), ('القسم 01', 'Section 01', False),
    ('السوق الإجمالية المتاحة', 'Total Addressable Market', True), ('المنتجات والخدمات', 'Products & Services', False),
    ('عرض البيع الفريد', 'Unique Selling Proposition', False), ('القسم 02', 'Section 02', False),
    ('استراتيجيات التسعير', 'Pricing Strategy', True), ('خطة المبيعات والتوزيع', 'Sales & Distribution Plan', False),
    ('المزيج التسويقي السباعي', '7 Ps of Marketing', False), ('القسم 03', 'Section 03', False),
]
SECTIONS += globals().get('SECTIONS2', [])

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'marketing', 'icon': '📣',
    'name': 'خطة التسويق', 'nameEn': 'Marketing Plan',
    'description': '33 شريحة لخطة تسويق كاملة: السوق والتسعير والشرائح والميزانية ورحلة العميل والمخاطر ولوحتا متابعة',
    'descriptionEn': '33-slide marketing plan: market, pricing, segments, budget, customer journey, risks and two dashboards',
    'sections': [{'title': a, 'titleEn': b, 'needsData': c} for a, b, c in SECTIONS],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ الرسوم البيانية تُرسم من كتل chart-data وchart-data-2 وchart-data-3 وchart-data-4 فعدّل أرقامها هناك.',
}
