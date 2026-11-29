# -*- coding: utf-8 -*-
# نموذج «تقديم المشروع»: اثنتا عشرة شريحة بهوية بنفسجية وخطوط موجية رفيعة (SVG مولَّد)، غلاف داكن ثم شرائح بيضاء.
KEY = 'sl-project-introduction'
TITLE = {'ar': 'تقديم المشروع', 'en': 'Project Introduction'}
COMMENT = 'نموذج «تقديم المشروع»: غلاف بنفسجي داكن بموجة خطوط، ثم نظرة عامة، الأهداف ومعايير النجاح (حلقتا تقدّم من chart-data)، النطاق، المخرجات، أصحاب المصلحة، المعالم، النهج، المخاطر (أشرطة من chart-data-2)، الاعتمادات، التواصل والحوكمة، والخطوات التالية.'
VARS = '--ink: #000000; --ink-2: #404040; --accent: #6429D1; --deep: #341469; --lav: #E1D6F4; --line: #E5E0F7; --bg: #FFFFFF;'

FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

# ---------- النصوص ----------
STR = {'ar': {}, 'en': {}}


def T(name, en, ar):
    STR['en'][name] = en; STR['ar'][name] = ar
    return '§%s§' % name


SEN = {'a': ('This is a sample text.', 'هذا نص توضيحي.'), 'b': ('Insert your desired text here.', 'أدخل النص المطلوب هنا.'),
       'c': ('You can add sample text.', 'يمكنك إضافة نص توضيحي.'), 'd': ('Insert your sample text here.', 'أدخل نصك التوضيحي هنا.'),
       'e': ('You can add text.', 'يمكنك إضافة نص.'), 'f': ('Insert your text here.', 'أدخل نصك هنا.')}


def P(name, code):
    return T(name, ' '.join(SEN[c][0] for c in code), ' '.join(SEN[c][1] for c in code))


ETH = ('Edit Text Here', 'حرّر النص هنا')
EYT = ('Edit Your Text Here', 'حرّر نصك هنا')
EYT2 = ('Edit Your<br>Text Here', 'حرّر نصك<br>هنا')

# ---------- الموجة ----------


def _lerp(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def _cr(pts):
    d = 'M%.1f,%.1f' % pts[0]
    for i in range(len(pts) - 1):
        p0 = pts[i - 1] if i > 0 else pts[i]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[i + 2] if i + 2 < len(pts) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6); c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += ' C%.1f,%.1f %.1f,%.1f %.1f,%.1f' % (c1 + c2 + p2)
    return d


def _lines(A, B, n, sched):
    return ''.join('<path d="%s"/>' % _cr([_lerp(a, b, s(i / (n - 1))) for (a, b), s in zip(zip(A, B), sched)]) for i in range(n))


_I = lambda t: t
def _C(k): return lambda t: .5 + (t - .5) * k


# موجة أعلى الزاوية (إحداثيات الشريحة 640..1280 × 0..420) تُستخدم في عدة شرائح بأحجام مختلفة
WAVE_TR = _lines([(680, 0), (880, 140), (1045, 186), (1190, 270), (1290, 420)],
                 [(1012, 0), (998, 105), (1075, 182), (1200, 205), (1290, 170)], 26, [_I, _I, _C(.4), _I, _I])
WAVE_CV = _lines([(450, 725), (650, 600), (845, 460), (960, 512), (1090, 505), (1200, 390), (1290, 335)],
                 [(770, 725), (740, 600), (785, 545), (960, 540), (1100, 590), (1220, 510), (1290, 475)], 26,
                 [_I, _I, _C(.4), _C(.5), _I, _C(.75), _I])


def wave(cls):
    return '<svg class="wave %s" viewBox="640 0 640 420" preserveAspectRatio="none" aria-hidden="true"><g>%s</g></svg>' % (cls, WAVE_TR)


# ---------- الأيقونات ----------
def ic(body, fill=False):
    if fill:
        return '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">%s</svg>' % body
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % body


