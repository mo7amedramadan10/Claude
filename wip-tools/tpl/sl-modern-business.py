# -*- coding: utf-8 -*-
# نموذج «أعمال عصرية»: اثنتا عشرة شريحة بهوية زرقاء (كحلي #06377A وأزرق #1F7AFE) وأشكال متوازية مائلة،
# وصور فوتوغرافية مقصوصة بأشكال مائلة. كل الأشكال الزخرفية في طبقة SVG بحجم الإطار تُعكس كاملة في العربية،
# والصور تُعكس مع قصّها المائل؛ النصوص كلها HTML بخصائص منطقية.
KEY = 'sl-modern-business'
TITLE = {'ar': 'أعمال عصرية', 'en': 'Modern Business'}
COMMENT = 'نموذج «أعمال عصرية»: غلاف بصورة أبراج، نظرة تنفيذية، لمحة بالأرقام، أولويات، جدولان، رسم أعمدة مجمّعة، محرّكات نمو، نموذج تشغيل، خارطة طريق، خلاصات، وشريحة تواصل. طبقة .deco (SVG بإحداثيات الإطار) تُعكس في العربية، والصور .ph تُعكس مع قصّها.'
VARS = '--ink: #2B3537; --navy: #06377A; --accent: #1F7AFE; --light: #94C0FD; --gray-bg: #F2F2F2; --text: #595959; --text-2: #4D4D4D; --line: #D9D9D9; --alt: #F4F9FF; --bg: #FFFFFF;'

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-modern-business/assets/'

