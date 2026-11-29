# -*- coding: utf-8 -*-
# نموذج «منهج دلفي»: أربع شرائح بتدرّج أزرق-فيروزي (كحلي ← أزرق ← سماوي ← سماوي فاتح ← فيروزي):
# التعريف والمبادئ مع مخطط الخبراء حول الميسّر، خطوات العملية الخمس، جولات الإجماع المتكررة بأقماع، والنتائج والإجماع.
KEY = 'sl-delphi-method'
TITLE = {'ar': 'منهج دلفي', 'en': 'Delphi Method'}
COMMENT = 'نموذج «منهج دلفي»: شريحة تعريف بمبادئ أربعة ومخطط أربعة خبراء حول ميسّر العملية، شريحة خمس خطوات بدوائر متدرجة الألوان، شريحة جولات الإجماع بأقماع SVG ونقاط، وشريحة نتائج بحلقة نسبة الإجماع وترتيب الأولويات وأشرطة الاتفاق والتوصيات.'
VARS = ('--ink: #262626; --accent: #0473CD; --bg: #FFFFFF; --c1: #01427C; --c2: #0473CD; --c3: #209CF4; --c4: #0EB5D7; --c5: #0AAFA1; '
        '--head: #1F3864; --panel: #F2F2F2; --text: #3E3E3E; --rule: #D8D8D8; --line: #EDEDED;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Arabic:wght@400;500;600;700&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Noto Sans Arabic', 'Segoe UI', Tahoma, sans-serif", 'en': "'Noto Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-delphi-method/assets/'


def P(top, start, width=None, height=None):
    """موضع مطلق بإحداثيات الأصل (خصائص منطقية تنعكس في العربية)."""
    s = 'top:%spx;inset-inline-start:%spx' % (top, start)
    if width is not None: s += ';width:%spx' % width
    if height is not None: s += ';height:%spx' % height
    return ' style="%s"' % s


# أيقونات مصمتة/خطية بسيطة (24×24)
ICON = {
    'user': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 20c0-4.4 3.6-7 8-7s8 2.6 8 7z"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 4h12v8H7l-3 3v-3H2z"/><path d="M16 8h6v9h-2v3l-3-3h-7v-3h6z"/><circle cx="5.5" cy="8" r="1" fill="#12B3D9"/><circle cx="8" cy="8" r="1" fill="#12B3D9"/><circle cx="10.5" cy="8" r="1" fill="#12B3D9"/></svg>',
    'cycle': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 12a7 7 0 0 1 11.5-5.4"/><path d="M19 12a7 7 0 0 1-11.5 5.4"/><path d="M17 3v4h-4" /><path d="M7 21v-4h4"/></svg>',
    'group': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><circle cx="12" cy="7.5" r="3"/><circle cx="5.5" cy="9" r="2.3"/><circle cx="18.5" cy="9" r="2.3"/><path d="M6.5 18v-1.8c0-2.6 2.5-4.5 5.5-4.5s5.5 1.9 5.5 4.5V18z"/><path d="M1.5 17v-1.3c0-1.8 1.8-3.1 4-3.1.4 0 .8 0 1.1.1A5.6 5.6 0 0 0 5 16.2V17z"/><path d="M22.5 17v-1.3c0-1.8-1.8-3.1-4-3.1-.4 0-.8 0-1.1.1a5.6 5.6 0 0 1 1.6 4V17z"/></svg>',
    'question': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11" fill="#FFFFFF"/><path d="M9 9.2a3 3 0 1 1 4.2 2.8c-.8.4-1.2 1-1.2 1.8v.7" fill="none" stroke="#01427C" stroke-width="2.4" stroke-linecap="round"/><circle cx="12" cy="18" r="1.4" fill="#01427C"/></svg>',
    'msg': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 3h20v14H9l-5 4v-4H2z"/><circle cx="7.5" cy="10" r="1.4" fill="#209CF4"/><circle cx="12" cy="10" r="1.4" fill="#209CF4"/><circle cx="16.5" cy="10" r="1.4" fill="#209CF4"/></svg>',
    'bars': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="2" y="16" width="3.6" height="6"/><rect x="7.5" y="12" width="3.6" height="10"/><rect x="13" y="7" width="3.6" height="15"/><rect x="18.5" y="2" width="3.6" height="20"/></svg>',
    'target': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M19.5 9.5A8.5 8.5 0 1 1 14.5 4"/><path d="M15.6 10.8A4 4 0 1 1 13 8.2"/><circle cx="11.5" cy="12.5" r="1" fill="currentColor"/><path d="M11.5 12.5 19 5"/><path d="M17 3v4h4" stroke-width="2"/></svg>',
    'person': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><circle cx="12" cy="8.5" r="4"/><path d="M4 21v-2.5C4 15.5 7.5 14 12 14s8 1.5 8 4.5V21z"/></svg>',
    'bulb': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" aria-hidden="true"><path d="M9 16.5c0-2-3-3.5-3-7.5a6 6 0 0 1 12 0c0 4-3 5.5-3 7.5z"/><path d="M9.5 19h5 M10 21.5h4"/><path d="M12 1v1.5 M3.5 4.5l1 1 M20.5 4.5l-1 1 M1 10h1.5 M21.5 10H23 M3.5 15.5l1-1 M20.5 15.5l-1-1"/></svg>',
}

GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="dg-arr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#209CF4" stop-opacity="0"/><stop offset="1" stop-color="#209CF4"/></linearGradient>'
               '<linearGradient id="dg-arr2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7FD3EC" stop-opacity=".15"/><stop offset=".55" stop-color="#3EC0E2"/><stop offset="1" stop-color="#0EB5D7"/></linearGradient>'
               '<linearGradient id="dg-f1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A9D3FB"/><stop offset=".5" stop-color="#F5FAFF"/><stop offset="1" stop-color="#9FCBF7"/></linearGradient>'
               '<linearGradient id="dg-f1e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#B9DCFD"/><stop offset="1" stop-color="#A3CAF4"/></linearGradient>'
               '<linearGradient id="dg-f2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7ED8F2"/><stop offset=".5" stop-color="#F2FCFF"/><stop offset="1" stop-color="#6FD0EE"/></linearGradient>'
               '<linearGradient id="dg-f2e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#A3E4F6"/><stop offset="1" stop-color="#8ADBF2"/></linearGradient>'
               '<linearGradient id="dg-donut" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#0473CD"/><stop offset="1" stop-color="#0AAFA1"/></linearGradient>'
               + ''.join('<linearGradient id="sg%d" x1="0" x2="1"><stop offset="0" stop-color="%s" stop-opacity=".1"/><stop offset="1" stop-color="%s"/></linearGradient>' % (i, c, c) for i, c in enumerate(['#01427C', '#0473CD', '#209CF4', '#0EB5D7']))
               + '</defs>')

