# -*- coding: utf-8 -*-
# نموذج «نظرة عامة على علاقات المستثمرين»: 18 شريحة بهوية خضراء/كحلية — غلاف، محتويات، فاصل قسم، ملخص تنفيذي،
# رسالة ورؤية، المشكلة، فرصة السوق، الحل، نموذج العمل، الزخم والنمو، المشهد التنافسي، دخول السوق، النظرة المالية،
# الفريق، خارطة الطريق، فرصة الاستثمار، أسئلة وأجوبة، وشكر وتواصل.
KEY = 'sl-investors-relations-overview'
TITLE = {'ar': 'نظرة عامة على علاقات المستثمرين', 'en': 'Investors Relations Overview'}
COMMENT = ('نموذج «نظرة عامة على علاقات المستثمرين»: شرائح الغلاف والفواصل بخلفية خضراء داكنة متدرّجة إلى الكحلي مع كتل '
           'مدوّرة وكتل مخطّطة بخطوط رأسية رفيعة، وشرائح المحتوى بيضاء بعنوان كحلي (جزء غامق وجزء رفيع) وألوان '
           'الكحلي والأخضر والتركوازي والأزرق السماوي. الرسوم البيانية تُرسم من كتل chart-data.')
VARS = ('--ink: #0D0D0D; --accent: #5CA754; --bg: #FFFFFF; --navy: #285380; --title: #21487A; --hs: #2A5480; '
        '--green: #5CA754; --teal: #3E8388; --sky: #4D9CD4; --dkg: #2E532A; --dkn: #142840; --cyan: #CBEEF2; --muted: #595959;')

