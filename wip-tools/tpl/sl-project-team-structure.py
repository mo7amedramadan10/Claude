# -*- coding: utf-8 -*-
# نموذج «هيكل فريق المشروع»: ثلاث شرائح لهيكل تنظيمي بصور شخصية سداسية وأشرطة أسماء ملوّنة لكل فريق.
KEY = 'sl-project-team-structure'
TITLE = {'ar': 'هيكل فريق المشروع', 'en': 'Project Team Structure'}
COMMENT = 'نموذج «هيكل فريق المشروع»: قائد أعلى بصورة سداسية وسقف ملوّن، ثم فرق ملوّنة (بنفسجي، أخضر مزرق، أحمر، برتقالي) بأشرطة أسماء وخطوط وصل؛ الشريحة الثالثة صفوف أدوار بنص جانبي.'
VARS = ('--ink: #000000; --ink-2: #333333; --accent: #3F71E0; --blue: #3F71E0; --purple: #9257A7; --teal: #20967C; --red: #AA3126; '
        '--orange: #DB8200; --line: #262626; --bg: #FFFFFF; --ga: 90deg;')
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

STYLE = """  .frame p, .frame h1 { margin: 0; }
  html[dir="rtl"] { --ga: 270deg; }
  .ttl { position: absolute; top: 41px; inset-inline-start: 64px; font-size: 42px; line-height: 46px; font-weight: 400; color: var(--ink); white-space: nowrap; letter-spacing: -.2px; }
  html[lang="ar"] .ttl { font-weight: 500; top: 36px; }
  .band { position: absolute; inset-inline-start: 47px; width: 1186px; border-radius: 12px; background: linear-gradient(var(--ga), #F3EBF6 0%, #E4E8EF 20%, #CFE8E2 42%, #E8E8E4 62%, #F6E9E6 78%, #FEF8EC 100%); }
  .row { position: absolute; inset-inline-start: 47px; width: 1186px; border-radius: 10px; background: #F7F7F7; }
  svg.wires { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] svg.wires { transform: scaleX(-1); }
  .wires path { fill: none; stroke: var(--line); stroke-width: 1.3; }
  .wires circle { fill: var(--line); }
  .wires circle.p { fill: #442551; }
  /* الوحدة: سداسي بصورة وإطار أبيض وسقف ملوّن خلفه */
  .hx { position: absolute; }
  .hx svg { position: absolute; top: -30px; inset-inline-start: -30px; overflow: visible; }
  html[dir="rtl"] .hx svg { transform: scaleX(-1); }
  .hx img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; display: block; clip-path: polygon(50% 0, 100% 25%, 100% 75%, 50% 100%, 0 75%, 0 25%); }
  .bar { position: absolute; display: flex; align-items: center; padding-inline-start: 10px; color: #fff; font-weight: 700; white-space: nowrap; }
  .bar, .ph { font-size: var(--fs); }
  html[lang="ar"] .bar, html[lang="ar"] .ph { font-size: calc(var(--fs) * 1.12); }
  .ph { position: absolute; font-weight: 700; color: var(--ink); white-space: nowrap; line-height: 1; transform: translateY(-50%); }
  .rt { position: absolute; inset-inline-start: 70px; width: 120px; font-size: 18.5px; line-height: 22.5px; color: var(--ink-2); }"""

A = '/templates/freeform/' + KEY + '/assets/'


def hexpts(w, h, dx=0, dy=0):
    return ' '.join('%.1f,%.1f' % (x + dx, y + dy) for x, y in ((w / 2, 0), (w, h / 4), (w, h * 3 / 4), (w / 2, h), (0, h * 3 / 4), (0, h / 4)))


def unit(x, y, w, dx, dy, roof, img, border=3.5):
    """سداسي بصورة: x,y,w موضع الصورة السداسية، dx,dy إزاحة السقف الملوّن خلفها."""
    h = round(w * 1.1547)
    return ('<div class="hx" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">'
            '<svg width="%d" height="%d" viewBox="-30 -30 %d %d" aria-hidden="true"><polygon points="%s" fill="%s"/>'
            '<polygon points="%s" fill="#fff" stroke="#fff" stroke-width="%.1f" stroke-linejoin="miter"/></svg>'
            '<img src="%s%s.jpg" alt="§ALT§"></div>'
            % (y, x, w, h, w + 60, h + 60, w + 60, h + 60, hexpts(w, h, dx, dy), roof, hexpts(w, h), border * 2, A, img))


def bar(x, y, w, h, bg, fs, color='#fff', pad=10):
    return ('<div class="bar" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx;background:%s;--fs:%spx;color:%s;padding-inline-start:%dpx">§NAME§</div>'
            % (y, x, w, h, bg, fs, color, pad))


def ph(x, cy, fs):
    return '<p class="ph" style="top:%dpx;inset-inline-start:%dpx;--fs:%spx">§PH§</p>' % (cy, x, fs)


def g(a, b):
    return 'linear-gradient(var(--ga), %s, %s)' % (a, b)


