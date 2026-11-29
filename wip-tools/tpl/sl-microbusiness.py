# -*- coding: utf-8 -*-
# نموذج «استراتيجية المشاريع الصغيرة»: ثلاث عشرة شريحة بألوان ترابية (بني داكن، بيج، رملي) وصور حِرفية،
# تبدأ بغلاف ثم نظرة عامة، الرؤية، المشكلة والفرصة، المنتجات، العميل، نموذج العمل، الميزة التنافسية،
# خطة التسويق، التشغيل، التوقعات المالية (رسم أعمدة)، خارطة النمو، وخطة العمل.
KEY = 'sl-microbusiness'
TITLE = {'ar': 'استراتيجية المشاريع الصغيرة', 'en': 'Micro Business Strategy'}
COMMENT = 'نموذج «استراتيجية المشاريع الصغيرة»: عناوين كبيرة بنية داكنة، كتل بنية وبيج ورملية بإحداثيات مطلقة، مربعات أيقونات بلون التان، صور فوتوغرافية مقصوصة من الأصل، ورسم أعمدة مجمّعة من كتلة chart-data.'
VARS = ('--ink: #3F362C; --dark: #42382C; --tan: #9F876B; --band: #C1B2A0; --line: #C0B2A5; --cream: #F3F0EB; '
        '--sand: #DFD8CE; --gray: #7A7A7A; --muted: #8A7B6A; --on-dark: #DCD3C8; --hd-dark: #F3F0EB; '
        '--accent: #9F876B; --bg: #FFFFFF;')

A = '/templates/freeform/sl-microbusiness/assets/'

# ---------- الأيقونات (خطية، بلون النص الحالي) ----------
def _ic(body, sw='1.5'):
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>' % (sw, body))

ICONS = {
    'users': _ic('<circle cx="12" cy="8" r="2.6"/><path d="M7.6 16.5c.4-2.4 2.2-3.9 4.4-3.9s4 1.5 4.4 3.9"/>'
                 '<circle cx="6" cy="9.6" r="2"/><path d="M2.6 16c.3-1.8 1.6-2.9 3.3-2.9"/>'
                 '<circle cx="18" cy="9.6" r="2"/><path d="M21.4 16c-.3-1.8-1.6-2.9-3.3-2.9"/>'),
    'shirt': _ic('<path d="M8.5 3.5 4 5.5 2.8 11h3v9.5h12.4V11h3L20 5.5l-4.5-2"/><path d="M8.5 3.5 12 7l3.5-3.5"/>'
                 '<path d="M8.5 3.5 7.8 9l4.2-2"/><path d="M15.5 3.5l.7 5.5L12 7"/><path d="M12 7l-1 6 1 2.2 1-2.2z"/>'),
    'badge': _ic('<path d="M12 2.5l2 1.8 2.6-.6.9 2.5 2.5.9-.6 2.6 1.8 2-1.8 2 .6 2.6-2.5.9-.9 2.5-2.6-.6-2 1.8-2-1.8-2.6.6-.9-2.5-2.5-.9.6-2.6-1.8-2 1.8-2-.6-2.6 2.5-.9.9-2.5 2.6.6z"/>'
                 '<path d="M8.6 11.2h1.6v4.2H8.6z"/><path d="M10.2 11.2l1.8-2.6c.6-.8 1.6-.4 1.4.6l-.3 1.6h2.1c.7 0 1.1.6.9 1.2l-.9 2.6c-.2.5-.6.8-1.1.8h-3.9"/>'),
    'clock': _ic('<circle cx="14" cy="12.5" r="7"/><path d="M14 8.5v4l2.6 1.8"/><path d="M2.5 9.5h4M2 12.5h3.5M2.5 15.5h4"/>'
                 '<path d="M17.5 3.8l1.6 1.4"/>'),
    'note': _ic('<path d="M15 5H5.5A2.5 2.5 0 0 0 3 7.5v9A2.5 2.5 0 0 0 5.5 19h11a2.5 2.5 0 0 0 2.5-2.5V13"/>'
                '<path d="M6.5 9.5h.01M8.8 9.5h.01M11 9.5h.01M6.5 13.5h6"/><path d="M12 15.5c1.5-5 4.5-9 9-11-.5 4.5-3.5 8.5-8 10.5z"/><path d="M15 12.5l-3 3"/>'),
    'fan': _ic('<circle cx="12" cy="12.5" r="2.2"/><path d="M10.2 11.2C8.5 7.5 9 4 12.5 3.5c3 .2 3.8 3.4 1.8 6.3"/>'
               '<path d="M14.2 13.6c4 .3 6.6 2.8 5 6-1.7 2.5-4.9 1.6-6.4-1.5"/><path d="M11.6 14.7c-2.3 3.3-5.6 4.4-7.6 1.5-1.3-2.7 1-5 4.5-5.3"/>'),
    'sprout': _ic('<path d="M5 20.5c3-4 6.5-9 13.5-15"/><path d="M9 15.5c-3.5.5-5.5-1.5-5.5-4.5 3.5-.2 5.4 1.6 5.5 4.5z"/>'
                  '<path d="M11.8 12.2C11 8.6 12.4 6 15 5c1.3 3.2.2 5.7-3.2 7.2z"/><path d="M13 14.5c3.5-1.2 6.2-.4 7.5 2-3 1.6-5.8 1-7.5-2z"/>'),
    'phone': _ic('<path d="M6.5 3.5 9 3l1.8 4-1.6 1.3c.9 2 2.5 3.7 4.5 4.6l1.3-1.6 4 1.8-.5 2.5c-.3 1.2-1.4 2-2.6 1.9C9.6 17.1 4.4 11.9 4 5.6c-.1-1.2.7-2.3 2.5-2.1z"/>'
                 '<path d="M8.5 20.5c1-.9 2-.9 3 0s2 .9 3 0 2-.9 3 0"/>'),
    'helm': _ic('<circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2.2"/>'
                '<path d="M12 1.5v8.3M12 14.2v8.3M1.5 12h8.3M14.2 12h8.3M4.6 4.6l5.8 5.8M13.6 13.6l5.8 5.8M19.4 4.6l-5.8 5.8M10.4 13.6l-5.8 5.8"/>', '1.8'),
    'pile': _ic('<path d="M8.2 9.5 11 5a1.2 1.2 0 0 1 2 0l2.8 4.5"/><path d="M3.5 18.5a4 4 0 0 1 8 0z"/><path d="M12.5 18.5a4 4 0 0 1 8 0z"/>'
                '<path d="M7.5 13.5a4.5 4.5 0 0 1 9 0"/><path d="M3 18.5h18"/>'),
    'boxup': _ic('<rect x="3.5" y="3.5" width="17" height="17" rx="3.5"/><path d="M9 3.5v4.5h6V3.5"/><path d="M12 17.5v-5M9.8 14.5 12 12.3l2.2 2.2"/>'),
    'gift': _ic('<rect x="3.5" y="8" width="17" height="4" rx="1"/><path d="M5 12v7.5a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V12"/><path d="M12 8v12.5M3.5 10h17"/>'
                '<path d="M12 8C9 8 7 7.2 7 5.5S9 3.2 12 8zM12 8c3 0 5-.8 5-2.5S15 3.2 12 8z"/>'),
    'gifts': _ic('<rect x="5" y="9" width="14" height="4.5" rx="1"/><rect x="4" y="13.5" width="16" height="7" rx="1"/><path d="M4 17h16M12 9v11.5"/>'
                 '<path d="M12 9c-2.6 0-4.2-.8-4.2-2.3S9.7 4.5 12 9zM12 9c2.6 0 4.2-.8 4.2-2.3S14.3 4.5 12 9z"/>'),
    'headset': _ic('<path d="M4 13v-1.5a8 8 0 0 1 16 0V13"/><rect x="2.5" y="12" width="3.5" height="5" rx="1.5"/><rect x="18" y="12" width="3.5" height="5" rx="1.5"/>'
                   '<path d="M19.8 17c0 2-2 3.5-5 3.5"/><rect x="11.5" y="19.3" width="3.4" height="2.2" rx="1.1"/>'),
    'hands': _ic('<path d="M2.5 4.5 7 11.5l5 6 5-6 4.5-7"/><path d="M7 11.5 4.5 9M17 11.5 19.5 9"/>'
                 '<path d="M12 15c-1.6-1.4-3.5-2.8-3.5-4.6 0-1.1.8-1.9 1.8-1.9.8 0 1.4.4 1.7 1 .3-.6.9-1 1.7-1 1 0 1.8.8 1.8 1.9 0 1.8-1.9 3.2-3.5 4.6z"/>'
                 '<path d="M5 7.5l3.5 5.5M19 7.5l-3.5 5.5"/>'),
    'list': _ic('<circle cx="4.5" cy="5.5" r="1.6" fill="currentColor"/><circle cx="4.5" cy="12" r="1.6" fill="currentColor"/>'
                '<circle cx="4.5" cy="18.5" r="1.6" fill="currentColor"/><path d="M9 5.5h12M9 12h12M9 18.5h12"/>'),
    'craft': _ic('<path d="M3 15.5h11v5H3z"/><path d="M5.5 15.5 13 5.5a2.2 2.2 0 0 1 3.4 2.8L10 15.5"/><path d="M14.3 7.2l2.3 2.3"/>'
                 '<path d="M11.5 15.5h9v5h-9"/>'),
    'star4': _ic('<path d="M12 2.5c.9 5.2 4.3 8.6 9.5 9.5-5.2.9-8.6 4.3-9.5 9.5-.9-5.2-4.3-8.6-9.5-9.5 5.2-.9 8.6-4.3 9.5-9.5z"/>'
                 '<circle cx="12" cy="12" r=".9" fill="currentColor"/><path d="M6 6l2.4 2.4M18 6l-2.4 2.4M6 18l2.4-2.4M18 18l-2.4-2.4"/>'),
    'tap': _ic('<path d="M9.5 21.5 6 16.5c-.6-.9-.2-2 .8-2.1.6-.1 1.1.2 1.5.6l1.2 1.4V7a1.4 1.4 0 0 1 2.8 0v6"/>'
               '<path d="M12.3 12V9.8a1.4 1.4 0 0 1 2.8 0V12M15.1 12v-1.2a1.4 1.4 0 0 1 2.8 0V12M17.9 12v-.2a1.4 1.4 0 0 1 2.6.7v3.5c0 2.6-1.4 4.6-2.9 5.5"/>'
               '<path d="M5 6.5 3.5 5M6.3 3.5 6 2M3.5 8.5 2 8.8"/>'),
    'video': _ic('<rect x="2.5" y="4" width="19" height="16" rx="4"/><path d="M2.5 8.5h19M2.5 15.5h19"/><path d="M10.5 10v4l3.5-2z"/>'),
}