ICON = {
    'gear': ic('<circle cx="12" cy="12" r="3"/><path d="M12 2.8l1.6 2.1 2.6-.6.6 2.6 2.4 1.2-1 2.4 1 2.4-2.4 1.2-.6 2.6-2.6-.6L12 21.2l-1.6-2.1-2.6.6-.6-2.6-2.4-1.2 1-2.4-1-2.4 2.4-1.2.6-2.6 2.6.6z"/>'),
    'cart': ic('<path d="M3 4h2.2l2.3 10.5h10.2L20 7H6.4"/><circle cx="9" cy="19" r="1.4"/><circle cx="16.5" cy="19" r="1.4"/>'),
    'bill': ic('<path d="M4 8.5l13-3.2.6 2.2" /><rect x="3" y="9" width="18" height="10" rx="1.2" fill="currentColor" stroke="none"/><circle cx="12" cy="14" r="2.3" fill="#6429D1" stroke="none"/><circle cx="6.2" cy="14" r=".9" fill="#6429D1" stroke="none"/><circle cx="17.8" cy="14" r=".9" fill="#6429D1" stroke="none"/>'),
    'piggy': ic('<path d="M4.5 11.5c0-3 3-5 7-5 2.2 0 4 .6 5.2 1.6L19 7v3l1.5.5v3L19 14c-.6 1-1.4 1.7-2.4 2.2V19h-2.4v-1.8c-.8.1-1.6.2-2.4.2-.7 0-1.4 0-2-.2V19H7.4v-2.4C5.6 15.4 4.5 13.6 4.5 11.5z"/><circle cx="15.8" cy="10.6" r=".8" fill="#6429D1"/><path d="M10 5.2a2.2 2.2 0 1 1 3.6-.6" fill="none" stroke="currentColor" stroke-width="1.4"/>', True),
    'coins': ic('<ellipse cx="9" cy="6.5" rx="5.5" ry="2.2"/><path d="M3.5 6.5v3c0 1.2 2.5 2.2 5.5 2.2s5.5-1 5.5-2.2v-3"/><ellipse cx="15" cy="13.5" rx="5.5" ry="2.2"/><path d="M9.5 13.5v3c0 1.2 2.5 2.2 5.5 2.2s5.5-1 5.5-2.2v-3"/><path d="M3.5 9.5v3c0 1.2 2.5 2.2 5.5 2.2"/>'),
    'wallet': ic('<path d="M4 7.5A2.5 2.5 0 0 1 6.5 5H17v3H6.5" fill="none" stroke="currentColor" stroke-width="1.6"/><rect x="4" y="7" width="16.5" height="12" rx="2.5"/><circle cx="16.5" cy="13" r="1.2" fill="#6429D1"/>', True),
    'flow': ic('<rect x="3" y="3" width="7" height="5" rx="1.6"/><rect x="14" y="3" width="7" height="5" rx="1.6"/><path d="M6.5 8v2.5h11V8"/><path d="M12 10.5v6"/><path d="M9.5 14.5L12 17l2.5-2.5"/><path d="M3 15v4a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-4"/>'),
    'climb': ic('<circle cx="17" cy="7" r="4"/><circle cx="6.5" cy="4.5" r="1.8"/><path d="M5 8.5h4l3.5 3.5"/><path d="M5.5 8.5V14l3 1.5V21"/><path d="M5.5 14L3 21"/><path d="M11 21l10-6.5"/>'),
    'store': ic('<path d="M4.5 4h15l1.5 5a3 3 0 0 1-6 .5 3 3 0 0 1-6 0 3 3 0 0 1-6-.5z"/><path d="M5 11v8a1.5 1.5 0 0 0 1.5 1.5h11A1.5 1.5 0 0 0 19 19v-8"/><path d="M8 4l-.8 5.5M16 4l.8 5.5M12 4v5.5"/><path d="M5 16h14"/>'),
    'check': ic('<path d="M5 12.5l4.5 4.5L19 7"/>'),
    'ball': ic('<circle cx="12" cy="12" r="9"/><path d="M7.5 4.2c3.5 4 6 9.5 6.5 16.5"/><path d="M3.2 10.5c5 .5 11-1 15.6-5"/><path d="M5.5 18.3c3.5-4.5 9-6.5 15.4-5"/>'),
    'xx': ic('<path d="M4 4l16 16M20 4L4 20"/><path d="M4 4h4.5L20 20h-4.5z" stroke-width="1.4"/>'),
    'insta': ic('<rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".6" fill="currentColor"/>'),
}

LOGO = ('<svg class="logo" viewBox="0 0 80 80" aria-hidden="true"><g transform="rotate(-8 40 40)">'
        '<path fill="#B5B5B5" fill-rule="evenodd" d="M24 6h34q16 0 16 16v34q0 18-18 18H22Q6 74 6 58V24Q6 6 24 6zm4 13q-9 0-9 9v24q0 9 9 9h26q9 0 9-9V28q0-9-9-9z"/>'
        '</g></svg>')
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 6l6 6-6 6M12 6l6 6-6 6"/></svg>'