STYLE = """  .ttl { position: absolute; top: 40px; inset-inline-start: 64px; margin: 0; font-size: 41.5px; font-weight: 400; line-height: 54px; color: #0D0D0D; letter-spacing: -0.2px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 38px; font-weight: 500; }
  .panel { position: absolute; background: var(--panel); border-radius: 16px; }
  .ab { position: absolute; margin: 0; }
  .ico { display: grid; place-items: center; }
  .vr { position: absolute; width: 1px; background: var(--line); } .hr { position: absolute; height: 1px; background: var(--line); }
  /* 1) التعريف والمبادئ */
  .s1 .intro { top: 118px; inset-inline-start: 64px; width: 492px; height: 215px; }
  .s1 .intro p { position: absolute; inset: 0; margin: 0; padding: 0 46px; display: flex; align-items: center; justify-content: center; text-align: center; font-size: 18px; line-height: 25px; color: var(--ink); }
  .s1 .kp { top: 359px; inset-inline-start: 65px; font-size: 20px; font-weight: 700; line-height: 28px; color: var(--head); }
  .s1 .kprule { top: 395px; inset-inline-start: 64px; width: 492px; background: var(--rule); }
  .s1 .card { width: 492px; height: 108px; border-radius: 10px; }
  .s1 .pc { position: absolute; width: 62px; height: 62px; border-radius: 50%; color: #FFFFFF; }
  .s1 .pc svg { width: 26px; height: 26px; }
  .s1 .pt { font-size: 17px; line-height: 21px; color: var(--text); }
  .s1 .blob { position: absolute; top: 162px; inset-inline-start: 701px; width: 413px; height: 413px; border-radius: 50%; background: var(--panel); }
  .s1 .ring { position: absolute; width: 144px; height: 144px; border-radius: 50%; background: var(--panel); }
  .s1 .av { position: absolute; width: 104px; height: 104px; border-radius: 50%; object-fit: cover; }
  .s1 .arr { position: absolute; width: 50px; height: 50px; }
  .s1 .hub { position: absolute; top: 290px; inset-inline-start: 830px; width: 156px; height: 156px; border-radius: 50%; background: var(--c1); color: #FFFFFF; text-align: center; }
  .s1 .hub svg { position: absolute; top: 28px; inset-inline-start: 56px; width: 44px; height: 44px; }
  .s1 .hub b { position: absolute; top: 81px; inset-inline-start: 0; width: 156px; font-size: 17.5px; line-height: 24px; font-weight: 700; }
  .s1 .hub span { position: absolute; top: 106px; inset-inline-start: 0; width: 156px; font-size: 16px; line-height: 22px; }
  .s1 .ex { width: 180px; text-align: center; }
  .s1 .ex b { display: block; font-size: 18px; line-height: 26px; font-weight: 700; color: var(--ink); }
  .s1 .ex span { display: block; font-size: 16.5px; line-height: 24px; color: var(--text); }
  /* 2) خطوات العملية */
  .s2 .band { top: 137px; inset-inline-start: 64px; width: 1152px; height: 216px; }
  .s2 .st { position: absolute; top: 164px; width: 162px; height: 162px; border-radius: 50%; color: #FFFFFF; }
  .s2 .st .n { position: absolute; top: 33px; inset-inline-start: 0; width: 162px; text-align: center; font-size: 27px; font-weight: 700; line-height: 36px; }
  .s2 .st .sep { position: absolute; top: 80px; inset-inline-start: 20px; width: 122px; height: 1px; background: rgb(255 255 255 / .45); }
  .s2 .st svg { position: absolute; top: 98px; inset-inline-start: 59px; width: 44px; height: 44px; }
  .s2 .sa { position: absolute; top: 227px; width: 44px; height: 36px; }
  html[dir="rtl"] .s2 .sa, html[dir="rtl"] .s3 .flow, html[dir="rtl"] .s4 .donut { transform: scaleX(-1); }
  .s2 .sh { top: 441px; width: 220px; text-align: center; font-size: 19.5px; font-weight: 700; line-height: 25px; }
  .s2 .sx { top: 525px; width: 220px; text-align: center; font-size: 17.5px; line-height: 22px; color: var(--ink); }
  /* 3) جولات الإجماع */
  .s3 .no { top: 108px; font-size: 62px; font-weight: 700; line-height: 80px; letter-spacing: -1px; }
  .s3 .rn { top: 195px; font-size: 20px; font-weight: 700; line-height: 28px; color: var(--head); }
  .s3 .rd { top: 229px; font-size: 17.5px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .s3 .cv { position: absolute; top: 113px; width: 1px; height: 163px; background: var(--rule); }
  .s3 .flow { position: absolute; top: 260px; inset-inline-start: 60px; width: 1100px; height: 300px; }
  .s3 .tb { top: 557px; inset-inline-start: 64px; width: 1152px; height: 108px; background: var(--c4); border-radius: 12px; }
  .s3 .tt { top: 588px; width: 300px; font-size: 18px; line-height: 23px; color: #FFFFFF; }
  .s3 .tv { position: absolute; top: 576px; width: 1px; height: 70px; background: rgb(255 255 255 / .7); }
  /* 4) النتائج والإجماع */
  .s4 .card { position: absolute; background: #FFFFFF; border: 1px solid #E8E8E8; border-radius: 16px; }
  .s4 .donut { position: absolute; top: 151px; inset-inline-start: 111px; width: 212px; height: 212px; }
  .s4 .pct { top: 222px; inset-inline-start: 64px; width: 306px; text-align: center; font-size: 46px; font-weight: 700; line-height: 66px; color: var(--head); }
  .s4 .cl { top: 380px; inset-inline-start: 64px; width: 306px; text-align: center; font-size: 29px; font-weight: 700; line-height: 35px; color: var(--head); }
  .s4 .cx { inset-inline-start: 84px; width: 266px; text-align: center; font-size: 18px; line-height: 20px; color: var(--ink); }
  .s4 .ppl { position: absolute; top: 538px; inset-inline-start: 143px; display: flex; gap: 5px; }
  .s4 .ppl svg { width: 25px; height: 28px; }
  .s4 .ch { font-size: 20px; font-weight: 700; line-height: 28px; color: var(--head); }
  .s4 .crule { background: var(--rule); }
  .s4 .rk { position: absolute; width: 32px; height: 32px; border-radius: 50%; color: #FFFFFF; font-size: 16px; font-weight: 700; line-height: 32px; text-align: center; }
  .s4 .rl { font-size: 18px; line-height: 24px; color: var(--text); }
  .s4 .rv { width: 60px; text-align: end; font-size: 18px; font-weight: 700; line-height: 24px; color: var(--head); }
  .s4 .tl { font-size: 15px; line-height: 20px; color: var(--text); }
  .s4 .trk { position: absolute; width: 310px; height: 8px; background: var(--panel); }
  .s4 .trk i { position: absolute; top: 0; inset-inline-start: 0; height: 8px; width: 0; }
  .s4 .tv { width: 70px; text-align: end; font-size: 18px; font-weight: 700; line-height: 24px; }
  .s4 .bulb { position: absolute; top: 526px; inset-inline-start: 401px; width: 123px; height: 121px; border-radius: 8px; background: var(--c1); color: #FFFFFF; display: grid; place-items: center; }
  .s4 .bulb svg { width: 66px; height: 66px; }
  .s4 .li { position: absolute; margin: 0; display: flex; align-items: center; gap: 15px; font-size: 18px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .s4 .li b { flex: none; width: 23px; height: 23px; border-radius: 50%; background: var(--c5); color: #FFFFFF; font-size: 13px; line-height: 23px; text-align: center; }
  .s4 .rt { top: 549px; inset-inline-start: 955px; width: 232px; text-align: center; font-size: 20px; line-height: 23.5px; color: var(--ink); }"""