STYLE = """  /* طبقات مشتركة: الأشكال الزخرفية والصور تُعكس في العربية */
  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  .ph { position: absolute; display: block; object-fit: cover; }
  html[dir="rtl"] .deco, html[dir="rtl"] .ph { transform: scaleX(-1); }
  .frame h1, .frame h2, .frame h3, .frame p { margin: 0; }
  .abs { position: absolute; }
  .sub { position: absolute; top: 49px; inset-inline-start: 83px; font-size: 22px; line-height: 30px; color: var(--accent); font-weight: 400; }
  .ttl { position: absolute; top: 91px; inset-inline-start: 82px; font-size: 56px; line-height: 63px; font-weight: 700; color: var(--ink); letter-spacing: -0.6px; }
  .tx { font-size: 18.5px; line-height: 25.6px; color: var(--text); }
  .hd { font-size: 23px; line-height: 29px; font-weight: 700; color: var(--ink); }
  .ic { color: #BFBFBF; }
  .ic svg { width: 100%; height: 100%; }
  html[lang="ar"] .ttl { letter-spacing: 0; font-weight: 800; }
  html[lang="ar"] .tx { line-height: 27px; }
  .logo { position: absolute; display: flex; align-items: center; gap: 13px; }
  .logo svg { width: 56px; height: 58px; flex: none; }
  .logo span { font-size: 16px; line-height: 23px; letter-spacing: 2.4px; }
  html[lang="ar"] .logo span { letter-spacing: 0; font-size: 17px; }
  .star { position: absolute; }
  /* 1: الغلاف */
  .s1 .logo { top: 85px; inset-inline-start: 100px; color: #000; }
  .s1 .big { position: absolute; top: 225px; inset-inline-start: 100px; font-size: 94px; line-height: 88px; font-weight: 700; letter-spacing: -1px; color: var(--ink); }
  .s1 .big span { display: block; color: #0A3981; }
  html[lang="ar"] .s1 .big { font-size: 100px; line-height: 104px; top: 212px; font-weight: 800; letter-spacing: 0; }
  .s1 .tick { position: absolute; top: 452px; inset-inline-start: 47px; width: 17px; height: 64px; background: var(--accent); }
  .s1 .bar { position: absolute; top: 452px; inset-inline-start: 72px; width: 573px; height: 64px; background: linear-gradient(to right, #1F7AFE, #06377A); color: #fff; font-size: 31px; letter-spacing: 5.4px; padding-inline-start: 31px; display: flex; align-items: center; }
  html[dir="rtl"] .s1 .bar { background: linear-gradient(to left, #1F7AFE, #06377A); letter-spacing: 0; font-size: 34px; }
  .s1 .lead { position: absolute; top: 562px; inset-inline-start: 97px; width: 448px; font-size: 20.5px; line-height: 29px; color: var(--text); }
  .s1 .ph { top: 0; inset-inline-start: 733px; width: 547px; height: 720px; clip-path: polygon(67px 0, 547px 0, 547px 720px, 0 720px, 113px 267px, 0 267px); }
  /* 2: نظرة تنفيذية */
  .s2 .p1 { position: absolute; top: 279px; inset-inline-start: 86px; width: 405px; }
  .s2 .p2 { position: absolute; top: 380px; inset-inline-start: 86px; width: 405px; }
  .s2 .stat { position: absolute; top: 535px; }
  .s2 .stat b { display: block; font-size: 39px; line-height: 50px; font-weight: 700; color: var(--navy); letter-spacing: -0.5px; }
  .s2 .stat p { margin-top: 10px; width: 120px; font-size: 19.5px; line-height: 25.5px; color: var(--text); }
  .s2 .st1 { inset-inline-start: 141px; } .s2 .st2 { inset-inline-start: 371px; }
  .s2 .star { top: 552px; width: 26px; height: 26px; color: var(--accent); }
  .s2 .sr1 { inset-inline-start: 94px; } .s2 .sr2 { inset-inline-start: 332px; }
  .s2 .num { position: absolute; width: 80px; text-align: center; font-size: 24px; line-height: 30px; font-weight: 700; color: var(--navy); }
  .s2 .n1 { top: 109px; inset-inline-start: 743px; } .s2 .n2 { top: 314px; inset-inline-start: 686px; } .s2 .n3 { top: 518px; inset-inline-start: 642px; }
  .s2 .card { position: absolute; width: 290px; }
  .s2 .card .hd { font-size: 25px; line-height: 32px; margin-bottom: 7px; }
  .s2 .c1 { top: 103px; inset-inline-start: 857px; } .s2 .c2 { top: 308px; inset-inline-start: 801px; width: 345px; } .s2 .c3 { top: 512px; inset-inline-start: 756px; width: 380px; }
  /* 3: لمحة عن الأعمال */
  .s3 .bricks { position: absolute; top: 385px; inset-inline-start: 87px; width: 48px; height: 47px; }
  .s3 .wlead { position: absolute; top: 496px; inset-inline-start: 86px; width: 280px; color: #fff; }
  .s3 .vl { position: absolute; top: 104px; inset-inline-start: 914px; width: 1px; height: 510px; background: var(--line); }
  .s3 .hl { position: absolute; top: 360px; inset-inline-start: 622px; width: 587px; height: 1px; background: var(--line); }
  .s3 .cx { position: absolute; top: 359px; inset-inline-start: 882px; width: 66px; height: 2px; background: var(--navy); }
  .s3 .cy { position: absolute; top: 328px; inset-inline-start: 914px; width: 2px; height: 63px; background: var(--navy); }
  .s3 .cell { position: absolute; width: 235px; }
  .s3 .cell b { display: block; font-size: 70px; line-height: 80px; font-weight: 700; color: var(--accent); letter-spacing: -1px; }
  .s3 .cell .hd { font-size: 22px; margin: 10px 0 13px; }
  .s3 .k1 { top: 93px; inset-inline-start: 626px; } .s3 .k2 { top: 93px; inset-inline-start: 975px; }
  .s3 .k3 { top: 417px; inset-inline-start: 626px; } .s3 .k4 { top: 417px; inset-inline-start: 975px; }
  /* 4: الأولويات الاستراتيجية */
  .s4 .lead { position: absolute; top: 192px; inset-inline-start: 86px; width: 532px; }
  .s4 .ph { top: 0; inset-inline-start: 793px; width: 487px; height: 322px; clip-path: polygon(72px 29px, 270px 29px, 277px 0, 487px 0, 487px 322px, 0 322px); }
  .s4 .col { position: absolute; top: 397px; width: 240px; }
  .s4 .col .tx { width: 225px; }
  .s4 .col .ic { width: 68px; height: 68px; margin-bottom: 44px; }
  .s4 .col .hd { font-size: 25px; line-height: 32px; margin-bottom: 13px; }
  .s4 .q1 { inset-inline-start: 86px; } .s4 .q2 { inset-inline-start: 380px; } .s4 .q3 { inset-inline-start: 674px; } .s4 .q4 { inset-inline-start: 967px; }
  /* 5 و9: الجداول */
  .tbl { position: absolute; inset-inline-start: 55px; width: 1170px; border-collapse: collapse; table-layout: fixed; }
  .tbl th { background: var(--navy); color: #fff; font-size: 20px; font-weight: 700; text-align: start; padding: 0; padding-inline: 19px 8px; }
  .tbl td { font-size: 18px; color: var(--text); text-align: start; padding-inline: 19px 8px; }
  .tbl tbody tr:nth-child(even) td { background: var(--alt); }
  .tbl .b { font-weight: 700; color: var(--text-2); }
  .s5 .sub, .s5 .ttl { inset-inline-start: 0; width: 1280px; text-align: center; }
  .s5 .lead { position: absolute; top: 196px; inset-inline-start: 85px; width: 1110px; text-align: center; }
  .s5 .tbl { top: 279px; } .s5 .tbl th { height: 65px; } .s5 .tbl td { height: 64.4px; }
  .s5 .tbl td:first-child { color: var(--ink); }
  /* 6: الأداء */
  .s6 .panel { position: absolute; top: 0; inset-inline-end: 0; width: 464px; height: 720px; background: var(--gray-bg); }
  .s6 .sub { inset-inline-start: 86px; } .s6 .ttl { inset-inline-start: 84px; }
  .s6 .lead { position: absolute; top: 188px; inset-inline-start: 86px; width: 660px; }
  .s6 .chart { position: absolute; top: 270px; inset-inline-start: 60px; width: 710px; height: 430px; }
  .s6 .chart text { font-family: var(--font); font-size: 13px; fill: var(--text); }
  .s6 .chart text.v { font-size: 16px; font-weight: 700; }
  .s6 .it { position: absolute; inset-inline-start: 860px; width: 380px; display: flex; gap: 33px; }
  .s6 .it .ic { flex: none; width: 58px; height: 58px; color: #C5C5C5; margin-top: -10px; }
  .s6 .it .hd { font-size: 22px; margin-bottom: 9px; }
  .s6 .it .tx { width: 280px; }
  .s6 .r1 { top: 114px; } .s6 .r2 { top: 260px; } .s6 .r3 { top: 406px; } .s6 .r4 { top: 552px; }
  /* 7: محرّكات النمو */
  .s7 .ph { top: 0; inset-inline-start: 0; width: 532px; height: 404px; clip-path: polygon(0 0, 209px 0, 216px 29px, 415px 29px, 505px 404px, 0 404px); }
  .s7 .sub { inset-inline-start: 658px; } .s7 .ttl { inset-inline-start: 657px; }
  .s7 .lead { position: absolute; top: 279px; inset-inline-start: 658px; width: 530px; }
  .s7 .div { position: absolute; top: 448px; width: 1px; height: 241px; background: #D5D6D8; }
  .s7 .dv1 { inset-inline-start: 327px; } .s7 .dv2 { inset-inline-start: 626px; } .s7 .dv3 { inset-inline-start: 925px; }
  .s7 .col { position: absolute; top: 457px; width: 220px; }
  .s7 .col b { display: block; font-size: 44px; line-height: 60px; font-weight: 700; color: var(--accent); }
  .s7 .col .hd { margin: 25px 0 14px; font-size: 22px; }
  .s7 .col .tx { width: 200px; }
  .s7 .q1 { inset-inline-start: 78px; } .s7 .q2 { inset-inline-start: 377px; } .s7 .q3 { inset-inline-start: 676px; } .s7 .q4 { inset-inline-start: 975px; }
  /* 8: نموذج التشغيل */
  .s8 .ph { top: 310px; inset-inline-start: 0; width: 517px; height: 410px; clip-path: polygon(0 0, 197px 0, 206px 37px, 415px 37px, 517px 410px, 0 410px); }
  .s8 .vbar { position: absolute; top: 0; inset-inline-start: 783px; width: 25px; height: 196px; background: linear-gradient(#06377A, #1F7AFE); }
  .s8 .vrail { position: absolute; top: 196px; inset-inline-start: 787px; width: 20px; height: 524px; background: #F8F8F8; }
  .s8 .stg { position: absolute; inset-inline-start: 557px; width: 190px; text-align: end; }
  .s8 .stg .hd { font-size: 22px; line-height: 30px; }
  .s8 .stg span { display: block; margin-top: 15px; font-size: 22px; line-height: 30px; color: var(--text); }
  .s8 .sp { position: absolute; inset-inline-start: 845px; width: 395px; }
  .s8 .g1 { top: 69px; } .s8 .g2 { top: 234px; } .s8 .g3 { top: 399px; } .s8 .g4 { top: 564px; }
  /* 9: المبادرات */
  .s9 .head { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 210px; background: var(--gray-bg); }
  .s9 .tbl { top: 253px; } .s9 .tbl th { height: 65px; } .s9 .tbl td { height: 62px; }
  .s9 .dot { display: inline-block; width: 21px; height: 21px; border-radius: 50%; vertical-align: -4px; margin-inline: -3px 19px; }
  .s9 .tbl td .b { color: var(--text-2); }
  .s9 .foot { position: absolute; top: 650px; inset-inline-start: 0; width: 1280px; height: 70px; background: var(--gray-bg); }
  .s9 .foot p { position: absolute; top: 21px; inset-inline-start: 64px; width: 1150px; }
  /* 10: خارطة الطريق */
  .s10 .pn { position: absolute; top: 106px; inset-inline-start: 997px; width: 200px; color: #fff; }
  .s10 .qt { position: absolute; top: 261px; font-size: 22px; line-height: 30px; font-weight: 700; color: #fff; }
  .s10 .col { position: absolute; top: 361px; width: 230px; }
  .s10 .col .ic { width: 60px; height: 60px; margin-bottom: 38px; }
  .s10 .col .hd { font-size: 22px; margin-bottom: 6px; }
  .s10 .col .tx { width: 200px; }
  .s10 .q1 { inset-inline-start: 84px; } .s10 .q2 { inset-inline-start: 376px; } .s10 .q3 { inset-inline-start: 668px; } .s10 .q4 { inset-inline-start: 959px; }
  .s10 .star { top: 661px; inset-inline-start: 67px; width: 34px; height: 34px; color: var(--accent); }
  .s10 .ft { position: absolute; top: 664px; inset-inline-start: 119px; width: 640px; }
  .s10 .hash { position: absolute; top: 659px; inset-inline-end: 50px; color: #fff; font-size: 18px; line-height: 26px; }
  /* 11: الخلاصات */
  .s11 .ph { top: 0; inset-inline-start: 498px; width: 782px; height: 377px; clip-path: polygon(445px 0, 782px 0, 782px 377px, 0 377px, 114px 35px, 433px 35px); }
  .s11 .sub { inset-inline-start: 86px; }
  .s11 .lead { position: absolute; top: 266px; inset-inline-start: 86px; width: 356px; }
  .s11 .quote { position: absolute; top: 92px; inset-inline-start: 962px; width: 291px; height: 316px; background: linear-gradient(#06377A, #1F7AFE); color: #fff; }
  .s11 .quote .star { top: 45px; inset-inline-start: 45px; width: 46px; height: 46px; color: #fff; }
  .s11 .quote p { position: absolute; top: 133px; inset-inline-start: 43px; width: 225px; font-size: 27px; line-height: 35px; }
  .s11 .col { position: absolute; top: 463px; width: 250px; }
  .s11 .col b { display: block; font-size: 24px; line-height: 32px; font-weight: 700; color: var(--accent); }
  .s11 .col .hd { font-size: 19.5px; margin: 28px 0 9px; letter-spacing: 0.2px; }
  .s11 .col .tx { width: 218px; }
  html[lang="ar"] .s11 .col .tx, html[lang="ar"] .s7 .col .tx, html[lang="ar"] .s10 .col .tx { width: 220px; }
  .s11 .q1 { inset-inline-start: 83px; } .s11 .q2 { inset-inline-start: 383px; } .s11 .q3 { inset-inline-start: 683px; } .s11 .q4 { inset-inline-start: 983px; }
  /* 12: تواصل معنا */
  .s12 { background: linear-gradient(#06377A 0%, #06377A 8%, #1F7AFE 100%); color: #fff; }
  .s12 .star { top: 237px; inset-inline-start: 251px; width: 46px; height: 46px; color: #fff; }
  .s12 .git { position: absolute; top: 243px; inset-inline-start: 314px; font-size: 26px; line-height: 36px; }
  .s12 .big { position: absolute; top: 302px; inset-inline-start: 246px; font-size: 92px; line-height: 95px; font-weight: 700; letter-spacing: -1px; }
  html[lang="ar"] .s12 .big { font-weight: 800; letter-spacing: 0; line-height: 110px; top: 290px; }
  .s12 .ct { position: absolute; top: 640px; font-size: 20px; line-height: 28px; color: #D6E4FF; }
  .s12 .ct1 { inset-inline-start: 260px; } .s12 .ct2 { inset-inline-start: 612px; }
  .s12 .logo { top: 617px; inset-inline-start: 964px; color: #fff; }"""