# ---------- الأنماط ----------
STYLE = """  .frame { color: var(--ink); }
  .wave { position: absolute; top: 0; inset-inline-end: 0; width: 640px; height: 420px; pointer-events: none; }
  .wave g { fill: none; stroke: #8A63E8; stroke-width: 1; vector-effect: non-scaling-stroke; }
  html[dir="rtl"] .wave { transform: scaleX(-1); }
  .wave.w-strong g { stroke: #7A4FE3; opacity: .7; }
  .wave.w-soft g { stroke: #9C7EEA; opacity: .42; }
  .wave.w-mid { width: 480px; height: 300px; }
  .wave.w-low { width: 520px; height: 260px; }
  /* العناوين: الجزء الغامق في <b> والباقي خفيف */
  .ttl { position: absolute; top: 96px; inset-inline-start: 78px; margin: 0; font-size: 60px; line-height: 64px; font-weight: 400; letter-spacing: -0.4px; color: var(--ink); white-space: nowrap; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 54px; letter-spacing: 0; font-weight: 400; }
  html[lang="ar"] .ttl b { font-weight: 800; }
  .lead { position: absolute; inset-inline-start: 78px; margin: 0; font-size: 20px; line-height: 25.5px; color: var(--ink); }
  .sub { position: absolute; inset-inline-start: 78px; margin: 0; font-size: 29px; line-height: 39px; color: #6332B0; font-weight: 400; }
  .ph { position: absolute; margin: 0; object-fit: cover; display: block; }
  .bdi { unicode-bidi: isolate; }

  /* 1 الغلاف */
  .s1 { background: var(--deep); }
  .s1 .cover-wave { position: absolute; inset: 0; width: 1280px; height: 720px; }
  .s1 .cover-wave g { fill: none; stroke: #E8DFFA; stroke-width: 1; opacity: .55; }
  html[dir="rtl"] .s1 .cover-wave { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 56px; inset-inline-end: 260px; width: 82px; height: 82px; }
  .s1 .logo-tx { position: absolute; top: 76px; inset-inline-start: 1050px; margin: 0; width: 200px; font-size: 19px; line-height: 24px; letter-spacing: 1.2px; color: #F3EEFC; }
  .s1 h1 { position: absolute; top: 224px; inset-inline-start: 74px; margin: 0; font-size: 78px; line-height: 88px; font-weight: 700; color: #fff; letter-spacing: -0.5px; }
  .s1 h1 span { display: block; color: var(--lav); }
  html[lang="ar"] .s1 h1 { font-size: 80px; line-height: 92px; font-weight: 800; top: 214px; }
  .s1 .kick { position: absolute; top: 421px; inset-inline-start: 78px; margin: 0; font-size: 22px; line-height: 30px; letter-spacing: 3.2px; color: #fff; }
  html[lang="ar"] .kick { letter-spacing: 0; font-size: 24px; }
  .s1 .bar { position: absolute; top: 488px; inset-inline-start: 77px; width: 101px; height: 3px; background: #fff; }
  .s1 .lead { top: 519px; width: 530px; color: #fff; font-size: 20.5px; line-height: 25.5px; }
  .s1 .pills { position: absolute; top: 596px; inset-inline-start: 77px; display: flex; gap: 7px; }
  .s1 .pill { height: 46px; border-radius: 23px; border: 1.5px solid #fff; color: #fff; display: grid; place-items: center; font-size: 18.5px; margin: 0; }
  .s1 .p1 { width: 199px; } .s1 .p2 { width: 101px; }
  .s1 .p3 { width: 100px; background: var(--lav); border-color: var(--lav); color: var(--accent); }
  .s1 .p3 svg { width: 26px; height: 26px; }
  html[dir="rtl"] .s1 .p3 svg { transform: scaleX(-1); }

  /* 2 نظرة عامة */
  .s2 .ttl { top: 90px; line-height: 80px; }
  .s2 .lead { top: 275px; width: 540px; }
  .s2 .ph { top: 383px; inset-inline-start: 77px; width: 465px; height: 283px; border-radius: 22px; }
  .s2 .list { position: absolute; top: 346px; inset-inline-start: 625px; width: 602px; margin: 0; padding: 0; list-style: none; }
  .s2 .list li { display: flex; justify-content: space-between; align-items: center; height: 80px; border-bottom: 1.5px solid #7B5CD0; font-size: 30px; padding-top: 0; }
  .s2 .list li span:first-child { padding-bottom: 2px; }

  /* 3 الأهداف */
  .s3 .ttl { font-size: 56px; }
  html[lang="ar"] .s3 .ttl { font-size: 54px; }
  .s3 .sub { top: 273px; }
  .s3 .lead { top: 370px; width: 420px; }
  .s3 .rings { position: absolute; top: 494px; inset-inline-start: 72px; display: flex; gap: 22px; }
  .s3 .ring { position: relative; width: 146px; height: 146px; }
  .s3 .ring svg { position: absolute; inset: 0; width: 146px; height: 146px; }
  html[dir="rtl"] .s3 .ring svg { transform: scaleX(-1); }
  .s3 .ring .t { position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; }
  .s3 .ring b { font-size: 26px; line-height: 30px; color: var(--accent); font-weight: 700; }
  .s3 .ring span { font-size: 17px; line-height: 22px; }
  .s3 .itm { position: absolute; width: 280px; text-align: center; }
  .s3 .itm .ic { width: 68px; height: 68px; margin: 0 auto 26px; border-radius: 50%; background: linear-gradient(160deg, #6A2BD9, #4A1FA0); color: #fff; display: grid; place-items: center; box-shadow: 0 0 0 30px rgb(0 0 0 / .025), 0 10px 40px 26px rgb(0 0 0 / .06); }
  .s3 .itm .ic svg { width: 34px; height: 34px; }
  .s3 .itm h2 { margin: 0 0 6px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--accent); }
  .s3 .itm p { margin: 0 auto; width: 232px; font-size: 17px; line-height: 22.5px; color: var(--ink-2); }
  .s3 .i1 { top: 115px; inset-inline-start: 631px; } .s3 .i2 { top: 413px; inset-inline-start: 929px; }
  .s3 .ph1 { top: 72px; inset-inline-start: 930px; width: 278px; height: 278px; border-start-end-radius: 140px; }
  .s3 .ph2 { top: 370px; inset-inline-start: 632px; width: 278px; height: 278px; border-end-start-radius: 140px; }

  /* 4 النطاق */
  .s4 .lead { top: 198px; width: 540px; }
  .s4 .card { position: absolute; top: 338px; height: 420px; width: 261px; border-radius: 28px; background: #F2F2F2; padding: 36px 22px 0 26px; box-shadow: 0 10px 30px rgb(0 0 0 / .05); }
  .s4 .card .ic { width: 62px; height: 62px; border-radius: 50%; background: var(--accent); color: #fff; display: grid; place-items: center; box-shadow: 0 10px 24px rgb(0 0 0 / .14); }
  .s4 .card .ic svg { width: 32px; height: 32px; }
  .s4 .card h2 { margin: 61px 0 10px; font-size: 26px; line-height: 34px; font-weight: 400; }
  .s4 .card p { margin: 0; font-size: 19.5px; line-height: 25.5px; }
  .s4 .c1 { inset-inline-start: 77px; } .s4 .c2 { inset-inline-start: 349px; } .s4 .c4 { inset-inline-start: 943px; }
  .s4 .c3 { inset-inline-start: 622px; top: 280px; width: 309px; height: 480px; background: var(--accent); color: #fff; padding: 40px 50px 0 34px; padding-inline-start: 34px; padding-inline-end: 50px; box-shadow: none; }
  .s4 .c3 .ic { background: #F4F2F8; color: var(--accent); }
  .s4 .c3 h2 { margin-top: 50px; }

  /* 5 المخرجات */
  .s5 .ph { top: 0; inset-inline-start: 786px; width: 494px; height: 720px; border-start-start-radius: 190px 262px; }
  /* في العربية تُقلب الصورة أفقيًا حتى يبقى الجزء المغطّى باللوحة تحتها */
  html[dir="rtl"] .s5 .ph { transform: scaleX(-1); border-start-start-radius: 0; border-start-end-radius: 190px 262px; }
  .s5 .sub { top: 266px; }
  .s5 .lead { top: 321px; width: 600px; }
  .s5 .panel { position: absolute; top: 414px; inset-inline-start: 72px; width: 978px; height: 268px; border-start-start-radius: 64px; background: linear-gradient(170deg, #6429CF 0%, #5A25BA 55%, #4D1E9E 100%); box-shadow: 0 24px 50px rgb(0 0 0 / .12); }
  .s5 .dv { position: absolute; top: 46px; width: 205px; color: #fff; }
  .s5 .dv b { display: block; font-size: 40px; line-height: 50px; font-weight: 700; margin-bottom: 21px; }
  .s5 .dv p { margin: 0; font-size: 18px; line-height: 22.6px; }
  .s5 .d1 { inset-inline-start: 44px; } .s5 .d2 { inset-inline-start: 276px; } .s5 .d3 { inset-inline-start: 508px; } .s5 .d4 { inset-inline-start: 741px; }

  /* 6 أصحاب المصلحة */
  .s6 .lead { top: 255px; width: 1110px; }
  .s6 .ph { top: 358px; width: 256px; height: 305px; border-radius: 42px; }
  .s6 .ph1 { inset-inline-start: 364px; } .s6 .ph2 { inset-inline-start: 660px; }
  .s6 .who { position: absolute; top: 386px; width: 300px; }
  .s6 .who h2 { margin: 0; font-size: 31px; line-height: 40px; font-weight: 300; }
  .s6 .who i { display: block; font-size: 18px; line-height: 24px; color: var(--ink-2); margin-top: 1px; }
  .s6 .who .acc { display: flex; align-items: center; gap: 10px; margin-top: 70px; color: #6332B0; font-size: 21px; }
  .s6 .who .acc .soc { display: flex; gap: 6px; }
  .s6 .who .acc svg { width: 19px; height: 19px; color: #6332B0; }
  .s6 .who p { margin: 8px 0 0; font-size: 20px; line-height: 25.5px; color: var(--ink-2); }
  .s6 .w1 { inset-inline-start: 69px; width: 250px; text-align: end; } .s6 .w1 .acc { justify-content: flex-end; }
  .s6 .w2 { inset-inline-start: 961px; width: 255px; } .s6 .w2 .acc { flex-direction: row-reverse; justify-content: flex-end; }

  /* 7 المعالم */
  .s7 .lead { top: 187px; width: 990px; }
  .s7 .tl { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  html[dir="rtl"] .s7 .tl { transform: scaleX(-1); }
  .s7 .tl line { stroke: #6A2AE2; stroke-width: 1.3; stroke-dasharray: 6 4; }
  .s7 .tl circle, .s7 .tl path { fill: #6A2AE2; }
  .s7 .ms { position: absolute; width: 270px; }
  .s7 .ms b { display: block; font-size: 30px; line-height: 36px; font-weight: 700; color: #6429D1; margin: 0 0 14px 4px; margin-inline-start: 4px; margin-inline-end: 0; }
  .s7 .ms p { margin: 0; font-size: 20px; line-height: 25.5px; }
  .s7 .m1 { top: 316px; inset-inline-start: 112px; } .s7 .m2 { top: 506px; inset-inline-start: 379px; }
  .s7 .m3 { top: 316px; inset-inline-start: 664px; } .s7 .m4 { top: 506px; inset-inline-start: 939px; }

  /* 8 النهج */
  .s8 .wave { inset-inline-end: auto; inset-inline-start: 0; width: 480px; height: 345px; transform: scaleX(-1); }
  html[dir="rtl"] .s8 .wave { transform: none; }
  .s8 .ttl { top: 348px; }
  .s8 .lead { top: 536px; width: 500px; }
  .s8 .pl { position: absolute; inset-inline-start: 668px; width: 640px; height: 168px; border-start-start-radius: 84px; border-end-start-radius: 84px; background: #fff; box-shadow: 0 12px 40px rgb(0 0 0 / .09); padding: 30px 0 0 95px; padding-inline-start: 95px; padding-inline-end: 0; }
  .s8 .pl .ic { position: absolute; top: 41px; inset-inline-start: -42px; width: 86px; height: 86px; border-radius: 50%; background: #fff; color: var(--accent); display: grid; place-items: center; box-shadow: 0 8px 26px rgb(0 0 0 / .08); }
  .s8 .pl .ic svg { width: 40px; height: 40px; }
  .s8 .pl h2 { margin: 0 0 8px; font-size: 30px; line-height: 38px; font-weight: 700; }
  .s8 .pl p { margin: 0; font-size: 19.5px; line-height: 25.5px; width: 480px; }
  .s8 .q1 { top: 92px; } .s8 .q2 { top: 276px; } .s8 .q3 { top: 461px; }
  .s8 .q2 { background: linear-gradient(100deg, #6A2BD9 0%, #5A24BE 50%, #4E1FA1 100%); color: #fff; box-shadow: none; }
  .s8 .q2 .ic { background: linear-gradient(160deg, #6429CF, #4A1C9A); color: #fff; box-shadow: 0 8px 22px rgb(60 20 140 / .35); }

  /* 9 المخاطر */
  .s9 .bx { position: absolute; top: 275px; width: 540px; height: 400px; border-radius: 18px; padding: 34px 43px 0 37px; padding-inline-start: 37px; padding-inline-end: 43px; }
  .s9 .b1 { inset-inline-start: 77px; background: linear-gradient(150deg, #6429D3 0%, #5523B8 50%, #4C1F9E 100%); color: #fff; box-shadow: 0 24px 50px rgb(0 0 0 / .14); }
  .s9 .b2 { inset-inline-start: 655px; background: #fff; box-shadow: 0 10px 60px rgb(0 0 0 / .10); }
  .s9 .bx h2 { margin: 0 0 12px; font-size: 25px; line-height: 32px; font-weight: 700; }
  .s9 .b1 > p { width: 420px; }
  .s9 .bx > p { margin: 0 0 40px; font-size: 17px; line-height: 23px; opacity: .92; }
  .s9 .b2 > p { color: var(--ink-2); }
  .s9 .rw { position: relative; height: 55px; }
  .s9 .rw .lb { display: flex; justify-content: space-between; font-size: 20px; line-height: 26px; }
  .s9 .rw .tr { position: absolute; top: 31px; inset-inline-start: 0; inset-inline-end: 0; height: 4px; border-radius: 2px; background: rgb(255 255 255 / .25); }
  .s9 .rw .fl { height: 4px; border-radius: 2px; background: #fff; width: 0; }
  .s9 .b2 .rw .tr { background: #EEEEEE; } .s9 .b2 .rw .fl { background: #6429D1; }

  /* 10 الاعتمادات */
  .s10 .lead { top: 265px; width: 475px; }
  .s10 .chk { position: absolute; top: 138px; inset-inline-start: 723px; width: 487px; height: 207px; border: 2px solid var(--line); border-radius: 18px; margin: 0; padding: 22px 0 0 26px; padding-inline-start: 26px; padding-inline-end: 0; list-style: none; }
  .s10 .chk li { display: flex; align-items: center; gap: 13px; height: 40px; font-size: 20px; color: var(--ink-2); }
  .s10 .chk svg { width: 17px; height: 17px; color: var(--accent); flex: none; }
  .s10 .hr { position: absolute; top: 382px; inset-inline-start: 68px; width: 1148px; height: 1px; background: #DDDDDD; }
  .s10 .cd { position: absolute; top: 427px; width: 376px; height: 234px; border-radius: 18px; border: 2px solid var(--line); background: #fff; padding: 78px 20px 0 21px; padding-inline-start: 21px; padding-inline-end: 20px; }
  .s10 .cd .ic { position: absolute; top: 27px; inset-inline-end: 23px; width: 48px; height: 48px; color: var(--accent); }
  .s10 .cd h2 { margin: 0 0 18px; font-size: 25px; line-height: 32px; font-weight: 700; }
  .s10 .cd p { margin: 0; font-size: 17.5px; line-height: 22.5px; color: var(--ink-2); }
  .s10 .k1 { inset-inline-start: 69px; background: #6429D1; border-color: #6429D1; color: #fff; } .s10 .k1 .ic, .s10 .k1 p { color: #fff; }
  .s10 .k2 { inset-inline-start: 456px; } .s10 .k3 { inset-inline-start: 841px; }

  /* 11 التواصل */
  .s11 .lead { top: 245px; width: 990px; }
  .s11 .cc { position: absolute; top: 338px; height: 341px; border-radius: 22px; }
  .s11 .c3 { inset-inline-start: 790px; width: 436px; background: #6429D1; border: 1px solid #B9A6E6; color: #fff; padding-top: 47px; padding-inline-start: 86px; }
  .s11 .c2 { inset-inline-start: 395px; width: 426px; background: #fff; border: 1px solid #F0F0F0; padding-top: 47px; padding-inline-start: 79px; }
  .s11 .c1 { inset-inline-start: 77px; width: 343px; background: #fff; border: 1px solid #EDEDED; padding-top: 47px; padding-inline-start: 27px; }
  .s11 .cc b { display: block; height: 100px; font-size: 50px; line-height: 60px; font-weight: 400; color: #6429D1; }
  .s11 .c3 b { font-size: 82px; line-height: 80px; color: #fff; }
  .s11 .cc h2 { margin: 18px 0 8px; font-size: 25px; line-height: 32px; font-weight: 700; }
  .s11 .cc p { margin: 0; width: 280px; font-size: 18px; line-height: 22.6px; color: var(--ink-2); }
  .s11 .c3 p { color: #fff; width: 292px; }

  /* 12 الخطوات التالية */
  .s12 .side { position: absolute; top: 0; inset-inline-start: 0; width: 510px; height: 720px; background: #6429D1; }
  .s12 .ttl { color: #fff; }
  .s12 .lead { top: 340px; width: 400px; color: #fff; }
  .s12 .stp { position: absolute; inset-inline-start: 564px; width: 654px; height: 148px; border-bottom: 1px solid #E0E0E0; }
  .s12 .stp:last-of-type { border-bottom: 0; }
  .s12 .stp .n { position: absolute; top: 2px; inset-inline-start: 0; font-size: 58px; line-height: 70px; font-weight: 300; color: #6429D1; }
  .s12 .stp h2 { position: absolute; top: 0; inset-inline-start: 111px; margin: 0; font-size: 26px; line-height: 32px; font-weight: 400; color: #6429D1; }
  .s12 .stp p { position: absolute; top: -2px; inset-inline-start: 290px; width: 370px; margin: 0; font-size: 17px; line-height: 22.6px; color: var(--ink-2); }
  .s12 .r1 { top: 118px; } .s12 .r2 { top: 266px; } .s12 .r3 { top: 414px; }
  .s12 .r1 p { color: var(--ink-2); } .s12 .r2 p, .s12 .r3 p { color: #222; }
  .s12 .ph { top: 532px; inset-inline-start: 335px; width: 906px; height: 147px; border-radius: 22px; }"""

