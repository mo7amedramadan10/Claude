# -*- coding: utf-8 -*-
# نموذج «تقرير أداء الموقع الإلكتروني»: اثنتا عشرة شريحة على خلفية رمادية فاتحة ببطاقات بيضاء مدوّرة:
# غلاف بنافذة متصفح ورسم توضيحي، ملخص تنفيذي، بطاقة أداء، اتجاهات، مؤشرات الويب الأساسية، جدول رحلة الصفحات،
# تحليل الموارد، الاختناقات، مصفوفة التحسين، الأثر على الأعمال، خارطة الطريق، والتوصيات.
# كل الرسوم SVG تُرسم بجافاسكربت من كتل chart-data… (القيم مقروءة من الأصل)، والمؤشرات نصوص HTML قابلة للتعديل.
KEY = 'sl-website-performance'
TITLE = {'ar': 'تقرير أداء الموقع الإلكتروني', 'en': 'Website Performance Report'}
COMMENT = ('نموذج «تقرير أداء الموقع الإلكتروني»: خلفية #F6F7F9 وبطاقات بيضاء مدوّرة، عناوين سوداء عريضة، أرقام كحلية، '
           'شارات حالة ملوّنة بنص (جيد/متوسط/ضعيف)، ورسوم SVG تُرسم من كتل JSON بالمعرّفات chart-data إلى chart-data-9 (الفئة الأولى في جهة البداية).')