# أيقونات بسيطة مضمّنة (24×24، currentColor)
ICONS = {
    'star': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 0C12.9 7.6 16.4 11.1 24 12 16.4 12.9 12.9 16.4 12 24 11.1 16.4 7.6 12.9 0 12 7.6 11.1 11.1 7.6 12 0Z"/></svg>',
    'logo': '<svg viewBox="0 0 60 60" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M19 8C27 6 43 10 48 14 51 17 51 40 47 46 41 50 21 53 14 50 9 46 8 22 11 16 13 11 15 9 19 8ZM17 18C23 16 39 18 43 21 44 25 44 36 42 40 36 42 23 44 18 42 15 38 14 24 17 18Z"/><path d="M10 19 17 10 21 15 14 22Z"/></svg>',
    'bricks': '<svg viewBox="0 0 48 47" fill="#95C1FF" aria-hidden="true"><rect x="0" y="0" width="30" height="21" rx="3"/><rect x="34" y="0" width="14" height="21" rx="3"/><rect x="0" y="25" width="14" height="22" rx="3"/><rect x="18" y="25" width="30" height="22" rx="3"/></svg>',
    'buildings': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5 2h7v20H5zM14 9h6v13h-6zM0 12h5v10H0z"/><g fill="#fff"><rect x="6.5" y="4" width="1.6" height="1.6"/><rect x="9.3" y="4" width="1.6" height="1.6"/><rect x="6.5" y="7.5" width="1.6" height="1.6"/><rect x="9.3" y="7.5" width="1.6" height="1.6"/><rect x="6.5" y="11" width="1.6" height="1.6"/><rect x="9.3" y="11" width="1.6" height="1.6"/><rect x="6.5" y="14.5" width="1.6" height="1.6"/><rect x="9.3" y="14.5" width="1.6" height="1.6"/><rect x="15.4" y="11" width="1.4" height="1.6"/><rect x="17.6" y="11" width="1.4" height="1.6"/><rect x="15.4" y="14.5" width="1.4" height="1.6"/><rect x="17.6" y="14.5" width="1.4" height="1.6"/><rect x="15.4" y="18" width="1.4" height="1.6"/><rect x="17.6" y="18" width="1.4" height="1.6"/><rect x="1.4" y="14.5" width="1.4" height="1.6"/><rect x="1.4" y="18" width="1.4" height="1.6"/><rect x="7.8" y="18.5" width="1.8" height="3.5"/></g></svg>',
    'pie': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M11 3.1A9.5 9.5 0 1 0 20.9 13H11z"/><path d="M13 1.5V11h9.5A9.5 9.5 0 0 0 13 1.5z"/><path d="M13.6 13.4h8.2a9.3 9.3 0 0 1-2.4 5.4z"/></svg>',
    'briefcase': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8.5 3h7a1.5 1.5 0 0 1 1.5 1.5V7h-2V5h-6v2H7V4.5A1.5 1.5 0 0 1 8.5 3z"/><path d="M1 8h22v5H1z"/><path d="M1 14.3h22V21H1z"/></svg>',
    'brain': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M7 4.2c1-1.6 3.3-2 4.8-.9 1.4-1 3.5-.8 4.6.5 1.8-.2 3.4 1 3.7 2.8 1.6.7 2.4 2.5 1.8 4.1.6 1.6-.1 3.5-1.7 4.2-.4 1.7-2.1 2.8-3.8 2.5-.6.5-1.4.8-2.2.8v4.6h-2.6v-5c-1 .2-2-.1-2.7-.8-1.7.4-3.4-.4-4-2-1.7-.4-2.8-2-2.5-3.7C1.4 9.7 1.6 7.6 3 6.6c.4-1.7 2.2-2.8 4-2.4z"/><g fill="none" stroke="#fff" stroke-width="1.1" stroke-linecap="round"><path d="M12 4.6V16M12 7.8c-1.5 0-2.6 1-2.6 2.4M12 7.8c1.8 0 3 1 3 2.6M15 10.4c1.5 0 2.6-.8 3.1-2M9.4 10.2c-1.4 0-2.6-.6-3.2-1.8M12 12.8c1.5 0 2.6.7 3.1 1.9M12 12.4c-1.4 0-2.5.6-3.1 1.7M17.6 12.4c1.4 0 2.4.5 3 1.3M6.4 11.9c-1.3.2-2.2.9-2.6 1.8"/></g></svg>',
    'coins': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><ellipse cx="8" cy="5" rx="7" ry="2.6"/><path d="M1 6.3c0 1.5 3.1 2.7 7 2.7s7-1.2 7-2.7v2.1C15 9.8 11.9 11 8 11S1 9.8 1 8.4z"/><path d="M1 9.7c0 1.5 3.1 2.7 7 2.7 1 0 2-.1 2.9-.3v2.1c-.9.2-1.9.3-2.9.3-3.9 0-7-1.2-7-2.7z"/><ellipse cx="16" cy="13" rx="7" ry="2.6"/><path d="M9 14.3c0 1.5 3.1 2.7 7 2.7s7-1.2 7-2.7v2.1c0 1.4-3.1 2.6-7 2.6s-7-1.2-7-2.6z"/><path d="M9 17.7c0 1.5 3.1 2.7 7 2.7s7-1.2 7-2.7v2.1c0 1.5-3.1 2.7-7 2.7s-7-1.2-7-2.7z"/></svg>',
    'masks': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path fill-rule="evenodd" d="M11 1h12v8.5c0 3.6-2.7 6.5-6 6.5s-6-2.9-6-6.5zm2.5 4.2v1.6h2.6V5.2zm4.6 0v1.6h2.6V5.2zm-3.7 4.3c.8 1.6 1.8 2.4 2.7 2.4s1.9-.8 2.7-2.4z"/><path fill-rule="evenodd" d="M1 8h11v8c0 3.5-2.5 6.3-5.5 6.3S1 19.5 1 16zm2.2 3.5v1.5h2.4v-1.5zm4.2 0v1.5h2.4v-1.5zm-3.4 7.3h5c-.6-1.3-1.5-2-2.5-2s-1.9.7-2.5 2z"/></svg>',
    'network': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.1"><path d="M5 9 10 5.5 17.5 4 19 9.5 13 13 5 9M13 13l-6 3.5-3 4.5M13 13l5 3.5M10 5.5 13 13M19 9.5 21.5 15"/><circle cx="10" cy="5.5" r="2.2"/><circle cx="17.5" cy="4" r="2.6"/><circle cx="5" cy="9" r="3"/><circle cx="13" cy="13" r="3.2"/><circle cx="19" cy="9.5" r="2"/><circle cx="18" cy="16.5" r="1.8"/><circle cx="4" cy="21" r="1.8"/><circle cx="21.5" cy="15" r="1.5"/></g><circle cx="17.5" cy="3.4" r="1"/><path d="M15.8 5.6a1.8 1.8 0 0 1 3.4 0z"/><circle cx="5" cy="8.3" r="1.2"/><path d="M2.8 11a2.3 2.3 0 0 1 4.4 0z"/><circle cx="13" cy="12.2" r="1.3"/><path d="M10.6 15.2a2.5 2.5 0 0 1 4.8 0z"/></svg>',
    'hub': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><g stroke="currentColor" stroke-width="1.6"><path d="M12 12 12 2.5M12 12 3 8.5M12 12 21 8.5M12 12 5.5 21M12 12 18.5 21"/></g><circle cx="12" cy="12" r="3.6"/><circle cx="12" cy="2.5" r="2.2"/><circle cx="3" cy="8.5" r="2.2"/><circle cx="21" cy="8.5" r="2.2"/><circle cx="5.5" cy="21" r="2.2"/><circle cx="18.5" cy="21" r="2.2"/></svg>',
    'hands': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><g id="hnd"><path d="M12 11.2 10.6 4.4 9.6 1.8a.8.8 0 0 1 1.4-.6l1.2 2.2.1-2.6a.8.8 0 0 1 1.6 0l.1 2.8.8-2.2a.8.8 0 0 1 1.5.5l-1 3.7.7-.9a.8.8 0 0 1 1.3 1L14 9.3z"/></g><use href="#hnd" transform="rotate(72 12 12)"/><use href="#hnd" transform="rotate(144 12 12)"/><use href="#hnd" transform="rotate(216 12 12)"/><use href="#hnd" transform="rotate(288 12 12)"/></svg>',
    'flame': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13 1c.6 3.4-1 5.2-2.7 7.3C8.6 10.4 6.5 12.6 6.5 16.2 6.5 20 9 23 12.5 23s6-2.6 6-6.4c0-2.6-1.2-4.4-2.4-5.9.1 1.8-.4 3.3-1.6 4.1.3-3.1-.6-5.5-1.8-7.6 1.6 4.2-.7 6-2 8.5-.8 1.5-.4 3.4.8 4.6-2.8-.4-4.2-2.5-4-5.2.3-3.2 2.9-5.3 4.7-8.4 1.1-2 1.4-4 .8-6.1z"/></svg>',
    'puzzle': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M2 8h4.2a2 2 0 1 1 3.6 0H12v4.2a2 2 0 1 0 0 3.6V21H2v-5.2a2 2 0 1 0 0-3.6z"/><path d="M13.2 13.2v-2.4a2 2 0 1 0 0-3.6V2.8h4a2 2 0 1 1 3.6 0H23v10.4h-4.6a2 2 0 1 1-3.6 0z" transform="rotate(-12 18 8)"/><path d="M13.2 14.2H17a2 2 0 1 0 3.6 0H22V22h-8.8v-3.4a2 2 0 1 0 0-3.6z"/></svg>',
    'handshake': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M0 8.5 3 5l3.2 2.7-3.1 3.7zM24 8.5 21 5l-3.2 2.7 3.1 3.7z"/><path d="M6.9 8.3l3.4-1.8c1.1-.6 2.2-.5 3.2.1l1.6 1-3.1 2.2c-.6.4-1.4.3-1.8-.2-.3-.4-.8-.5-1.2-.2L4 13.8 3.9 11.9z"/><path d="M17.1 8.4 20.1 12l-1.3 1.6-5.4-3.4 1.6-1.1c.8-.5 1.7-.6 2.1-.7z"/><path d="M4.8 14.6l4.7-3.7 8.8 4c.7.4.7 1.3.1 1.8-.4.3-1 .3-1.4 0l-2.2-1.5 1.9 2c.5.5.4 1.3-.2 1.6-.4.3-1 .2-1.4-.2l-1.8-1.6 1.4 1.7c.4.5.3 1.2-.2 1.5-.5.3-1.1.2-1.4-.2l-1.4-1.4.7 1c.3.5.1 1.1-.4 1.3-.4.2-1 .1-1.3-.3z"/></svg>',
}