A = '/templates/freeform/%s/assets/' % KEY


def img(cls, name, alt):
    return '<img class="ph %s" src="%s%s.jpg" alt="%s">' % (cls, A, name, alt)


# 1 الغلاف
S1 = ('\n    <svg class="cover-wave" viewBox="0 0 1280 720" aria-hidden="true"><g>%s</g></svg>' % WAVE_CV
      + '\n    ' + LOGO + '<p class="logo-tx">' + T('LOGO', 'YOUR COMPANY<br>LOGO HERE', 'شعار شركتك<br>هنا') + '</p>'
      + '\n    <h1>' + T('C1', 'PROJECT', 'تقديم') + '<span>' + T('C2', 'INTRODUCTION', 'المشروع') + '</span></h1>'
      + '\n    <p class="kick">' + T('C3', 'PRESENTATION TEMPLATE', 'قالب عرض تقديمي') + '</p><div class="bar"></div>'
      + '\n    <p class="lead">' + P('C4', 'abcd') + '</p>'
      + '\n    <div class="pills"><p class="pill p1">' + T('C5', 'Edit Text Here', 'حرّر النص هنا') + '</p><p class="pill p2"><bdi dir="ltr">2040</bdi></p><p class="pill p3">' + CHEV + '</p></div>\n  ')