def s1():
    out = ('\n    <h1 class="ttl">§T1§</h1>'
           '<div class="panel intro"><p>§INTRO§</p></div>'
           '<h2 class="ab kp">§KP§</h2><div class="hr kprule"></div>'
           '<div class="panel card"%s></div><div class="panel card"%s></div>' % (P(419, 64), P(550, 64))
           + '<div class="vr"%s></div><div class="vr"%s></div>' % (P(438, 305, None, 71), P(568, 305, None, 71)))
    for i, (ic, col, x, y) in enumerate([('user', '#0A6BC6', 80, 442), ('chat', '#12B3D9', 321, 442), ('cycle', '#2196F3', 80, 572), ('group', '#0AAFA1', 321, 572)], 1):
        out += '<div class="pc ico" style="top:%dpx;inset-inline-start:%dpx;background:%s">%s</div>' % (y, x, col, ICON[ic])
        out += '<p class="ab pt"%s>§P%d§</p>' % (P(y + 10, x + 76, 150), i)
    out += '<div class="blob"></div>'
    for i, (cx, cy) in enumerate([(758, 222), (1057, 222), (758, 518), (1057, 518)], 1):
        out += '<div class="ring"%s></div>' % P(cy - 72, cx - 72)
        out += '<img class="av" src="%sexpert-%d.jpg" alt="§AV%d§"%s>' % (A, i, i, P(cy - 52, cx - 52))
    # الأسهم المائلة نحو الميسّر (اتجاهاتها متماثلة حول المركز فلا تحتاج عكسًا)
    for x, y, rot in [(795, 255, 45), (972, 255, 135), (795, 434, -45), (972, 434, -135)]:
        out += ('<svg class="arr" viewBox="0 0 50 50" style="top:%dpx;inset-inline-start:%dpx;transform:rotate(%ddeg)" aria-hidden="true">'
                '<path d="M2 20h30v-9l16 14-16 14v-9H2z" fill="url(#dg-arr)"/></svg>' % (y, x, rot))
    out += '<div class="hub">%s<b>§HUB§</b><span>§FAC§</span></div>' % ICON['person']
    for i, (cx, y) in enumerate([(671, 291), (1145, 291), (756, 590), (1058, 590)], 1):
        out += '<p class="ab ex"%s><b>§EX%d§</b><span>§SAMPLE§</span></p>' % (P(y, cx - 90), i)
    return out + '\n  '