STAR = ('<svg class="bul" viewBox="0 0 12 12" aria-hidden="true"><path fill="currentColor" d="M6 0l1 3.6L10.2 1.8 8.4 5 12 6 8.4 7 10.2 10.2 7 8.4 6 12 5 8.4 1.8 10.2 3.6 7 0 6 3.6 5 1.8 1.8 5 3.6z"/></svg>')


def bullets(cls, keys):
    return '<ul class="bl %s">%s</ul>' % (cls, ''.join('<li>%s<span>§%s§</span></li>' % (STAR, k) for k in keys))


def ic(name, cls='ic'):
    return '<span class="%s">%s</span>' % (cls, ICONS[name])


STYLE = r"""  /* عناصر مشتركة */
  .ttl { position: absolute; top: 77px; inset-inline-start: 102px; margin: 0; font-size: 62px; font-weight: 700; line-height: 70px; letter-spacing: -1.6px; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .ttl { font-weight: 800; letter-spacing: 0; font-size: 58px; }
  .lead { position: absolute; margin: 0; font-size: 18px; line-height: 26px; color: var(--gray); }
  .blk { position: absolute; }
  .bg-dark { background: var(--dark); } .bg-cream { background: var(--cream); } .bg-sand { background: var(--sand); } .bg-tan { background: var(--tan); }
  .ph { position: absolute; display: block; object-fit: cover; }
  .hd { position: absolute; margin: 0; font-size: 20px; font-weight: 700; line-height: 29px; color: var(--ink); letter-spacing: -.1px; }
  .tx { position: absolute; margin: 0; font-size: 18px; line-height: 26px; color: var(--muted); }
  .on-dark .hd, .hd.lt { color: var(--hd-dark); } .on-dark .tx, .tx.lt { color: var(--on-dark); }
  .ic { position: absolute; display: grid; place-items: center; color: var(--band); }
  .ic svg { width: 100%; height: 100%; }
  .sq { position: absolute; background: var(--tan); color: #fff; display: grid; place-items: center; }
  .sq svg { width: 40px; height: 40px; }
  .vl { position: absolute; width: 1.5px; } .hl { position: absolute; height: 1.5px; }
  .bl { position: absolute; margin: 0; padding: 0; list-style: none; font-size: 18px; line-height: 26px; color: var(--muted); }
  .bl li { display: flex; align-items: flex-start; gap: 13px; margin-bottom: 3.5px; }
  .bl .bul { flex: none; width: 11px; height: 11px; margin-top: 8px; color: var(--tan); }
  .foot-ic { position: absolute; width: 52px; height: 52px; color: var(--band); }
  .foot-ic svg { width: 100%; height: 100%; }
  .foot { position: absolute; inset-inline-start: 169px; width: 1010px; margin: 0; font-size: 18px; line-height: 26px; color: var(--on-dark); }
  /* 1) الغلاف */
  .s1 .logo { position: absolute; top: 43px; inset-inline-start: 55px; width: 50px; height: 54px; color: var(--band); }
  .s1 .meta { position: absolute; top: 61px; margin: 0; font-size: 19px; line-height: 26px; color: #A39079; white-space: nowrap; }
  .s1 .meta1 { inset-inline-start: 534px; z-index: 2; } .s1 .meta2 { inset-inline-start: 1064px; z-index: 2; }
  .s1 .meta .dot { display: inline-block; width: 5px; height: 5px; border-radius: 50%; background: currentColor; vertical-align: middle; margin: 0 13px 3px; }
  .s1 .rule { position: absolute; inset-inline: 0; height: 3px; background: var(--line); }
  .s1 .band { position: absolute; inset-inline: 0; top: 439px; height: 139px; background: var(--band); }
  .s1 .base { position: absolute; inset-inline: 0; top: 578px; bottom: 0; background: var(--cream); }
  .s1 .big { position: absolute; top: 188px; inset-inline-start: 116px; margin: 0; font-size: 113px; font-weight: 700; line-height: 115px; letter-spacing: -4px; color: #6B5A46; }
  html[lang="ar"] .s1 .big { font-size: 104px; letter-spacing: 0; font-weight: 800; line-height: 118px; top: 182px; }
  .s1 .strat { position: absolute; top: 469px; inset-inline-start: 116px; margin: 0; font-size: 87px; font-weight: 700; line-height: 87px; letter-spacing: 0; color: #fff; }
  html[lang="ar"] .s1 .strat { font-weight: 800; top: 462px; }
  .s1 .sub { position: absolute; top: 621px; inset-inline-start: 118px; margin: 0; font-size: 38px; font-weight: 400; line-height: 40px; letter-spacing: 3.4px; color: var(--tan); }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-weight: 500; }
  .s1 .ph { top: 40px; inset-inline-start: 750px; width: 440px; height: 680px; }
  /* 2) نظرة عامة */
  .s2 .ph { top: 0; inset-inline-start: 640px; width: 640px; height: 483px; }
  .s2 .sq { top: 373px; width: 88px; height: 137px; place-items: end center; padding-bottom: 26px; } .s2 .sq svg { width: 44px; height: 44px; }
  .s2 .vl { top: 547px; height: 121px; background: #D9D1C7; }
  .s2 .ic { width: 44px; height: 44px; color: var(--tan); }
  .s2 .hd2 { position: absolute; margin: 0; font-size: 20px; font-weight: 700; line-height: 29px; color: var(--ink); white-space: nowrap; }
  /* 3) الرؤية والرسالة */
  .s3 .card { position: absolute; top: 220px; width: 268px; height: 348px; background: #F2EEE9; }
  .s3 .card .sq { top: 0; inset-inline-start: 0; width: 111px; height: 102px; } .s3 .card .sq svg { width: 46px; height: 46px; }
  .s3 .card .hd, .s3 .card .tx { inset-inline-start: 33px; }
  .s3 .card .hd { top: 173px; } .s3 .card .tx { top: 211px; width: 200px; }
  /* 4) المشكلة والفرصة */
  .s4 .ph { top: 335px; inset-inline-start: 0; width: 579px; height: 385px; }
  .s4 .dash { position: absolute; inset-inline-start: 624px; width: 53px; height: 3px; background: #fff; }
  .s4 .num { position: absolute; inset-inline-start: 715px; margin: 0; font-size: 41px; font-weight: 700; line-height: 44px; color: var(--tan); }
  .s4 .hd { inset-inline-start: 808px; } .s4 .tx { inset-inline-start: 808px; width: 380px; }
  .s4 .bl { color: #4A4038; } .s4 .bl .bul { color: var(--dark); }
  /* 5) المنتجات والخدمات */
  .s5 .ic { width: 44px; height: 44px; top: 370px; }
  .s5 .vl { top: 358px; height: 299px; background: #6A5E52; }
  .s5 .hd { top: 455px; width: 220px; } .s5 .tx { top: 536px; width: 200px; }
  .s5 .dk .ic { color: var(--dark); } .s5 .dk .hd { color: var(--ink); } .s5 .dk .tx { color: var(--muted); }
  /* 6) العميل المستهدف */
  .s6 .ph { top: 46px; inset-inline-start: 900px; width: 380px; height: 628px; }
  .s6 .ic { width: 42px; height: 42px; inset-inline-start: 549px; }
  .s6 .hd { inset-inline-start: 554px; white-space: nowrap; } .s6 .tx { inset-inline-start: 554px; width: 300px; }
  /* 7) نموذج العمل */
  .s7 .ic { width: 56px; height: 56px; top: 266px; }
  .s7 .hd { top: 373px; width: 300px; } .s7 .tx { top: 447px; width: 250px; }
  .s7 .card { position: absolute; top: 186px; inset-inline-start: 832px; width: 403px; height: 377px; background: #F2EEE9; }
  .s7 .card .sq { top: 0; inset-inline-start: 54px; width: 106px; height: 164px; } .s7 .card .sq svg { width: 56px; height: 56px; }
  .s7 .card .hd { top: 187px; inset-inline-start: 76px; } .s7 .card .tx { top: 261px; inset-inline-start: 76px; color: var(--muted); }
  /* 8) الميزة التنافسية */
  .s8 table, .s13 table { position: absolute; border-collapse: collapse; table-layout: fixed; }
  .s8 table { top: 199px; inset-inline-start: 92px; width: 1115px; }
  .s8 th, .s8 td, .s13 th, .s13 td { padding: 0 19px; text-align: start; font-size: 20px; }
  .s8 th, .s13 th { background: var(--dark); color: #fff; font-weight: 700; height: 75px; border-inline-start: 1.5px solid #E9E3DB; }
  .s8 th:first-child, .s13 th:first-child { border-inline-start: 0; }
  .s8 td { height: 79px; color: #858585; border-inline-start: 1.5px solid #E9E3DB; }
  .s8 td:first-child, .s13 td:first-child { border-inline-start: 0; }
  .s8 tbody tr:nth-child(even) td, .s13 tbody tr:nth-child(even) td { background: #F2EEE9; }
  .s8 tbody tr:nth-child(odd) td, .s13 tbody tr:nth-child(odd) td { background: #fff; }
  /* 9) خطة التسويق والمبيعات */
  .s9 .sq { top: 299px; width: 97px; height: 115px; font-size: 52px; font-weight: 700; }
  .s9 .hd { top: 473px; width: 300px; }
  .s9 .bl { top: 549px; width: 300px; }
  .s9 .vl { top: 470px; height: 195px; background: #DDD6CC; }
  /* 10) خطة التشغيل */
  .s10 .ph { top: 0; inset-inline-start: 732px; width: 548px; height: 720px; }
  .s10 .ic { width: 42px; height: 42px; }
  .s10 .vl, .s10 .hl { background: #5A5045; }
  /* 11) التوقعات المالية */
  .s11 .chart { position: absolute; top: 250px; inset-inline-start: 90px; width: 670px; height: 420px; overflow: visible; }
  .s11 .chart text { font-family: var(--font); font-size: 16px; fill: #595959; }
  .s11 .dash { position: absolute; inset-inline-start: 824px; width: 53px; height: 3px; background: #fff; }
  .s11 .kv { position: absolute; inset-inline-start: 910px; margin: 0; font-size: 50px; font-weight: 700; line-height: 54px; color: var(--tan); }
  .s11 .hd { inset-inline-start: 910px; white-space: nowrap; letter-spacing: -.4px; } .s11 .tx { inset-inline-start: 910px; white-space: nowrap; }
  /* 12) خارطة النمو */
  .s12 .ttl { inset-inline-start: 0; width: 1280px; text-align: center; }
  .s12 .lead { top: 174px; inset-inline-start: 0; width: 1280px; text-align: center; }
  .s12 .vl { top: 318px; height: 270px; width: 2.5px; background: #fff; }
  .s12 .ic { top: 330px; width: 50px; height: 50px; }
  .s12 .hd { top: 423px; width: 300px; } .s12 .tx { top: 495px; width: 280px; }
  .s12 .years { position: absolute; top: 588px; inset-inline-start: 70px; width: 1147px; height: 57px; background: var(--tan); display: grid; grid-template-columns: repeat(10, 1fr); align-items: center; }
  .s12 .years span { text-align: center; font-size: 20px; font-weight: 700; color: #fff; border-inline-start: 1px solid #A99677; line-height: 38px; }
  .s12 .years span:first-child { border-inline-start: 0; }
  /* 13) خطة العمل */
  .s13 .ph { top: 46px; inset-inline-start: 0; width: 415px; height: 628px; }
  .s13 table { top: 279px; inset-inline-start: 514px; width: 695px; }
  .s13 td { height: 79px; font-size: 18px; letter-spacing: .2px; color: #5A5A5A; border-inline-start: 1.5px solid #E9E3DB; }
  .s13 td.b { color: #111; font-weight: 700; }"""