FONTS = {
    'ar': '<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@300;400;500;700;800&family=Open+Sans:wght@700&display=swap" rel="stylesheet">',
    'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">',
}
FONT_STACK = {'ar': "'Tajawal', 'Segoe UI', Tahoma, sans-serif", 'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

STYLE = """  /* عناصر مشتركة */
  .frame > * { position: absolute; margin: 0; }
  .stp { background: repeating-linear-gradient(90deg, #6CAE64 0 1px, #FFFFFF 1px 4px); }
  .co { top: 72px; inset-inline-start: 42px; font-size: 17px; letter-spacing: 3.3px; line-height: 1.2; color: var(--ink); white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0.5px; font-size: 18px; }
  .ttl { top: 108px; inset-inline-start: 35px; font-size: 41px; line-height: 1.25; font-weight: 300; color: var(--title); white-space: nowrap; letter-spacing: -0.3px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 42px; letter-spacing: 0; }
  .tx { font-size: 17.5px; line-height: 23px; color: var(--ink); }
  html[lang="ar"] .tx { font-size: 18px; line-height: 25px; }
  .st { font-size: 25px; line-height: 32px; font-weight: 700; color: var(--ink); }
  .hs { font-size: 30px; line-height: 38.5px; font-weight: 700; color: var(--hs); }
  html[lang="ar"] .hs { font-size: 30px; line-height: 40px; }
  .num { font-weight: 300; color: var(--green); line-height: 1; }
  .logo { display: flex; align-items: center; gap: 24px; color: #FFFFFF; }
  .logo svg { width: 54px; height: 58px; flex: none; }
  .logo span { font-size: 18px; letter-spacing: 2.4px; line-height: 23px; }
  html[lang="ar"] .logo span { letter-spacing: 0.5px; font-size: 18px; }
  .bl { display: flex; gap: 22px; align-items: flex-start; }
  .bl svg { width: 23px; height: 23px; flex: none; margin-top: 1px; color: var(--hs); }
  html[dir="rtl"] .bl svg, html[dir="rtl"] .rm .bl svg { transform: scaleX(-1); }
  .bar8 { height: 8px; width: 63px; }
  .frame .wt { color: #FFFFFF; }
  bdi { unicode-bidi: isolate; }

  /* 1 — الغلاف */
  .frame.s1 { background: radial-gradient(ellipse 78% 105% at 56% 60%, #2E532A 38%, #26462F 62%, #152941 100%); }
  html[dir="rtl"] .frame.s1 { background: radial-gradient(ellipse 78% 105% at 44% 60%, #2E532A 38%, #26462F 62%, #152941 100%); }
  .s1 .vb { width: 38px; }
  .s1 .up { background: linear-gradient(to top, #4A8443 0%, rgb(74 132 67 / .25) 100%); }
  .s1 .dn { background: linear-gradient(to bottom, #4A7B45 0%, rgb(74 123 69 / .2) 100%); }
  .s1 .lg { top: 80px; inset-inline-start: 70px; }
  .s1 .lg svg { color: var(--green); }
  .s1 h1 { top: 190px; inset-inline-start: 68px; font-size: 68px; line-height: 88px; font-weight: 700; color: #FFFFFF; letter-spacing: -0.5px; }
  html[lang="ar"] .s1 h1 { font-size: 66px; line-height: 88px; font-weight: 800; letter-spacing: 0; }
  .s1 .sub { top: 465px; inset-inline-start: 70px; font-size: 29px; letter-spacing: 1.4px; color: #FFFFFF; white-space: nowrap; }
  html[lang="ar"] .s1 .sub { letter-spacing: 0; font-size: 30px; }
  .s1 .sa { top: 0; inset-inline-start: 857px; width: 259px; height: 675px; border-end-end-radius: 96px; }
  .s1 .sb { top: 675px; inset-inline-start: 511px; width: 346px; height: 45px; }
  .s1 .dk { top: 0; inset-inline-start: 930px; width: 350px; height: 360px; border-start-start-radius: 96px; background: linear-gradient(to top right, #2E532A 45%, #213F36 75%, #162B3E 100%); }
  html[dir="rtl"] .s1 .dk { background: linear-gradient(to top left, #2E532A 45%, #213F36 75%, #162B3E 100%); }
  .s1 .gr { top: 520px; inset-inline-start: 511px; width: 346px; height: 155px; border-start-start-radius: 86px; background: var(--green); }

  /* 2 — جدول المحتويات */
  .frame.s2 { background: linear-gradient(155deg, #2E532A 42%, #22433A 68%, #142840 100%); }
  html[dir="rtl"] .frame.s2 { background: linear-gradient(205deg, #2E532A 42%, #22433A 68%, #142840 100%); }
  .s2 .sa { top: 47px; inset-inline-start: 0; width: 40px; height: 357px; }
  .s2 .gr { top: 47px; inset-inline-start: 40px; width: 142px; height: 357px; border-start-end-radius: 96px; background: var(--green); }
  .s2 .sb { top: 404px; inset-inline-start: 40px; width: 286px; height: 168px; border-end-start-radius: 96px; }
  .s2 .bk { top: 404px; inset-inline-start: 326px; width: 374px; height: 316px; border-start-end-radius: 96px; background: linear-gradient(150deg, #2E532A 10%, #22403A 55%, #15293F 100%); }
  html[dir="rtl"] .s2 .bk { background: linear-gradient(210deg, #2E532A 10%, #22403A 55%, #15293F 100%); }
  .s2 .co { inset-inline-start: 211px; color: #FFFFFF; }
  .s2 h1 { top: 110px; inset-inline-start: 205px; font-size: 60px; line-height: 76px; font-weight: 700; color: #FFFFFF; }
  html[lang="ar"] .s2 h1 { font-weight: 800; font-size: 62px; }
  .s2 .st { top: 297px; inset-inline-start: 216px; color: #FFFFFF; }
  .s2 .tr { inset-inline-start: 790px; display: flex; align-items: center; gap: 20px; height: 44px; }
  .s2 .tr .num { font-size: 38px; width: 40px; }
  .s2 .tr h2 { font-size: 25.5px; font-weight: 700; color: #FFFFFF; letter-spacing: -0.2px; }
  .s2 .ln { inset-inline-start: 789px; width: 326px; height: 4px; background: linear-gradient(90deg, #4C8A45 0%, #3B6E37 55%, rgb(46 83 42 / 0) 100%); }
  html[dir="rtl"] .s2 .ln { background: linear-gradient(270deg, #4C8A45 0%, #3B6E37 55%, rgb(46 83 42 / 0) 100%); }

  /* 3 — فاصل القسم */
  .frame.s3 { background: linear-gradient(to top right, #152941 0%, #1F3B37 30%, #2A4D2E 55%, #2E532A 70%); }
  html[dir="rtl"] .frame.s3 { background: linear-gradient(to top left, #152941 0%, #1F3B37 30%, #2A4D2E 55%, #2E532A 70%); }
  .s3 .rp { top: 0; inset-inline-start: 940px; width: 340px; height: 720px; background: linear-gradient(to bottom left, #47803F 0%, #3A6935 45%, #2E542A 100%); }
  html[dir="rtl"] .s3 .rp { background: linear-gradient(to bottom right, #47803F 0%, #3A6935 45%, #2E542A 100%); }
  .s3 .d2 { top: 384px; inset-inline-start: 545px; width: 395px; height: 336px; background: #2E532A; }
  .s3 .sa { top: 0; inset-inline-start: 545px; width: 241px; height: 678px; border-end-end-radius: 96px; }
  .s3 .dk { top: 0; inset-inline-start: 613px; width: 327px; height: 384px; border-start-start-radius: 92px; background: linear-gradient(to top right, #2E532A 30%, #25453A 60%, #1A2F46 100%); }
  html[dir="rtl"] .s3 .dk { background: linear-gradient(to top left, #2E532A 30%, #25453A 60%, #1A2F46 100%); }
  .s3 .sb { top: 678px; inset-inline-start: 223px; width: 322px; height: 42px; }
  .s3 .gr { top: 535px; inset-inline-start: 223px; width: 322px; height: 143px; border-start-start-radius: 82px; background: var(--green); }
  .s3 .lg { top: 115px; inset-inline-start: 973px; }
  .s3 .lg svg { color: var(--green); }
  .s3 h1 { top: 112px; inset-inline-start: 70px; font-size: 40px; line-height: 52px; font-weight: 700; color: var(--green); }
  html[lang="ar"] .s3 h1 { font-weight: 800; font-size: 42px; line-height: 56px; }
  .s3 .st { top: 266px; inset-inline-start: 70px; color: #FFFFFF; }
  .s3 .tx { top: 396px; inset-inline-start: 70px; color: #FFFFFF; white-space: nowrap; }
  .s3 .big { top: 342px; inset-inline-start: 858px; font-family: 'Open Sans', Arial, sans-serif; font-size: 390px; line-height: 1; font-weight: 700; color: #FFFFFF; letter-spacing: -28px; }
  html[dir="rtl"] .s3 .big { inset-inline-start: 870px; }

  /* 4 — الملخص التنفيذي */
  .s4 .st { top: 199px; inset-inline-start: 35px; }
  .s4 .p { top: 286px; inset-inline-start: 34px; white-space: nowrap; }
  .s4 .band { top: 347px; inset-inline-start: 0; width: 845px; height: 280px; background: linear-gradient(90deg, #FFFFFF 0%, #E6F0E3 35%, #BEDDBB 100%); }
  html[dir="rtl"] .s4 .band { background: linear-gradient(270deg, #FFFFFF 0%, #E6F0E3 35%, #BEDDBB 100%); }
  .s4 .k { top: 383px; width: 214px; text-align: center; }
  .s4 .k h3 { margin: 0; font-size: 21px; font-weight: 700; line-height: 30px; }
  .s4 .k .num { font-size: 44px; margin-top: 16px; height: 60px; }
  .s4 .k hr { margin: 0; border: 0; height: 1px; background: var(--green); }
  .s4 .k p { margin: 14px 0 0; }
  .s4 .pn { top: 80px; inset-inline-start: 845px; width: 435px; height: 598px; border-start-start-radius: 82px; border-end-start-radius: 82px; background: var(--navy); }
  .s4 .r { inset-inline-start: 893px; display: flex; align-items: center; gap: 36px; }
  .s4 .r .num { font-size: 44px; width: 46px; }
  .s4 .r p { margin: 0; color: #FFFFFF; font-size: 17.5px; line-height: 25px; }
  html[lang="ar"] .s4 .r p { font-size: 18px; }

  /* 5 — الرسالة والرؤية */
  .s5 .st { top: 204px; inset-inline-start: 35px; }
  .s5 .p { top: 304px; inset-inline-start: 156px; }
  .s5 .rings { top: 80px; inset-inline-start: 600px; width: 560px; height: 560px; }
  .s5 .sa { top: 287px; inset-inline-start: 0; width: 69px; height: 258px; border-start-end-radius: 36px; }
  .s5 .gr { top: 370px; inset-inline-start: 69px; width: 69px; height: 175px; border-start-end-radius: 36px; background: var(--green); }
  .s5 .d1 { top: 545px; inset-inline-start: 0; width: 290px; height: 175px; background: linear-gradient(165deg, #172F3B 0%, #2A4D2F 35%, #2E532A 60%); }
  html[dir="rtl"] .s5 .d1 { background: linear-gradient(195deg, #172F3B 0%, #2A4D2F 35%, #2E532A 60%); }
  .s5 .d2 { top: 545px; inset-inline-start: 276px; width: 305px; height: 175px; border-start-end-radius: 40px; background: linear-gradient(160deg, #2E532A 20%, #25443A 60%, #172C3F 100%); }
  html[dir="rtl"] .s5 .d2 { background: linear-gradient(200deg, #2E532A 20%, #25443A 60%, #172C3F 100%); }
  .s5 .sb { top: 545px; inset-inline-start: 69px; width: 207px; height: 122px; border-end-start-radius: 36px; }
  .s5 .cd { width: 346px; height: 464px; border-radius: 40px; color: #FFFFFF; }
  .s5 .cd > * { position: absolute; margin: 0; }
  .s5 .m { top: 224px; inset-inline-start: 514px; background: var(--navy); }
  .s5 .v { top: 39px; inset-inline-start: 900px; background: var(--green); width: 345px; }
  .s5 .cd h2 { top: 50px; inset-inline-start: 30px; font-size: 23px; font-weight: 300; line-height: 30px; letter-spacing: 0.3px; }
  .s5 .cd h2 b { font-weight: 700; }
  .s5 .cd .ip { top: 87px; inset-inline-start: 30px; font-size: 17.5px; line-height: 23px; }
  .s5 .cd .hl { top: 157px; inset-inline-start: 30px; width: 106px; height: 3px; background: #FFFFFF; }
  .s5 .cd .li { inset-inline-start: 30px; display: flex; gap: 18px; align-items: flex-start; }
  .s5 .cd .li .num { font-size: 40px; font-weight: 200; width: 18px; margin-top: -4px; }
  .s5 .v .li .num { color: #9FD399; }
  .s5 .cd .li p { margin: 0; font-size: 17.5px; line-height: 23px; }
  html[lang="ar"] .s5 .cd .li p, html[lang="ar"] .s5 .cd .ip { font-size: 18px; line-height: 24px; }

  /* 6 — المشكلة */
  .s6 .ph { top: 252px; inset-inline-start: 36px; width: 564px; height: 403px; object-fit: cover; border-radius: 40px 0 0 40px; }
  html[dir="rtl"] .s6 .ph { transform: scaleX(-1); }
  .s6 .dk { top: 0; inset-inline-start: 481px; width: 799px; height: 655px; border-end-start-radius: 110px; background: var(--dkn); }
  .s6 .nv { top: 0; inset-inline-start: 481px; width: 411px; height: 527px; border-end-end-radius: 92px; background: var(--navy); }
  .s6 .ps { top: 121px; inset-inline-start: 523px; font-size: 30px; line-height: 38.5px; font-weight: 700; color: #FFFFFF; }
  .s6 .p { top: 320px; inset-inline-start: 521px; color: #FFFFFF; }
  .s6 .val { inset-inline-start: 922px; font-size: 46px; }
  .s6 .val sup { font-size: 24px; vertical-align: 18px; }
  .s6 .gb { inset-inline-start: 926px; background: var(--green); width: 62px; }
  .s6 .vt { inset-inline-start: 1084px; color: #FFFFFF; font-size: 17.5px; line-height: 25px; }
  html[lang="ar"] .s6 .vt { font-size: 18px; }

  /* 7 — فرصة السوق */
  .s7 .rp { top: 0; inset-inline-start: 784px; width: 496px; height: 720px; background: var(--cyan); }
  .s7 .kv { top: 222px; font-size: 33px; font-weight: 700; color: var(--navy); line-height: 44px; }
  .s7 .kb { top: 287px; background: var(--teal); }
  .s7 .kt { top: 318px; }
  .s7 .ph { top: 424px; inset-inline-start: 0; width: 755px; height: 232px; object-fit: cover; border-radius: 0 116px 116px 0; }
  html[dir="rtl"] .s7 .ph { transform: scaleX(-1); }
  .s7 .hs { top: 221px; inset-inline-start: 817px; }
  .s7 .p { top: 360px; inset-inline-start: 815px; }
  .s7 .bl { inset-inline-start: 813px; gap: 16px; }
  .s7 .bl svg { width: 17px; height: 17px; color: var(--ink); margin-top: 3px; }

  /* 8 — الحل */
  .s8 .cd { top: 187px; width: 272px; height: 465px; border-radius: 40px; }
  .s8 .in { top: 209px; width: 230px; height: 260px; border-radius: 30px 30px 0 0; }
  .s8 h3 { top: 284px; font-size: 19.5px; line-height: 25px; font-weight: 700; color: #FFFFFF; }
  html[lang="ar"] .s8 h3 { font-size: 22px; line-height: 30px; }
  .s8 .hl { top: 417px; width: 189px; height: 3px; background: #FFFFFF; }
  .s8 .p { top: 440px; color: #FFFFFF; }
  .s8 .dot { top: 384px; width: 70px; height: 70px; border-radius: 50%; border: 5px solid #FFFFFF; }

  /* 9 — نموذج العمل */
  .s9 .hs { top: 221px; inset-inline-start: 37px; }
  .s9 .p { top: 360px; inset-inline-start: 35px; }
  .s9 .n { top: 459px; font-size: 36px; }
  .s9 .nt { top: 519px; }
  .s9 .ring { top: -45px; inset-inline-start: 580px; width: 672px; height: 672px; border-radius: 50%; background: linear-gradient(90deg, #92C3E0 0%, #9AC8C8 50%, #9BCAA6 100%); overflow: hidden; }
  html[dir="rtl"] .s9 .ring { background: linear-gradient(270deg, #92C3E0 0%, #9AC8C8 50%, #9BCAA6 100%); }
  .s9 .ring i { position: absolute; inset: 36px; border-radius: 50%; background: linear-gradient(180deg, #5CA754 0%, #7DBB86 10%, #A7D0C8 32%, #A0CDBD 60%, #9BCAA6 100%); }
  .s9 .tl { overflow: hidden; color: #FFFFFF; }
  .s9 .tl > * { position: absolute; margin: 0; }
  .s9 .tl i { width: 266px; height: 266px; border-radius: 50%; }
  .s9 .tl h3 { font-size: 19.5px; line-height: 25px; font-weight: 700; }
  html[lang="ar"] .s9 .tl h3 { font-size: 22px; line-height: 29px; }
  .s9 .tl p { font-size: 17.5px; line-height: 22.5px; }
  html[lang="ar"] .s9 .tl p { font-size: 18px; line-height: 24px; }
  .s9 .t1 { top: 36px; inset-inline-start: 640px; width: 267px; height: 318px; background: var(--navy); border-start-start-radius: 40px; border-start-end-radius: 10px; border-end-start-radius: 10px; border-end-end-radius: 40px; }
  .s9 .t2 { top: 36px; inset-inline-start: 929px; width: 266px; height: 318px; background: var(--green); border-start-start-radius: 36px; border-start-end-radius: 40px; border-end-start-radius: 40px; border-end-end-radius: 10px; }
  .s9 .t3 { top: 375px; inset-inline-start: 640px; width: 267px; height: 317px; background: var(--teal); border-start-start-radius: 10px; border-start-end-radius: 40px; border-end-start-radius: 40px; border-end-end-radius: 10px; }
  .s9 .t4 { top: 375px; inset-inline-start: 929px; width: 266px; height: 317px; background: var(--sky); border-start-start-radius: 10px; border-start-end-radius: 10px; border-end-start-radius: 10px; border-end-end-radius: 40px; }
  .s9 .t1 i { top: -89px; inset-inline-start: 145px; background: #1E3E60; }
  .s9 .t2 i { top: -89px; inset-inline-start: -144px; background: #457D40; }
  .s9 .t3 i { top: 142px; inset-inline-start: 145px; background: #2F6265; }
  .s9 .t4 i { top: 142px; inset-inline-start: -144px; background: #2B78AC; }
  .s9 .t1 h3, .s9 .t3 h3, .s9 .t1 p, .s9 .t3 p { inset-inline-start: 25px; }
  .s9 .t2 h3, .s9 .t4 h3, .s9 .t2 p, .s9 .t4 p { inset-inline-end: 30px; text-align: end; }
  .s9 .t1 h3, .s9 .t2 h3 { top: 146px; } .s9 .t1 p, .s9 .t2 p { top: 220px; }
  .s9 .t3 h3, .s9 .t4 h3 { top: 30px; } .s9 .t3 p, .s9 .t4 p { top: 103px; }

  /* 10 — زخم السوق والنمو */
  .s10 .hs { top: 221px; inset-inline-start: 37px; }
  .s10 .p { top: 315px; inset-inline-start: 35px; font-size: 19px; line-height: 25.5px; }
  .s10 .bl { inset-inline-start: 37px; }
  .s10 .dn { top: 187px; inset-inline-start: 392px; width: 256px; height: 256px; }
  html[dir="rtl"] .s10 .dn { transform: scaleX(-1); }
  .s10 .dv { top: 262px; inset-inline-start: 392px; width: 256px; text-align: center; font-size: 42px; color: var(--green); font-weight: 400; line-height: 56px; }
  .s10 .dl { top: 328px; inset-inline-start: 392px; width: 256px; text-align: center; font-size: 17.5px; line-height: 23px; font-weight: 700; }
  .s10 .cs { top: 199px; inset-inline-start: 701px; font-size: 17.5px; white-space: nowrap; }
  .s10 .ch { top: 238px; inset-inline-start: 690px; }
  .s10 .pn { top: 468px; inset-inline-start: 388px; width: 892px; height: 217px; border-start-start-radius: 30px; border-end-start-radius: 30px; background: var(--navy); }
  .s10 .kv { top: 507px; font-size: 33px; font-weight: 700; color: #FFFFFF; line-height: 44px; }
  .s10 .kb { top: 574px; background: var(--teal); }
  .s10 .kt { top: 603px; color: #FFFFFF; }

  /* 11 — المشهد التنافسي */
  .s11 .row { inset-inline-start: 0; width: 1280px; }
  .s11 .o { background: #F1FBFC; } .s11 .e { background: #DBF3F7; }
  .s11 .ca { top: 178px; width: 247px; height: 215px; border-radius: 38px 38px 0 0; background: linear-gradient(180deg, #CBEDF2 0%, #CBEDF2 38%, rgb(203 237 242 / .55) 70%, rgb(203 237 242 / 0) 100%); }
  .s11 .yb { top: 178px; inset-inline-start: 307px; width: 199px; height: 80px; border-radius: 30px 30px 0 0; background: linear-gradient(180deg, #172B42, #1C353A); }
  .s11 .yb2 { top: 258px; inset-inline-start: 307px; width: 199px; height: 393px; background: radial-gradient(ellipse 90% 45% at 20% 100%, #5E90AE 0%, rgb(94 144 174 / 0) 100%), radial-gradient(ellipse 60% 40% at 90% 85%, #586F70 0%, rgb(88 111 112 / 0) 100%), linear-gradient(180deg, #4C6A63 0%, #5A7E70 25%, #608F7B 50%, #5C935F 70%, #5D887E 100%); }
  .s11 .hh { top: 205px; inset-inline-start: 39px; font-size: 19.5px; font-weight: 700; }
  .s11 .ch { top: 204px; width: 247px; text-align: center; font-size: 19.5px; font-weight: 700; color: var(--hs); }
  .s11 .ch.w { color: #FFFFFF; }
  .s11 .rl { inset-inline-start: 39px; }
  .s11 .ic { width: 31px; height: 31px; }

  /* 12 — استراتيجية دخول السوق */
  .s12 .hs { top: 221px; inset-inline-start: 37px; }
  .s12 .p { top: 360px; inset-inline-start: 35px; }
  .s12 .bl { inset-inline-start: 37px; }
  .s12 .c1 { top: 186px; inset-inline-start: 496px; width: 210px; height: 456px; border-start-start-radius: 42px; border-end-start-radius: 42px; background: var(--cyan); }
  .s12 .c2 { top: 186px; inset-inline-start: 706px; width: 236px; height: 456px; background: var(--navy); }
  .s12 .c3 { top: 186px; inset-inline-start: 942px; width: 338px; height: 456px; background: var(--green); }
  .s12 .kv { top: 319px; font-size: 34px; font-weight: 700; line-height: 46px; color: #FFFFFF; white-space: nowrap; }
  .s12 .kv.n { color: var(--navy); }
  .s12 .kb { top: 386px; }
  .s12 .kt { top: 416px; }

  /* 13 — النظرة المالية */
  .s13 .cd { top: 194px; width: 281px; height: 166px; border-radius: 6px 6px 0 0; background: linear-gradient(180deg, var(--c) 0 15px, #E6E6E6 15px, #F1F1F1 55%, #FFFFFF 100%); text-align: center; }
  .s13 .cd > * { position: absolute; margin: 0; inset-inline-start: 0; width: 100%; }
  .s13 .cd .v { top: 37px; font-size: 35px; font-weight: 700; line-height: 46px; color: var(--c); }
  .s13 .cd .l { top: 96px; font-size: 17.5px; line-height: 24px; }
  html[lang="ar"] .s13 .cd .l { font-size: 18px; }
  .s13 .cd .pl { top: 140px; inset-inline-start: 55px; width: 158px; height: 33px; border-radius: 17px; background: var(--c); color: #FFFFFF; font-size: 17px; line-height: 33px; }
  html[lang="ar"] .s13 .cd .pl { font-size: 16px; }
  .s13 .cs { top: 424px; inset-inline-start: 44px; font-size: 17.5px; white-space: nowrap; }
  .s13 .ch { top: 470px; inset-inline-start: 20px; }
  .s13 .sk { top: 427px; inset-inline-start: 649px; width: 631px; height: 250px; border-start-start-radius: 30px; border-end-start-radius: 30px; background: var(--sky); }
  .s13 .nv { top: 427px; inset-inline-start: 670px; width: 610px; height: 250px; border-start-start-radius: 30px; border-end-start-radius: 30px; background: var(--navy); }
  .s13 .st { top: 483px; inset-inline-start: 713px; color: #FFFFFF; font-size: 25px; }
  .s13 .p { top: 579px; inset-inline-start: 707px; color: #FFFFFF; }

  /* 14 — فريق الخبراء */
  .s14 .band { top: 430px; inset-inline-start: 0; width: 1280px; height: 131px; background: linear-gradient(180deg, #FFFFFF 0%, #F0F0F0 50%, #DADADA 100%); }
  .s14 .col { top: 185px; width: 280px; height: 376px; background: linear-gradient(180deg, #FFFFFF 0%, var(--c) 100%); }
  .s14 .low { top: 561px; width: 280px; height: 106px; background: linear-gradient(180deg, var(--l) 0%, #FFFFFF 100%); }
  .s14 .ph { top: 296px; width: 280px; height: 265px; object-fit: cover; }
  .s14 h3 { top: 201px; font-size: 21.5px; line-height: 30px; font-weight: 700; color: var(--c2); }
  .s14 .rl { top: 238px; font-size: 17px; line-height: 24px; }
  .s14 .bar8 { top: 281px; width: 62px; background: var(--c2); }
  .s14 .bt { top: 588px; }
  .s14 .st { top: 230px; inset-inline-start: 914px; font-size: 26px; line-height: 32px; }
  .s14 .p { top: 359px; inset-inline-start: 908px; }

  /* 15 — خارطة الطريق */
  .s15 .band { top: 280px; inset-inline-start: 0; width: 1280px; height: 112px; background: linear-gradient(180deg, #FFFFFF 0%, #F4F4F4 25%, #D8D8D8 100%); }
  .s15 h3 { top: 199px; font-size: 19.5px; line-height: 25px; font-weight: 700; color: var(--c); }
  html[lang="ar"] .s15 h3 { font-size: 21px; line-height: 28px; }
  .s15 .t { top: 283px; line-height: 22px; }
  .s15 .seg { top: 385px; height: 16px; background: var(--c); }
  .s15 .seg.f { border-start-start-radius: 8px; border-end-start-radius: 8px; }
  .s15 .pin { top: 348px; width: 86px; height: 86px; color: #FFFFFF; text-align: center; }
  .s15 .pin::before { content: ''; position: absolute; inset: 0; border-radius: 0 50% 50% 50%; background: var(--c); transform: rotate(-45deg); }
  html[dir="rtl"] .s15 .pin::before { transform: rotate(135deg); }
  .s15 .pin b, .s15 .pin span { position: relative; display: block; }
  .s15 .pin b { font-size: 19px; line-height: 24px; margin-top: 12px; }
  .s15 .pin span { font-size: 17px; line-height: 24px; }
  html[lang="ar"] .s15 .pin b { font-size: 17px; margin-top: 14px; }
  .s15 .bl { gap: 22px; }
  .s15 .bl svg { color: var(--c); }
  .s15 .bl p { margin: 0; line-height: 22.5px; }

  /* 16 — فرصة الاستثمار */
  .s16 .hh { top: 182px; inset-inline-start: 39px; font-size: 17.5px; font-weight: 700; white-space: pre; }
  .s16 .ch { top: 226px; inset-inline-start: 20px; }
  .s16 .pn { top: 510px; inset-inline-start: 0; width: 761px; height: 176px; border-start-end-radius: 30px; border-end-end-radius: 30px; background: var(--cyan); }
  .s16 .st { top: 536px; inset-inline-start: 39px; font-size: 19.5px; line-height: 25px; }
  .s16 .p { top: 603px; inset-inline-start: 39px; }
  .s16 .dv { top: 528px; width: 1px; height: 142px; background: #B7DCE3; }
  .s16 .kc { top: 536px; width: 150px; text-align: center; }
  .s16 .kc p { margin: 0; font-size: 17.5px; line-height: 23px; }
  .s16 .kc hr { margin: 12px auto 0; width: 72px; height: 3px; border: 0; background: var(--green); }
  .s16 .kc b { display: block; margin-top: 10px; font-size: 34px; line-height: 44px; }
  .s16 .kc b small { font-size: 24px; }
  .s16 .pl { inset-inline-start: 845px; width: 67px; border-radius: 34px 34px 0 0; background: linear-gradient(180deg, #B7D7EE 0%, #D6E7F5 45%, rgb(255 255 255 / 0) 100%); }
  .s16 .ok { inset-inline-start: 859px; width: 38px; height: 38px; }
  .s16 .rh { inset-inline-start: 943px; font-size: 19.5px; line-height: 25px; font-weight: 700; color: var(--hs); }
  html[lang="ar"] .s16 .rh { font-size: 21px; line-height: 28px; }
  .s16 .rt { inset-inline-start: 943px; }

  /* 17 — أسئلة وأجوبة */
  .frame.s17 { background: radial-gradient(ellipse 55% 60% at 100% 100%, #2A5A88 0%, rgb(42 90 136 / 0) 100%), radial-gradient(ellipse 40% 45% at 0% 100%, #152941 0%, rgb(21 41 65 / 0) 100%), linear-gradient(180deg, #1F3E36 0%, #2E532A 40%, #2C5236 75%, #23453F 100%); }
  html[dir="rtl"] .frame.s17 { background: radial-gradient(ellipse 55% 60% at 0% 100%, #2A5A88 0%, rgb(42 90 136 / 0) 100%), radial-gradient(ellipse 40% 45% at 100% 100%, #152941 0%, rgb(21 41 65 / 0) 100%), linear-gradient(180deg, #1F3E36 0%, #2E532A 40%, #2C5236 75%, #23453F 100%); }
  .s17 .t1 { top: 2px; inset-inline-start: 0; width: 326px; height: 316px; background: #2E5328; }
  .s17 .t2 { top: 2px; inset-inline-start: 326px; width: 374px; height: 316px; border-end-end-radius: 82px; background: linear-gradient(to bottom left, #172C45 0%, #22413A 45%, #2E532A 100%); }
  html[dir="rtl"] .s17 .t2 { background: linear-gradient(to bottom right, #172C45 0%, #22413A 45%, #2E532A 100%); }
  .s17 .sa { top: 151px; inset-inline-start: 41px; width: 285px; height: 167px; border-start-start-radius: 86px; }
  .s17 .sb { top: 320px; inset-inline-start: 0; width: 41px; height: 357px; }
  .s17 .gr { top: 320px; inset-inline-start: 41px; width: 141px; height: 357px; border-end-end-radius: 86px; background: var(--green); }
  .s17 .lg { top: 50px; inset-inline-start: 31px; gap: 30px; }
  .s17 .qa { top: 318px; inset-inline-start: 200px; font-size: 168px; line-height: 1; font-weight: 800; color: #FFFFFF; letter-spacing: -4px; white-space: nowrap; }
  html[lang="ar"] .s17 .qa { font-size: 150px; letter-spacing: 0; top: 330px; }
  .s17 .dq { top: 514px; inset-inline-start: 216px; font-size: 28.5px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  .s17 .p { top: 587px; inset-inline-start: 216px; font-size: 19.5px; line-height: 25px; color: #FFFFFF; }
  .s17 .n { inset-inline-start: 866px; font-size: 29px; }
  .s17 .rh { inset-inline-start: 946px; font-size: 19.5px; font-weight: 700; color: #FFFFFF; line-height: 26px; }
  .s17 .rt { inset-inline-start: 946px; color: #FFFFFF; }
  .s17 .ln { inset-inline-start: 946px; width: 139px; height: 1px; background: #5CA754; }

  /* 18 — شكرًا وتواصل */
  .frame.s18 { background: radial-gradient(ellipse 55% 65% at 0% 100%, #28537E 0%, rgb(40 83 126 / 0) 100%), radial-gradient(ellipse 45% 50% at 100% 0%, #152941 0%, rgb(21 41 65 / 0) 100%), linear-gradient(180deg, #1D3A38 0%, #2E532A 45%, #2B4F2F 75%, #1F3D36 100%); }
  html[dir="rtl"] .frame.s18 { background: radial-gradient(ellipse 55% 65% at 100% 100%, #28537E 0%, rgb(40 83 126 / 0) 100%), radial-gradient(ellipse 45% 50% at 0% 0%, #152941 0%, rgb(21 41 65 / 0) 100%), linear-gradient(180deg, #1D3A38 0%, #2E532A 45%, #2B4F2F 75%, #1F3D36 100%); }
  .s18 .t1 { top: 0; inset-inline-start: 0; width: 405px; height: 232px; border-end-start-radius: 112px; background: linear-gradient(to right, #23453B 0%, #2C4F2D 60%, #2E532A 100%); }
  html[dir="rtl"] .s18 .t1 { background: linear-gradient(to left, #23453B 0%, #2C4F2D 60%, #2E532A 100%); }
  .s18 .t2 { top: 0; inset-inline-start: 405px; width: 367px; height: 232px; border-start-end-radius: 82px; background: linear-gradient(to bottom right, #2E532A 40%, #244335 70%, #172C45 100%); }
  html[dir="rtl"] .s18 .t2 { background: linear-gradient(to bottom left, #2E532A 40%, #244335 70%, #172C45 100%); }
  .s18 .sa { top: 70px; inset-inline-start: 405px; width: 275px; height: 162px; border-start-end-radius: 82px; }
  .s18 .gr { top: 232px; inset-inline-start: 589px; width: 92px; height: 233px; border-end-start-radius: 76px; background: var(--green); }
  .s18 .sb { top: 232px; inset-inline-start: 681px; width: 91px; height: 345px; border-end-start-radius: 46px; border-end-end-radius: 46px; }
  .s18 h1 { top: 245px; inset-inline-start: 35px; font-size: 59px; line-height: 73px; font-weight: 700; color: #FFFFFF; white-space: nowrap; }
  html[lang="ar"] .s18 h1 { font-weight: 800; font-size: 62px; line-height: 78px; top: 240px; }
  .s18 .p { top: 434px; inset-inline-start: 46px; font-size: 19.5px; line-height: 25px; color: #FFFFFF; }
  .s18 .lg { top: 578px; inset-inline-start: 52px; gap: 38px; }
  .s18 .ci { inset-inline-start: 849px; width: 34px; height: 34px; color: var(--green); }
  .s18 .rh { inset-inline-start: 939px; font-size: 19.5px; font-weight: 700; color: #FFFFFF; line-height: 26px; }
  .s18 .rt { inset-inline-start: 939px; color: #FFFFFF; }
  .s18 .ln { width: 236px; height: 1px; background: rgb(255 255 255 / .85); }"""

# ----- أيقونات وأشكال -----
LOGO_SVG = ('<svg viewBox="0 0 56 60" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M9 9C21 2 41 4 51 12c5 12 4 27-3 38-11 7-31 9-42 3C1 41 1 22 9 9zM17 18c-3 8-3 19-1 27 9 3 20 2 26-3 4-7 5-15 3-22-8-5-20-6-28-2z"/>'
            '<path fill="currentColor" opacity=".35" d="M9 9l8 9-1 1zM48 50l-6-8 1 0z"/></svg>')
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="10.3" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M6.8 12h9.6M12.6 8.2l3.8 3.8-3.8 3.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STAR = '<svg class="ic" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15.5" fill="#5CA754"/><path fill="%s" d="M16 7.2l2.6 5.6 6.1.7-4.5 4.2 1.2 6-5.4-3-5.4 3 1.2-6-4.5-4.2 6.1-.7z"/></svg>'
MINUS = '<svg class="ic" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15.5" fill="#A6DDEA"/><rect x="9" y="14.6" width="14" height="2.8" rx="1.4" fill="#FFFFFF"/></svg>'
CHECK = '<svg class="ok" style="top:%dpx" viewBox="0 0 38 38" aria-hidden="true"><circle cx="19" cy="19" r="19" fill="#5CA754"/><path d="M11.5 19.5l5 5 10-10.5" fill="none" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICON_MAIL = '<svg class="ci" style="top:%dpx" viewBox="0 0 34 34" aria-hidden="true"><path d="M3 13l14-10 14 10v18H3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><rect x="9" y="7" width="16" height="14" rx="1" fill="currentColor"/><path d="M12 11h10M12 14.5h10M12 18h7" stroke="#2C4F2E" stroke-width="1.6"/><path d="M3 13l14 10 14-10M3 31l11-9M31 31l-11-9" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ICON_WEB = '<svg class="ci" style="top:%dpx" viewBox="0 0 34 34" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="2"><circle cx="17" cy="17" r="14"/><ellipse cx="17" cy="17" rx="6.5" ry="14"/><path d="M3 17h28M5.5 9.5h23M5.5 24.5h23"/></g></svg>'
ICON_PHONE = '<svg class="ci" style="top:%dpx" viewBox="0 0 34 34" aria-hidden="true"><path fill="currentColor" d="M8.5 6.5l3.6-1.2 3.4 6-2.6 2.2c1.2 2.8 3.4 5 6.2 6.4l2.3-2.5 6 3.3-1.2 3.7c-.6 1.6-2.3 2.6-4 2.2C13.7 24.7 7.6 18.6 5.8 10.2c-.3-1.6.8-3.2 2.7-3.7z"/><g fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M19 5.5a9.5 9.5 0 0 1 9.5 9.5"/><path d="M19 9.5a5.5 5.5 0 0 1 5.5 5.5"/></g></svg>'


def logo(cls):
    return '<div class="logo lg %s">%s<span>§LOGO1§<br>§LOGO2§</span></div>' % (cls, LOGO_SVG)


def co(cls=''):
    return '<p class="co%s">§CO§</p>' % cls


def bul(left, top, key, cls='tx', extra=''):
    return '<div class="bl" style="top:%dpx;inset-inline-start:%dpx%s">%s<p class="%s" style="margin:0">§%s§</p></div>' % (top, left, extra, ARROW, cls, key)


def V(s):  # الأرقام داخل عزل اتجاه حتى لا ينقلب ترتيبها في العربية
    return '<bdi dir="ltr">%s</bdi>' % s


# ----- الشرائح -----
S1 = ('\n    '
      + ''.join('<div class="vb up" style="top:%dpx;inset-inline-start:%dpx;height:%dpx"></div>' % (t, l, h) for l, t, h in ((2, 387, 333), (57, 498, 222), (113, 537, 183)))
      + ''.join('<div class="vb up" style="top:%dpx;inset-inline-start:%dpx;height:%dpx"></div>' % (t, l, h) for l, t, h in ((691, 360, 160), (747, 300, 220), (803, 210, 310)))
      + '<div class="stp sa"></div><div class="stp sb"></div><div class="dk"></div><div class="gr"></div>'
      + ''.join('<div class="vb dn" style="top:360px;inset-inline-start:%dpx;height:%dpx"></div>' % (l, h) for l, h in ((1133, 183), (1188, 250), (1244, 332)))
      + '\n    ' + logo('') + '\n    <h1>§T1§</h1>\n    <p class="sub">§SUB§</p>\n  ')

S2 = ('\n    <div class="stp sa"></div><div class="gr"></div><div class="stp sb"></div><div class="bk"></div>\n    '
      + co() + '\n    <h1>§TOC§</h1>\n    <p class="st">§ST2§</p>\n    '
      + ''.join('<div class="tr" style="top:%dpx"><span class="num">%s</span><h2>§HP§</h2></div>' % (c - 22, V('0%d' % (i + 1))) for i, c in enumerate((160, 270, 380, 490, 601)))
      + ''.join('<div class="ln" style="top:%dpx"></div>' % t for t in (208, 323, 432, 547)) + '\n  ')

S3 = ('\n    <div class="rp"></div><div class="d2"></div><div class="stp sa"></div><div class="dk"></div><div class="stp sb"></div><div class="gr"></div>\n    '
      + logo('') + '\n    <h1>§TOPIC§</h1>\n    <p class="st">§ST3§</p>\n    <p class="tx">§IDT1§</p>\n    <p class="big">' + V('01') + '</p>\n  ')

S4 = ('\n    ' + co() + '\n    <h1 class="ttl">§T4§</h1>\n    <p class="st">§ST2§</p>\n    <p class="tx p">§P4§</p>\n    <div class="band"></div>\n    '
      + ''.join('<div class="k" style="inset-inline-start:%dpx"><h3>§HH§</h3><div class="num">%s</div><hr><p class="tx">§KT§</p></div>' % (l, V(v)) for l, v in ((25, '$3.5B'), (292, '500+'), (560, '4.7%')))
      + '\n    <div class="pn"></div>\n    '
      + ''.join('<div class="r" style="top:%dpx"><span class="num">%s</span><p>§IDT2§</p></div>' % (c - 25, V('0%d' % (i + 1))) for i, c in enumerate((230, 378, 527)))
      + '\n  ')


def card(cls, rows):
    return ('<div class="cd %s"><h2>§%s§</h2><p class="ip">§IDT2§</p><div class="hl"></div>' % (cls, 'MIS' if cls == 'm' else 'VIS')
            + ''.join('<div class="li" style="top:%dpx"><span class="num">%s</span><p>§LI§</p></div>' % (t, V(str(i + 1))) for i, t in enumerate(rows))
            + '</div>')


S5 = ('\n    ' + co() + '\n    <h1 class="ttl">§T5§</h1>\n    <p class="st">§ST2§</p>\n    <p class="tx p">§P5§</p>\n    '
      '<svg class="rings" viewBox="0 0 560 560" aria-hidden="true"><g fill="none" stroke="#D9D9D9" stroke-width="2.5"><circle cx="280" cy="280" r="186"/><circle cx="280" cy="280" r="232"/><circle cx="280" cy="280" r="278"/></g></svg>\n    '
      '<div class="stp sa"></div><div class="gr"></div><div class="d1"></div><div class="d2"></div><div class="stp sb"></div>\n    '
      + card('m', (196, 284, 380)) + '\n    ' + card('v', (198, 286, 382)) + '\n  ')

S6 = ('\n    ' + co() + '\n    <h1 class="ttl">§T6§</h1>\n    '
      '<img class="ph" src="/templates/freeform/sl-investors-relations-overview/assets/problem.jpg" alt="§ALT6§">\n    '
      '<div class="dk"></div><div class="nv"></div>\n    <p class="ps">§PS§</p>\n    <p class="tx p">§P6§</p>\n    '
      + ''.join('<p class="num val" style="top:%dpx">%s</p><div class="bar8 gb" style="top:%dpx"></div><p class="vt" style="top:%dpx">§IYD§</p>' % (t, V(v), b, x)
                for t, v, b, x in ((119, '$3.5B', 187, 142), (297, '74<sup>%</sup>', 366, 324), (486, '300<sup>+</sup>', 555, 518)))
      + '\n  ')

S7 = ('\n    <div class="rp"></div>\n    ' + co() + '\n    <h1 class="ttl">§T7§</h1>\n    '
      + ''.join('<p class="kv" style="inset-inline-start:%dpx">%s</p><div class="bar8 kb" style="inset-inline-start:%dpx"></div><p class="tx kt" style="inset-inline-start:%dpx">§K3L§</p>' % (l, V(v), l - 2, l - 2)
                for l, v in ((37, '$45.3M'), (294, '74%'), (551, '500+')))
      + '\n    <img class="ph" src="/templates/freeform/sl-investors-relations-overview/assets/handshake.jpg" alt="§ALT7§">\n    '
      '<p class="hs">§HS3§</p>\n    <p class="tx p">§P7§</p>\n    ' + bul(813, 468, 'IDT2') + bul(813, 554, 'IDT2') + '\n  ')

COL = (('#285380', '#162C44'), ('#5CA754', '#447F3F'), ('#3E8388', '#2E6466'), ('#4D9CD4', '#2C79AD'))


def sol(i, x, dotx):
    c, d = COL[i]
    return ('<div class="cd" style="inset-inline-start:%dpx;background:%s"></div>' % (x, c)
            + '<div class="in" style="inset-inline-start:%dpx;background:linear-gradient(180deg,%s 0%%,%s 40%%,%s 100%%)"></div>' % (x + 21, d, d + 'D9', c)
            + '<h3 style="inset-inline-start:%dpx">§HPU§</h3><div class="hl" style="inset-inline-start:%dpx"></div><p class="tx p" style="inset-inline-start:%dpx">§K3L§</p>' % (x + 48, x + 48, x + 48)
            + '<div class="dot" style="inset-inline-start:%dpx;background:%s"></div>' % (dotx - 35, c))


S8 = ('\n    ' + co() + '\n    <h1 class="ttl">§T8§</h1>\n    '
      + '\n    '.join(sol(i, x, d) for i, (x, d) in enumerate(((55, 58), (363, 345), (670, 652), (978, 960)))) + '\n  ')

S9 = ('\n    ' + co() + '\n    <h1 class="ttl">§T9§</h1>\n    <p class="hs">§HS3§</p>\n    <p class="tx p">§P7§</p>\n    '
      '<p class="num n" style="inset-inline-start:27px">' + V('01') + '</p><p class="tx nt" style="inset-inline-start:28px">§K3L§</p>'
      '<p class="num n" style="inset-inline-start:288px">' + V('02') + '</p><p class="tx nt" style="inset-inline-start:288px">§K3L§</p>\n    '
      '<div class="ring"><i></i></div>\n    '
      + ''.join('<div class="tl t%d"><i></i><h3>§HPU§</h3><p>§K3L§</p></div>' % n for n in (1, 2, 3, 4)) + '\n  ')

S10 = ('\n    ' + co() + '\n    <h1 class="ttl">§T10§</h1>\n    <p class="hs">§HS10§</p>\n    <p class="tx p">§P10§</p>\n    '
       + bul(37, 473, 'IDT2') + bul(37, 567, 'IDT2') + '\n    '
       '<svg class="dn" viewBox="0 0 256 256" aria-hidden="true"><circle cx="128" cy="128" r="111.5" fill="none" stroke="#E6E6E6" stroke-width="33"/>'
       '<circle cx="128" cy="128" r="111.5" fill="none" stroke="#5CA754" stroke-width="33" stroke-dasharray="455.4 700.6" transform="rotate(-90 128 128)"/></svg>\n    '
       '<p class="dv">' + V('65%') + '</p><p class="dl">§DH§</p>\n    <p class="tx cs">§CS§</p>\n    '
       '<svg class="ch" width="560" height="210" data-src="chart-data" data-px="33" data-pw="507" data-py="13" data-ph="158" data-ly="200" data-bw="22" data-gap="6" aria-hidden="true"></svg>\n    '
       '<div class="pn"></div>\n    '
       + ''.join('<p class="kv" style="inset-inline-start:%dpx">%s</p><div class="bar8 kb" style="inset-inline-start:%dpx"></div><p class="tx kt" style="inset-inline-start:%dpx">§K2L§</p>' % (l, V(v), l - 3, l - 3)
                 for l, v in ((431, '$45.3M'), (722, '74%'), (1013, '500+')))
       + '\n  ')

GRID = (('s', 's', 'm', 'm'), ('s', 's', 'm', 's'), ('s', 'm', 's', 's'), ('s', 'm', 's', 'm'))
XS = (407, 640, 886, 1132)
YS = (307, 406, 504, 601)


def cell(k, j, cy):
    svg = (STAR % ('#3F7155' if j == 0 else '#FFFFFF')) if k == 's' else MINUS
    return svg.replace('class="ic"', 'class="ic" style="top:%dpx;inset-inline-start:%dpx"' % (cy - 15, XS[j] - 15))


S11 = ('\n    ' + co() + '\n    <h1 class="ttl">§T11§</h1>\n    '
       + ''.join('<div class="row %s" style="top:%dpx;height:%dpx"></div>' % (c, t, h) for c, t, h in (('o', 258, 98), ('e', 356, 99), ('o', 455, 98), ('e', 553, 98)))
       + '\n    <div class="ca" style="inset-inline-start:519px"></div><div class="ca" style="inset-inline-start:1009px"></div><div class="yb"></div><div class="yb2"></div>\n    '
       '<p class="hh">§HH§</p>'
       + ''.join('<p class="ch%s" style="inset-inline-start:%dpx">§%s§</p>' % (w, x - 123, k) for x, k, w in ((407, 'YB', ' w'), (640, 'CA', ''), (886, 'CB', ''), (1132, 'CC', '')))
       + '\n    ' + ''.join('<p class="tx rl" style="top:%dpx">§RS§</p>' % (cy - 23) for cy in YS)
       + '\n    ' + ''.join(cell(k, j, YS[i]) for i, r in enumerate(GRID) for j, k in enumerate(r)) + '\n  ')

S12 = ('\n    ' + co() + '\n    <h1 class="ttl">§T12§</h1>\n    <p class="hs">§HS3§</p>\n    <p class="tx p">§P7§</p>\n    '
       + bul(37, 473, 'IDT2') + bul(37, 567, 'IDT2') + '\n    <div class="c1"></div><div class="c2"></div><div class="c3"></div>\n    '
       '<p class="kv n" style="inset-inline-start:521px">' + V('$45.3M') + '</p><div class="bar8 kb" style="inset-inline-start:519px;background:var(--teal)"></div><p class="tx kt" style="inset-inline-start:519px">§K3L§</p>'
       '<p class="kv" style="inset-inline-start:733px">' + V('~800') + '</p><div class="bar8 kb" style="inset-inline-start:731px;background:var(--teal)"></div><p class="tx kt wt" style="inset-inline-start:731px">§K3L§</p>'
       '<p class="kv" style="inset-inline-start:968px">' + V('$25-150M') + '</p><div class="bar8 kb" style="inset-inline-start:967px;background:#FFFFFF"></div><p class="tx kt wt" style="inset-inline-start:967px">§K2L§</p>\n  ')

S13 = ('\n    ' + co() + '\n    <h1 class="ttl">§T13§</h1>\n    '
       + ''.join('<div class="cd" style="inset-inline-start:%dpx;--c:%s"><p class="v">%s</p><p class="l">§IYT§</p><p class="pl">§YOY§</p></div>' % (x, c, V(v))
                 for x, c, v in ((35, '#285380', '$1.35B'), (342, '#5CA754', '$365M'), (649, '#3E8388', '56%'), (956, '#4D9CD4', '15,000+')))
       + '\n    <p class="tx cs">§CS§</p>\n    '
       '<svg class="ch" width="620" height="210" data-src="chart-data-2" data-px="46" data-pw="551" data-py="13" data-ph="159" data-ly="200" data-bw="24" data-gap="7" aria-hidden="true"></svg>\n    '
       '<div class="sk"></div><div class="nv"></div>\n    <p class="st">§HS13§</p>\n    <p class="tx p">§P7§</p>\n  ')

TEAM = ((0, 39, 41, 28, '#98BADF', '#CFDEEC', '#285380', 'team-1'), (300, 331, 326, 331, '#BDDCBA', '#E0EEDF', '#5CA754', 'team-2'), (602, 633, 633, 633, '#A9D4DB', '#D7EEEF', '#3E8388', 'team-3'))
S14 = ('\n    <div class="band"></div>\n    ' + co() + '\n    <h1 class="ttl">§T14§</h1>\n    '
       + '\n    '.join('<div class="col" style="inset-inline-start:%dpx;--c:%s"></div><div class="low" style="inset-inline-start:%dpx;--l:%s"></div>'
                      '<img class="ph" style="inset-inline-start:%dpx" src="/templates/freeform/sl-investors-relations-overview/assets/%s.jpg" alt="§ALT14§">'
                      '<h3 style="inset-inline-start:%dpx;--c2:%s">§NAME§</h3><p class="rl" style="inset-inline-start:%dpx">§ROLE§</p>'
                      '<div class="bar8" style="inset-inline-start:%dpx;--c2:%s"></div><p class="tx bt" style="inset-inline-start:%dpx">§TT§</p>'
                      % (x, c, x, l, x, img, nx, c2, nx, bx, c2, tx) for x, nx, bx, tx, c, l, c2, img in TEAM)
       + '\n    <p class="st">§HS14§</p>\n    <p class="tx p">§P6§</p>\n  ')

RM = ((35, 37, 82, 298, 35, '#285380'), (345, 349, 394, 580, 340, '#5CA754'), (626, 630, 675, 866, 622, '#3E8388'), (911, 913, 958, 1153, 908, '#4D9CD4'))
S15 = ('\n    ' + co() + '\n    <h1 class="ttl">§T15§</h1>\n    <div class="band"></div>\n    '
       + '\n    '.join('<h3 style="inset-inline-start:%dpx;--c:%s">§HPU§</h3><p class="tx t" style="inset-inline-start:%dpx">§K3L§</p>'
                      '<div class="seg%s" style="inset-inline-start:%dpx;width:%dpx;--c:%s"></div>'
                      '<div class="pin" style="inset-inline-start:%dpx;--c:%s"><b>§Q%d§</b><span>§YEAR§</span></div>'
                      % (hx, c, hx, ' f' if i == 0 else '', sx, cx - sx, c, cx - 43, c, i + 1) for i, (hx, ix, tx, cx, sx, c) in enumerate(RM))
       + '\n    ' + ''.join('<div class="bl rm" style="top:%dpx;inset-inline-start:%dpx;--c:%s">%s<p class="tx">§K3L§</p></div>' % (t, ix, c, ARROW) for (hx, ix, tx, cx, sx, c) in RM for t in (444, 550))
       + '\n  ')

S16 = ('\n    ' + co() + '\n    <h1 class="ttl">§T16§</h1>\n    <p class="hh">§HTH§</p>\n    '
       '<svg class="ch" width="760" height="250" data-src="chart-data-3" data-px="48" data-pw="694" data-py="12" data-ph="201" data-ly="242" data-bw="32" data-gap="3" aria-hidden="true"></svg>\n    '
       '<div class="pn"></div>\n    <p class="st">§HS16§</p>\n    <p class="tx p">§RS§</p>\n    '
       '<div class="dv" style="inset-inline-start:457px"></div><div class="dv" style="inset-inline-start:599px"></div>\n    '
       + ''.join('<div class="kc" style="inset-inline-start:%dpx"><p>§HT2§</p><hr><b>%s</b></div>' % (cx - 75, V(v)) for cx, v in ((372, '46<small>%</small>'), (522, '125<small>K</small>'), (673, '23')))
       + '\n    '
       + ''.join('<div class="pl" style="top:%dpx;height:%dpx"></div>' % (t, h) for t, h in ((120, 180), (295, 185), (478, 167)))
       + ''.join(CHECK % (cy - 19) for cy in (157, 327, 512))
       + ''.join('<p class="rh" style="top:%dpx">§HPU§</p><p class="tx rt" style="top:%dpx">§IDT2§</p>' % (h, t) for h, t in ((136, 205), (315, 385), (499, 568)))
       + '\n  ')

S17 = ('\n    <div class="t1"></div><div class="t2"></div><div class="stp sa"></div><div class="stp sb"></div><div class="gr"></div>\n    '
       + logo('') + '\n    <p class="qa">§QA§</p>\n    <p class="dq">§DQ§</p>\n    <p class="p">§P7§</p>\n    '
       + ''.join('<p class="num n" style="top:%dpx">%s</p><p class="rh" style="top:%dpx">§HP§</p><p class="tx rt" style="top:%dpx">§IDT2§</p>' % (t + 2, V('0%d' % (i + 1)), t, t + 39)
                 for i, t in enumerate((152, 333, 514)))
       + '<div class="ln" style="top:283px"></div><div class="ln" style="top:465px"></div>\n  ')

S18 = ('\n    <div class="t1"></div><div class="t2"></div><div class="stp sa"></div><div class="gr"></div><div class="stp sb"></div>\n    '
       '<h1>§TY§</h1>\n    <p class="p">§P7§</p>\n    ' + logo('') + '\n    '
       + (ICON_MAIL % 207) + (ICON_WEB % 355) + (ICON_PHONE % 490)
       + ''.join('<p class="rh" style="top:%dpx">§%s§</p><p class="tx rt" style="top:%dpx">§IDT§</p>' % (t, k, t + 35) for t, k in ((211, 'EMAIL'), (356, 'WEB'), (491, 'CON')))
       + '<div class="ln" style="top:313px;inset-inline-start:847px"></div><div class="ln" style="top:452px;inset-inline-start:852px"></div>\n  ')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15, S16, S17, S18]