STEP_COL = ['var(--c1)', 'var(--c2)', 'var(--c3)', 'var(--c4)', 'var(--c5)']
STEP_HEX = ['#01427C', '#0473CD', '#209CF4', '#0EB5D7', '#0AAFA1']


def s2():
    out = '\n    <h1 class="ttl">§T2§</h1><div class="panel band"></div>'
    icons = ['question', 'group', 'msg', 'bars', 'target']
    xs = [179, 410, 640, 870, 1101]
    for i, cx in enumerate(xs):
        out += ('<div class="st" style="inset-inline-start:%dpx;background:%s"><span class="n">0%d</span><span class="sep"></span>%s</div>'
                % (cx - 81, STEP_COL[i], i + 1, ICON[icons[i]]))
        if i < 4:
            out += ('<svg class="sa" viewBox="0 0 44 36" style="inset-inline-start:%dpx" aria-hidden="true">'
                    '<path d="M0 9h26V0l18 18-18 18v-9H0z" fill="url(#sg%d)"/></svg>' % (cx + 81, i))
        out += '<h2 class="ab sh" style="inset-inline-start:%dpx;color:%s">§H%d§</h2>' % (cx - 110, STEP_HEX[i] if i != 0 else '#153F65', i + 1)
        out += '<p class="ab sx" style="inset-inline-start:%dpx">§X§</p>' % (cx - 110)
        if i < 4:
            out += '<div class="vr"%s></div>' % P(420, [294, 525, 755, 986][i], None, 235)
    return out + '\n  '


