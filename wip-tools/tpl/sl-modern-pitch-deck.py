# -*- coding: utf-8 -*-
# نموذج «عرض استثماري حديث»: شريحة ختام واحدة بخلفية رمادية فاتحة، وأقواس زخرفية من أربع دوائر متقاطعة
# (منطقة تقاطعها تتبادل اللون بقاعدة evenodd)، وشعار عام، وشارة «شكرًا» بلون ليموني، وعنوان كبير وعنوان فرعي أخضر.
KEY = 'sl-modern-pitch-deck'
TITLE = {'ar': 'عرض استثماري حديث', 'en': 'Modern Pitch Deck'}
COMMENT = 'نموذج «عرض استثماري حديث»: شريحة ختام بخلفية #E7E8EA، أربع دوائر بنصف قطر 325px في SVG واحد بقاعدة evenodd تنعكس في العربية، شعار عام، شارة ليمونية، عنوان كبير بخط Public Sans وعنوان فرعي أخضر.'
VARS = '--ink: #000000; --accent: #BEF035; --green: #6B8A10; --bg: #E7E8EA; --arc: #D6D9DE;'
FONTS = {'ar': '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;500;700&display=swap" rel="stylesheet">',
         'en': '<link href="https://fonts.googleapis.com/css2?family=Public+Sans:wght@400;500;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'ar': "'IBM Plex Sans Arabic', 'Segoe UI', Tahoma, sans-serif", 'en': "'Public Sans', 'Segoe UI', Arial, sans-serif"}

LOGO = ('<svg viewBox="0 0 72 80" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M22 6C34 3 52 8 64 13c6 2 8 6 7 13l-2 26c-1 8-4 12-11 15C45 73 30 78 18 79 9 80 4 77 3 68L1 32c0-12 5-18 13-22zM19 21c11-2 27 0 38 4 3 1 4 4 3 8l-2 23c0 4-2 6-6 7-10 2-22 5-30 6-4 0-6-2-6-6L15 29c0-5 1-7 4-8z"/>'
        '<path d="M13.5 22.5 22 4.5M59.5 61 69 70.5" stroke="#E7E8EA" stroke-width="1.6"/></svg>')


def circle(cx, cy, r):  # دائرة كمسار مغلق حتى تُجمع الدوائر في مسار واحد بقاعدة evenodd
    return 'M%g %gA%g %g 0 1 0 %g %gA%g %g 0 1 0 %g %gZ' % (cx - r, cy, r, r, cx + r, cy, r, r, cx - r, cy)


ARCS = ''.join(circle(*c) for c in [(828, -7, 325), (988, -142, 325), (1220, 97, 325), (1303, -100, 325)])

STYLE = """  .frame p, .frame h1 { margin: 0; }
  html[dir="rtl"] .dec { transform: scaleX(-1); }
  .dec { position: absolute; inset: 0; width: 1280px; height: 720px; }
  .logo { position: absolute; top: 110px; inset-inline-start: 118px; width: 53px; height: 59px; color: #000; }
  .logo-t { position: absolute; top: 117px; inset-inline-start: 198px; font-size: 16px; line-height: 23px; letter-spacing: 2.9px; color: #111; font-weight: 500; }
  html[lang="ar"] .logo-t { letter-spacing: 0; font-size: 17px; }
  .tag { position: absolute; top: 307px; inset-inline-start: 99px; height: 48px; padding: 0 16px; border-radius: 6px; background: var(--accent); color: #000; font-size: 24.5px; line-height: 48px; font-weight: 700; letter-spacing: -0.3px; }
  html[lang="ar"] .tag { letter-spacing: 0; font-size: 24px; }
  .ttl { position: absolute; top: 369px; inset-inline-start: 112px; font-size: 87px; line-height: 103px; font-weight: 700; color: var(--ink); letter-spacing: -1.6px; word-spacing: -6px; white-space: nowrap; }
  html[lang="ar"] .ttl { letter-spacing: 0; word-spacing: 0; font-size: 84px; }
  .sub { position: absolute; top: 590px; inset-inline-start: 112px; font-size: 44.5px; line-height: 52px; color: var(--green); letter-spacing: -0.2px; white-space: nowrap; }
  html[lang="ar"] .sub { letter-spacing: 0; font-size: 38px; }"""

SLIDES = ['\n    <svg class="dec" viewBox="0 0 1280 720" aria-hidden="true"><path d="' + ARCS + '" fill="#D6D9DE" fill-rule="evenodd"/></svg>'
          + '\n    <div class="logo">' + LOGO + '</div><p class="logo-t">§LOGO§</p>'
          + '\n    <p class="tag">§TAG§</p>'
          + '\n    <h1 class="ttl">§TTL§</h1>'
          + '\n    <p class="sub">§SUB§</p>\n  ']

STR = {
    'en': {'LOGO': 'YOUR COMPANY<br>LOGO HERE', 'TAG': 'THANK YOU', 'TTL': 'BUILDING THE<br>FUTURE OF WELLNESS', 'SUB': 'Smarter, Healthier, Better You'},
    'ar': {'LOGO': 'شعار شركتك<br>هنا', 'TAG': 'شكرًا لكم', 'TTL': 'نبني مستقبل<br>الصحة والعافية', 'SUB': 'أذكى، أصحّ، نسخة أفضل منك'},
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🙏',
    'name': 'عرض استثماري حديث', 'nameEn': 'Modern Pitch Deck',
    'description': 'شريحة ختام بشارة «شكرًا» وعنوان كبير وعنوان فرعي وأقواس زخرفية متقاطعة',
    'descriptionEn': 'A closing slide with a “Thank you” tag, a large headline, a subtitle and interlocking decorative arcs',
    'sections': [{'title': 'شريحة الختام', 'titleEn': 'Thank You'}],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأقواس الزخرفية، وغيّر النصوص فقط.',
}