def sq(cls, style, inner):
    return '<div class="sq %s" style="%s">%s</div>' % (cls, style, inner)


# ---------- الشرائح ----------
S1 = ('<svg class="logo" viewBox="0 0 50 54" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="7.5" stroke-linejoin="round" '
      'd="M10 9c10-4 22-5 31-2 4 1 5 4 5 9v19c0 6-3 9-8 12-9 4-20 4-28 1-4-1-6-4-6-9V18c0-5 2-8 6-9z"/></svg>'
      '<p class="meta meta1">§M1§<span class="dot"></span>§M2§</p><p class="meta meta2">§MDATE§</p>'
      '<div class="rule" style="top:138px"></div><div class="rule" style="top:148px;height:2.5px"></div>'
      '<div class="band"></div><div class="base"></div>'
      '<h1 class="big">§C_BIG§</h1><p class="strat">§C_STRAT§</p><p class="sub">§C_SUB§</p>'
      '<img class="ph" src="' + A + 'artisan.jpg" alt="§ALT1§">')

S2 = ('<h1 class="ttl">§T2§</h1><p class="lead" style="top:242px;inset-inline-start:102px;width:410px">§LEAD§</p>'
      '<div class="blk bg-cream" style="top:373px;inset-inline-start:33px;width:1247px;height:347px"></div>'
      '<img class="ph" src="' + A + 'soap-makers.jpg" alt="§ALT2§">'
      + sq('', 'inset-inline-start:92px', ICONS['users']) + sq('', 'inset-inline-start:387px', ICONS['shirt'])
      + '<h2 class="hd" style="top:546px;inset-inline-start:92px;width:240px">§S2H1§</h2><p class="tx" style="top:613px;inset-inline-start:92px;width:240px">§TX2§</p>'
      '<h2 class="hd" style="top:546px;inset-inline-start:384px;width:240px">§S2H2§</h2><p class="tx" style="top:613px;inset-inline-start:384px;width:240px">§TX2§</p>'
      '<div class="vl" style="inset-inline-start:349px"></div><div class="vl" style="inset-inline-start:640px"></div>'
      + ic('badge').replace('class="ic"', 'class="ic" style="top:546px;inset-inline-start:736px"')
      + ic('clock').replace('class="ic"', 'class="ic" style="top:617px;inset-inline-start:736px"')
      + '<h2 class="hd2" style="top:554px;inset-inline-start:813px">§S2H3§</h2><h2 class="hd2" style="top:625px;inset-inline-start:813px">§S2H4§</h2>')