STR = {
    'en': {
        'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE', 'T1': 'INVESTORS<br>RELATIONS<br>OVERVIEW', 'SUB': 'PRESENTATION TEMPLATE',
        'CO': 'YOUR COMPANY NAME HERE', 'TOC': 'TABLE OF<br>CONTENTS', 'HP': 'Heading Placeholder',
        'ST2': 'Insert your heading statement here.<br>A brief statement about your topic.',
        'TOPIC': 'TOPIC TITLE<br>PLACEHOLER', 'ST3': 'Insert your heading<br>statement here. A brief<br>statement about your topic.',
        'IDT1': 'Insert your desired text here. This is a sample text.',
        'T4': '<b>EXECUTIVE SUMMARY</b> SLIDE', 'P4': 'Insert your desired text here. This is a sample text. A brief statement about your topic.',
        'HH': 'Heading Here', 'KT': 'Insert your desired<br>text here.', 'IDT2': 'Insert your desired text here.<br>This is a sample text.',
        'T5': '<b>MISSION &amp; VISION</b> SLIDE', 'P5': 'Insert your desired text here. This is<br>a sample text. A brief statement<br>about your topic.',
        'MIS': 'OUR <b>MISSION</b>', 'VIS': 'OUR <b>VISION</b>', 'LI': 'Insert your desired text<br>here. This is a sample text.',
        'T6': '<b>THE PROBLEM</b> SLIDE', 'PS': 'Insert your main<br>problem statement<br>here. This is a<br>sample text.',
        'P6': 'Insert your desired text here. This is a<br>sample text. A brief statement about<br>your topic.', 'IYD': 'Insert your<br>desired text here.',
        'ALT6': 'Analyst reviewing financial charts with a pen and calculator',
        'T7': '<b>MARKET OPPORTUNITY</b> SLIDE', 'K3L': 'Insert your desired<br>text here. This is a<br>sample text.',
        'HS3': 'Insert your heading<br>statement here. A brief<br>statement about your topic.',
        'P7': 'Insert your desired text here. This is a sample text.<br>A brief statement about your topic.',
        'ALT7': 'Business handshake blended with a city skyline',
        'T8': '<b>OUR SOLUTION</b> SLIDE', 'HPU': 'HEADING<br>PLACEHOLDER',
        'T9': '<b>BUSINESS MODEL</b> SLIDE',
        'T10': '<b>MARKET TRACTION &amp; GROWTH</b> SLIDE', 'HS10': 'Insert your heading<br>statement here.',
        'P10': 'Insert your desired text here.<br>This is a sample text. A brief<br>statement about your topic.', 'DH': 'Heading<br>Placeholder',
        'CS': 'Insert your desired statement here. This is a sample text.', 'K2L': 'Insert your desired text<br>here. This is a sample text.',
        'T11': '<b>COMPETITIVE LANDSCAPE</b> SLIDE', 'YB': 'YOUR BUSINESS', 'CA': 'COMPANY A', 'CB': 'COMPANY B', 'CC': 'COMPANY C',
        'RS': 'Insert your desired<br>statement here.',
        'T12': '<b>GO-TO-MARKET STRATEGY</b> SLIDE',
        'T13': '<b>FINANCIAL OVERVIEW</b> SLIDE', 'IYT': 'INSERT YOUR TEXT HERE', 'YOY': '+4% YoY',
        'HS13': 'Insert your heading statement here.<br>A brief statement here.',
        'T14': '<b>OUR EXPERT TEAM</b> SLIDE', 'NAME': 'NAME HERE', 'ROLE': 'ROLE HERE', 'TT': 'Insert your desired text here.<br>This is a sample text here.',
        'HS14': 'Insert your heading<br>statement here. A brief<br>statement here.', 'ALT14': 'Team member portrait',
        'T15': '<b>ROADMAP &amp; MILESTONES</b> SLIDE', 'Q1': 'Q1', 'Q2': 'Q2', 'Q3': 'Q3', 'Q4': 'Q4', 'YEAR': 'YEAR',
        'T16': '<b>INVESTMENT OPPORTUNITY</b> SLIDE', 'HTH': 'Heading Title  Here', 'HS16': 'Insert your heading<br>statement  here.',
        'HT2': 'Heading<br>Title Here',
        'QA': 'Q&amp;A', 'DQ': 'DO YOU HAVE ANY QUESTIONS?',
        'TY': 'Thank You<br>Connect With Us', 'EMAIL': 'EMAIL', 'WEB': 'WEBSITE', 'CON': 'CONTACT', 'IDT': 'Insert your desired text here.',
    },
    'ar': {
        'LOGO1': 'شعار شركتك', 'LOGO2': 'هنا', 'T1': 'نظرة عامة<br>على علاقات<br>المستثمرين', 'SUB': 'قالب عرض تقديمي',
        'CO': 'اسم شركتك هنا', 'TOC': 'جدول<br>المحتويات', 'HP': 'عنوان نائب',
        'ST2': 'أدخل عبارتك الرئيسية هنا.<br>عبارة موجزة عن موضوعك.',
        'TOPIC': 'عنوان الموضوع<br>النائب', 'ST3': 'أدخل عبارتك الرئيسية<br>هنا. عبارة موجزة<br>عن موضوعك.',
        'IDT1': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'T4': 'شريحة <b>الملخص التنفيذي</b>', 'P4': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك.',
        'HH': 'عنوان هنا', 'KT': 'أدخل النص المطلوب<br>هنا.', 'IDT2': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي.',
        'T5': 'شريحة <b>الرسالة والرؤية</b>', 'P5': 'أدخل النص المطلوب هنا. هذا<br>نص توضيحي. عبارة موجزة<br>عن موضوعك.',
        'MIS': '<b>رسالتنا</b>', 'VIS': '<b>رؤيتنا</b>', 'LI': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.',
        'T6': 'شريحة <b>المشكلة</b>', 'PS': 'أدخل بيان المشكلة<br>الرئيسية هنا. هذا<br>نص توضيحي.',
        'P6': 'أدخل النص المطلوب هنا. هذا نص<br>توضيحي. عبارة موجزة عن<br>موضوعك.', 'IYD': 'أدخل النص<br>المطلوب هنا.',
        'ALT6': 'محلل يراجع رسومًا بيانية مالية بقلم وآلة حاسبة',
        'T7': 'شريحة <b>فرصة السوق</b>', 'K3L': 'أدخل النص المطلوب<br>هنا. هذا نص<br>توضيحي.',
        'HS3': 'أدخل عبارتك الرئيسية<br>هنا. عبارة موجزة<br>عن موضوعك.',
        'P7': 'أدخل النص المطلوب هنا. هذا نص توضيحي.<br>عبارة موجزة عن موضوعك.',
        'ALT7': 'مصافحة عمل ممزوجة بأفق مدينة',
        'T8': 'شريحة <b>حلّنا</b>', 'HPU': 'عنوان<br>نائب',
        'T9': 'شريحة <b>نموذج العمل</b>',
        'T10': 'شريحة <b>زخم السوق والنمو</b>', 'HS10': 'أدخل عبارتك الرئيسية<br>هنا.',
        'P10': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي. عبارة<br>موجزة عن موضوعك.', 'DH': 'عنوان<br>نائب',
        'CS': 'أدخل العبارة المطلوبة هنا. هذا نص توضيحي.', 'K2L': 'أدخل النص المطلوب<br>هنا. هذا نص توضيحي.',
        'T11': 'شريحة <b>المشهد التنافسي</b>', 'YB': 'نشاطك التجاري', 'CA': 'الشركة أ', 'CB': 'الشركة ب', 'CC': 'الشركة ج',
        'RS': 'أدخل العبارة<br>المطلوبة هنا.',
        'T12': 'شريحة <b>استراتيجية دخول السوق</b>',
        'T13': 'شريحة <b>النظرة المالية العامة</b>', 'IYT': 'أدخل نصك هنا', 'YOY': '<bdi dir="ltr">+4%</bdi> على أساس سنوي',
        'HS13': 'أدخل عبارتك الرئيسية هنا.<br>عبارة موجزة هنا.',
        'T14': 'شريحة <b>فريق خبرائنا</b>', 'NAME': 'الاسم هنا', 'ROLE': 'المنصب هنا', 'TT': 'أدخل النص المطلوب هنا.<br>هذا نص توضيحي هنا.',
        'HS14': 'أدخل عبارتك الرئيسية<br>هنا. عبارة موجزة<br>هنا.', 'ALT14': 'صورة أحد أعضاء الفريق',
        'T15': 'شريحة <b>خارطة الطريق والمحطات</b>', 'Q1': 'الربع 1', 'Q2': 'الربع 2', 'Q3': 'الربع 3', 'Q4': 'الربع 4', 'YEAR': 'السنة',
        'T16': 'شريحة <b>فرصة الاستثمار</b>', 'HTH': 'العنوان الرئيسي هنا', 'HS16': 'أدخل عبارتك الرئيسية<br>هنا.',
        'HT2': 'العنوان<br>الرئيسي هنا',
        'QA': 'س &amp; ج', 'DQ': 'هل لديكم أي أسئلة؟',
        'TY': 'شكرًا لكم<br>تواصلوا معنا', 'EMAIL': 'البريد الإلكتروني', 'WEB': 'الموقع الإلكتروني', 'CON': 'التواصل', 'IDT': 'أدخل النص المطلوب هنا.',
    },
}