# 2 نظرة عامة
S2 = ('\n    ' + wave('w-strong')
      + '\n    <h1 class="ttl">' + T('T2', '<b>Project Overview</b><br>Presentation Slide', '<b>نظرة عامة على المشروع</b><br>شريحة عرض تقديمي') + '</h1>'
      + '\n    <p class="lead">' + T('L2', 'This is a sample text. Insert your desired text here.<br>You can add sample text. Insert your sample text here.', 'هذا نص توضيحي. أدخل النص المطلوب هنا.<br>يمكنك إضافة نص توضيحي. أدخل نصك التوضيحي هنا.') + '</p>'
      + '\n    ' + img('', 'overview', T('ALT2', 'Woman using a tablet', 'امرأة تستخدم جهازًا لوحيًا'))
      + '\n    <ul class="list">'
      + ''.join('<li><span>%s</span><span><bdi dir="ltr">0%d</bdi></span></li>' % (T('LI%d' % i, SEN[c][0].rstrip('.'), SEN[c][1].rstrip('.')), i) for i, c in zip(range(1, 5), 'abcd'))
      + '</ul>\n  ')

# 3 الأهداف
RING = '<div class="ring"><svg viewBox="0 0 146 146" aria-hidden="true"><circle cx="73" cy="73" r="67" fill="none" stroke="#EDEDED" stroke-width="10"/><circle class="arc" cx="73" cy="73" r="67" fill="none" stroke="#6429D1" stroke-width="10" stroke-linecap="round" transform="rotate(-90 73 73)"/></svg><div class="t"><b><bdi dir="ltr" class="pct"></bdi></b><span>%s</span></div></div>'