def card3(i, x, icon):
    return ('<div class="card" style="inset-inline-start:%dpx">%s<h2 class="hd">§S3H%d§</h2><p class="tx">§TX3§</p></div>'
            % (x, sq('', '', ICONS[icon]), i))


def footer(y_ic, y_tx):
    return ('<span class="foot-ic" style="top:%dpx;inset-inline-start:86px">%s</span><p class="foot" style="top:%dpx">§FOOT§</p>'
            % (y_ic, ICONS['helm'], y_tx))


S3 = ('<h1 class="ttl">§T3§</h1><p class="lead" style="top:85px;inset-inline-start:739px;width:410px">§LEAD§</p>'
      '<div class="blk bg-dark" style="top:417px;inset-inline-start:0;width:1280px;height:303px"></div>'
      + card3(1, 73, 'note') + card3(2, 362, 'fan') + card3(3, 650, 'sprout') + card3(4, 939, 'phone')
      + footer(622, 619))

S4 = ('<h1 class="ttl">§T4§</h1><p class="lead" style="top:242px;inset-inline-start:102px;width:410px">§LEAD§</p>'
      '<img class="ph" src="' + A + 'home-office.jpg" alt="§ALT4§">'
      '<div class="blk bg-dark on-dark" style="top:75px;inset-inline-start:624px;width:656px;height:645px"></div>'
      '<div class="blk bg-sand" style="top:447px;inset-inline-start:579px;width:669px;height:273px"></div>'
      '<div class="dash" style="top:158px"></div><p class="num" style="top:140px">01</p>'
      '<h2 class="hd lt" style="top:141px">§S4H1§</h2><p class="tx lt" style="top:179px">§S4P§</p>'
      '<div class="dash" style="top:303px"></div><p class="num" style="top:284px">02</p>'
      '<h2 class="hd lt" style="top:285px">§S4H1§</h2><p class="tx lt" style="top:324px">§S4P§</p>'
      '<h2 class="hd" style="top:497px;inset-inline-start:715px;font-size:22px;white-space:nowrap">§S4H2§</h2>'
      + bullets('', ['B1', 'B2', 'B3']).replace('<ul class="bl ">', '<ul class="bl" style="top:550px;inset-inline-start:716px;width:420px">'))