# ----- الرسوم البيانية -----
SERIES = [{'color': '#285380', 'values': [4.3, 2.5, 3.5, 4.5]}, {'color': '#5CA754', 'values': [2.4, 4.4, 1.8, 2.8]}, {'color': '#3E8388', 'values': [2.0, 2.0, 3.0, 5.0]}]


def chart(lang):
    names = ['Series 1', 'Series 2', 'Series 3'] if lang == 'en' else ['السلسلة 1', 'السلسلة 2', 'السلسلة 3']
    labels = ['Item 1', 'Item 2', 'Item 3', 'Item 4'] if lang == 'en' else ['البند 1', 'البند 2', 'البند 3', 'البند 4']
    return {'max': 6, 'step': 2, 'labels': labels, 'series': [dict(s, name=n) for s, n in zip(SERIES, names)]}


JSON_BLOCKS = {k: {'ar': chart('ar'), 'en': chart('en')} for k in ('chart-data', 'chart-data-2', 'chart-data-3')}

EXTRA_SCRIPT = """  // رسم الأعمدة المجمّعة من كتل chart-data؛ الفئة الأولى في جهة البداية (يمين العربية)
  function drawCharts() {
    var NS = 'http://www.w3.org/2000/svg';
    Array.prototype.forEach.call(document.querySelectorAll('svg.ch[data-src]'), function (svg) {
      var d = JSON.parse(document.getElementById(svg.dataset.src).textContent);
      var W = +svg.getAttribute('width'), px = +svg.dataset.px, pw = +svg.dataset.pw, py = +svg.dataset.py, ph = +svg.dataset.ph;
      var ly = +svg.dataset.ly, bw = +svg.dataset.bw, gap = +svg.dataset.gap, max = d.max || 6, step = d.step || 2;
      function X(x) { return RTL ? W - x : x; }
      function el(n, a, t) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); if (t != null) e.textContent = t; svg.appendChild(e); return e; }
      svg.innerHTML = '';
      for (var v = 0; v <= max; v += step) {
        var y = py + ph - v / max * ph;
        el('line', { x1: X(px), x2: X(px + pw), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 });
        el('text', { x: X(px - 22), y: y + 5, 'text-anchor': 'middle', fill: '#595959', 'font-size': 15 }, String(v));
      }
      var n = d.labels.length, m = d.series.length, gw = pw / n, tot = m * bw + (m - 1) * gap;
      d.labels.forEach(function (lb, i) {
        var c = px + gw * (i + 0.5);
        d.series.forEach(function (s, k) {
          var h = s.values[i] / max * ph, x = c - tot / 2 + k * (bw + gap);
          el('rect', { x: RTL ? W - x - bw : x, y: py + ph - h, width: bw, height: h, fill: s.color });
        });
        el('text', { x: X(c), y: ly, 'text-anchor': 'middle', fill: '#595959', 'font-size': 15 }, lb);
      });
    });
  }
  drawCharts();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'finance', 'icon': '💼',
    'name': 'نظرة عامة على علاقات المستثمرين', 'nameEn': 'Investors Relations Overview',
    'description': '18 شريحة لعرض المستثمرين: الملخص، المشكلة والحل، السوق، نموذج العمل، المالية، الفريق، خارطة الطريق',
    'descriptionEn': '18 investor slides: summary, problem and solution, market, business model, financials, team, roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول المحتويات', 'titleEn': 'Table of Contents'},
        {'title': 'فاصل القسم', 'titleEn': 'Section Divider'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'الرسالة والرؤية', 'titleEn': 'Mission & Vision'},
        {'title': 'المشكلة', 'titleEn': 'The Problem', 'needsData': True},
        {'title': 'فرصة السوق', 'titleEn': 'Market Opportunity', 'needsData': True},
        {'title': 'حلّنا', 'titleEn': 'Our Solution'},
        {'title': 'نموذج العمل', 'titleEn': 'Business Model'},
        {'title': 'زخم السوق والنمو', 'titleEn': 'Market Traction & Growth', 'needsData': True},
        {'title': 'المشهد التنافسي', 'titleEn': 'Competitive Landscape'},
        {'title': 'استراتيجية دخول السوق', 'titleEn': 'Go-to-Market Strategy', 'needsData': True},
        {'title': 'النظرة المالية العامة', 'titleEn': 'Financial Overview', 'needsData': True},
        {'title': 'فريق الخبراء', 'titleEn': 'Our Expert Team'},
        {'title': 'خارطة الطريق والمحطات', 'titleEn': 'Roadmap & Milestones'},
        {'title': 'فرصة الاستثمار', 'titleEn': 'Investment Opportunity', 'needsData': True},
        {'title': 'أسئلة وأجوبة', 'titleEn': 'Q&A'},
        {'title': 'شكرًا وتواصل', 'titleEn': 'Thank You & Contact'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والألوان وغيّر النصوص والأرقام فقط؛ '
              'الرسوم البيانية في الشرائح 10 و13 و16 تُرسم من كتل chart-data وchart-data-2 وchart-data-3 فعدّل قيمها هناك، '
              'وحلقة النسبة في الشريحة 10 تُضبط بقيمة stroke-dasharray.'),
}