def s3item(n, icon):
    return ('<div class="itm i%d"><div class="ic">%s</div><h2>%s</h2><p>%s</p></div>' % (n, ICON[icon], T('H3%d' % n, *ETH), P('P3%d' % n, 'abc')))


S3 = ('\n    <h1 class="ttl">' + T('T3', '<b>Objectives<br>&amp; Success Criteria</b>', '<b>الأهداف<br>ومعايير النجاح</b>') + '</h1>'
      + '\n    <p class="sub">' + T('S3', *EYT2) + '</p>'
      + '\n    <p class="lead">' + P('L3', 'abcda') + '</p>'
      + '\n    <div class="rings">' + RING % T('R1', 'Add Text', 'أضف نصًا') + RING % T('R2', 'Add Text', 'أضف نصًا') + '</div>'
      + '\n    ' + s3item(1, 'gear') + img('ph1', 'objectives-1', T('ALT31', 'Team meeting with digital displays', 'اجتماع فريق مع شاشات رقمية'))
      + '\n    ' + img('ph2', 'objectives-2', T('ALT32', 'Meeting room with holographic display', 'غرفة اجتماعات بعرض رقمي')) + s3item(2, 'cart') + '\n  ')

# 4 النطاق


def card(n, icon):
    return '<div class="card c%d"><div class="ic">%s</div><h2>%s</h2><p>%s</p></div>' % (n, ICON[icon], T('H4%d' % n, *ETH), P('P4%d' % n, 'abcd' if n == 3 else 'abef'))


S4 = ('\n    ' + wave('w-soft')
      + '\n    <h1 class="ttl">' + T('T4', '<b>Project Scope</b> Slide', 'شريحة <b>نطاق المشروع</b>') + '</h1>'
      + '\n    <p class="lead">' + P('L4', 'abcd') + '</p>'
      + '\n    ' + card(1, 'bill') + card(2, 'piggy') + card(3, 'coins') + card(4, 'wallet') + '\n  ')