def ic(name, cls='ic'):
    return '<div class="%s">%s</div>' % (cls, ICONS[name])


# تدرّجات الأشكال (تُعرَّف مرة خارج الشرائح)
GLOBAL_DEFS = ('<defs>'
               '<linearGradient id="mbv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#1F7AFE"/></linearGradient>'
               '<linearGradient id="mbh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#1F7AFE"/></linearGradient>'
               '<linearGradient id="mb9a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#1966D8"/></linearGradient>'
               '<linearGradient id="mb9b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#1155B6"/></linearGradient>'
               '<linearGradient id="mb12a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#165DC7"/></linearGradient>'
               '<linearGradient id="mb12b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06377A"/><stop offset="1" stop-color="#0C4A9F"/></linearGradient>'
               '<linearGradient id="mb12c" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1256B7"/><stop offset="1" stop-color="#1A6CE2"/></linearGradient>'
               '</defs>')


def deco(*polys):
    """طبقة SVG بإحداثيات الإطار؛ كل عنصر (نقاط، تعبئة)."""
    return ('<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">'
            + ''.join('<polygon points="%s" fill="%s"/>' % (p, f) for p, f in polys) + '</svg>')


def photo(name, alt):
    return '<img class="ph" src="%s%s.jpg" alt="§%s§">' % (A, name, alt)


SUB = '<p class="sub">§SUB§</p>'