def wires(paths, dots, pdots=()):
    return ('<svg class="wires" viewBox="0 0 1280 720" aria-hidden="true">' + ''.join('<path d="%s"/>' % p for p in paths)
            + ''.join('<circle cx="%d" cy="%d" r="4.5"/>' % d for d in dots)
            + ''.join('<circle class="p" cx="%d" cy="%d" r="4.5"/>' % d for d in pdots) + '</svg>')


TTL = '<h1 class="ttl">§TTL§</h1>'

# ----- الشريحة 1: قائد + ثلاثة فرق + أعضاء بلا صور -----
S1 = ('\n    ' + TTL + '<i class="band" style="top:361px;height:109px"></i>\n    '
      + wires(['M570,268 L522,305 L413,305 L351,348', 'M640,306 V332', 'M712,268 L760,305 L869,305 L931,348',
               'M304,469 V484 M181,484 H427 M181,484 V500 M427,484 V500', 'M644,469 V608 M644,526 H666 M644,608 H666', 'M985,469 V526 H1008'],
              [(351, 348), (640, 332), (931, 348), (666, 526), (666, 608), (1008, 526)], [(181, 500), (427, 500)])
      + '\n    ' + unit(570, 140, 144, 12, -14, '#3F6FE0', 'p-a', 4) + bar(720, 166, 197, 35, '#3F71E0', 21, pad=13) + ph(733, 221, 17)
      + '\n    ' + unit(258, 364, 91, -7, -9, '#1E9D80', 'p-b') + bar(352, 402, 152, 31, g('#22A084', '#20967C'), 16.5) + ph(362, 448, 14)
      + '\n    ' + unit(600, 365, 90, -8, -9, '#B0362B', 'p-c') + bar(692, 402, 152, 31, g('#A43C2F', '#A9372A'), 16.5) + ph(703, 448, 14)
      + '\n    ' + unit(939, 364, 91, -7, -9, '#EF9100', 'p-d') + bar(1033, 402, 154, 31, g('#E08400', '#D07A02'), 16.5) + ph(1044, 448, 14)
      + '\n    ' + bar(93, 511, 154, 30, g('#1A806A', '#20AD8B'), 16, pad=8) + ph(101, 557, 13.8)
      + bar(351, 511, 154, 30, g('#21AA8E', '#19816A'), 16, pad=8) + ph(359, 557, 13.8)
      + bar(351, 593, 154, 30, g('#21AA8E', '#19816A'), 16, pad=8) + ph(359, 639, 13.8)
      + bar(692, 511, 154, 30, g('#E57F7A', '#BD3A26'), 16, pad=8) + ph(700, 557, 13.8)
      + bar(692, 593, 154, 30, g('#E57F7A', '#BD3A26'), 16, pad=8) + ph(700, 639, 13.8)
      + bar(1032, 511, 154, 30, g('#B87100', '#F99500'), 16, pad=8) + ph(1040, 557, 13.8) + '\n  ')


# ----- الشريحة 2: قائد + أربعة فرق بعضوين لكل فريق -----
def team2(hx, roofdx, roof, col_a, col_b, img, bx, bw, vx, small, sroof, sa, sb, stext):
    out = unit(hx, 333, 92, roofdx, -10, roof, img) + bar(bx, 370, bw, 28, g(col_a, col_b), 16) + ph(bx + 10, 412, 14)
    for i, (y, by, pcy) in enumerate(((490, 514, 555), (585, 609, 650))):
        sx = vx + 33
        out += unit(sx, y, 64, 6, -9, sroof, small[i], 3) + bar(sx + 67, by, 119, 28, g(sa, sb), 16, stext, 6) + ph(sx + 71, pcy, 14)
    return out


S2 = ('\n    ' + TTL + '<i class="band" style="top:306px;height:149px"></i>\n    '
      + wires(['M475,241 L430,270 L205,270 L126,318', 'M497,262 L441,328', 'M583,262 L667,328', 'M608,241 L660,270 L908,270 L995,318',
               'M109,437 V618 M109,523 H132 M109,618 H132', 'M406,437 V618 M406,523 H429 M406,618 H429',
               'M710,437 V618 M710,523 H732 M710,618 H732', 'M1015,437 V618 M1015,523 H1036 M1015,618 H1036'],
              [(126, 318), (441, 328), (667, 328), (995, 318), (132, 523), (132, 618), (429, 523), (429, 618), (732, 523), (732, 618), (1036, 523), (1036, 618)])
      + '\n    ' + unit(475, 121, 134, 11, -14, '#3F6FE0', 'p-a', 4) + bar(613, 145, 192, 33, '#3F71E0', 21, pad=15) + ph(628, 197, 17)
      + '\n    ' + team2(63, 8, '#A15BB6', '#9459A8', '#9257A7', 'p-b', 155, 125, 109, ('p-g', 'p-h'), '#DCC0E6', '#D9BDE3', '#CF9FD9', '#5B2C6F')
      + '\n    ' + team2(361, 5, '#22A587', '#21987D', '#18997B', 'p-e', 453, 123, 406, ('p-i', 'p-j'), '#A4EADD', '#93E5D7', '#61E2C6', '#17614F')
      + '\n    ' + team2(667, -7, '#B5352A', '#AA3126', '#AB3124', 'p-c', 757, 124, 710, ('p-k', 'p-l'), '#F0B0A8', '#E7A39A', '#E28178', '#7A2A20')
      + '\n    ' + team2(969, -4, '#F09A16', '#D88207', '#DB8300', 'p-f', 1060, 126, 1015, ('p-m', 'p-n'), '#FFD59A', '#FFCC8A', '#FFC061', '#7A4A00')
      + '\n  ')