VARS = ('--ink: #262626; --accent: #44AB58; --bg: #F6F7F9; --navy: #071532; --navy-2: #44546A; --green: #44AB58; --green-l: #D4F0DA; '
        '--blue: #1C75D2; --orange: #F0A04B; --red: #E8202A; --muted: #595959; --muted-2: #7F7F7F; --line: #D9D9D9;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Carlito:wght@400;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Carlito', 'Calibri', 'Segoe UI', Arial, sans-serif"}

STYLE = """  .ttl { position: absolute; top: 49px; inset-inline-start: 84px; margin: 0; font-size: 49px; font-weight: 700; line-height: 62px; color: #000; letter-spacing: -0.4px; white-space: nowrap; }
  html[lang="ar"] .ttl { font-size: 44px; font-weight: 800; letter-spacing: 0; }
  .card { position: absolute; background: #fff; border-radius: 20px; }
  /* نصوص الأصل الرمادية أعرض من Calibri العادي: تباعد أحرف خفيف للإنجليزية فقط */
  html[lang="en"] .tx, html[lang="en"] .vs, html[lang="en"] .bigvs, html[lang="en"] .g100, html[lang="en"] .s3 .p, html[lang="en"] .s3 .ul { letter-spacing: .9px; }
  .card > * { position: absolute; margin: 0; }
  .ch { top: 0; inset-inline-start: 0; pointer-events: none; overflow: visible; }
  .ch text { font-family: var(--font); }
  .lb { font-size: 19.5px; font-weight: 700; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .nv { color: var(--navy); }
  .tx { font-size: 18.5px; line-height: 25.6px; color: var(--muted); }
  .bd { display: inline-grid; place-items: center; height: 28px; padding: 0 12px; border-radius: 4px; font-size: 15.5px; line-height: 1; white-space: nowrap; }
  .bd.g { background: var(--green-l); color: var(--green); } .bd.o { background: #FDE9D8; color: #EE9A42; } .bd.r { background: #FDE3E6; color: var(--red); }
  .bd.b { background: #CFE2F8; color: #1F63AE; }
  .ic svg { width: 100%; height: 100%; display: block; }
  html[dir="rtl"] .flip svg { transform: scaleX(-1); }
  .banner { position: absolute; inset-inline-start: 52px; width: 1176px; border-radius: 12px; display: flex; align-items: center; color: #fff; }
  .banner .ic { position: absolute; inset-inline-start: 185px; width: 38px; height: 38px; }
  .banner p { position: absolute; inset-inline-start: 245px; margin: 0; font-size: 26.5px; line-height: 30px; white-space: nowrap; }
  html[lang="ar"] .banner p { font-size: 25px; }
  /* الشريحة 1: نافذة متصفح */
  .s1 { background: #D8DCE5; }
  .s1 .win { position: absolute; top: 36px; inset-inline-start: 40px; width: 1200px; height: 720px; background: #fff; border-radius: 30px; }
  .s1 .logo { position: absolute; top: 62px; inset-inline-start: 87px; width: 48px; height: 50px; color: #A7B0BF; }
  .s1 .url { position: absolute; top: 62px; inset-inline-start: 218px; width: 844px; height: 50px; border-radius: 25px; background: #EBEEF3; margin: 0; display: grid; place-items: center; font-size: 22px; color: #5E6884; }
  .dots { position: absolute; display: flex; gap: 8px; }
  .dots i { width: 22px; height: 22px; border-radius: 50%; display: block; }
  .dots i:nth-child(1) { background: #44AB58; } .dots i:nth-child(2) { background: #FDC200; } .dots i:nth-child(3) { background: #FE0000; }
  .s1 .dots { top: 76px; inset-inline-start: 1115px; }
  .s1 .w1, .s1 .w2, .s1 .w3 { position: absolute; margin: 0; font-weight: 700; white-space: nowrap; color: var(--navy-2); }
  .s1 .w1 { top: 185px; inset-inline-start: 133px; font-size: 113px; line-height: 128px; letter-spacing: -1px; }
  .s1 .gbar { position: absolute; top: 304px; inset-inline-start: 114px; width: 605px; height: 89px; background: #47AA57; }
  .s1 .w2 { top: 304px; inset-inline-start: 136px; font-size: 76px; line-height: 89px; color: #fff; }
  .s1 .w3 { top: 398px; inset-inline-start: 136px; font-size: 76px; line-height: 92px; }
  html[lang="ar"] .s1 .w1 { font-size: 96px; top: 176px; line-height: 128px; letter-spacing: 0; }
  html[lang="ar"] .s1 .w2 { font-size: 66px; top: 300px; line-height: 96px; }
  html[lang="ar"] .s1 .w3 { font-size: 72px; top: 392px; line-height: 100px; }
  .s1 .gline { position: absolute; top: 437px; inset-inline-start: 443px; width: 150px; height: 8px; border-radius: 4px; background: #ACB5C6; }
  .s1 .subbox { position: absolute; top: 513px; inset-inline-start: 114px; width: 624px; height: 89px; background: #F6F7F9; }
  .s1 .sub { position: absolute; top: 534px; inset-inline-start: 136px; margin: 0; font-size: 34px; line-height: 46px; letter-spacing: 7.6px; color: #2673C5; white-space: nowrap; }
  html[lang="ar"] .s1 .gline { inset-inline-start: 600px; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; word-spacing: 10px; font-size: 34px; font-weight: 500; }
  .s1 .edit { position: absolute; top: 640px; inset-inline-start: 136px; margin: 0; font-size: 23px; font-weight: 700; line-height: 28px; color: #646E8A; }
  .s1 .art { position: absolute; top: 176px; inset-inline-start: 816px; width: 334px; height: 480px; object-fit: contain; }
  html[dir="rtl"] .s1 .art { transform: scaleX(-1); }
  /* الشريحة 2: مؤشرات + زيارات + مقياس */
  .k .lb { top: 30px; inset-inline-start: 29px; color: var(--navy); font-size: 19px; }
  .k .row { top: 92px; inset-inline-start: 29px; display: flex; align-items: center; gap: 23px; }
  .k .v { margin: 0; font-size: 41px; font-weight: 700; line-height: 44px; color: var(--navy); white-space: nowrap; }
  .k .vs { top: 142px; inset-inline-start: 29px; font-size: 19px; line-height: 24px; color: #A6A6A6; white-space: nowrap; }
  .s2 .big { top: 156px; inset-inline-start: 29px; font-size: 66px; font-weight: 700; line-height: 76px; color: var(--navy); }
  .s2 .bigbd { top: 242px; inset-inline-start: 27px; height: 27px; }
  .s2 .bigvs { top: 243px; inset-inline-start: 129px; font-size: 19px; line-height: 24px; color: #A6A6A6; }
  .s2 .g89 { top: 136px; inset-inline-start: 0; width: 286px; text-align: center; font-size: 66px; font-weight: 700; line-height: 66px; color: var(--navy); }
  .s2 .g100 { top: 200px; inset-inline-start: 0; width: 286px; text-align: center; font-size: 21px; line-height: 24px; color: #A6A6A6; }
  .s2 .ghs { top: 242px; inset-inline-start: 0; width: 286px; text-align: center; font-size: 21px; font-weight: 700; line-height: 24px; color: var(--muted); }
  /* الشريحة 3: بطاقة الأداء */
  .sc .lb { top: 30px; inset-inline-start: 29px; font-size: 23px; }
  .sc .n { top: 89px; inset-inline-start: 26px; font-size: 115px; font-weight: 700; line-height: 120px; color: var(--navy); letter-spacing: -1px; }
  .sc .n.dk { color: var(--ink); }
  .sc .bd { top: 150px; inset-inline-start: 170px; width: 96px; height: 33px; font-size: 18px; }
  .sc .vs { top: 209px; inset-inline-start: 29px; font-size: 19px; line-height: 24px; color: var(--muted); white-space: nowrap; }
  .s3 .rk { top: 34px; inset-inline-start: 38px; width: 70px; height: 70px; border-radius: 50%; background: #CFE3F9; color: var(--blue); display: grid; place-items: center; }
  .s3 .rk svg { width: 30px; height: 30px; }
  .s3 .h { top: 127px; inset-inline-start: 50px; font-size: 31px; font-weight: 700; line-height: 36px; color: var(--navy); }
  .s3 .p { top: 186px; inset-inline-start: 50px; width: 410px; font-size: 19px; line-height: 25.5px; color: var(--muted-2); }
  .s3 .ul { top: 290px; inset-inline-start: 50px; padding: 0; list-style: none; font-size: 19px; line-height: 25.5px; color: var(--muted-2); }
  .s3 .ul li { display: flex; align-items: center; gap: 9px; margin-bottom: 13.5px; }
  .s3 .ul li i { width: 14px; height: 14px; color: var(--blue); display: block; flex: none; } .s3 .ul li i svg { width: 14px; height: 14px; }
  .btn { top: 432px; height: 53px; border-radius: 6px; border: 1.3px solid; display: flex; align-items: center; justify-content: center; gap: 15px; font-size: 24px; }
  .btn i { width: 20px; height: 20px; display: block; } .btn i svg { width: 20px; height: 20px; }
  .btn.g { inset-inline-start: 50px; width: 205px; color: var(--green); border-color: var(--green); }
  .btn.b { inset-inline-start: 271px; width: 206px; color: var(--blue); border-color: var(--blue); }
  html[dir="rtl"] .btn i svg { transform: scaleX(-1); }
  /* الشريحة 4 */
  .s4 .ctl { top: 28px; inset-inline-start: 37px; font-size: 22.5px; color: var(--navy); }
  .tr .ic { width: 62px; height: 40px; }
  .tr .pc { font-size: 40px; font-weight: 700; line-height: 46px; }
  .tr .nm { font-size: 23.5px; font-weight: 700; line-height: 26px; color: var(--navy); white-space: nowrap; }
  .tr .tx { width: 300px; color: var(--muted-2); }
  /* الشريحة 5 */
  .cw .lb { top: 31px; inset-inline-start: 28px; font-size: 19.5px; }
  .cw .v { top: 73px; inset-inline-start: 26px; font-size: 62px; font-weight: 700; line-height: 66px; color: var(--ink); letter-spacing: -0.8px; white-space: nowrap; }
  .cw .vs { top: 143px; inset-inline-start: 28px; font-size: 19px; line-height: 24px; color: var(--muted); white-space: nowrap; }
  html[lang="ar"] .cw .lb { font-size: 18px; }
  /* الشريحة 6: جدول */
  .s6 table { position: absolute; top: 16px; inset-inline-start: 38px; width: 1092px; border-collapse: collapse; table-layout: fixed; }
  .s6 th, .s6 td { height: 71px; padding: 0; text-align: center; font-size: 19.5px; color: var(--muted); font-weight: 400; border-bottom: 1px solid #EDEFF1; }
  .s6 th { font-size: 23.5px; font-weight: 700; color: var(--navy); border-bottom: 2px solid #A9AFB8; }
  .s6 tr:last-child td { border-bottom: 0; }
  .s6 th:first-child, .s6 td:first-child { text-align: start; border-inline-end: 2px solid #8E959E; }
  .s6 th:first-child { padding-inline-start: 9px; }
  .s6 td:first-child { font-weight: 700; color: #333; font-size: 20.5px; letter-spacing: 0 !important; }
  html[lang="en"] .s6 td { letter-spacing: .9px; }
  .s6 td:first-child span { display: flex; align-items: center; gap: 20px; padding-inline-start: 10px; }
  .s6 td:first-child i { width: 26px; height: 26px; display: block; flex: none; } .s6 td:first-child i svg { width: 26px; height: 26px; }
  /* الشريحة 7 */
  .rs .lb { top: 30px; inset-inline-start: 27px; font-size: 18.5px; }
  .rs .v { top: 92px; inset-inline-start: 26px; font-size: 39px; font-weight: 700; line-height: 44px; color: var(--navy); white-space: nowrap; letter-spacing: -0.5px; }
  .rs .vs { top: 142px; inset-inline-start: 27px; font-size: 19px; line-height: 24px; color: var(--muted); white-space: nowrap; }
  .tip { position: absolute; width: 230px; }
  .tip .ic { position: absolute; top: 0; width: 56px; height: 44px; color: #C8C8C8; }
  .tip p, .tip h3 { margin: 0; }
  .tip h3 { position: absolute; top: 79px; margin: 0; font-size: 22px; font-weight: 700; line-height: 29px; color: var(--ink); white-space: nowrap; }
  .tip .tx { position: absolute; top: 153px; white-space: nowrap; }
  .tip .pg { position: absolute; top: 230px; inset-inline-start: -10px; width: 224px; height: 7px; border-radius: 4px; background: #D9F0DC; overflow: hidden; }
  .tip .pg i { display: block; height: 100%; width: 0; background: var(--green); border-radius: 4px; }
  html[lang="ar"] .tip h3 { font-size: 20px; }
  /* الشريحة 8 */
  .s8 .ttl { top: 51px; white-space: normal; line-height: 57px; }
  .s8 .snail { position: absolute; top: 273px; inset-inline-start: 86px; width: 90px; height: 46px; color: #E31B1B; }
  .s8 .x { position: absolute; top: 349px; inset-inline-start: 83px; margin: 0; font-size: 60px; font-weight: 700; line-height: 68px; color: var(--navy); letter-spacing: -2px; }
  .s8 .xs { position: absolute; top: 420px; inset-inline-start: 84px; margin: 0; }
  .s8 .xp { position: absolute; top: 548px; inset-inline-start: 84px; width: 370px; margin: 0; color: #8C8C8C; }
  .bn .bd { top: 31px; inset-inline-start: 33px; height: 33px; width: 76px; font-size: 18px; }
  .bn h3 { top: 198px; inset-inline-start: 42px; font-size: 22px; font-weight: 700; line-height: 26px; color: var(--ink); white-space: nowrap; }
  .bn .tx { top: 233px; inset-inline-start: 42px; white-space: nowrap; }
  /* الشريحة 9 */
  .om .bd { top: 23px; inset-inline-start: 35px; width: 122px; height: 33px; font-size: 18px; }
  .om .ic { top: 83px; inset-inline-start: 35px; width: 48px; height: 48px; color: #7F7F7F; }
  .om h3 { top: 169px; inset-inline-start: 35px; font-size: 22.5px; font-weight: 700; line-height: 26px; color: var(--ink); white-space: nowrap; }
  .om .tx { top: 207px; inset-inline-start: 35px; white-space: nowrap; }
  .s9 .yr { top: 36px; inset-inline-start: 39px; font-size: 26px; font-weight: 700; line-height: 30px; color: var(--ink); }
  .s9 .yp { top: 106px; inset-inline-start: 39px; width: 352px; }
  /* الشريحة 10 */
  .bi .lb { top: 29px; inset-inline-start: 28px; font-size: 23px; }
  .s10 .ctl { top: 29px; inset-inline-start: 26px; font-size: 23px; }
  /* الشريحة 11: خارطة الطريق */
  .s11 .rule { position: absolute; top: 222px; inset-inline-start: 0; width: 1280px; height: 2.5px; background: #A5A6A8; }
  .s11 .yr { position: absolute; top: 165px; margin: 0; font-size: 40px; font-weight: 700; line-height: 44px; color: #0E1F45; }
  .s11 .dash { position: absolute; top: 226px; width: 0; height: 50px; border-inline-start: 2.5px dashed #C9CACD; }
  .s11 .card { border-radius: 24px; }
  .s11 .ic { top: 40px; inset-inline-start: 22px; width: 52px; height: 52px; color: var(--green); }
  .s11 h3 { top: 141px; inset-inline-start: 24px; font-size: 22px; font-weight: 700; line-height: 29px; color: var(--ink); white-space: nowrap; }
  .s11 .tx { top: 218px; inset-inline-start: 24px; width: 170px; }
  /* الشريحة 12 */
  .s12 .white { position: absolute; top: 216px; inset-inline-start: 0; width: 628px; height: 504px; background: #fff; border-start-end-radius: 42px; }
  .s12 .panel { position: absolute; top: 36px; inset-inline-start: 596px; width: 645px; height: 684px; background: #D8DCE5; border-start-start-radius: 30px; border-start-end-radius: 30px; }
  .s12 .ttl { top: 50px; white-space: normal; line-height: 57px; }
  .s12 .ph { position: absolute; background: #E7EAF0; border-radius: 15px; }
  .s12 .ph.u { background: #F6F7F9; border-radius: 25px; }
  .s12 .ph.s { border-radius: 10px; }
  .s12 .dots { top: 76px; inset-inline-start: 1121px; }
  .st { position: absolute; inset-inline-start: 82px; }
  .st .no { position: absolute; top: 0; inset-inline-start: 0; width: 63px; height: 63px; border-radius: 50%; background: var(--green); color: #fff; display: grid; place-items: center; margin: 0; font-size: 21px; font-weight: 700; }
  .st h3 { position: absolute; top: 13px; inset-inline-start: 92px; margin: 0; font-size: 25.5px; font-weight: 700; line-height: 30px; color: var(--ink); white-space: nowrap; letter-spacing: -0.3px; }
  .st .tx { position: absolute; top: 50px; inset-inline-start: 92px; width: 392px; margin: 0; }
  .s12 .vl { position: absolute; inset-inline-start: 113px; width: 0; border-inline-start: 1.5px dashed #6CC17E; }"""

# أيقونات (24×24 ما لم يُذكر غير ذلك)
I = {
    'rocket': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5c2.6 2 4 5.3 4 9.3v4.7l2.3 2.6v3.4l-3.6-1.9H9.3l-3.6 1.9v-3.4L8 15.5v-4.7c0-4 1.4-7.3 4-9.3zm0 6.2a1.8 1.8 0 1 0 0 3.6 1.8 1.8 0 0 0 0-3.6z"/><path d="M10.6 20.6h2.8L12 23.5z"/></svg>',
    'burst': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 0l2.2 7 6.3-3.5-3.5 6.3L24 12l-7 2.2 3.5 6.3-6.3-3.5L12 24l-2.2-7-6.3 3.5 3.5-6.3L0 12l7-2.2L3.5 3.5l6.3 3.5z"/></svg>',
    'arrow': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 19 19 5M8 5h11v11"/></svg>',
    'plane': '<svg viewBox="0 0 62 40" fill="currentColor" aria-hidden="true"><path d="M4 22l4-1 5 4 11-3-9-14 5-1 15 12 12-3c3-.8 6 .2 6.5 1.5.4 1.3-1.7 3-4.7 3.8L12 30z"/><rect x="2" y="37" width="58" height="3" rx="1.5"/></svg>',
    'plane2': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5c.9 0 1.6 1 1.6 2.4v5.7l8.4 5v2.2l-8.4-2.6v5.3l2.4 1.8v1.9L12 22.1l-4 1.1v-1.9l2.4-1.8v-5.3L2 16.8v-2.2l8.4-5V3.9c0-1.4.7-2.4 1.6-2.4z"/></svg>',
    'bed': '<svg viewBox="0 0 62 40" fill="currentColor" aria-hidden="true"><rect x="2" y="2" width="4.5" height="34" rx="1.5"/><circle cx="14" cy="15" r="5"/><path d="M21 9h33a6 6 0 0 1 6 6v21h-4.5v-6H6.5v-8h14.5z"/><path d="M6.5 22H21v4H6.5z"/></svg>',
    'star': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1.5l3.2 7.1 7.8.8-5.8 5.2 1.7 7.7L12 18.4l-6.9 3.9 1.7-7.7L1 9.4l7.8-.8z"/></svg>',
    'hourglass': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5 1.5h14v2.2h-1.2c0 4-2.2 6.3-4.4 8.3 2.2 2 4.4 4.3 4.4 8.3H19v2.2H5v-2.2h1.2c0-4 2.2-6.3 4.4-8.3-2.2-2-4.4-4.3-4.4-8.3H5zm3.4 2.2c.2 2.6 1.6 4.3 3.6 6 2-1.7 3.4-3.4 3.6-6zM12 14.2c-2 1.7-3.4 3.4-3.6 6.1h7.2c-.2-2.7-1.6-4.4-3.6-6.1z"/><path d="M8.6 20.3c.3-2 1.6-3.4 3.4-4.8 1.8 1.4 3.1 2.8 3.4 4.8z"/></svg>',
    'bolt': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.8 1 5.5 13.6h5.4L9.6 23l8.9-13.3h-5.6z"/></svg>',
    'cursor': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 3l17 6.3-6.8 2.5 7.1 7.1-2.4 2.4-7.1-7.1-2.5 6.8z"/></svg>',
    'elephant': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.5 5.5h7.5c4 0 6.5 2.6 6.5 6.3v8.2h-3v-4h-1.2v4h-3v-4H11v4H8v-4H7v4H4.2v-6.6c-.9.5-1.4 1.4-1.4 2.6v3.2H1v-3.4c0-2.5 1.4-4.3 3.4-5V9.4C4.4 7.2 6.1 5.5 8.5 5.5z"/><circle cx="8.2" cy="10" r=".9" fill="#fff"/></svg>',
    'cloud': '<svg viewBox="0 0 56 44" fill="currentColor" aria-hidden="true"><path d="M14 38a9 9 0 0 1-1.6-17.9A12 12 0 0 1 35.6 17a8 8 0 0 1 11.3 6.6A7.2 7.2 0 0 1 45.2 38z"/></svg>',
    'tree': '<svg viewBox="0 0 56 56" fill="currentColor" aria-hidden="true"><circle cx="28" cy="15" r="11"/><circle cx="16" cy="22" r="9"/><circle cx="40" cy="22" r="9"/><circle cx="21" cy="31" r="8"/><circle cx="35" cy="31" r="8"/><path d="M25.5 30h5v13.5l6-5 2 2.5-8 6.5V55h-5v-5l-8-6.5 2-2.5 6 5z"/></svg>',
    'bird': '<svg viewBox="0 0 56 44" fill="currentColor" aria-hidden="true"><path d="M3 2c6 3 11 8 14 14 1.5-4.5 4.5-7 8-7.8L24 4c3.5 1 6 3 7.5 5.5 1.8-.9 3.8-1.2 5.8-.6l17-.4-15 4c-.4 5-3.6 9-8.3 11.5L23 30l-8 10 2.5-10.5-8 2 6-6.5C9 21 4.5 12.5 3 2z"/></svg>',
    'wave': '<svg viewBox="0 0 56 44" fill="currentColor" aria-hidden="true"><path d="M4 30c4-10 10-18 21-20 9-1.6 16 2.5 18 9-4.5-2.5-11-1.5-12.5 3.5-1.3 4.3 2.4 7.5 6 7.5H4z"/><path d="M4 34h48v3H4zM4 39.5c4-2 8-2 12 0s8 2 12 0 8-2 12 0 8 2 12 0V43c-4 2-8 2-12 0s-8-2-12 0-8 2-12 0-8-2-12 0z"/></svg>',
    'snail': '<svg viewBox="0 0 90 46" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 43h60c4 0 6-2 7-5l4-14"/><circle cx="32" cy="23" r="17"/><path d="M32 23c0-4 6-4 6 0 0 6-10 7-11 0-1-8 11-10 14-2 3 9-6 15-14 14"/><path d="M68 25l-6-16M74 24l9-14"/><circle cx="61" cy="8" r="2"/><circle cx="84" cy="9" r="2"/><path d="M15 40c-5-2-9-1-11 3"/></svg>',
    'flower': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 1a3.5 3.5 0 0 1 3.3 4.7 3.5 3.5 0 0 1 5 1.9 3.5 3.5 0 0 1-1.6 4.4 3.5 3.5 0 0 1 1.6 4.4 3.5 3.5 0 0 1-5 1.9A3.5 3.5 0 0 1 12 23a3.5 3.5 0 0 1-3.3-4.7 3.5 3.5 0 0 1-5-1.9A3.5 3.5 0 0 1 5.3 12a3.5 3.5 0 0 1-1.6-4.4 3.5 3.5 0 0 1 5-1.9A3.5 3.5 0 0 1 12 1zm0 7.6a3.4 3.4 0 1 0 0 6.8 3.4 3.4 0 0 0 0-6.8z"/></svg>',
    'atom': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><ellipse cx="12" cy="12" rx="10.5" ry="4.2"/><ellipse cx="12" cy="12" rx="10.5" ry="4.2" transform="rotate(60 12 12)"/><ellipse cx="12" cy="12" rx="10.5" ry="4.2" transform="rotate(-60 12 12)"/><circle cx="12" cy="12" r="1.7" fill="currentColor"/></svg>',
    'flame': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13 1c1 4.5 6.5 7.5 6.5 14A7.5 7.5 0 0 1 12 22.5a7 7 0 0 1-7-7c0-3 1.4-5.2 3.3-7 .1 2.3.8 4.3 2.6 5.3C9.4 8.7 12.6 5.6 13 1z"/></svg>',
    'monitor': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M1 3h22v15H14v2.5h3.5V22h-11v-1.5H10V18H1zm2 2v11h18V5z"/></svg>',
    'ear': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 9.5a6.5 6.5 0 0 1 13 0c0 3.5-2.6 4.6-3.6 6.8-.9 2.2-1 5.2-4.4 5.2-2 0-3.3-1.2-3.6-3"/><path d="M9.3 9.7a3.2 3.2 0 0 1 6.4 0c0 1.8-1.6 2.3-1.6 3.8"/><path d="M11 13.5c1 .2 1.4 1 1.2 2"/></svg>',
    'masks': '<svg viewBox="0 0 56 56" fill="currentColor" aria-hidden="true"><path d="M26 6h28v16c0 8-6 13-14 13s-14-5-14-13z"/><path d="M2 22h28v16c0 8-6 13-14 13S2 46 2 38z"/><g fill="#fff"><circle cx="34" cy="15" r="2.6"/><circle cx="46" cy="15" r="2.6"/><path d="M33 22c3 5 11 5 14 0l-1.8-.4c-2.6 3-7.8 3-10.4 0z"/><circle cx="10" cy="32" r="2.6"/><circle cx="22" cy="32" r="2.6"/><path d="M9 45c3-5 11-5 14 0l-1.8.6c-2.6-3-7.8-3-10.4 0z"/></g></svg>',
    'logo': '<svg viewBox="0 0 48 50" fill="none" stroke="currentColor" stroke-width="5.5" aria-hidden="true"><rect x="7" y="8" width="34" height="34" rx="10" transform="rotate(-9 24 25)"/></svg>',
}


def box(cls, x, y, w, h, inner='', style=''):
    return ('<div class="%s" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx%s">%s</div>'
            % (cls, y, x, w, h, (';' + style) if style else '', inner))


def at(tag, cls, x, y, text, style=''):
    return '<%s class="%s" style="top:%dpx;inset-inline-start:%dpx%s">%s</%s>' % (tag, cls, y, x, (';' + style) if style else '', text, tag)


def chart(cid, w, h, i=None):
    return ('<svg class="ch" data-chart="%s"%s width="%d" height="%d" viewBox="0 0 %d %d" aria-hidden="true"></svg>'
            % (cid, '' if i is None else ' data-i="%d"' % i, w, h, w, h))


def icon(cls, name):
    return '<span class="ic %s">%s</span>' % (cls, I[name])


# ---------- الشريحة 1: الغلاف ----------
S1 = ('\n    <div class="win"></div><span class="logo">' + I['logo'] + '</span><p class="url">§URL§</p><div class="dots"><i></i><i></i><i></i></div>'
      '\n    <h1 class="w1">§W1§</h1><div class="gbar"></div><p class="w2">§W2§</p><p class="w3">§W3§</p><div class="gline"></div>'
      '\n    <div class="subbox"></div><p class="sub">§SUB§</p><p class="edit">§EDIT§</p>'
      '\n    <img class="art" src="/templates/freeform/sl-website-performance/assets/report-art.jpg" alt="§ALT_ART§">\n  ')

# ---------- الشريحة 2: الملخص التنفيذي ----------
def kcard(n, x):
    return box('card k', x, 156, 285, 184,
               '<p class="lb">§K%dL§</p><div class="row"><p class="v">§K%dV§</p><span class="bd g">§K%dB§</span></div><p class="vs">§K%dS§</p>' % (n, n, n, n))


S2 = ('\n    <h1 class="ttl">§T2§</h1>'
      + ''.join('\n    ' + kcard(n + 1, x) for n, x in enumerate([51, 348, 645, 942]))
      + '\n    ' + box('card k', 51, 356, 879, 303, chart('chart-data', 879, 303)
                         + '<p class="lb" style="top:31px">§TVL§</p><p class="big">§TVV§</p><span class="bd g bigbd">§TVB§</span><p class="bigvs">§TVS§</p>')
      + '\n    ' + box('card k', 942, 356, 286, 303, chart('chart-data-2', 286, 303)
                         + '<p class="lb" style="top:21px;inset-inline-start:28px">§HSL§</p><p class="g89">§HSV§</p><p class="g100">§HSM§</p><p class="ghs">§HSN§</p>')
      + '\n  ')

# ---------- الشريحة 3: بطاقة أداء الموقع ----------
def scard(n, x, y, tone, dark=False):
    return box('card sc', x, y, 316, 252,
               '<p class="lb">§S%dL§</p><p class="n%s">§S%dV§</p><span class="bd %s">§S%dB§</span><p class="vs">§S%dS§</p>'
               % (n, ' dk' if dark else '', n, tone, n, n))


S3 = ('\n    <h1 class="ttl">§T3§</h1>'
      + '\n    ' + scard(1, 53, 155, 'g') + '\n    ' + scard(2, 386, 155, 'g', True)
      + '\n    ' + scard(3, 53, 425, 'o') + '\n    ' + scard(4, 386, 425, 'g')
      + '\n    ' + box('card', 722, 155, 506, 522,
                         '<span class="rk">' + I['rocket'] + '</span><h2 class="h">§DRH§</h2><p class="p">§DRP§</p>'
                         '<ul class="ul"><li><i>' + I['burst'] + '</i>§DRB1§</li><li><i>' + I['burst'] + '</i>§DRB2§</li></ul>'
                         '<a class="btn g"><i>' + I['arrow'] + '</i>§BTN1§</a><a class="btn b"><i>' + I['arrow'] + '</i>§BTN2§</a>')
      + '\n  ')

# ---------- الشريحة 4: اتجاهات الأداء ----------
S4 = ('\n    <h1 class="ttl">§T4§</h1>'
      + '\n    ' + box('card', 52, 156, 794, 521, chart('chart-data-3', 794, 521) + '<p class="lb ctl">§T4C§</p>')
      + '\n    ' + box('card tr', 866, 156, 362, 521,
                         at('span', 'ic', 43, 31, I['plane'], 'color:#CDEBD3;width:60px;height:42px')
                         + at('p', 'pc', 38, 91, '§F1V§', 'color:var(--green)') + at('p', 'nm', 39, 149, '§F1N§') + at('p', 'tx', 39, 186, '§F1T§')
                         + at('span', 'ic', 43, 294, I['bed'], 'color:#C9DDF5;width:60px;height:38px')
                         + at('p', 'pc', 38, 347, '§F2V§', 'color:var(--blue)') + at('p', 'nm', 39, 403, '§F2N§') + at('p', 'tx', 39, 440, '§F2T§'))
      + '\n  ')

# ---------- الشريحة 5: مؤشرات الويب الأساسية ----------
S5 = ('\n    <h1 class="ttl">§T5§</h1>'
      + ''.join('\n    ' + box('card cw', x, 155, 278, 387, chart('chart-data-4', 278, 387, n)
                                 + '<p class="lb">§C%dL§</p><p class="v">§C%dV§</p><p class="vs">§VSL§</p>' % (n + 1, n + 1))
                for n, x in enumerate([53, 352, 650, 949]))
      + '\n    <div class="banner" style="top:562px;height:95px;background:#F2A251"><span class="ic" style="color:#F9CFA6">' + I['star'] + '</span><p>§BAN§</p></div>'
      + '\n  ')

# ---------- الشريحة 6: تجربة المستخدم ورحلة الصفحات ----------
ROWS6 = [('hourglass', '#F05454', 'R1', ['1.4s', '1.6s', '1.9s', '2.1s', '2.6s']),
         ('bolt', '#3C8DE0', 'R2', ['90ms', '110ms', '120ms', '130ms', '161ms']),
         ('cursor', '#F5A66A', 'R3', ['0.02', '0.03', '0.02', '0.03', '0.04']),
         ('elephant', '#6CC17E', 'R4', ['1.6MB', '1.8MB', '2.0MB', '2.3MB', '2.7MB'])]
TABLE6 = ('<table><colgroup><col style="width:217px">' + '<col style="width:175px">' * 5 + '</colgroup><thead><tr>'
          + ''.join('<th>§TH%d§</th>' % i for i in range(1, 7)) + '</tr></thead><tbody>'
          + ''.join('<tr><td><span><i style="color:%s">%s</i>§%s§</span></td>%s</tr>' % (c, I[ic], k, ''.join('<td>%s</td>' % v for v in vals))
                    for ic, c, k, vals in ROWS6)
          + '</tbody></table>')
S6 = ('\n    <h1 class="ttl">§T6§</h1>'
      + '\n    ' + box('card', 52, 152, 1176, 399, TABLE6)
      + '\n    <div class="banner" style="top:576px;height:81px;background:#1C75D3"><span class="ic" style="color:#8CC4F5">' + I['star'] + '</span><p>§BAN§</p></div>'
      + '\n  ')

# ---------- الشريحة 7: تحليل الموارد والتحميل ----------
def tip(n, x, icn, iw, ih, it, il):
    return ('<div class="tip" style="top:395px;inset-inline-start:%dpx"><span class="ic" style="top:%dpx;inset-inline-start:%dpx;width:%dpx;height:%dpx">%s</span>'
            '<h3>§TP%dH§</h3><p class="tx">§TP%dT§</p><div class="pg"><i></i></div></div>' % (x, it, il, iw, ih, I[icn], n, n))


S7 = ('\n    <h1 class="ttl">§T7§</h1>'
      + ''.join('\n    ' + box('card rs', x, 156, 375, 184, chart('chart-data-5', 375, 184, n)
                                 + '<p class="lb">§R%dL§</p><p class="v">§R%dV§</p><p class="vs">§VSL§</p>' % (n + 1, n + 1))
                for n, x in enumerate([52, 451, 850]))
      + '\n    ' + box('card', 51, 358, 1176, 302, '')
      + '\n    ' + tip(1, 104, 'cloud', 56, 44, 6, -5) + tip(2, 391, 'tree', 56, 56, -2, -5)
      + tip(3, 679, 'bird', 52, 42, 4, -3) + tip(4, 966, 'wave', 56, 44, 3, -4)
      + '\n  ')

# ---------- الشريحة 8: اختناقات الأداء ----------
def bcard(n, x, y):
    return box('card bn', x, y, 355, 280, chart('chart-data-6', 355, 280, n - 1)
               + '<span class="bd r">§POOR§</span><h3>§BN%dH§</h3><p class="tx">§BNT§</p>' % n)


S8 = ('\n    <h1 class="ttl">§T8§</h1><span class="snail">' + I['snail'] + '</span>'
      '<p class="x">§X§</p><p class="tx xs">§XS§</p><p class="tx xp">§XP§</p>'
      + '\n    ' + bcard(1, 509, 69) + '\n    ' + bcard(2, 881, 69) + '\n    ' + bcard(3, 509, 367) + '\n    ' + bcard(4, 881, 367)
      + '\n  ')

# ---------- الشريحة 9: مصفوفة التحسين ----------
def ocard(n, x, tone, icn):
    return box('card om', x, 155, 279, 282, '<span class="bd %s">§OM%dB§</span>%s<h3>§OM%dH§</h3><p class="tx">§OMT§</p>'
               % (tone, n, icon('', icn), n))


S9 = ('\n    <h1 class="ttl">§T9§</h1>'
      + '\n    ' + ocard(1, 52, 'r', 'flower') + '\n    ' + ocard(2, 351, 'o', 'atom') + '\n    ' + ocard(3, 650, 'b', 'flame') + '\n    ' + ocard(4, 948, 'g', 'monitor')
      + '\n    ' + box('card', 51, 458, 1176, 214, chart('chart-data-7', 1176, 214) + '<p class="yr">§YR§</p><p class="tx yp">§YRP§</p>')
      + '\n  ')

# ---------- الشريحة 10: الأثر على الأعمال ----------
S10 = ('\n    <h1 class="ttl">§T10§</h1>'
       + ''.join('\n    ' + box('card bi', x, 156, 375, 184, chart('chart-data-8', 375, 184, n) + '<p class="lb">§BI%dL§</p>' % (n + 1))
                 for n, x in enumerate([51, 450, 849]))
       + '\n    ' + box('card', 51, 358, 1176, 333, chart('chart-data-9', 1176, 333) + '<p class="lb ctl">§T4C§</p>')
       + '\n  ')

# ---------- الشريحة 11: خارطة طريق التنفيذ ----------
CARDS11 = [(60, 221, 92, 86, 'plane2'), (295, 220, 329, 320, 'ear'), (530, 220, 566, 555, 'bird'), (765, 453, 803, 790, 'masks')]
S11 = ('\n    <h1 class="ttl">§T11§</h1><div class="rule"></div>'
       + ''.join('\n    <p class="yr" style="inset-inline-start:%dpx">§Y%d§</p><div class="dash" style="inset-inline-start:%dpx"></div>' % (yx, i + 1, dx - 1)
                 for i, (cx, cw, dx, yx, ic) in enumerate(CARDS11))
       + ''.join('\n    ' + box('card', cx, 283, cw, 378, icon('', ic) + '<h3>§RM%dH§</h3><p class="tx"%s>§RM%dT§</p>'
                                  % (i + 1, ' style="width:404px"' if cw > 300 else '', i + 1))
                 for i, (cx, cw, dx, yx, ic) in enumerate(CARDS11))
       + '\n  ')

# ---------- الشريحة 12: التوصيات والخطوات التالية ----------
S12 = ('\n    <div class="panel"></div><div class="white"></div><h1 class="ttl">§T12§</h1>'
       '\n    <div class="ph u" style="top:62px;inset-inline-start:677px;width:406px;height:50px"></div><div class="dots"><i></i><i></i><i></i></div>'
       '\n    <div class="ph" style="top:141px;inset-inline-start:677px;width:505px;height:236px"></div>'
       '<div class="ph s" style="top:393px;inset-inline-start:677px;width:303px;height:39px"></div>'
       '<div class="ph s" style="top:393px;inset-inline-start:1103px;width:79px;height:39px"></div>'
       '<div class="ph s" style="top:446px;inset-inline-start:677px;width:213px;height:18px;border-radius:9px"></div>'
       '<div class="ph" style="top:514px;inset-inline-start:677px;width:245px;height:157px"></div>'
       '<div class="ph" style="top:514px;inset-inline-start:936px;width:246px;height:157px"></div>'
       '\n    <div class="vl" style="top:343px;height:69px"></div><div class="vl" style="top:475px;height:67px"></div>'
       + ''.join('\n    <div class="st" style="top:%dpx"><p class="no">§N%d§</p><h3>§NS%dH§</h3><p class="tx">§NS%dT§</p></div>' % (y, i + 1, i + 1, i + 1)
                 for i, y in enumerate([280, 412, 542]))
       + '\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]

MONTHS = {'en': ['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Des'],
          'en4': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'],
          'ar': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']}
Q = {'en': ['Q1', 'Q2', 'Q3', 'Q4'], 'ar': ['الربع 1', 'الربع 2', 'الربع 3', 'الربع 4']}
VISITS = [3, 2.5, 3.5, 3.7, 2.3, 1.5, 3.5, 2.7, 2.3, 3.3, 3.5, 4.5]

GLOBAL_DEFS = '<defs id="gdefs"></defs>'


def both(fn):
    return {'ar': fn('ar'), 'en': fn('en')}


JSON_BLOCKS = {
    # الشريحة 2: الزيارات الشهرية (مساحة) مقابل الفترة السابقة (خط متقطع) على المحور نفسه
    'chart-data': both(lambda l: {'categories': MONTHS[l], 'max': 5, 'ticks': [0, 1, 2, 3, 4, 5],
                                  'series': [{'name': {'en': 'Visits', 'ar': 'الزيارات'}[l], 'color': '#2E78D2', 'fill': '#6FA8EC', 'values': VISITS},
                                             {'name': {'en': 'Last period', 'ar': 'الفترة السابقة'}[l], 'color': '#7F7F7F', 'dashed': True,
                                              'values': [1, 2, 2, 3, 1, 2, 2, 1, 3, 3, 4, 3.6]}]}),
    # الشريحة 2: مقياس درجة الصحة (القيمة من الحد الأقصى)
    'chart-data-2': {'value': 89, 'max': 100, 'color': '#47AA57', 'rest': '#DAF0DE'},
    # الشريحة 4: مساحتان شهريتان
    'chart-data-3': both(lambda l: {'categories': MONTHS['en4' if l == 'en' else 'ar'], 'max': 1800, 'ticks': [0, 200, 400, 600, 800, 1000, 1200, 1400, 1600, 1800],
                                    'series': [{'name': {'en': 'Flight Bookings', 'ar': 'حجوزات الطيران'}[l], 'color': '#44AB58', 'fill': '#8CD199',
                                                'values': [820, 910, 870, 1080, 1240, 1420, 1360, 1520, 1310, 1460, 1380, 1720]},
                                               {'name': {'en': 'Hotel Reservations', 'ar': 'حجوزات الفنادق'}[l], 'color': '#1C75D2', 'fill': '#6FA8EC',
                                                'values': [290, 340, 320, 430, 540, 690, 650, 760, 620, 700, 660, 890]}]}),
    # الشريحة 5: أعمدة ربعية لكل مؤشر (بالترتيب: LCP، INP، CLS، TTFB)
    'chart-data-4': both(lambda l: {'categories': Q[l], 'color': '#7FCB8E', 'charts': [
        {'max': 5, 'grid': 5, 'values': [4.3, 2.5, 3.5, 4.5]}, {'max': 5, 'grid': 5, 'values': [2.5, 3.2, 4.3, 2.5]},
        {'max': 6, 'grid': 6, 'values': [5.2, 2.7, 3.5, 2.2]}, {'max': 5, 'grid': 5, 'values': [3.5, 2.5, 4.2, 1.5]}]}),
    # الشريحة 7: خطوط مصغّرة لحجم الموارد + نسب أشرطة التقدّم للتوصيات الأربع
    'chart-data-5': {'max': 100, 'charts': [{'color': '#44AB58', 'values': [0, 31, 39, 60, 66, 100]},
                                            {'color': '#F0A04B', 'values': [0, 31, 39, 84, 79, 39]},
                                            {'color': '#1C75D2', 'values': [0, 31, 39, 50, 87, 79]}],
                     'progress': [38, 61, 10, 88]},
    # الشريحة 8: اتجاهات الاختناقات الأربعة
    'chart-data-6': {'max': 110, 'color': '#E8101A', 'charts': [[0, 38, 48, 104, 97, 48], [0, 45, 35, 65, 52, 108],
                                                                [0, 68, 102, 69, 102, 110], [0, 46, 33, 46, 96, 102]]},
    # الشريحة 9: التقرير السنوي ربعيًا لثلاث سنوات
    'chart-data-7': both(lambda l: {'categories': Q[l] * 3, 'max': 5, 'color': '#44AB58',
                                    'values': [4.3, 2.5, 3.5, 4.5, 4.3, 2.5, 3.5, 4.5, 4.3, 2.5, 3.5, 4.5]}),
    # الشريحة 10: أعمدة شهرية مصغّرة للمؤشرات الثلاثة
    'chart-data-8': {'max': 61, 'charts': [{'color': '#44AB58', 'values': [58, 32, 45, 61, 58, 32, 45, 61, 58, 32, 45, 61]},
                                           {'color': '#F0A04B', 'values': [58, 32, 45, 61, 58, 32, 45, 61, 58, 32, 45, 61]},
                                           {'color': '#2E7BD8', 'values': [58, 32, 45, 61, 58, 32, 45, 61, 58, 32, 45, 61]}]},
    # الشريحة 10: مساحة + خطان متقطعان على المحور نفسه
    'chart-data-9': both(lambda l: {'categories': MONTHS[l], 'max': 4, 'ticks': [0, 1, 2, 3, 4],
                                    'series': [{'name': {'en': 'Series 1', 'ar': 'السلسلة 1'}[l], 'color': '#44AB58', 'fill': '#7CC98A', 'values': VISITS},
                                               {'name': {'en': 'Series 2', 'ar': 'السلسلة 2'}[l], 'color': '#2E78D2', 'dashed': True,
                                                'values': [2, 1, 3, 4, 2, 3, 1, 2, 1, 2, 3, 3.6]},
                                               {'name': {'en': 'Series 3', 'ar': 'السلسلة 3'}[l], 'color': '#F0A04B', 'dashed': True,
                                                'values': [1, 2, 2, 3, 1, 2, 2, 1, 3, 3, 4, 3.6]}]}),
}

EXTRA_SCRIPT = r"""  // ----- محرك الرسوم: كل رسم يُقرأ من كتلة JSON بمعرّفه ويُرسم بإحداثيات بطاقته؛ X() يعكس الإحداثيات للعربية -----
  var NS = 'http://www.w3.org/2000/svg', GD = document.getElementById('gdefs'), gid = 0, gcache = {};
  function J(id) { return JSON.parse(document.getElementById(id).textContent); }
  function E(tag, a, p) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; }
  function host(id, i) {
    var s = document.querySelector('svg[data-chart="' + id + '"]' + (i == null ? '' : '[data-i="' + i + '"]')); while (s.firstChild) s.removeChild(s.firstChild);
    var W = +s.getAttribute('width');
    return { s: s, W: W, X: function (x) { return RTL ? W - x : x; }, R: function (x, w) { return RTL ? W - x - w : x; },
      T: function (x, y, str, o) { o = o || {}; var t = E('text', { x: RTL ? W - x : x, y: y, 'font-size': o.size || 13, fill: o.fill || '#595959', 'text-anchor': o.anchor === 'end' ? (RTL ? 'start' : 'end') : (o.anchor || 'middle'), 'dominant-baseline': 'central' }, s); t.textContent = str; return t; } };
  }
  // تدرّج رأسي معتم من اللون إلى الأبيض (to = لون النهاية)
  function grad(color, to, op) {
    var key = color + (to || '') + (op || ''); if (gcache[key]) return 'url(#' + gcache[key] + ')';
    var id = 'wg' + (++gid), g = E('linearGradient', { id: id, x1: 0, y1: 0, x2: 0, y2: 1 }, GD);
    E('stop', { offset: 0, 'stop-color': color, 'stop-opacity': op == null ? 1 : op }, g); E('stop', { offset: 1, 'stop-color': to || '#fff', 'stop-opacity': to === 'none' ? 0 : 1 }, g);
    if (to === 'none') g.lastChild.setAttribute('stop-color', color);
    gcache[key] = id; return 'url(#' + id + ')';
  }
  function poly(pts) { return pts.map(function (p, i) { return (i ? 'L' : 'M') + p[0] + ',' + p[1]; }).join(' '); }
  function hline(h, x1, x2, y, c, dash, w) { E('line', { x1: h.X(x1), y1: y, x2: h.X(x2), y2: y, stroke: c || '#D9D9D9', 'stroke-width': w || 1, 'stroke-dasharray': dash || 'none' }, h.s); }
  // مساحة: خط ومنطقة مملوءة حتى القاعدة
  function area(h, pts, base, color, fill, w, op) {
    var X = pts.map(function (p) { return [h.X(p[0]), p[1]]; });
    E('path', { d: poly(X) + ' L' + X[X.length - 1][0] + ',' + base + ' L' + X[0][0] + ',' + base + ' Z', fill: grad(fill, op == null ? '#fff' : 'none', op) }, h.s);
    E('path', { d: poly(X), fill: 'none', stroke: color, 'stroke-width': w || 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' }, h.s);
  }
  // رسم خطي/مساحي شهري: L = {base, k, tickX, gx1, gx2, x0, step, labY, size, solidGrid}
  function trend(id, L) { var d = J(id), h = host(id), k = (L.base - L.top) / d.max;
    d.ticks.forEach(function (t) { var y = L.base - t * k; h.T(L.tickX, y, String(t), { anchor: L.tickAnchor, size: L.size, fill: '#595959' });
      hline(h, L.gx1, L.gx2, y, t ? (L.solidGrid ? '#D9D9D9' : '#D9D9D9') : '#D0D0D0', t && !L.solidGrid ? '4 3' : null, 1); });
    d.categories.forEach(function (c, i) { h.T(L.x0 + i * L.step, L.labY, c, { size: RTL ? (L.step < 60 ? 10.5 : L.size - 1.5) : L.size, fill: '#595959' }); });
    d.series.forEach(function (s) { var pts = s.values.map(function (v, i) { return [L.x0 + i * L.step, L.base - v * k]; });
      if (s.dashed) E('path', { d: poly(pts.map(function (p) { return [h.X(p[0]), p[1]]; })), fill: 'none', stroke: s.color, 'stroke-width': 1.8, 'stroke-dasharray': '5 4' }, h.s);
      else area(h, pts, L.base - 0.5, s.color, s.fill, 2); });
  }
  trend('chart-data', { base: 233, top: 26, tickX: 315, gx1: 329, gx2: 834, x0: 354, step: 42.2, labY: 253, size: 13.5 });
  trend('chart-data-3', { base: 458, top: 92, tickX: 70, tickAnchor: 'end', gx1: 81, gx2: 753, x0: 111, step: 55.7, labY: 479, size: 15, solidGrid: true });
  trend('chart-data-9', { base: 282, top: 106, tickX: 51, gx1: 71, gx2: 1134, x0: 114, step: 88.7, labY: 302, size: 15 });
  // مقياس نصف دائري
  (function () { var d = J('chart-data-2'), h = host('chart-data-2'), cx = 144, cy = 181, r1 = 118, r0 = 76;
    function band(t0, t1, fill) { var a = function (t, r) { var th = Math.PI * t; return [h.X(cx - r * Math.cos(th)), cy - r * Math.sin(th)]; }, sw = RTL ? 0 : 1;
      var p1 = a(t0, r1), p2 = a(t1, r1), p3 = a(t1, r0), p4 = a(t0, r0);
      E('path', { d: 'M' + p1 + ' A' + r1 + ',' + r1 + ' 0 0 ' + sw + ' ' + p2 + ' L' + p3 + ' A' + r0 + ',' + r0 + ' 0 0 ' + (1 - sw) + ' ' + p4 + 'Z', fill: fill, stroke: '#fff', 'stroke-width': 1.5 }, h.s); }
    var f = Math.max(0, Math.min(1, d.value / d.max)); band(f, 1, d.rest); band(0, f, d.color);
  })();
  // أعمدة متدرّجة بشبكة متقطعة وقاعدة بعلامات: L = {base, h, gx1, gx2, x0, step, bw, labY}
  function bars(h, d, vals, max, grid, L, color) { var k = L.h / max;
    for (var j = 1; j <= grid; j++) hline(h, L.gx1, L.gx2, L.base - j * L.h / grid, '#DDDDDD', '4 3', 1);
    hline(h, L.gx1, L.gx2, L.base, '#BFBFBF', null, 1);
    for (var t = 0; t <= vals.length; t++) { var tx = h.X(L.gx1 + t * (L.gx2 - L.gx1) / vals.length); E('line', { x1: tx, y1: L.base, x2: tx, y2: L.base + 5, stroke: '#BFBFBF', 'stroke-width': 1 }, h.s); }
    vals.forEach(function (v, i) { var bh = v * k, x = L.x0 + i * L.step; E('rect', { x: h.R(x, L.bw), y: L.base - bh, width: L.bw, height: bh, fill: grad(color) }, h.s);
      if (d.categories) h.T(x + L.bw / 2, L.labY, d.categories[i], { size: 12, fill: '#595959' }); });
  }
  (function () { var d = J('chart-data-4'); d.charts.forEach(function (c, i) { bars(host('chart-data-4', i), d, c.values, c.max, c.grid,
    { base: 339, h: 141, gx1: 39, gx2: 238, x0: 48, step: 50, bw: 33, labY: 357 }, d.color); }); })();
  (function () { var d = J('chart-data-7'); bars(host('chart-data-7'), d, d.values, d.max, 5, { base: 162, h: 143, gx1: 507, gx2: 1135, x0: 517, step: 52.2, bw: 34, labY: 178 }, d.color); })();
  // خطوط مصغّرة بمساحة شفافة (الشريحة 7) + أشرطة التقدّم
  (function () { var d = J('chart-data-5');
    d.charts.forEach(function (c, i) { var h = host('chart-data-5', i), k = 104 / d.max;
      area(h, c.values.map(function (v, j) { return [193 + j * 33.2, 160 - v * k]; }), 160, c.color, c.color, 2.5, 0.55); });
    var bars = document.querySelectorAll('.s7 .pg i'); d.progress.forEach(function (p, i) { if (bars[i]) bars[i].style.width = p + '%'; });
  })();
  // اتجاهات الاختناقات (الشريحة 8)
  (function () { var d = J('chart-data-6');
    d.charts.forEach(function (vals, i) { var h = host('chart-data-6', i), k = 110 / d.max;
      area(h, vals.map(function (v, j) { return [48 + j * 52.4, 166 - v * k]; }), 166, d.color, '#FF5A60', 3); });
  })();
  // أعمدة مصغّرة متدرّجة (الشريحة 10)
  (function () { var d = J('chart-data-8');
    d.charts.forEach(function (c, i) { var h = host('chart-data-8', i), k = 61 / d.max;
      c.values.forEach(function (v, j) { var bh = v * k; E('rect', { x: h.R(28 + j * 27.3, 18), y: 147 - bh, width: 18, height: bh, fill: grad(c.color) }, h.s); }); });
  })();
"""

TXT = {'en': 'This is a sample text. Insert desired text.', 'ar': 'هذا نص توضيحي. أدرج النص المطلوب.'}
STR = {
    'en': {
        'URL': 'www.your-website.com', 'W1': 'WEBSITE', 'W2': 'PERFORMANCE', 'W3': 'REPORT', 'SUB': 'PRESENTATION TEMPLATE', 'EDIT': 'Edit your text here',
        'ALT_ART': 'Illustration of report pages with charts and a hand holding a pen',
        'T2': 'Executive Summary Slide Template',
        'K1L': 'Performance', 'K1V': '85/100', 'K1B': '▲ 4,5%', 'K1S': 'vs 56/100 last period',
        'K2L': 'Total  Page Load Time', 'K2V': '1.9s', 'K2B': '▲ +23%', 'K2S': 'vs 3.2s last period',
        'K3L': 'Total  Page Size', 'K3V': '2.1 MB', 'K3B': '▲ -18%', 'K3S': 'vs 4.2 MB last period',
        'K4L': 'Est. Conversion  Impact', 'K4V': '+27.1%', 'K4B': '▲ +12%', 'K4S': 'vs +5.25% last period',
        'TVL': 'Total  Visit', 'TVV': '446.7K', 'TVB': '▲ 24,4%', 'TVS': 'vs last period',
        'HSL': 'Overall  Health  Score', 'HSV': '89', 'HSM': '/100', 'HSN': 'Health Score',
        'T3': 'Website Performance Scorecard Slide Template',
        'S1L': 'Performance', 'S1V': '89', 'S1B': 'GOOD', 'S1S': 'vs 72 last period',
        'S2L': 'Accessibility', 'S2V': '92', 'S2B': 'GOOD', 'S2S': 'vs 72 last period',
        'S3L': 'Best Practices', 'S3V': '72', 'S3B': 'AVERAGE', 'S3S': 'vs 72 last period',
        'S4L': 'SEO', 'S4V': '97', 'S4B': 'GOOD', 'S4S': 'vs 72 last period',
        'DRH': 'December Report', 'DRP': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text. Add text here. This is a sample text.',
        'DRB1': 'Add bullet point content here', 'DRB2': 'This is sample for bullet point text', 'BTN1': 'Analyze this', 'BTN2': 'Download',
        'T4': 'Performance Trends Slide Template', 'T4C': 'Add title here',
        'F1V': '+32%', 'F1N': 'Flight Bookings', 'F1T': 'This is a sample text. Insert your desired text here.',
        'F2V': '+24%', 'F2N': 'Hotel Reservations', 'F2T': 'This is a sample text. Insert your desired text here.',
        'T5': 'Core Web Vitals Dashboard Slide Template', 'C1L': 'LCP', 'C1V': '2.1s', 'C2L': 'INP', 'C2V': '110ms', 'C3L': 'CLS', 'C3V': '0.03',
        'C4L': 'TTFB', 'C4V': '180ms', 'VSL': 'vs last period', 'BAN': 'Your website is performing well. Keep up the good work!',
        'T6': 'User Experience &amp; Page Journey Analysis', 'TH1': 'Metric', 'TH2': 'Homepage', 'TH3': 'Page 1', 'TH4': 'Page 2', 'TH5': 'Page 3', 'TH6': 'Page 4',
        'R1': 'Load Time', 'R2': 'INP', 'R3': 'CLS', 'R4': 'Page Size',
        'T7': 'Resource &amp; Load Analysis Slide Template', 'R1L': 'Images', 'R1V': '2.1 MB', 'R2L': 'JavaScript', 'R2V': '0.6 MB', 'R3L': 'Other', 'R3V': '0.1 MB',
        'TP1H': 'Images are the<br>heaviest factor', 'TP2H': 'Reduce JavaScript<br>impact', 'TP3H': 'Optimize fonts<br>and styles', 'TP4H': 'Focus on faster<br>load time',
        'TP1T': 'This is a sample text.<br>Insert desired text.', 'TP2T': 'This is a sample text.<br>Insert desired text.',
        'TP3T': 'This is a sample text.<br>Insert desired text.', 'TP4T': 'This is a sample text.<br>Insert desired text.',
        'T8': 'Performance<br>Bottlenecks<br>Slide Template', 'X': '1.3x', 'XS': 'Add text here',
        'XP': 'This is a sample text. Insert your desired text here. Add text here. This is a sample text. Add text here.',
        'POOR': 'POOR', 'BN1H': 'Large Image Sizes', 'BN2H': 'Third Party Scripts', 'BN3H': 'High JavaScript  Usage', 'BN4H': 'Render Resources',
        'BNT': 'Add your sample text here.',
        'T9': 'Optimization Matrix', 'OM1B': 'High Priority', 'OM2B': 'Med Priority', 'OM3B': 'Low Priority', 'OM4B': 'Ongoing',
        'OM1H': 'Optimize Images', 'OM2H': 'Reduce JavaScript', 'OM3H': 'Optimize CSS', 'OM4H': 'Web Performance', 'OMT': 'This is a sample text.<br>Insert desired text.',
        'YR': 'Yearly Report', 'YRP': 'This is a sample text. Insert your desired text here. This is a sample text. Insert your desired text here.',
        'T10': 'Business Impact Slide Template', 'BI1L': 'Reduction in Bounce Rate', 'BI2L': 'Increase in Pages / Session', 'BI3L': 'Increase in Conversion Rate',
        'T11': 'Implementation Roadmap Slide Template', 'Y1': '2026', 'Y2': '2028', 'Y3': '2032', 'Y4': '2034',
        'RM1H': 'Planning<br>&amp; Setup', 'RM2H': 'Quick<br>Performance', 'RM3H': 'Performance<br>Optimization', 'RM4H': 'Performance<br>Continuous Monitoring',
        'RM1T': 'This is a sample text. Insert desired text. This is a text. Insert desired text.',
        'RM2T': 'This is a sample text. Insert desired text. This is a text. Insert desired text.',
        'RM3T': 'This is a sample text. Insert desired text. This is a text. Insert desired text.',
        'RM4T': 'This is a sample text. Insert desired text. This is a text. Insert desired text. This is a text. Insert desired text. Add text here. This is a sample text. Insert desired text.',
        'T12': 'Recommendation<br>&amp; Next Steps Slide', 'N1': '01', 'N2': '02', 'N3': '03',
        'NS1H': 'Review &amp; Approve This Report', 'NS2H': 'Prioritize &amp; Plan Optimizations', 'NS3H': 'Implement &amp; Test Improvements',
        'NS1T': 'This is a sample text. Insert desired text. This is a text. Insert desired text.',
        'NS2T': 'This is a sample text. Insert your desired text here. This is a sample text.',
        'NS3T': 'Insert your desired text here. This is a sample text. Insert your desired text here.',
    },
    'ar': {
        'URL': 'عنوان موقعك الإلكتروني', 'W1': 'تقرير', 'W2': 'أداء الموقع', 'W3': 'الإلكتروني', 'SUB': 'قالب عرض تقديمي', 'EDIT': 'حرّر النص هنا',
        'ALT_ART': 'رسم توضيحي لصفحات تقرير برسوم بيانية ويد تمسك قلمًا',
        'T2': 'قالب شريحة الملخص التنفيذي',
        'K1L': 'الأداء', 'K1V': '<bdi dir="ltr">85/100</bdi>', 'K1B': '<bdi dir="ltr">▲ 4,5%</bdi>', 'K1S': 'مقابل <bdi dir="ltr">56/100</bdi> في الفترة السابقة',
        'K2L': 'إجمالي زمن تحميل الصفحة', 'K2V': '<bdi dir="ltr">1.9 ث</bdi>', 'K2B': '<bdi dir="ltr">▲ +23%</bdi>', 'K2S': 'مقابل <bdi dir="ltr">3.2 ث</bdi> في الفترة السابقة',
        'K3L': 'إجمالي حجم الصفحة', 'K3V': '<bdi dir="ltr">2.1 MB</bdi>', 'K3B': '<bdi dir="ltr">▲ -18%</bdi>', 'K3S': 'مقابل <bdi dir="ltr">4.2 MB</bdi> في الفترة السابقة',
        'K4L': 'الأثر المقدَّر على التحويل', 'K4V': '<bdi dir="ltr">+27.1%</bdi>', 'K4B': '<bdi dir="ltr">▲ +12%</bdi>', 'K4S': 'مقابل <bdi dir="ltr">+5.25%</bdi> في الفترة السابقة',
        'TVL': 'إجمالي الزيارات', 'TVV': '<bdi dir="ltr">446.7K</bdi>', 'TVB': '<bdi dir="ltr">▲ 24,4%</bdi>', 'TVS': 'مقابل الفترة السابقة',
        'HSL': 'درجة الصحة العامة', 'HSV': '89', 'HSM': '<bdi dir="ltr">/100</bdi>', 'HSN': 'درجة الصحة',
        'T3': 'قالب شريحة بطاقة أداء الموقع',
        'S1L': 'الأداء', 'S1V': '89', 'S1B': 'جيد', 'S1S': 'مقابل 72 في الفترة السابقة',
        'S2L': 'إمكانية الوصول', 'S2V': '92', 'S2B': 'جيد', 'S2S': 'مقابل 72 في الفترة السابقة',
        'S3L': 'أفضل الممارسات', 'S3V': '72', 'S3B': 'متوسط', 'S3S': 'مقابل 72 في الفترة السابقة',
        'S4L': 'تحسين محركات البحث', 'S4V': '97', 'S4B': 'جيد', 'S4S': 'مقابل 72 في الفترة السابقة',
        'DRH': 'تقرير ديسمبر', 'DRP': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا. هذا نص توضيحي.',
        'DRB1': 'أضف محتوى النقطة هنا', 'DRB2': 'هذا مثال لنص النقطة', 'BTN1': 'حلّل هذا', 'BTN2': 'تنزيل',
        'T4': 'قالب شريحة اتجاهات الأداء', 'T4C': 'أضف العنوان هنا',
        'F1V': '<bdi dir="ltr">+32%</bdi>', 'F1N': 'حجوزات الطيران', 'F1T': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'F2V': '<bdi dir="ltr">+24%</bdi>', 'F2N': 'حجوزات الفنادق', 'F2T': 'هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'T5': 'قالب شريحة لوحة مؤشرات الويب الأساسية', 'C1L': 'زمن عرض أكبر محتوى', 'C1V': '<bdi dir="ltr">2.1 ث</bdi>', 'C2L': 'التفاعل حتى العرض التالي',
        'C2V': '<bdi dir="ltr">110ms</bdi>', 'C3L': 'إزاحة التخطيط التراكمية', 'C3V': '0.03', 'C4L': 'زمن وصول أول بايت', 'C4V': '<bdi dir="ltr">180ms</bdi>',
        'VSL': 'مقابل الفترة السابقة', 'BAN': 'موقعك يحقق أداءً جيدًا. واصل العمل الرائع!',
        'T6': 'تحليل تجربة المستخدم ورحلة الصفحات', 'TH1': 'المقياس', 'TH2': 'الصفحة الرئيسية', 'TH3': 'الصفحة 1', 'TH4': 'الصفحة 2', 'TH5': 'الصفحة 3', 'TH6': 'الصفحة 4',
        'R1': 'زمن التحميل', 'R2': 'زمن التفاعل', 'R3': 'إزاحة التخطيط', 'R4': 'حجم الصفحة',
        'T7': 'قالب شريحة تحليل الموارد والتحميل', 'R1L': 'الصور', 'R1V': '<bdi dir="ltr">2.1 MB</bdi>', 'R2L': 'جافاسكربت', 'R2V': '<bdi dir="ltr">0.6 MB</bdi>',
        'R3L': 'أخرى', 'R3V': '<bdi dir="ltr">0.1 MB</bdi>',
        'TP1H': 'الصور هي<br>العامل الأثقل', 'TP2H': 'تقليل أثر<br>جافاسكربت', 'TP3H': 'تحسين الخطوط<br>والأنماط', 'TP4H': 'التركيز على تسريع<br>زمن التحميل',
        'TP1T': 'هذا نص توضيحي.<br>أدرج النص المطلوب.', 'TP2T': 'هذا نص توضيحي.<br>أدرج النص المطلوب.',
        'TP3T': 'هذا نص توضيحي.<br>أدرج النص المطلوب.', 'TP4T': 'هذا نص توضيحي.<br>أدرج النص المطلوب.',
        'T8': 'قالب شريحة<br>اختناقات<br>الأداء', 'X': '<bdi dir="ltr">1.3x</bdi>', 'XS': 'أضف النص هنا',
        'XP': 'هذا نص توضيحي. أدرج النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي. أضف النص هنا.',
        'POOR': 'ضعيف', 'BN1H': 'أحجام الصور الكبيرة', 'BN2H': 'سكربتات الجهات الخارجية', 'BN3H': 'الاستخدام المرتفع لجافاسكربت', 'BN4H': 'موارد العرض',
        'BNT': 'أضف نصك التوضيحي هنا.',
        'T9': 'مصفوفة التحسين', 'OM1B': 'أولوية عالية', 'OM2B': 'أولوية متوسطة', 'OM3B': 'أولوية منخفضة', 'OM4B': 'مستمر',
        'OM1H': 'تحسين الصور', 'OM2H': 'تقليل جافاسكربت', 'OM3H': 'تحسين أوراق الأنماط', 'OM4H': 'أداء الويب', 'OMT': 'هذا نص توضيحي.<br>أدرج النص المطلوب.',
        'YR': 'التقرير السنوي', 'YRP': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
        'T10': 'قالب شريحة الأثر على الأعمال', 'BI1L': 'انخفاض معدل الارتداد', 'BI2L': 'زيادة الصفحات لكل جلسة', 'BI3L': 'زيادة معدل التحويل',
        'T11': 'قالب شريحة خارطة طريق التنفيذ', 'Y1': '2026', 'Y2': '2028', 'Y3': '2032', 'Y4': '2034',
        'RM1H': 'التخطيط<br>والإعداد', 'RM2H': 'الأداء<br>السريع', 'RM3H': 'تحسين<br>الأداء', 'RM4H': 'الأداء<br>والمراقبة المستمرة',
        'RM1T': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب.',
        'RM2T': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب.',
        'RM3T': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب.',
        'RM4T': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب. أضف النص هنا. هذا نص توضيحي. أدرج النص المطلوب.',
        'T12': 'التوصيات<br>والخطوات التالية', 'N1': '01', 'N2': '02', 'N3': '03',
        'NS1H': 'مراجعة هذا التقرير واعتماده', 'NS2H': 'ترتيب أولويات التحسينات وتخطيطها', 'NS3H': 'تنفيذ التحسينات واختبارها',
        'NS1T': 'هذا نص توضيحي. أدرج النص المطلوب. هذا نص. أدرج النص المطلوب.',
        'NS2T': 'هذا نص توضيحي. أدرج النص المطلوب هنا. هذا نص توضيحي.',
        'NS3T': 'أدرج النص المطلوب هنا. هذا نص توضيحي. أدرج النص المطلوب هنا.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'ops', 'icon': '🌐',
    'name': 'تقرير أداء الموقع الإلكتروني', 'nameEn': 'Website Performance Report',
    'description': '12 شريحة: غلاف، ملخص تنفيذي، بطاقة أداء، اتجاهات، مؤشرات الويب، رحلة الصفحات، الموارد، الاختناقات، التحسين وخارطة الطريق',
    'descriptionEn': '12 slides: cover, summary, scorecard, trends, web vitals, page journey, resources, bottlenecks, optimization, roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'بطاقة أداء الموقع', 'titleEn': 'Website Performance Scorecard', 'needsData': True},
        {'title': 'اتجاهات الأداء', 'titleEn': 'Performance Trends', 'needsData': True},
        {'title': 'لوحة مؤشرات الويب الأساسية', 'titleEn': 'Core Web Vitals Dashboard', 'needsData': True},
        {'title': 'تحليل تجربة المستخدم ورحلة الصفحات', 'titleEn': 'User Experience & Page Journey Analysis', 'needsData': True},
        {'title': 'تحليل الموارد والتحميل', 'titleEn': 'Resource & Load Analysis', 'needsData': True},
        {'title': 'اختناقات الأداء', 'titleEn': 'Performance Bottlenecks', 'needsData': True},
        {'title': 'مصفوفة التحسين', 'titleEn': 'Optimization Matrix', 'needsData': True},
        {'title': 'الأثر على الأعمال', 'titleEn': 'Business Impact', 'needsData': True},
        {'title': 'خارطة طريق التنفيذ', 'titleEn': 'Implementation Roadmap'},
        {'title': 'التوصيات والخطوات التالية', 'titleEn': 'Recommendation & Next Steps'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط ومحرك الرسوم، وغيّر النصوص والأرقام فقط؛ '
              'قيم الرسوم وتسمياتها (ونسب أشرطة التقدّم في الشريحة 7 ونسبة المقياس في الشريحة 2) في كتل JSON بالمعرّفات chart-data إلى chart-data-9، '
              'والمؤشرات والجدول وشارات الحالة نصوص HTML.'),
}