S1 = ('\n    ' + photo('towers', 'ALT1')
      + deco(('778,0 848,0 818,120 748,120', 'url(#mbv)'), ('823,305 906,305 803,720 720,720', 'url(#mbv)'))
      + '\n    <div class="logo">' + ICONS['logo'] + '<span>§LOGO1§<br>§LOGO2§</span></div>'
      + '\n    <h1 class="big">§COV1§<span>§COV2§</span></h1>'
      + '\n    <div class="tick"></div><div class="bar">§COV3§</div>'
      + '\n    <p class="lead">§COVP§</p>\n  ')

S2 = ('\n    ' + deco(('710,0 1280,0 1280,720 530,720', '#06377A'), ('691,0 711,0 531,720 511,720', '#1F7AFE'),
                      ('0,481 608,481 548,720 0,720', '#F2F2F2'),
                      ('777,71 1203,71 1203,240 735,240', '#FFFFFF'), ('720,275 1203,275 1203,444 678,444', '#FFFFFF'),
                      ('672,479 1203,479 1203,648 630,648', '#FFFFFF'),
                      ('759,89 829,89 808,159 738,159', '#94C0FD'), ('700,294 774,294 754,364 680,364', '#94C0FD'),
                      ('657,498 728,498 708,568 637,568', '#94C0FD'))
      + '\n    ' + SUB + '<h1 class="ttl">§T2A§<br>§T2B§</h1>'
      + '\n    <p class="tx p1">§P2A§</p><p class="tx p2">§P2B§</p>'
      + '\n    <div class="star sr1">' + ICONS['star'] + '</div><div class="stat st1"><b>§K2A§</b><p>§K2T§</p></div>'
      + '\n    <div class="star sr2">' + ICONS['star'] + '</div><div class="stat st2"><b>§K2B§</b><p>§K2T§</p></div>'
      + ''.join('\n    <span class="num n%d">§N%d§</span><div class="card c%d"><h2 class="hd">§C2H%d§</h2><p class="tx">§C2P%d§</p></div>' % (i, i, i, i, i) for i in (1, 2, 3))
      + '\n  ')

S3 = ('\n    ' + deco(('0,0 567,0 494,298 0,298', '#F2F2F2'), ('0,298 510,298 405,720 0,720', 'url(#mbv)'),
                      ('462,493 512,493 458,720 408,720', 'url(#mbv)'))
      + '\n    ' + SUB + '<h1 class="ttl">§T3A§<br>§T3B§</h1>'
      + '\n    <div class="bricks">' + ICONS['bricks'] + '</div><p class="tx wlead">§P3§</p>'
      + '\n    <div class="vl"></div><div class="hl"></div><div class="cx"></div><div class="cy"></div>'
      + ''.join('\n    <div class="cell k%d"><b>§K3%d§</b><h2 class="hd">§K3H%d§</h2><p class="tx">§K3P%d§</p></div>' % (i, i, i, i) for i in (1, 2, 3, 4))
      + '\n  ')

S4 = ('\n    ' + deco(('0,0 842,0 762,322 0,322', '#F2F2F2')) + photo('building', 'ALT4')
      + '\n    ' + SUB + '<h1 class="ttl">§T4§</h1><p class="tx lead">§P4§</p>'
      + ''.join('\n    <div class="col q%d">%s<h2 class="hd">§Q4H%d§</h2><p class="tx">§Q4P§</p></div>' % (i, ic(n), i)
                for i, n in zip((1, 2, 3, 4), ('buildings', 'pie', 'briefcase', 'brain')))
      + '\n  ')


def table(head, rows):
    h = '<thead><tr>' + ''.join('<th style="width:%dpx">§%s§</th>' % (w, k) for k, w in head) + '</tr></thead>'
    b = '<tbody>' + ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in rows) + '</tbody>'
    return '<table class="tbl">' + h + b + '</table>'


S5_ROWS = [['§M%dA§' % i, '<span class="b">§M%dB§</span>' % i, '<span class="b">§M%dC§</span>' % i, '§M%dD§' % i] for i in range(1, 6)]
S5 = ('\n    ' + deco(('0,0 1280,0 1280,322 0,322', '#F2F2F2'))
      + '\n    ' + SUB + '<h1 class="ttl">§T5§</h1><p class="tx lead">§P5§</p>'
      + '\n    ' + table([('H5A', 293), ('H5B', 236), ('H5C', 203), ('H5D', 438)], S5_ROWS) + '\n  ')

S6 = ('\n    <div class="panel"></div>'
      + '\n    ' + SUB + '<h1 class="ttl">§T6§</h1><p class="tx lead">§P6§</p>'
      + '\n    <svg class="chart" id="mb-chart" viewBox="60 270 710 430" aria-hidden="true"></svg>'
      + ''.join('\n    <div class="it r%d">%s<div><h2 class="hd">§I6H%d§</h2><p class="tx">§I6P§</p></div></div>' % (i, ic(n), i)
                for i, n in zip((1, 2, 3, 4), ('coins', 'masks', 'network', 'hub')))
      + '\n  ')

S7 = ('\n    ' + photo('skyline', 'ALT7')
      + deco(('419,52 441,52 530,404 508,404', '#1F7AFE'), ('212,13 219,13 223,29 216,29', '#1F7AFE'))
      + '\n    ' + SUB + '<h1 class="ttl">§T7A§<br>§T7B§</h1><p class="tx lead">§P7§</p>'
      + '\n    <div class="div dv1"></div><div class="div dv2"></div><div class="div dv3"></div>'
      + ''.join('\n    <div class="col q%d"><b>§N%d§</b><h2 class="hd">§Q7H%dA§<br>§Q7H%dB§</h2><p class="tx">§Q7P§</p></div>' % (i, i, i, i) for i in (1, 2, 3, 4))
      + '\n  ')

S8 = ('\n    ' + photo('office', 'ALT8')
      + deco(('195,320 221,320 228,347 202,347', '#1F7AFE'), ('418,355 442,355 544,720 520,720', '#1F7AFE'))
      + '\n    <div class="vrail"></div><div class="vbar"></div>'
      + '\n    ' + SUB + '<h1 class="ttl">§T8A§<br>§T8B§</h1>'
      + ''.join('\n    <div class="stg g%d"><h2 class="hd">§S8H%d§</h2><span>§S8L%d§</span></div><p class="tx sp g%d">§P8§</p>' % (i, i, i, i) for i in (1, 2, 3, 4))
      + '\n  ')

S9_ROWS = [['§R%dA§' % i, '§R%dB§' % i, '<span class="dot" style="background:%s"></span><span class="b">§R%dC§</span>' % (c, i), '§R%dD§' % i]
           for i, c in zip(range(1, 6), ('#758E95', '#1F7AFE', '#758E95', '#7F7551', '#1F7AFE'))]
S9 = ('\n    <div class="head"></div>'
      + deco(('1003,0 1280,0 1280,210 1047,210', 'url(#mb9a)'), ('970,126 1028,126 1047,210 989,210', 'url(#mb9b)'))
      + '\n    ' + SUB + '<h1 class="ttl">§T9§</h1>'
      + '\n    ' + table([('H9A', 293), ('H9B', 293), ('H9C', 292), ('H9D', 292)], S9_ROWS)
      + '\n    <div class="foot"><p class="tx">§P9§</p></div>\n  ')