DOTS1 = [(78, 359, 1), (130, 336, 5), (112, 376, 2), (175, 347, 4), (155, 375, 3), (217, 383, 1), (74, 416, 2), (136, 410, 1),
         (185, 398, 5), (103, 426, 5), (162, 436, 2), (203, 430, 4), (128, 452, 4), (92, 467, 3), (188, 472, 3), (139, 484, 1)]
DOTS2 = [(540, 370, 1), (573, 367, 5), (523, 396, 2), (573, 396, 3), (606, 393, 4), (546, 407, 4), (570, 422, 1), (531, 438, 5), (564, 451, 2), (601, 436, 3)]
DOTS3 = [(999, 390, 1), (980, 400, 5), (1014, 406, 2), (982, 421, 4), (1004, 427, 3)]


def s3():
    out = '\n    <h1 class="ttl">§T3§</h1>'
    for i, (x, col) in enumerate([(64, '#146FB8'), (460, '#12B3D9'), (857, '#0AAFA1')], 1):
        out += '<div class="cv"%s></div>' % P(113, x)
        out += '<p class="ab no" style="inset-inline-start:%dpx;color:%s"><bdi dir="ltr">0%d</bdi></p>' % (x + 21, col, i)
        out += '<h2 class="ab rn"%s>§RN%d§</h2>' % (P(195, x + 21), i)
        out += '<p class="ab rd"%s>§RD%d§</p>' % (P(229, x + 21), i)
    # الأقماع والنقاط بإحداثيات الأصل (viewBox بإزاحة 60,260)؛ تُعكس في العربية مع اتجاه التدفق
    dot = lambda pts: ''.join('<circle cx="%d" cy="%d" r="10" fill="%s"/>' % (x, y, STEP_HEX[c - 1]) for x, y, c in pts)
    out += ('<svg class="flow" viewBox="60 260 1100 300" aria-hidden="true">'
            '<path d="M190,276 L490,316 A25,95 0 0 1 490,506 L190,546 Z" fill="url(#dg-f1)"/>'
            '<ellipse cx="490" cy="411" rx="25" ry="95" fill="#D6EBFE"/>'
            '<ellipse cx="190" cy="411" rx="60" ry="135" fill="url(#dg-f1e)" stroke="#CFE6FD" stroke-width="5"/>'
            + dot(DOTS1) +
            '<path d="M590,316 L830,345 A20,63 0 0 1 830,471 L590,500 Z" fill="url(#dg-f2)"/>'
            '<ellipse cx="830" cy="408" rx="20" ry="63" fill="#C9F0FB"/>'
            '<ellipse cx="590" cy="408" rx="45" ry="92" fill="url(#dg-f2e)" stroke="#C3EFFA" stroke-width="4"/>'
            + dot(DOTS2) +
            '<path d="M495,400 h30 v-10 l20,20 -20,20 v-10 h-30z" fill="url(#dg-arr2)"/>'
            '<circle cx="997" cy="409" r="103" fill="none" stroke="#F2F2F2" stroke-width="74"/>'
            + dot(DOTS3) + '<path d="M838,398 h36 v-12 l20,22 -20,22 v-12 h-36z" fill="url(#dg-arr2)"/></svg>')
    out += '<div class="ab tb"></div>'
    for i, x in enumerate([64, 460, 857], 1):
        out += '<p class="ab tt"%s>§TT§</p>' % P(588, x + 21)
    out += '<div class="tv"%s></div><div class="tv"%s></div>' % (P(576, 460), P(576, 857))
    return out + '\n  '