# 5 المخرجات
S5 = ('\n    ' + img('', 'deliverables', T('ALT5', 'Man working on a laptop in an office', 'رجل يعمل على حاسوب في مكتب'))
      + '\n    <h1 class="ttl">' + T('T5', '<b>Key<br>Deliverables</b> Slide', 'شريحة <b>المخرجات</b><br><b>الرئيسية</b>') + '</h1>'
      + '\n    <p class="sub">' + T('S5', *EYT) + '</p>'
      + '\n    <p class="lead">' + P('L5', 'abcda') + '</p>'
      + '\n    <div class="panel">' + ''.join('<div class="dv d%d"><b><bdi dir="ltr">0%d</bdi></b><p>%s</p></div>' % (i, i, P('P5%d' % i, 'abcd')) for i in range(1, 5)) + '</div>\n  ')

# 6 أصحاب المصلحة
SOC = '<span class="soc">' + ICON['ball'] + ICON['xx'] + ICON['insta'] + '</span>'


def who(n):
    acc = '<span><bdi dir="ltr">' + T('AC6%d' % n, '@youraccount', '@حسابك') + '</bdi></span>'
    return ('<div class="who w%d"><h2>%s</h2><i>%s</i><div class="acc">%s%s</div><p>%s</p></div>'
            % (n, T('H6%d' % n, *ETH), T('A6%d' % n, 'Add Text', 'أضف نصًا'), acc, SOC, P('P6%d' % n, 'abc')))


S6 = ('\n    ' + wave('w-soft w-low')
      + '\n    <h1 class="ttl">' + T('T6', '<b>Stakeholders<br>&amp; Roles</b> Slide', 'شريحة <b>أصحاب المصلحة</b><br><b>والأدوار</b>') + '</h1>'
      + '\n    <p class="lead">' + P('L6', 'abcadabca') + '</p>'
      + '\n    ' + who(1) + img('ph1', 'stakeholder-1', T('ALT61', 'Portrait of a businessman', 'صورة رجل أعمال'))
      + img('ph2', 'stakeholder-2', T('ALT62', 'Portrait of a businesswoman', 'صورة سيدة أعمال')) + who(2) + '\n  ')

# 7 المعالم
TL = ('<svg class="tl" viewBox="0 0 1280 720" aria-hidden="true">'
      '<line x1="82" y1="481" x2="1203" y2="481"/>'
      '<line x1="82" y1="481" x2="82" y2="322"/><path d="M82,316 l-3.5,8 h7z"/>'
      '<line x1="632" y1="481" x2="632" y2="322"/><path d="M632,316 l-3.5,8 h7z"/>'
      '<line x1="357" y1="481" x2="357" y2="640"/><path d="M357,647 l-3.5,-8 h7z"/>'
      '<line x1="918" y1="481" x2="918" y2="640"/><path d="M918,647 l-3.5,-8 h7z"/>'
      '<circle cx="82" cy="481" r="5"/><circle cx="357" cy="481" r="5"/><circle cx="632" cy="481" r="5"/><circle cx="918" cy="481" r="5"/></svg>')
S7 = ('\n    ' + wave('w-soft w-mid')
      + '\n    <h1 class="ttl">' + T('T7', '<b>Milestones</b> Slide', 'شريحة <b>المعالم الرئيسية</b>') + '</h1>'
      + '\n    <p class="lead">' + P('L7', 'abcadabc') + '</p>'
      + '\n    ' + TL
      + ''.join('<div class="ms m%d"><b><bdi dir="ltr">%s</bdi></b><p>%s</p></div>' % (i, y, P('P7%d' % i, 'abc')) for i, y in zip(range(1, 5), ('2026', '2028', '2030', '2032'))) + '\n  ')

# 8 النهج
S8 = ('\n    ' + wave('w-soft')
      + '\n    <h1 class="ttl">' + T('T8', '<b>Approach<br>&amp; Methodology</b>', '<b>النهج<br>والمنهجية</b>') + '</h1>'
      + '\n    <p class="lead">' + P('L8', 'abcadabc') + '</p>'
      + ''.join('\n    <div class="pl q%d"><div class="ic">%s</div><h2>%s</h2><p>%s</p></div>' % (i, ICON[ic_], T('H8%d' % i, *ETH), P('P8%d' % i, 'abcf')) for i, ic_ in zip(range(1, 4), ('flow', 'climb', 'store'))) + '\n  ')

# 9 المخاطر


def box(n):
    rows = ''.join('<div class="rw"><div class="lb"><span>%s</span><span><bdi dir="ltr" class="v"></bdi></span></div><div class="tr"><div class="fl"></div></div></div>'
                   % T('R9%d%d' % (n, i), SEN[c][0].rstrip('.'), SEN[c][1].rstrip('.')) for i, c in zip(range(1, 5), 'abcd'))
    return '<div class="bx b%d" data-side="%s"><h2>%s</h2><p>%s</p>%s</div>' % (n, 'left' if n == 1 else 'right', T('H9%d' % n, *ETH), P('P9%d' % n, 'abca'), rows)


S9 = ('\n    ' + wave('w-soft w-low')
      + '\n    <h1 class="ttl">' + T('T9', '<b>Risks &amp; Assumptions</b><br>Presentation Slide', '<b>المخاطر والافتراضات</b><br>شريحة عرض تقديمي') + '</h1>'
      + '\n    ' + box(1) + box(2) + '\n  ')