S10 = ('\n    ' + deco(('908,0 1280,0 1280,241 870,241', '#06377A'), ('896,0 908,0 870,241 858,241', '#1F7AFE'),
                       ('0,241 303,241 320,313 0,313', 'url(#mbh)'), ('303,241 603,241 620,313 320,313', 'url(#mbh)'),
                       ('603,241 895,241 912,313 620,313', 'url(#mbh)'), ('895,241 1280,241 1280,313 912,313', 'url(#mbh)'),
                       ('0,628 797,628 780,720 0,720', '#F2F2F2'), ('806,628 1280,628 1280,720 792,720', '#06377A'),
                       ('797,628 806,628 792,720 780,720', '#1F7AFE'))
       + '\n    ' + SUB + '<h1 class="ttl">§T10§</h1><p class="tx pn">§P10A§</p>'
       + ''.join('\n    <p class="qt q%d">§Y%d§</p>' % (i, i) for i in (1, 2, 3, 4))
       + ''.join('\n    <div class="col q%d">%s<h2 class="hd">§Q10H%dA§<br>§Q10H%dB§</h2><p class="tx">§Q10P§</p></div>' % (i, ic(n), i, i)
                 for i, n in zip((1, 2, 3, 4), ('hands', 'flame', 'puzzle', 'handshake')))
       + '\n    <div class="star">' + ICONS['star'] + '</div><p class="tx ft">§P10B§</p><p class="hash">§HASH§</p>\n  ')

S11 = ('\n    ' + deco(('0,0 945,0 945,371 0,371', '#F2F2F2')) + photo('openoffice', 'ALT11')
       + '\n    ' + SUB + '<h1 class="ttl">§T11A§<br>§T11B§</h1><p class="tx lead">§P11§</p>'
       + '\n    <div class="quote"><div class="star">' + ICONS['star'] + '</div><p>§QUOTE§</p></div>'
       + ''.join('\n    <div class="col q%d"><b>§N%d§</b><h2 class="hd">§Q11H%d§</h2><p class="tx">§Q11P§</p></div>' % (i, i, i) for i in (1, 2, 3, 4))
       + '\n  ')