def s4():
    out = ('\n    <h1 class="ttl">§T4§</h1>'
           '<div class="card"%s></div><div class="card"%s></div><div class="card"%s></div>' % (P(118, 64, 306, 552), P(118, 382, 410, 322), P(118, 805, 411, 322))
           + '<div class="panel"%s></div>' % P(455, 382, 834, 215)
           + '<svg class="donut" viewBox="0 0 212 212" aria-hidden="true"><circle cx="106" cy="106" r="95" fill="none" stroke="#F2F2F2" stroke-width="20"/>'
             '<circle id="donut-arc" cx="106" cy="106" r="95" fill="none" stroke="url(#dg-donut)" stroke-width="20" transform="rotate(-90 106 106)"/></svg>'
           + '<p class="ab pct"><bdi dir="ltr">82%</bdi></p>'
           + '<h2 class="ab cl">§CL1§<br>§CL2§</h2>'
           + '<p class="ab cx"%s>§CX1§</p>' % P(466, 84)
           + '<div class="ppl">' + ''.join('<svg viewBox="0 0 25 28" aria-hidden="true"><circle cx="12.5" cy="7" r="6" fill="%s"/><path d="M1 28v-6c0-4 5-7 11.5-7S24 18 24 22v6z" fill="%s"/></svg>' % (c, c) for c in STEP_HEX) + '</div>'
           + '<p class="ab cx"%s>§CX2§</p>' % P(596, 84))
    # ترتيب الأولويات
    out += '<h2 class="ab ch"%s>§PR§</h2><div class="hr crule"%s></div>' % (P(131, 401), P(168, 401, 372))
    for i, (y, v) in enumerate([(201, '4.6'), (249, '4.2'), (297, '3.8'), (348, '3.5'), (397, '3.1')]):
        out += '<span class="rk" style="top:%dpx;inset-inline-start:401px;background:%s">%d</span>' % (y - 16, STEP_HEX[i], i + 1)
        out += '<p class="ab rl"%s>§PH§</p>' % P(y - 13, 451)
        out += '<p class="ab rv"%s><bdi dir="ltr">%s</bdi></p>' % (P(y - 11, 712), v)
        if i < 4:
            out += '<div class="hr"%s></div>' % P([226, 275, 323, 371][i], 451, 322)
    # الاتفاق حسب الموضوع
    out += '<h2 class="ab ch"%s>§AG§</h2><div class="hr crule"%s></div>' % (P(131, 825), P(168, 825, 372))
    for i, (ly, by, py) in enumerate([(181, 212, 193), (248, 278, 259), (307, 337, 318), (368, 398, 379)]):
        out += '<p class="ab tl"%s>§TP%d§</p>' % (P(ly, 825), i + 1)
        out += '<div class="trk"%s><i data-bar="%d" style="background:%s"></i></div>' % (P(by, 826), i, STEP_HEX[i])
        out += '<p class="ab tv" style="top:%dpx;inset-inline-start:1127px;color:%s"><bdi dir="ltr">92%%</bdi></p>' % (py, STEP_HEX[i])
        out += '<div class="hr"%s></div>' % P([236, 298, 358, 418][i], 825, 372)
    # التوصيات النهائية
    out += '<h2 class="ab ch"%s>§FR§</h2><div class="hr crule"%s></div>' % (P(469, 401), P(506, 401, 796))
    out += '<div class="bulb">%s</div>' % ICON['bulb']
    for i, y in enumerate([540, 571, 602, 632]):
        out += '<p class="li"%s><b>%d</b><span>§L%d§</span></p>' % (P(y - 12, 548), i + 1, i + 1)
    out += '<p class="ab rt">§RT§</p>'
    return out + '\n  '