def col5(i, x, icon, dk=False):
    return ('<div class="%s">%s<h2 class="hd" style="inset-inline-start:%dpx">§S5H%d§</h2><p class="tx" style="inset-inline-start:%dpx">§TX3§</p></div>'
            % ('dk' if dk else 'on-dark', ic(icon).replace('class="ic"', 'class="ic" style="inset-inline-start:%dpx"' % (x - 5)), x, i, x))


S5 = ('<h1 class="ttl">§T5§</h1><p class="lead" style="top:189px;inset-inline-start:102px;width:410px">§LEAD§</p>'
      '<div class="blk bg-dark" style="top:296px;inset-inline-start:0;width:943px;height:424px"></div>'
      '<div class="blk bg-sand" style="top:262px;inset-inline-start:943px;width:337px;height:458px"></div>'
      '<div class="vl" style="inset-inline-start:344px"></div><div class="vl" style="inset-inline-start:646px"></div>'
      + col5(1, 101, 'pile') + col5(2, 403, 'boxup') + col5(3, 704, 'gift') + col5(4, 1006, 'headset', True))

S6 = ('<h1 class="ttl">§T6§</h1><p class="lead" style="top:242px;inset-inline-start:102px;width:270px">§S6LEAD§</p>'
      '<h2 class="hd" style="top:546px;inset-inline-start:101px;white-space:nowrap">§S6H0§</h2>'
      + bullets('', ['B1', 'B2']).replace('<ul class="bl ">', '<ul class="bl" style="top:600px;inset-inline-start:102px;width:330px">')
      + '<div class="blk bg-dark on-dark" style="top:0;inset-inline-start:499px;width:781px;height:720px">'
      '</div><div class="on-dark">'
      + ic('sprout').replace('class="ic"', 'class="ic" style="top:63px"')
      + '<h2 class="hd" style="top:124px">§S6H1§</h2><p class="tx" style="top:163px">§S6P§</p>'
      + ic('pile').replace('class="ic"', 'class="ic" style="top:284px"')
      + '<h2 class="hd" style="top:344px">§S6H2§</h2><p class="tx" style="top:383px">§S6P§</p>'
      + ic('gifts').replace('class="ic"', 'class="ic" style="top:503px"')
      + '<h2 class="hd" style="top:565px">§S6H3§</h2><p class="tx" style="top:603px">§S6P§</p></div>'
      '<img class="ph" src="' + A + 'shop-window.jpg" alt="§ALT6§">')

S7 = ('<h1 class="ttl">§T7§</h1><p class="lead" style="top:85px;inset-inline-start:739px;width:410px">§LEAD§</p>'
      '<div class="blk bg-dark" style="top:220px;inset-inline-start:0;width:1280px;height:500px"></div>'
      '<div class="on-dark">'
      + ic('headset').replace('class="ic"', 'class="ic" style="inset-inline-start:97px"')
      + '<h2 class="hd" style="inset-inline-start:101px">§S7H1§</h2><p class="tx" style="inset-inline-start:101px">§S7P§</p>'
      + ic('hands').replace('class="ic"', 'class="ic" style="inset-inline-start:464px"')
      + '<h2 class="hd" style="inset-inline-start:468px">§S7H2§</h2><p class="tx" style="inset-inline-start:468px">§S7P§</p></div>'
      '<div class="card">' + sq('', '', ICONS['shirt']) + '<h2 class="hd" style="width:250px">§S7H3§</h2><p class="tx" style="width:250px">§S7P§</p></div>'
      '<div class="hl" style="top:594px;inset-inline-start:75px;width:1130px;background:#5A5045"></div>'
      + footer(630, 628))

ROWS8 = [('R1', 'V1'), ('R2', 'V2'), ('R3', 'V3'), ('R4', 'V4')]
S8 = ('<h1 class="ttl">§T8§</h1>'
      '<div class="blk bg-dark" style="top:497px;inset-inline-start:0;width:1280px;height:223px"></div>'
      '<table><thead><tr><th>§TH1§</th><th>§TH2§</th><th>§TH3§</th><th>§TH4§</th></tr></thead><tbody>'
      + ''.join('<tr><td>§%s§</td><td>§%s§</td><td>§ADD§</td><td>§ADD§</td></tr>' % r for r in ROWS8)
      + '</tbody></table>' + footer(630, 628))


def col9(i, x):
    return ('%s<h2 class="hd" style="inset-inline-start:%dpx">§S9H%d§</h2>' % (sq('', 'inset-inline-start:%dpx' % (x - 9), '<bdi dir="ltr">%d</bdi>' % i), x, i)
            + bullets('', ['B1', 'B2', 'B9']).replace('<ul class="bl ">', '<ul class="bl" style="inset-inline-start:%dpx">' % (x + 6)))


S9 = ('<h1 class="ttl">§T9§</h1><p class="lead" style="top:185px;inset-inline-start:102px;width:770px">§S9LEAD§</p>'
      '<div class="blk bg-cream" style="top:299px;inset-inline-start:0;width:1280px;height:421px"></div>'
      '<div class="vl" style="inset-inline-start:444px"></div><div class="vl" style="inset-inline-start:829px"></div>'
      + col9(1, 101) + col9(2, 491) + col9(3, 881))


def cell10(i, x, y, icon):
    return (ic(icon).replace('class="ic"', 'class="ic" style="top:%dpx;inset-inline-start:%dpx"' % (y, x))
            + '<h2 class="hd" style="top:%dpx;inset-inline-start:%dpx">§S10H%d§</h2><p class="tx" style="top:%dpx;inset-inline-start:%dpx;width:250px">§TX2§</p>'
            % (y + 61, x, i, y + 100, x))