# ----- الشريحة 3: قائد + ثلاثة صفوف أدوار بأربعة أعمدة -----
COLS = [(206, '#A665B8', '#9459A8', '#9256AC'), (467, '#22A889', '#20987C', '#129778'), (733, '#B83A2F', '#A73123', '#A73123'), (1000, '#EE9A2A', '#DB7F04', '#CC8B13')]
ROWS = [(314, ('p-b', 'p-e', 'p-m', 'p-g')), (448, ('p-c', 'p-p', 'p-q', 'p-f')), (581, ('p-l', 'p-r', 'p-n', 'p-j'))]


def row3(y, imgs):
    out = ''
    for (x, roof, ca, cb), img in zip(COLS, imgs):
        out += unit(x, y, 79, 6, -9, roof, img, 3) + bar(x + 81, y + 33, 113, 26, g(ca, cb), 15, pad=9) + ph(x + 90, y + 74, 13.5)
    return out


S3 = ('\n    ' + TTL + '<i class="row" style="top:295px;height:120px"></i><i class="band" style="top:429px;height:119px;border-radius:10px"></i><i class="row" style="top:562px;height:120px"></i>\n    '
      + wires(['M550,240 L520,257 L333,257 L268,298', 'M575,255 L532,306', 'M657,255 L720,306', 'M682,240 L715,257 L922,257 L994,299'],
              [(268, 298), (532, 306), (720, 306), (994, 299)])
      + '\n    ' + unit(551, 116, 133, 11, -14, '#3F6FE0', 'p-d', 4) + bar(694, 140, 186, 34, '#3F71E0', 21, pad=10) + ph(704, 192, 17)
      + '\n    ' + ''.join('<p class="rt" style="top:%dpx">§ROW§</p>' % (y + 4) for y, _ in ROWS)
      + '\n    ' + ''.join(row3(y, imgs) + '\n    ' for y, imgs in ROWS) + '\n  ')

SLIDES = [S1, S2, S3]

STR = {
    'ar': {'TTL': 'قالب هيكل فريق المشروع', 'NAME': 'الاسم', 'PH': 'عنوان نائب', 'ALT': 'صورة شخصية لعضو في الفريق', 'ROW': 'أدخل النص المطلوب هنا.'},
    'en': {'TTL': 'Project Team Structure PowerPoint Template', 'NAME': 'Name', 'PH': 'Placeholder', 'ALT': 'Team member portrait', 'ROW': 'Insert your desired text here.'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'projects', 'icon': '👥',
    'name': 'هيكل فريق المشروع', 'nameEn': 'Project Team Structure',
    'description': 'ثلاث شرائح لهيكل فريق المشروع: قائد وفرق ملوّنة بأعضائها، ثم صفوف أدوار بصور شخصية سداسية',
    'descriptionEn': 'Three project team org-chart slides: a lead, color-coded teams and members, then role rows with hexagon photos',
    'sections': [
        {'title': 'القائد وثلاثة فرق', 'titleEn': 'Lead and Three Teams'},
        {'title': 'القائد وأربعة فرق بأعضائها', 'titleEn': 'Lead and Four Teams with Members'},
        {'title': 'القائد وصفوف الأدوار', 'titleEn': 'Lead and Role Rows'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط وألوان الفرق والصور السداسية وخطوط الوصل، وغيّر الأسماء والمسميات والنصوص فقط.',
}

# الصور الفريدة: (الاسم، رقم الشريحة، x، y، العرض) — تُقصّ بارتفاع العرض × 1.1547
CROPS = [('p-a', 1, 570, 140, 144), ('p-b', 2, 63, 333, 92), ('p-c', 1, 600, 365, 90), ('p-d', 3, 551, 116, 133), ('p-e', 2, 362, 333, 90),
         ('p-f', 2, 969, 333, 89), ('p-g', 3, 1000, 314, 79), ('p-h', 2, 142, 585, 64), ('p-i', 2, 440, 490, 64), ('p-j', 3, 1000, 581, 79),
         ('p-k', 2, 744, 490, 63), ('p-l', 3, 206, 581, 79), ('p-m', 3, 733, 314, 79), ('p-n', 3, 733, 581, 79), ('p-p', 3, 467, 448, 79),
         ('p-q', 3, 733, 448, 79), ('p-r', 3, 467, 581, 79)]