SLIDES = [s1(), s2(), s3(), s4()]

JSON_BLOCKS = {'chart-data': {'consensus': 82, 'agreementBars': [64, 64, 64, 64]}}

EXTRA_SCRIPT = """  // حلقة نسبة الإجماع وأشرطة الاتفاق من كتلة chart-data (عرض الشريط نسبة من المسار)
  var CD = JSON.parse(document.getElementById('chart-data').textContent);
  var arc = document.getElementById('donut-arc'), C = 2 * Math.PI * 95;
  arc.setAttribute('stroke-dasharray', (C * CD.consensus / 100).toFixed(1) + ' ' + C.toFixed(1));
  Array.prototype.forEach.call(document.querySelectorAll('[data-bar]'), function (el) { el.style.width = (CD.agreementBars[+el.getAttribute('data-bar')] || 0) + '%'; });"""

EN = {
    'T1': 'Delphi Method PowerPoint Template',
    'INTRO': 'The Delphi Method is a structured communication process used to gather expert opinions and build consensus through multiple rounds of feedback.',
    'KP': 'Key Principles', 'P1': 'Anonymous<br>Expert Input', 'P2': 'Controlled<br>Feedback', 'P3': 'Iterative<br>Rounds', 'P4': 'Consensus<br>Building',
    'HUB': 'Delphi Process', 'FAC': 'Facilitator', 'SAMPLE': 'Sample text',
    'EX1': 'Expert 01', 'EX2': 'Expert 02', 'EX3': 'Expert 03', 'EX4': 'Expert 04',
    'AV1': 'Male expert avatar', 'AV2': 'Female expert avatar', 'AV3': 'Male expert avatar with glasses', 'AV4': 'Female expert avatar in a blazer',
    'T2': 'Delphi Method Process', 'H1': 'Define the<br>Question', 'H2': 'Select Expert<br>Panel', 'H3': 'Collect<br>Responses',
    'H4': 'Analyze &amp; Share<br>Feedback', 'H5': 'Repeat Until<br>Consensus', 'X': 'This is a sample text.<br>Insert your desired<br>text here.',
    'T3': 'Iterative Consensus Rounds', 'RN1': 'Round 1', 'RN2': 'Round 2', 'RN3': 'Round 3',
    'RD1': 'Independent expert opinions', 'RD2': 'Aggregated feedback + revised responses', 'RD3': 'Convergence toward consensus',
    'TT': 'This is a sample text. Insert your desired text here.',
    'T4': 'Delphi Results &amp; Consensus', 'CL1': 'Consensus', 'CL2': 'Level', 'CX1': 'Insert your desired<br>text here.',
    'CX2': 'This is a sample text. Insert your desired text here.', 'PR': 'Priority Rankings', 'PH': 'Placeholder',
    'AG': 'Agreement by Topic', 'TP1': 'Strategic Direction', 'TP2': 'Resource Allocation', 'TP3': 'Risk Management', 'TP4': 'Technology Adoption',
    'FR': 'Final Recommendations', 'L1': 'Insert your desired text here.', 'L2': 'This is a sample text.', 'L3': 'Insert your desired text here.', 'L4': 'This is a sample text.',
    'RT': 'This is a sample text. Insert your desired text here.',
}
AR = {
    'T1': 'قالب منهج دلفي',
    'INTRO': 'منهج دلفي عملية تواصل منظّمة تُستخدم لجمع آراء الخبراء وبناء الإجماع عبر جولات متعددة من التغذية الراجعة.',
    'KP': 'المبادئ الأساسية', 'P1': 'مدخلات خبراء<br>دون كشف الهوية', 'P2': 'تغذية راجعة<br>مضبوطة', 'P3': 'جولات<br>متكررة', 'P4': 'بناء<br>الإجماع',
    'HUB': 'عملية دلفي', 'FAC': 'الميسّر', 'SAMPLE': 'نص توضيحي',
    'EX1': 'الخبير 01', 'EX2': 'الخبير 02', 'EX3': 'الخبير 03', 'EX4': 'الخبير 04',
    'AV1': 'صورة رمزية لخبير', 'AV2': 'صورة رمزية لخبيرة', 'AV3': 'صورة رمزية لخبير بنظارة', 'AV4': 'صورة رمزية لخبيرة بسترة',
    'T2': 'مراحل منهج دلفي', 'H1': 'تحديد<br>السؤال', 'H2': 'اختيار فريق<br>الخبراء', 'H3': 'جمع<br>الإجابات',
    'H4': 'تحليل التغذية<br>الراجعة ومشاركتها', 'H5': 'التكرار حتى<br>الإجماع', 'X': 'هذا نص توضيحي.<br>أضف النص المطلوب<br>هنا.',
    'T3': 'جولات الإجماع المتكررة', 'RN1': 'الجولة 1', 'RN2': 'الجولة 2', 'RN3': 'الجولة 3',
    'RD1': 'آراء مستقلة للخبراء', 'RD2': 'تغذية راجعة مجمّعة + إجابات منقّحة', 'RD3': 'التقارب نحو الإجماع',
    'TT': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
    'T4': 'نتائج دلفي والإجماع', 'CL1': 'مستوى', 'CL2': 'الإجماع', 'CX1': 'أضف النص المطلوب<br>هنا.',
    'CX2': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'PR': 'ترتيب الأولويات', 'PH': 'عنوان نائب',
    'AG': 'الاتفاق حسب الموضوع', 'TP1': 'التوجه الاستراتيجي', 'TP2': 'توزيع الموارد', 'TP3': 'إدارة المخاطر', 'TP4': 'تبنّي التقنية',
    'FR': 'التوصيات النهائية', 'L1': 'أضف النص المطلوب هنا.', 'L2': 'هذا نص توضيحي.', 'L3': 'أضف النص المطلوب هنا.', 'L4': 'هذا نص توضيحي.',
    'RT': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
}
STR = {'ar': AR, 'en': EN}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🔮',
    'name': 'منهج دلفي', 'nameEn': 'Delphi Method',
    'description': 'أربع شرائح لمنهج دلفي: التعريف والمبادئ والخبراء، مراحل العملية، جولات الإجماع، والنتائج والتوصيات',
    'descriptionEn': 'Four Delphi Method slides: definition, principles and experts, process, consensus rounds, results',
    'sections': [
        {'title': 'تعريف منهج دلفي ومبادئه', 'titleEn': 'Delphi Method Overview'},
        {'title': 'مراحل منهج دلفي', 'titleEn': 'Delphi Method Process'},
        {'title': 'جولات الإجماع المتكررة', 'titleEn': 'Iterative Consensus Rounds'},
        {'title': 'نتائج دلفي والإجماع', 'titleEn': 'Delphi Results & Consensus', 'needsData': True},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وغيّر النصوص والأرقام فقط؛ نسبة الإجماع في الحلقة وأطوال أشرطة الاتفاق تُقرأ من كتلة chart-data (consensus وagreementBars) فعدّلها مع النصوص الظاهرة.',
}