S12 = ('\n    ' + deco(('1153,0 1280,0 1280,113 1214,113 1229,49 1141,49', 'url(#mb12c)'),
                       ('998,0 1153,0 1141,48 987,48', '#1E79FD'), ('1074,49 1229,49 1214,113 1059,113', '#1E79FD'),
                       ('1183,113 1280,113 1280,192 1162,192', '#1E79FD'),
                       ('0,444 107,444 41,720 0,720', 'url(#mb12a)'), ('50,555 135,555 95,720 11,720', 'url(#mb12b)'))
       + '\n    <div class="star">' + ICONS['star'] + '</div><p class="git">§GIT§</p>'
       + '\n    <h1 class="big">§T12A§<br>§T12B§</h1>'
       + '\n    <p class="ct ct1">§MAIL§</p><p class="ct ct2"><bdi dir="ltr">+1 (234) 567 890</bdi></p>'
       + '\n    <div class="logo">' + ICONS['logo'] + '<span>§LOGO1§<br>§LOGO2§</span></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]


def bd(x):  # الأرقام داخل bdi في العربية حتى لا ينقلب ترتيبها
    return '<bdi dir="ltr">%s</bdi>' % x


EN_SAMPLE = 'This is a sample text.'
STR = {
    'en': {
        'SUB': 'Add subheading here',
        'ALT1': 'Glass office towers against a blue sky', 'ALT4': 'Modern building facade against the sky', 'ALT7': 'City skyline with glass towers',
        'ALT8': 'Office workspace with plants and city view', 'ALT11': 'Open-plan office with desks',
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'COV1': 'MODERN', 'COV2': 'BUSINESS', 'COV3': 'PRESENTATION TEMPLATE',
        'COVP': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
        'T2A': 'Executive', 'T2B': 'Overview',
        'P2A': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here.',
        'P2B': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
        'K2A': '87%', 'K2B': '$5.2M', 'K2T': 'This is a sample text',
        'N1': '01', 'N2': '02', 'N3': '03', 'N4': '04',
        'C2H1': 'Strategic Direction', 'C2P1': 'This is a sample text. Add your desired text here. Add text here.',
        'C2H2': 'Operational Focus', 'C2P2': 'This is a sample text. Add your desired text here. This is a sample text.',
        'C2H3': 'Team Alignment', 'C2P3': 'This is a sample text. Add your desired text here. Add text here. This is a sample text.',
        'T3A': 'Business', 'T3B': 'Snapshot',
        'P3': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. This is a sample text.',
        'K31': '41', 'K32': '21', 'K33': '86%', 'K34': '16',
        'K3H1': 'Strategic Priorities', 'K3H2': 'Active Initiatives', 'K3H3': 'Execution Progress', 'K3H4': 'Key Indicators',
        'K3P1': 'This is a sample text. Add your desired text here.', 'K3P2': 'This is a sample text. Add your desired text here.',
        'K3P3': 'This is a sample text. Add your desired text here.', 'K3P4': 'Add your text here. This is a sample text.',
        'T4': 'Strategic Priorities',
        'P4': 'This is a sample text. Add your desired text here. This is a sample text. This is a sample text. Add your desired text here.',
        'Q4H1': 'Strengthen<br>Core Business', 'Q4H2': 'Expand Market Opportunities', 'Q4H3': 'Operational Efficiency', 'Q4H4': 'Accelerate Innovation',
        'Q4P': 'This is a sample text. Add your desired text here. This is a sample text.',
        'T5': 'Market Perspective',
        'P5': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here. Add your text here. This is a sample text.',
        'H5A': 'Market Segment', 'H5B': 'Opportunity', 'H5C': 'Priority', 'H5D': 'Next Step',
        'M1A': 'Core Customers', 'M1B': 'High', 'M1C': 'High', 'M1D': 'Add text here.',
        'M2A': 'Emerging Segments', 'M2B': 'Medium', 'M2C': 'High', 'M2D': 'This is a sample text.',
        'M3A': 'Digital Channels', 'M3B': 'High', 'M3C': 'High', 'M3D': 'Add your desired text here.',
        'M4A': 'Strategic Accounts', 'M4B': 'Medium', 'M4C': 'Medium', 'M4D': 'This is a sample text. Add text here.',
        'M5A': 'New Markets', 'M5B': 'Emerging', 'M5C': 'Medium', 'M5D': 'Add your desired text here.',
        'T6': 'Performance Overview',
        'P6': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here. Add your text here.',
        'I6H1': 'Revenue Growth', 'I6H2': 'Customer Engagement', 'I6H3': 'Operational Efficiency', 'I6H4': 'Strategic Delivery',
        'I6P': 'This is a sample text. Add your desired text here.',
        'T7A': 'Business', 'T7B': 'Growth Drivers',
        'P7': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your text here.',
        'Q7H1A': 'Customer', 'Q7H1B': 'Value', 'Q7H2A': 'Commercial', 'Q7H2B': 'Expansion', 'Q7H3A': 'Operational', 'Q7H3B': 'Excellence',
        'Q7H4A': 'Innovation', 'Q7H4B': 'Capability', 'Q7P': 'This is a sample text. Add your text here.',
        'T8A': 'Operating', 'T8B': 'Model',
        'S8H1': 'Stage 1', 'S8H2': 'Stage 2', 'S8H3': 'Stage 3', 'S8H4': 'Stage 4',
        'S8L1': 'DEFINE', 'S8L2': 'ALIGN', 'S8L3': 'EXECUTE', 'S8L4': 'REVIEW',
        'P8': 'This is a sample text. Add your text here. Add text here. This is a sample text. Add your text here. This is a sample text. Add text here.',
        'T9': 'Key Initiatives',
        'H9A': 'Initiative', 'H9B': 'Focus Area', 'H9C': 'Status', 'H9D': 'Next Milestone',
        'R1A': 'Customer Growth Program', 'R1B': 'Growth', 'R1C': 'On Track', 'R1D': 'Q4',
        'R2A': 'Process Optimization', 'R2B': 'Efficiency', 'R2C': 'In Progress', 'R2D': 'Q4',
        'R3A': 'Digital Experience', 'R3B': 'Customer Value', 'R3C': 'On Track', 'R3D': 'Q1',
        'R4A': 'New Market Pilot', 'R4B': 'Expansion', 'R4C': 'Planned', 'R4D': 'Q1',
        'R5A': 'Innovation Program', 'R5B': 'Future Growth', 'R5C': 'In Progress', 'R5D': 'Q2',
        'P9': 'This is a sample text. Add your desired text here. Add your text here. This is a sample text. Add your desired text here.',
        'T10': 'Strategic Roadmap', 'P10A': 'This is a sample text. Add your text here.',
        'Y1': 'Q1 2026', 'Y2': 'Q2 2027', 'Y3': 'Q3 2028', 'Y4': 'Q4 2029',
        'Q10H1A': 'Align &amp;', 'Q10H1B': 'Prepare', 'Q10H2A': 'Launch', 'Q10H2B': '&amp; Activate',
        'Q10H3A': 'Optimize', 'Q10H3B': '&amp; Expand', 'Q10H4A': 'Accelerate', 'Q10H4B': '&amp; Integrate',
        'Q10P': 'This is a sample text. Add your text here.',
        'P10B': 'This is a sample text. Add your text here. Add your desired text here.', 'HASH': '#addyourdesiredtexthere.',
        'T11A': 'Key', 'T11B': 'Takeaways',
        'P11': 'This is a sample text. Add your desired text here. This is a sample text. This is a sample text. Add your desired text here.',
        'QUOTE': '“The next stage of growth starts with focused action today.”',
        'Q11H1': 'Clearer Priorities', 'Q11H2': 'Stronger Alignment', 'Q11H3': 'Better Visibility', 'Q11H4': 'Sustainable Moment',
        'Q11P': 'This is a sample text. This is a sample text. Add your desired text here.',
        'GIT': 'Get in touch.', 'T12A': 'Contact Us', 'T12B': 'Slide', 'MAIL': 'Insert your email here',
    },
    'ar': {
        'SUB': 'أضف عنوانًا فرعيًا هنا',
        'ALT1': 'أبراج مكاتب زجاجية أمام سماء زرقاء', 'ALT4': 'واجهة مبنى حديث أمام السماء', 'ALT7': 'أفق مدينة بأبراج زجاجية',
        'ALT8': 'مساحة عمل مكتبية بنباتات وإطلالة على المدينة', 'ALT11': 'مكتب مفتوح بطاولات عمل',
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'COV1': 'أعمال', 'COV2': 'عصرية', 'COV3': 'قالب عرض تقديمي',
        'COVP': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
        'T2A': 'نظرة تنفيذية', 'T2B': 'عامة',
        'P2A': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'P2B': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
        'K2A': bd('87%'), 'K2B': bd('$5.2M'), 'K2T': 'هذا نص توضيحي',
        'N1': bd('01'), 'N2': bd('02'), 'N3': bd('03'), 'N4': bd('04'),
        'C2H1': 'التوجّه الاستراتيجي', 'C2P1': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا.',
        'C2H2': 'التركيز التشغيلي', 'C2P2': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'C2H3': 'مواءمة الفريق', 'C2P3': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف النص هنا. هذا نص توضيحي.',
        'T3A': 'لمحة عن', 'T3B': 'الأعمال',
        'P3': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. هذا نص توضيحي.',
        'K31': bd('41'), 'K32': bd('21'), 'K33': bd('86%'), 'K34': bd('16'),
        'K3H1': 'الأولويات الاستراتيجية', 'K3H2': 'المبادرات النشطة', 'K3H3': 'تقدّم التنفيذ', 'K3H4': 'المؤشرات الرئيسة',
        'K3P1': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'K3P2': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'K3P3': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'K3P4': 'أضف نصك هنا. هذا نص توضيحي.',
        'T4': 'الأولويات الاستراتيجية',
        'P4': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'Q4H1': 'تعزيز الأعمال<br>الأساسية', 'Q4H2': 'توسيع فرص السوق', 'Q4H3': 'الكفاءة التشغيلية', 'Q4H4': 'تسريع الابتكار',
        'Q4P': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي.',
        'T5': 'منظور السوق',
        'P5': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي.',
        'H5A': 'شريحة السوق', 'H5B': 'الفرصة', 'H5C': 'الأولوية', 'H5D': 'الخطوة التالية',
        'M1A': 'العملاء الأساسيون', 'M1B': 'مرتفعة', 'M1C': 'مرتفعة', 'M1D': 'أضف النص هنا.',
        'M2A': 'الشرائح الناشئة', 'M2B': 'متوسطة', 'M2C': 'مرتفعة', 'M2D': 'هذا نص توضيحي.',
        'M3A': 'القنوات الرقمية', 'M3B': 'مرتفعة', 'M3C': 'مرتفعة', 'M3D': 'أضف النص المطلوب هنا.',
        'M4A': 'الحسابات الاستراتيجية', 'M4B': 'متوسطة', 'M4C': 'متوسطة', 'M4D': 'هذا نص توضيحي. أضف النص هنا.',
        'M5A': 'الأسواق الجديدة', 'M5B': 'ناشئة', 'M5C': 'متوسطة', 'M5D': 'أضف النص المطلوب هنا.',
        'T6': 'نظرة عامة على الأداء',
        'P6': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا.',
        'I6H1': 'نمو الإيرادات', 'I6H2': 'تفاعل العملاء', 'I6H3': 'الكفاءة التشغيلية', 'I6H4': 'التنفيذ الاستراتيجي',
        'I6P': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T7A': 'محرّكات', 'T7B': 'نمو الأعمال',
        'P7': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف نصك هنا.',
        'Q7H1A': 'قيمة', 'Q7H1B': 'العملاء', 'Q7H2A': 'التوسّع', 'Q7H2B': 'التجاري', 'Q7H3A': 'التميّز', 'Q7H3B': 'التشغيلي',
        'Q7H4A': 'القدرة على', 'Q7H4B': 'الابتكار', 'Q7P': 'هذا نص توضيحي. أضف نصك هنا.',
        'T8A': 'نموذج', 'T8B': 'التشغيل',
        'S8H1': 'المرحلة ' + bd('1'), 'S8H2': 'المرحلة ' + bd('2'), 'S8H3': 'المرحلة ' + bd('3'), 'S8H4': 'المرحلة ' + bd('4'),
        'S8L1': 'التحديد', 'S8L2': 'المواءمة', 'S8L3': 'التنفيذ', 'S8L4': 'المراجعة',
        'P8': 'هذا نص توضيحي. أضف نصك هنا. أضف النص هنا. هذا نص توضيحي. أضف نصك هنا. هذا نص توضيحي. أضف النص هنا.',
        'T9': 'المبادرات الرئيسة',
        'H9A': 'المبادرة', 'H9B': 'مجال التركيز', 'H9C': 'الحالة', 'H9D': 'المحطة التالية',
        'R1A': 'برنامج نمو العملاء', 'R1B': 'النمو', 'R1C': 'على المسار', 'R1D': 'الربع الرابع',
        'R2A': 'تحسين العمليات', 'R2B': 'الكفاءة', 'R2C': 'قيد التنفيذ', 'R2D': 'الربع الرابع',
        'R3A': 'التجربة الرقمية', 'R3B': 'قيمة العملاء', 'R3C': 'على المسار', 'R3D': 'الربع الأول',
        'R4A': 'تجربة السوق الجديدة', 'R4B': 'التوسّع', 'R4C': 'مخطّط', 'R4D': 'الربع الأول',
        'R5A': 'برنامج الابتكار', 'R5B': 'النمو المستقبلي', 'R5C': 'قيد التنفيذ', 'R5D': 'الربع الثاني',
        'P9': 'هذا نص توضيحي. أضف النص المطلوب هنا. أضف نصك هنا. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'T10': 'خارطة الطريق الاستراتيجية', 'P10A': 'هذا نص توضيحي. أضف نصك هنا.',
        'Y1': 'الربع الأول ' + bd('2026'), 'Y2': 'الربع الثاني ' + bd('2027'), 'Y3': 'الربع الثالث ' + bd('2028'), 'Y4': 'الربع الرابع ' + bd('2029'),
        'Q10H1A': 'المواءمة', 'Q10H1B': 'والتحضير', 'Q10H2A': 'الإطلاق', 'Q10H2B': 'والتفعيل',
        'Q10H3A': 'التحسين', 'Q10H3B': 'والتوسّع', 'Q10H4A': 'التسريع', 'Q10H4B': 'والتكامل',
        'Q10P': 'هذا نص توضيحي. أضف نصك هنا.',
        'P10B': 'هذا نص توضيحي. أضف نصك هنا. أضف النص المطلوب هنا.', 'HASH': '#أضف_النص_المطلوب_هنا.',
        'T11A': 'أبرز', 'T11B': 'الخلاصات',
        'P11': 'هذا نص توضيحي. أضف النص المطلوب هنا. هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'QUOTE': '«تبدأ المرحلة التالية من النمو بعمل مركّز اليوم.»',
        'Q11H1': 'أولويات أوضح', 'Q11H2': 'مواءمة أقوى', 'Q11H3': 'رؤية أفضل', 'Q11H4': 'زخم مستدام',
        'Q11P': 'هذا نص توضيحي. هذا نص توضيحي. أضف النص المطلوب هنا.',
        'GIT': 'ابقَ على تواصل.', 'T12A': 'شريحة', 'T12B': 'تواصل معنا', 'MAIL': 'أدخل بريدك الإلكتروني هنا',
    },
}

# بيانات الرسم (الشريحة 6): سلسلتان على أربعة أرباع
JSON_BLOCKS = {
    'chart-data': {
        'ar': {'labels': ['الربع الأول', 'الربع الثاني', 'الربع الثالث', 'الربع الرابع'], 'max': 70, 'step': 10,
               'series': [{'name': 'السلسلة 1', 'color': '#06377A', 'values': [62, 48, 34, 28]},
                          {'name': 'السلسلة 2', 'color': '#1F7AFE', 'values': [56, 42, 38, 35]}]},
        'en': {'labels': ['Q1', 'Q2', 'Q3', 'Q4'], 'max': 70, 'step': 10,
               'series': [{'name': 'Series 1', 'color': '#06377A', 'values': [62, 48, 34, 28]},
                          {'name': 'Series 2', 'color': '#1F7AFE', 'values': [56, 42, 38, 35]}]},
    },
}

EXTRA_SCRIPT = r"""  // رسم الأعمدة المجمّعة (الشريحة 6) من كتلة chart-data؛ الفئة الأولى والسلسلة الأولى في جهة البداية
  (function () {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('mb-chart');
    if (!svg) return;
    var X0 = 113, X1 = 750, Y0 = 655, Y1 = 286, BW = 45.5, s = '', n = d.labels.length, m = d.series.length;
    function fx(x) { return RTL ? 830 - x : x; }  // انعكاس حول منتصف viewBox (60..770) فيطابق موضع الإطار المعكوس
    var unit = (Y0 - Y1) / d.max, step = (X1 - X0) / n;
    for (var v = 0; v <= d.max; v += d.step) {
      var y = Y0 - v * unit;
      s += '<line x1="' + fx(X0) + '" x2="' + fx(X1) + '" y1="' + y + '" y2="' + y + '" stroke="' + (v ? '#E6E6E6' : '#D9D9D9') + '" stroke-width="1"/>';
      s += '<text x="' + fx(X0 - 15) + '" y="' + (y + 5) + '" text-anchor="' + (RTL ? 'start' : 'end') + '">' + v + '</text>';
    }
    for (var i = 0; i < n; i++) {
      var cx = fx(X0 + step * (i + .5)), left = cx - m * BW / 2;
      for (var k = 0; k < m; k++) {
        var ser = d.series[RTL ? m - 1 - k : k], val = ser.values[i], top = Y0 - val * unit, x = left + k * BW;
        s += '<rect x="' + x + '" y="' + top + '" width="' + BW + '" height="' + (val * unit) + '" fill="' + ser.color + '"/>';
        s += '<text class="v" x="' + (x + BW / 2) + '" y="' + (top - 10) + '" text-anchor="middle" style="fill:' + ser.color + '">' + val + '</text>';
      }
      s += '<text x="' + cx + '" y="' + (Y0 + 25) + '" text-anchor="middle">' + d.labels[i] + '</text>';
    }
    svg.innerHTML = s;
  })();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🏢',
    'name': 'أعمال عصرية', 'nameEn': 'Modern Business',
    'description': 'اثنتا عشرة شريحة أعمال بهوية زرقاء: نظرة تنفيذية وأرقام وأولويات وجداول ورسم أداء وخارطة طريق وتواصل',
    'descriptionEn': 'Twelve blue business slides: overview, KPIs, priorities, tables, performance chart, roadmap and contact',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover', 'needsData': False},
        {'title': 'نظرة تنفيذية عامة', 'titleEn': 'Executive Overview', 'needsData': True},
        {'title': 'لمحة عن الأعمال', 'titleEn': 'Business Snapshot', 'needsData': True},
        {'title': 'الأولويات الاستراتيجية', 'titleEn': 'Strategic Priorities', 'needsData': False},
        {'title': 'منظور السوق', 'titleEn': 'Market Perspective', 'needsData': True},
        {'title': 'نظرة عامة على الأداء', 'titleEn': 'Performance Overview', 'needsData': True},
        {'title': 'محرّكات نمو الأعمال', 'titleEn': 'Business Growth Drivers', 'needsData': False},
        {'title': 'نموذج التشغيل', 'titleEn': 'Operating Model', 'needsData': False},
        {'title': 'المبادرات الرئيسة', 'titleEn': 'Key Initiatives', 'needsData': True},
        {'title': 'خارطة الطريق الاستراتيجية', 'titleEn': 'Strategic Roadmap', 'needsData': False},
        {'title': 'أبرز الخلاصات', 'titleEn': 'Key Takeaways', 'needsData': False},
        {'title': 'تواصل معنا', 'titleEn': 'Contact Us', 'needsData': False},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والأشكال المائلة والصور، وغيّر النصوص والأرقام فقط؛ أرقام رسم الأداء في كتلة chart-data (من query_data عند طلب بيانات).',
}