S10 = ('<h1 class="ttl">§T10§</h1><p class="lead" style="top:185px;inset-inline-start:102px;width:600px">§S10LEAD§</p>'
       '<img class="ph" src="' + A + 'team-planning.jpg" alt="§ALT10§">'
       '<div class="blk bg-dark" style="top:256px;inset-inline-start:0;width:732px;height:464px"></div>'
       '<div class="vl" style="top:303px;height:384px;inset-inline-start:375px"></div><div class="hl" style="top:492px;inset-inline-start:76px;width:593px"></div>'
       '<div class="on-dark">' + cell10(1, 101, 304, 'list') + cell10(2, 447, 304, 'craft')
       + cell10(3, 101, 522, 'headset') + cell10(4, 447, 522, 'boxup') + '</div>')


def kv(i, y):
    return ('<div class="dash" style="top:%dpx"></div><p class="kv" style="top:%dpx"><bdi dir="ltr">§KV%d§</bdi></p>'
            '<h2 class="hd" style="top:%dpx">§S11H%d§</h2><p class="tx" style="top:%dpx">§S11P§</p>' % (y, y - 28, i, y + 41, i, y + 78))


S11 = ('<h1 class="ttl">§T11§</h1><p class="lead" style="top:172px;inset-inline-start:102px;width:600px">§S10LEAD§</p>'
       '<svg class="chart" id="c11" viewBox="0 0 670 420" aria-label="§ALT11§" role="img"></svg>'
       '<div class="blk bg-dark" style="top:0;inset-inline-start:824px;width:456px;height:720px"></div>'
       '<div class="on-dark">' + kv(1, 103) + kv(2, 319) + kv(3, 534) + '</div>')


def col12(i, x, icon):
    return ('<div class="vl" style="inset-inline-start:%dpx"></div>' % x
            + ic(icon).replace('class="ic"', 'class="ic" style="inset-inline-start:%dpx"' % (x + 39))
            + '<h2 class="hd" style="inset-inline-start:%dpx">§S12H%d§</h2><p class="tx" style="inset-inline-start:%dpx">§TX2§</p>' % (x + 46, i, x + 46))


S12 = ('<h1 class="ttl">§T12§</h1><p class="lead">§LEAD12§</p>'
       '<div class="blk bg-dark" style="top:269px;inset-inline-start:0;width:1280px;height:451px"></div>'
       '<div class="on-dark">' + col12(1, 124, 'star4') + col12(2, 501, 'tap') + col12(3, 879, 'video') + '</div>'
       '<div class="years">' + ''.join('<span><bdi dir="ltr">%d</bdi></span>' % y for y in range(2026, 2036)) + '</div>')