# 10 الاعتمادات
S10 = ('\n    <h1 class="ttl">' + T('T10', '<b>Dependencies<br>&amp; Constraints</b>', '<b>الاعتمادات<br>والقيود</b>') + '</h1>'
       + '\n    <p class="lead">' + P('L10', 'abcada') + '</p>'
       + '\n    <ul class="chk">' + ''.join('<li>%s<span>%s</span></li>' % (ICON['check'], T('K10%d' % i, en, ar)) for i, (en, ar) in enumerate([
           ('This is a sample text', 'هذا نص توضيحي'), ('Insert your desired text here.', 'أدخل النص المطلوب هنا.'),
           ('You can add sample text', 'يمكنك إضافة نص توضيحي'), ('Insert your sample text here', 'أدخل نصك التوضيحي هنا')], 1)) + '</ul>'
       + '\n    <div class="hr"></div>'
       + ''.join('\n    <div class="cd k%d"><div class="ic">%s</div><h2>%s</h2><p>%s</p></div>' % (i, ICON[ic_], T('H10%d' % i, *ETH), P('P10%d' % i, 'abcaf')) for i, ic_ in zip(range(1, 4), ('climb', 'store', 'flow'))) + '\n  ')

# 11 التواصل
S11 = ('\n    ' + wave('w-soft w-mid')
       + '\n    <h1 class="ttl">' + T('T11', '<b>Communication<br>&amp; Governance</b>', '<b>التواصل<br>والحوكمة</b>') + '</h1>'
       + '\n    <p class="lead">' + P('L11', 'abcadabc') + '</p>'
       + ''.join('\n    <div class="cc c%d"><b><bdi dir="ltr">%s</bdi></b><h2>%s</h2><p>%s</p></div>' % (i, v, T('H11%d' % i, *ETH), P('P11%d' % i, 'abcaf')) for i, v in ((3, '100%'), (2, '2040'), (1, '+8302'))) + '\n  ')

# 12 الخطوات التالية
S12 = ('\n    <div class="side"></div>'
       + '\n    <h1 class="ttl">' + T('T12', '<b>Next Steps<br>&amp; Immediate<br>Actions</b> Slide', 'شريحة <b>الخطوات</b><br><b>التالية والإجراءات</b><br><b>الفورية</b>') + '</h1>'
       + '\n    <p class="lead">' + P('L12', 'abcadabe') + '</p>'
       + ''.join('\n    <div class="stp r%d"><span class="n"><bdi dir="ltr">0%d</bdi></span><h2>%s</h2><p>%s</p></div>' % (i, i, T('H12%d' % i, *EYT2), P('P12%d' % i, 'abcad')) for i in range(1, 4))
       + '\n    ' + img('', 'next-steps', T('ALT12', 'Open-plan office with employees at desks', 'مكتب مفتوح وموظفون على مكاتبهم')) + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

JSON_BLOCKS = {
    'chart-data': {'rings': [75, 95]},
    'chart-data-2': {'left': [70, 50, 90, 80], 'right': [70, 50, 90, 80]},
}

EXTRA_SCRIPT = """  // حلقتا التقدّم في شريحة الأهداف من chart-data
  try {
    var rd = JSON.parse(document.getElementById('chart-data').textContent).rings || [];
    var C = 2 * Math.PI * 67;
    Array.prototype.forEach.call(document.querySelectorAll('.s3 .ring'), function (el, i) {
      var v = Math.max(0, Math.min(100, +rd[i] || 0));
      var arc = el.querySelector('.arc'); arc.setAttribute('stroke-dasharray', (C * v / 100).toFixed(1) + ' ' + C.toFixed(1));
      el.querySelector('.pct').textContent = v + '%';
    });
  } catch (e) {}
  // أشرطة المخاطر من chart-data-2
  try {
    var bd = JSON.parse(document.getElementById('chart-data-2').textContent);
    Array.prototype.forEach.call(document.querySelectorAll('.s9 .bx'), function (bx) {
      var vals = bd[bx.getAttribute('data-side')] || [];
      Array.prototype.forEach.call(bx.querySelectorAll('.rw'), function (rw, i) {
        var v = Math.max(0, Math.min(100, +vals[i] || 0));
        rw.querySelector('.fl').style.width = v + '%'; rw.querySelector('.v').textContent = v + '%';
      });
    });
  } catch (e) {}"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '🚀',
    'name': 'تقديم المشروع', 'nameEn': 'Project Introduction',
    'description': 'اثنتا عشرة شريحة لتقديم مشروع: نظرة عامة، الأهداف، النطاق، المخرجات، المعالم، المخاطر والخطوات التالية',
    'descriptionEn': 'Twelve slides to introduce a project: overview, objectives, scope, deliverables, milestones, risks, next steps',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'نظرة عامة على المشروع', 'titleEn': 'Project Overview'},
        {'title': 'الأهداف ومعايير النجاح', 'titleEn': 'Objectives & Success Criteria', 'needsData': True},
        {'title': 'نطاق المشروع', 'titleEn': 'Project Scope'},
        {'title': 'المخرجات الرئيسية', 'titleEn': 'Key Deliverables'},
        {'title': 'أصحاب المصلحة والأدوار', 'titleEn': 'Stakeholders & Roles'},
        {'title': 'المعالم الرئيسية', 'titleEn': 'Milestones', 'needsData': True},
        {'title': 'النهج والمنهجية', 'titleEn': 'Approach & Methodology'},
        {'title': 'المخاطر والافتراضات', 'titleEn': 'Risks & Assumptions', 'needsData': True},
        {'title': 'الاعتمادات والقيود', 'titleEn': 'Dependencies & Constraints'},
        {'title': 'التواصل والحوكمة', 'titleEn': 'Communication & Governance', 'needsData': True},
        {'title': 'الخطوات التالية والإجراءات الفورية', 'titleEn': 'Next Steps & Immediate Actions'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والخطوط الموجية وغيّر النصوص والأرقام فقط؛ نسب حلقتي الأهداف في كتلة chart-data ونسب أشرطة المخاطر في chart-data-2.',
}