S13 = ('<div class="blk bg-dark" style="top:0;inset-inline-start:0;width:468px;height:720px"></div>'
       '<img class="ph" src="' + A + 'stock-room.jpg" alt="§ALT13§">'
       '<h1 class="ttl" style="inset-inline-start:524px">§T13§</h1><p class="lead" style="top:185px;inset-inline-start:524px;width:420px">§S13LEAD§</p>'
       '<table><colgroup><col style="width:323px"><col style="width:197px"><col style="width:175px"></colgroup>'
       '<thead><tr><th>§TH5§</th><th>§TH6§</th><th>§TH7§</th></tr></thead><tbody>'
       + ''.join('<tr><td>§P%d§</td><td>§ADD§</td><td class="b">§D%d§</td></tr>' % (i, i) for i in range(1, 5))
       + '</tbody></table>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13]

# ---------- الرسم البياني ----------
JSON_BLOCKS = {
    'chart-data': {
        'ar': {'labels': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'max': 45000, 'step': 5000, 'prefix': '$',
               'series': [{'name': 'الإيرادات', 'color': '#C2B3A0', 'values': [18000, 25000, 32000, 40000]},
                          {'name': 'المصروفات', 'color': '#42382C', 'values': [13000, 17000, 21000, 28000]},
                          {'name': 'الربح', 'color': '#6C5A46', 'values': [5000, 8000, 11000, 12000]}]},
        'ar': {'labels': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4'], 'max': 45000, 'step': 5000, 'prefix': '$',
               'series': [{'name': 'الإيرادات', 'color': '#C2B3A0', 'values': [18000, 25000, 32000, 40000]},
                          {'name': 'المصروفات', 'color': '#42382C', 'values': [13000, 17000, 21000, 28000]},
                          {'name': 'الربح', 'color': '#6C5A46', 'values': [5000, 8000, 11000, 12000]}]},
        'en': {'labels': ['Q1', 'Q2', 'Q3', 'Q4'], 'max': 45000, 'step': 5000, 'prefix': '$',
               'series': [{'name': 'Revenue', 'color': '#C2B3A0', 'values': [18000, 25000, 32000, 40000]},
                          {'name': 'Expenses', 'color': '#42382C', 'values': [13000, 17000, 21000, 28000]},
                          {'name': 'Profit', 'color': '#6C5A46', 'values': [5000, 8000, 11000, 12000]}]},
    }
}

EXTRA_SCRIPT = r"""  // أعمدة مجمّعة (الشريحة 11): الفئة الأولى في جهة البداية، وترتيب السلاسل داخل المجموعة ينعكس للعربية
  (function () {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('c11');
    var W = 670, px0 = 93, px1 = 656, y0 = 372, y1 = 14, bw = 42, s = '', n = d.labels.length, m = d.series.length;
    function fx(x) { return RTL ? W - x : x; }
    var unit = (y0 - y1) / d.max, step = (px1 - px0) / n;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = y0 - v * unit;
      s += '<line x1="' + fx(px0) + '" x2="' + fx(px1) + '" y1="' + y + '" y2="' + y + '" stroke="#D9D9D9" stroke-width="1"/>';
      s += '<text x="' + fx(px0 - 22) + '" y="' + (y + 6) + '" text-anchor="' + (RTL ? 'start' : 'end') + '" direction="ltr">' + d.prefix + v.toLocaleString('en-US') + '</text>';
    }
    for (var i = 0; i < n; i++) {
      var cx = fx(px0 + step * (i + .5)), total = m * bw;
      for (var k = 0; k < m; k++) {
        var kk = RTL ? m - 1 - k : k, val = d.series[kk].values[i];
        s += '<rect x="' + (cx - total / 2 + k * bw) + '" y="' + (y0 - val * unit) + '" width="' + bw + '" height="' + (val * unit) + '" fill="' + d.series[kk].color + '"><title>' + d.series[kk].name + ': ' + val + '</title></rect>';
      }
      s += '<text x="' + cx + '" y="' + (y0 + 31) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    }
    svg.innerHTML = s;
  })();"""

# ---------- النصوص ----------
STR = {
    'en': {
        'M1': 'Add text here', 'M2': 'Add text here', 'MDATE': 'Add date here',
        'C_BIG': 'MICRO<br>BUSINESS', 'C_STRAT': 'STRATEGY', 'C_SUB': 'PRESENTATION TEMPLATE',
        'ALT1': 'Artisan holding a handmade soap bar', 'ALT2': 'Two artisans wrapping handmade soap',
        'ALT4': 'Entrepreneur working on a laptop in a home studio', 'ALT6': 'Customers browsing a small shop through the window',
        'ALT10': 'Two partners planning at a table', 'ALT11': 'Quarterly financial forecast chart', 'ALT13': 'Artisan arranging soap on shelves',
        'LEAD': 'This is a sample text. Insert your desired<br>text here. Insert your text here. Add text here.',
        'TX2': 'This is a sample text.<br>Insert your desired text.',
        'TX3': 'This is a sample text. Insert your desired text. Add text here.',
        'T2': 'Business<br>Overview', 'S2H1': 'CUSTOMER-<br>FOCUSED SERVICE', 'S2H2': 'FLEXIBLE BUSINESS<br>OPERATIONS',
        'S2H3': 'CONSISTENT QUALITY STANDARDS', 'S2H4': 'FAST CUSTOMER RESPONSE',
        'T3': 'Vision &amp; Mission', 'S3H1': 'INTEGRITY', 'S3H2': 'INNOVATION', 'S3H3': 'RELIABILITY', 'S3H4': 'CUSTOMER CARE',
        'FOOT': 'This is a sample text. Insert your desired text here. Insert your text here. Add text here. This is a sample text.<br>Insert your desired text here. Insert your text here. Add text here. This is a sample text. Insert your desired text.',
        'T4': 'Problem &amp;<br>Opportunity', 'S4H1': 'ADD PROBLEM HERE', 'S4P': 'This is a sample text. Insert your desired text. Add text here. This is a sample text.',
        'S4H2': 'ADD OPPORTUNITY HERE', 'B1': 'This is a sample text.', 'B2': 'Insert your desired text.', 'B3': 'Add text here. This is a sample text.',
        'T5': 'Products &amp; Services', 'S5H1': 'HANDCRAFTED<br>PRODUCTS', 'S5H2': 'CUSTOM<br>ORDERS', 'S5H3': 'GIFT<br>COLLECTIONS', 'S5H4': 'CUSTOMER<br>SUPPORT',
        'T6': 'Target<br>Customer', 'S6LEAD': 'This is a sample text. Insert<br>your desired text here. This<br>is a sample text. Add text here.',
        'S6H0': 'CUSTOMER OPPORTUNITY', 'S6H1': 'ECO-CONSCIOUS', 'S6H2': 'MINIMALIST LIFESTYLE', 'S6H3': 'GIFT &amp; LIFESTYLE',
        'S6P': 'This is a sample text. Insert your desired text. Add text here.',
        'T7': 'Business Model', 'S7H1': 'PERSONALIZED<br>CUSTOMER SERVICE', 'S7H2': 'QUALITY HANDMADE<br>PRODUCTS', 'S7H3': 'DIRECT-TO-<br>CUSTOMER SALES',
        'S7P': 'This is a sample text. Insert your desired text. Add text here. This is a sample text.',
        'T8': 'Competitive Advantage', 'TH1': 'Feature', 'TH2': 'Our Business', 'TH3': 'Traditional Competitors', 'TH4': 'Online Alternatives',
        'R1': 'Personalized Service', 'V1': 'Excellent', 'R2': 'Response Speed', 'V2': 'Fast', 'R3': 'Flexible Solutions', 'V3': 'High',
        'R4': 'Customer Support', 'V4': 'Dedicated', 'ADD': 'Add text here',
        'T9': 'Marketing &amp; Sales Plan', 'S9LEAD': 'This is a sample text. Insert your desired text here. This is a sample text. Add text here. Insert desired text here. This is a sample text. Add text here. This is a sample text.',
        'S9H1': 'DIGITAL MARKETING<br>CHANNELS', 'S9H2': 'EFFECTIVE SALES<br>STRATEGY', 'S9H3': 'BUSINESS SUCCESS<br>METRICS',
        'B9': 'Add text here. This is a sample text. This is a sample text.',
        'T10': 'Operations Plan', 'S10LEAD': 'This is a sample text. Insert your desired text here.',
        'S10H1': 'PLANNING', 'S10H2': 'PRODUCTION', 'S10H3': 'SUPPORT', 'S10H4': 'LOGISTICS',
        'T11': 'Financial Forecast', 'KV1': '$115K', 'KV2': '$79K', 'KV3': '28%',
        'S11H1': 'PROJECTED REVENUE', 'S11H2': 'OPERATING EXPENSES', 'S11H3': 'PROFIT MARGIN', 'S11P': 'Insert desired text. Add text here.',
        'T12': 'Growth Roadmap', 'LEAD12': 'This is a sample text. Insert your desired<br>text here. Insert your text here. Add text here.',
        'S12H1': 'LAUNCH MARKETING<br>CAMPAIGN', 'S12H2': 'IMPROVE CUSTOMER<br>EXPERIENCE', 'S12H3': 'EXPAND PRODUCT<br>PORTFOLIO',
        'T13': 'Action Plan', 'S13LEAD': 'This is a sample text. Insert your desired<br>text here. This is a sample text. Add text here.',
        'TH5': 'Priority', 'TH6': 'Owner', 'TH7': 'Deadline',
        'P1': 'Launch Marketing Campaign', 'P2': 'Improve Customer Experience', 'P3': 'Expand Product Portfolio', 'P4': 'Review Business Performance',
        'D1': 'Week 1', 'D2': 'Month 1', 'D3': 'Quarter 2', 'D4': 'Quarterly',
    },
    'ar': {
        'M1': 'أضف النص هنا', 'M2': 'أضف النص هنا', 'MDATE': 'أضف التاريخ هنا',
        'C_BIG': 'المشاريع<br>الصغيرة', 'C_STRAT': 'الاستراتيجية', 'C_SUB': 'قالب عرض تقديمي',
        'ALT1': 'حرفية تحمل قطعة صابون مصنوعة يدويًا', 'ALT2': 'حرفيتان تغلّفان صابونًا يدويًا',
        'ALT4': 'رائدة أعمال تعمل على حاسوب في مرسم منزلي', 'ALT6': 'عميلتان تتجولان في متجر صغير عبر النافذة',
        'ALT10': 'شريكان يخططان على طاولة', 'ALT11': 'رسم التوقعات المالية الربعية', 'ALT13': 'حرفية ترتّب الصابون على الرفوف',
        'LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج نصك هنا. أضف النص هنا.',
        'TX2': 'هذا نص توضيحي.<br>أدرج النص المطلوب.',
        'TX3': 'هذا نص توضيحي. أدرج النص المطلوب. أضف النص هنا.',
        'T2': 'نظرة عامة<br>على الأعمال', 'S2H1': 'خدمة تتمحور<br>حول العميل', 'S2H2': 'عمليات أعمال<br>مرنة',
        'S2H3': 'معايير جودة ثابتة', 'S2H4': 'استجابة سريعة للعملاء',
        'T3': 'الرؤية والرسالة', 'S3H1': 'النزاهة', 'S3H2': 'الابتكار', 'S3H3': 'الموثوقية', 'S3H4': 'رعاية العملاء',
        'FOOT': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج نصك هنا. أضف النص هنا. هذا نص توضيحي. أدرج النص المطلوب هنا. أدرج نصك هنا. أضف النص هنا. هذا نص توضيحي. أدرج النص المطلوب.',
        'T4': 'المشكلة<br>والفرصة', 'S4H1': 'أضف المشكلة هنا', 'S4P': 'هذا نص توضيحي. أدرج النص المطلوب. أضف النص هنا. هذا نص توضيحي.',
        'S4H2': 'أضف الفرصة هنا', 'B1': 'هذا نص توضيحي.', 'B2': 'أدرج النص المطلوب.', 'B3': 'أضف النص هنا. هذا نص توضيحي.',
        'T5': 'المنتجات والخدمات', 'S5H1': 'منتجات<br>مصنوعة يدويًا', 'S5H2': 'طلبات<br>مخصصة', 'S5H3': 'مجموعات<br>الهدايا', 'S5H4': 'دعم<br>العملاء',
        'T6': 'العميل<br>المستهدف', 'S6LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أضف النص هنا.',
        'S6H0': 'فرصة العملاء', 'S6H1': 'الواعون بيئيًا', 'S6H2': 'أسلوب حياة بسيط', 'S6H3': 'الهدايا وأسلوب الحياة',
        'S6P': 'هذا نص توضيحي. أدرج النص المطلوب. أضف النص هنا.',
        'T7': 'نموذج العمل', 'S7H1': 'خدمة عملاء<br>مخصصة', 'S7H2': 'منتجات يدوية<br>عالية الجودة', 'S7H3': 'البيع المباشر<br>للعميل',
        'S7P': 'هذا نص توضيحي. أدرج النص المطلوب. أضف النص هنا. هذا نص توضيحي.',
        'T8': 'الميزة التنافسية', 'TH1': 'الميزة', 'TH2': 'أعمالنا', 'TH3': 'المنافسون التقليديون', 'TH4': 'البدائل الإلكترونية',
        'R1': 'خدمة مخصصة', 'V1': 'ممتازة', 'R2': 'سرعة الاستجابة', 'V2': 'سريعة', 'R3': 'حلول مرنة', 'V3': 'عالية',
        'R4': 'دعم العملاء', 'V4': 'مخصص', 'ADD': 'أضف النص هنا',
        'T9': 'خطة التسويق والمبيعات', 'S9LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أضف النص هنا. أدرج النص المطلوب هنا. هذا نص توضيحي. أضف النص هنا. هذا نص توضيحي.',
        'S9H1': 'قنوات التسويق<br>الرقمي', 'S9H2': 'استراتيجية مبيعات<br>فعّالة', 'S9H3': 'مقاييس نجاح<br>الأعمال',
        'B9': 'أضف النص هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'T10': 'خطة التشغيل', 'S10LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'S10H1': 'التخطيط', 'S10H2': 'الإنتاج', 'S10H3': 'الدعم', 'S10H4': 'الخدمات اللوجستية',
        'T11': 'التوقعات المالية', 'KV1': '$115K', 'KV2': '$79K', 'KV3': '28%',
        'S11H1': 'الإيرادات المتوقعة', 'S11H2': 'المصروفات التشغيلية', 'S11H3': 'هامش الربح', 'S11P': 'أدرج النص المطلوب. أضف النص هنا.',
        'T12': 'خارطة طريق النمو', 'LEAD12': 'هذا نص توضيحي. أدرج النص المطلوب<br>هنا. أدرج نصك هنا. أضف النص هنا.',
        'S12H1': 'إطلاق حملة<br>تسويقية', 'S12H2': 'تحسين تجربة<br>العملاء', 'S12H3': 'توسيع محفظة<br>المنتجات',
        'T13': 'خطة العمل', 'S13LEAD': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أضف النص هنا.',
        'TH5': 'الأولوية', 'TH6': 'المسؤول', 'TH7': 'الموعد النهائي',
        'P1': 'إطلاق حملة تسويقية', 'P2': 'تحسين تجربة العملاء', 'P3': 'توسيع محفظة المنتجات', 'P4': 'مراجعة أداء الأعمال',
        'D1': 'الأسبوع 1', 'D2': 'الشهر 1', 'D3': 'الربع 2', 'D4': 'كل ربع سنة',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🧼',
    'name': 'استراتيجية المشاريع الصغيرة', 'nameEn': 'Micro Business Strategy',
    'description': '13 شريحة ترابية لاستراتيجية مشروع صغير: الرؤية والنموذج والتسويق والتشغيل والتوقعات المالية وخطة العمل',
    'descriptionEn': '13 earthy slides for a micro business strategy: vision, model, marketing, operations, forecast and action plan',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على الأعمال', 'titleEn': 'Business Overview'},
        {'title': 'الرؤية والرسالة', 'titleEn': 'Vision & Mission'},
        {'title': 'المشكلة والفرصة', 'titleEn': 'Problem & Opportunity'},
        {'title': 'المنتجات والخدمات', 'titleEn': 'Products & Services'},
        {'title': 'العميل المستهدف', 'titleEn': 'Target Customer'},
        {'title': 'نموذج العمل', 'titleEn': 'Business Model'},
        {'title': 'الميزة التنافسية', 'titleEn': 'Competitive Advantage'},
        {'title': 'خطة التسويق والمبيعات', 'titleEn': 'Marketing & Sales Plan'},
        {'title': 'خطة التشغيل', 'titleEn': 'Operations Plan'},
        {'title': 'التوقعات المالية', 'titleEn': 'Financial Forecast', 'needsData': True},
        {'title': 'خارطة طريق النمو', 'titleEn': 'Growth Roadmap', 'needsData': True},
        {'title': 'خطة العمل', 'titleEn': 'Action Plan'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ رسم الأعمدة في الشريحة 11 يُرسم من كتلة chart-data فعدّل قيمها (من query_data عند طلب بيانات حقيقية) لا عناصر SVG.',
}
