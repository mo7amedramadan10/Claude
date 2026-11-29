# -*- coding: utf-8 -*-
# نموذج «الرؤية المؤسسية»: اثنتا عشرة شريحة بهوية خضراء داكنة وكريمية (غلاف أخضر، جدول أعمال، لمحة عن الشركة، الفريق،
# السوق والتحديات، عرض القيمة، المنتجات والخدمات، نموذج العمل، خطة التنفيذ، مؤشرات الأداء، خارطة الطريق، الختام والخطوات التالية).
KEY = 'sl-corporate-vision'
TITLE = {'ar': 'الرؤية المؤسسية', 'en': 'Corporate Vision'}
COMMENT = ('نموذج «الرؤية المؤسسية»: غلاف أخضر داكن بعنوان كبير أبيض وكريمي، ثم شرائح بيضاء بخطين زخرفيين أخضرين في الزاوية '
           'وعنوان بجزء غامق وجزء خفيف، وبطاقات بيضاء بظل خفيف أو خضراء أو كريمية، وصور فوتوغرافية مقصوصة من الأصل، '
           'ورسم خطي من كتلة chart-data.')
VARS = ('--ink: #111111; --accent: #003517; --bg: #FFFFFF; --green: #003517; --green-2: #0E6133; --cream: #E9D5B2; '
        '--gold: #D6B46C; --mint: #96FBC3; --num-gray: #CFCFCF; --line: #E6E6E6; --slate: #46555E; --band: #FAF6EE;')

FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Arial, sans-serif"}

A = '/templates/freeform/sl-corporate-vision/assets/'


def tp(ink, s, L):
    """أعلى صندوق السطر من أعلى حبر الحرف الكبير المقروء من الصورة (خط Open Sans)."""
    return round(ink - L / 2 + 0.326 * s)


ICON_FOLDER = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5.2 6.2h1.6v12.6H5.2a1.2 1.2 0 0 1-1.2-1.2V7.4a1.2 1.2 0 0 1 1.2-1.2z"/>'
               '<path d="M8 4.8h1.7v14H8a1 1 0 0 1-1-1v-12a1 1 0 0 1 1-1z"/><path d="M11 3h7.8A1.2 1.2 0 0 1 20 4.2V10h-9z"/>'
               '<circle cx="15.4" cy="5.6" r="1.25" fill="#fff"/><path d="M13.4 9.2c.3-1.2 1.1-1.8 2-1.8s1.7.6 2 1.8z" fill="#fff"/>'
               '<path d="M10.6 10.6h10.2c.8 0 1.3.7 1.1 1.4l-1.8 6.1a1.3 1.3 0 0 1-1.2.9h-9.9c-.7 0-1.1-.6-.9-1.2l1.7-6.3c.1-.5.5-.9.8-.9z"/></svg>')
ICON_BARS = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><rect x="5" y="11" width="3.4" height="8" rx="1.7"/>'
             '<rect x="10.3" y="5" width="3.4" height="14" rx="1.7"/><rect x="15.6" y="9" width="3.4" height="10" rx="1.7"/></svg>')
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3.5 3.5h11l-3.6 3.6 9.6 9.6-3.8 3.8-9.6-9.6-3.6 3.6z"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 12.5l4 3.8 8-8.3"/></svg>'
LOGO = ('<svg class="logo" viewBox="0 0 71 79" aria-hidden="true"><path fill="#fff" fill-rule="evenodd" d="M11 5.5Q36 -1 61 3.5Q71 5 70.5 16L69 58Q68.5 68 59 70.5Q34 78 13 77Q2 76 1.5 65L1 19Q1 8 11 5.5Z'
        'M19 20.5Q35 17 51 18.5Q56 19 56 24.5L55.5 55Q55 60 50 61Q35 65 21 63.5Q16 63 16 58L15.5 26Q15.5 21.5 19 20.5Z"/>'
        '<path fill="#003517" d="M48 61.5L70 52V58Q69 61 66 62Z"/></svg>')
STARS = '<p class="stars" aria-label="5/5">★★★★★</p>'

# ---------- السهم المتعرّج في شريحة خطة التنفيذ (ثلاث قطع خضراء بفواصل) ----------
ARROW_PATHS = (
    '<path d="M50 108H307V88L406 160L307 228V209H50Z"/>'
    '<path d="M357 108H500Q617 108 617 225V280H637L567 377L497 280H518V230Q518 209 497 209H363L430 160Z"/>'
    '<path d="M516 321L567 395L617 322V463Q617 483 637 483H683V463L778 533L683 603V583H616Q516 583 516 483Z"/>'
)


def dv(short):  # الخطان الزخرفيان في الزاوية
    return '<i class="dv%s"></i><i class="dh%s"></i>' % ((' short', ' short') if short else ('', ''))


SLIDES = [
    # 1 — الغلاف
    '''
    <p class="intro"><span>§C_L1§</span><span>§C_L2§</span><span>§C_L3§</span></p>
    <p class="pt">§C_PT§</p>
    <i class="vl"></i><i class="hl"></i><i class="fl1"></i><i class="fl2"></i>
    <div class="circ">%s</div>
    %s<p class="lt">§C_LOGO§</p>
    <h1 class="big"><span class="w">§C_T1§</span><span class="g">§C_T2§</span></h1>
  ''' % (ICON_ARROW, LOGO),
    # 2 — جدول الأعمال
    '''
    %s
    <h1 class="ttl">§A_T§</h1>
    <p class="body">§A_B§</p>
    <div class="cd c1"><span class="n">§N01§</span><h2>§EDIT§</h2><p>§INS§</p></div>
    <div class="cd c2 gr"><span class="n">§N02§</span><h2>§EDIT§</h2><p>§INS§</p></div>
    <div class="cd c3"><span class="n">§N03§</span><h2>§EDIT§</h2><p>§INS§</p></div>
    <div class="cd c4 cr"><span class="n">§N04§</span><h2>§EDIT§</h2><p>§INS§</p></div>
    <div class="cd c5"><span class="n">§N05§</span><h2>§EDIT§</h2><p>§INS§</p></div>
    <div class="cd c6"><span class="n">§N06§</span><h2>§EDIT§</h2><p>§INS§</p></div>
  ''' % dv(False),
    # 3 — لمحة عن الشركة
    '''
    %s
    <img class="ph" src="%smeeting.jpg" alt="§ALT_MEET§">
    <h1 class="ttl">§S_T§</h1>
    <p class="body">§S_B§</p>
    <h2 class="ed">§EDIT§</h2>
    <p class="yr"><bdi dir="ltr">2046</bdi></p>
    <p class="yd">§SAMPLE3§</p>
    <div class="sc k1"><span class="ib">%s</span><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
    <div class="sc k2 gr"><span class="ib">%s</span><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
    <div class="sc k3"><span class="ib">%s</span><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
  ''' % (dv(False), A, ICON_FOLDER, ICON_FOLDER, ICON_FOLDER),
    # 4 — الفريق
    '''
    %s
    <h1 class="ttl">§T_T§</h1>
    <p class="wide">§LONG§</p>
    <div class="tm m1"><img src="%steam-1.jpg" alt="§ALT_TEAM§"><h2>§EDIT§</h2><p>§SAMPLE2§</p>%s</div>
    <div class="tm m2 gr"><img src="%steam-2.jpg" alt="§ALT_TEAM§"><h2>§EDIT§</h2><p>§SAMPLE2§</p>%s</div>
    <div class="tm m3"><img src="%steam-3.jpg" alt="§ALT_TEAM§"><h2>§EDIT§</h2><p>§SAMPLE2§</p>%s</div>
    <div class="tm m4 gr"><img src="%steam-4.jpg" alt="§ALT_TEAM§"><h2>§EDIT§</h2><p>§SAMPLE2§</p>%s</div>
  ''' % (dv(True), A, STARS, A, STARS, A, STARS, A, STARS),
    # 5 — السوق والتحديات
    '''
    %s
    <h1 class="ttl">§M_T§</h1>
    <p class="body">§M_B§</p>
    <p class="bn n1"><bdi dir="ltr">01</bdi></p><p class="bl l1">§EDIT§</p><p class="bd d1">§SAMPLE4§</p>
    <i class="sep"></i>
    <p class="bn n2"><bdi dir="ltr">02</bdi></p><p class="bl l2">§EDIT§</p><p class="bd d2">§SAMPLE4§</p>
    <i class="rs r1"></i><i class="rs r2"></i><i class="band"></i>
    <div class="ri i1"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N01§</span></div>
    <div class="ri i2"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N02§</span></div>
    <div class="ri i3"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N03§</span></div>
  ''' % dv(True),
    # 6 — عرض القيمة
    '''
    <i class="vl6"></i><i class="hl6"></i>
    <p class="k-l">§EDIT§</p>
    <p class="k-v"><bdi dir="ltr">756k+</bdi></p>
    <p class="k-d">§SAMPLE6§</p>
    <div class="phone"><i class="btn b1"></i><i class="btn b2"></i><i class="btn b3"></i><div class="scr"><img src="%soffice.jpg" alt="§ALT_OFFICE§"></div></div>
    <div class="vc v1 gr"><span class="ib">%s</span><h2>§EDIT§</h2><p>§SAMPLE6§</p></div>
    <div class="vc v2"><span class="ib">%s</span><h2>§EDIT§</h2><p>§SAMPLE6§</p></div>
    <h1 class="ttl">§V_T§</h1>
    <p class="body">§V_B§</p>
    <div class="bar" role="img" aria-label="78%%"><i class="on"></i><i class="knob"></i></div>
    <p class="pct"><bdi dir="ltr">78%%</bdi></p>
  ''' % (A, ICON_BARS, ICON_BARS),
    # 7 — المنتجات والخدمات
    '''
    %s
    <i class="band7"></i>
    <h1 class="ttl">§P_T§</h1>
    <p class="wide">§LONG2§</p>
    <div class="pr p1"><img src="%sproduct-1.jpg" alt="§ALT_PROD§"><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
    <div class="pr p2"><img src="%sproduct-2.jpg" alt="§ALT_PROD§"><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
    <div class="pr p3"><img src="%sproduct-3.jpg" alt="§ALT_PROD§"><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
    <div class="pr p4"><img src="%sproduct-4.jpg" alt="§ALT_PROD§"><h2>§EDIT§</h2><p>§SAMPLE3§</p></div>
  ''' % (dv(True), A, A, A, A),
    # 8 — نموذج العمل
    '''
    <svg class="grid8" viewBox="0 0 1280 720" aria-hidden="true"><line x1="337" y1="0" x2="12" y2="720"/><line x1="1053.5" y1="0" x2="1053.5" y2="720"/><line x1="0" y1="468.5" x2="1280" y2="468.5"/></svg>
    <div class="bc b1 gr"><p class="pc"><bdi dir="ltr">50%</bdi></p><p class="pt8">§SAMPLE3§</p></div>
    <div class="bc b2"><p class="pc"><bdi dir="ltr">20%</bdi></p><p class="pt8">§SAMPLE3§</p></div>
    <div class="bc b3"><p class="pc"><bdi dir="ltr">30%</bdi></p><p class="pt8">§SAMPLE3§</p></div>
    <div class="lb q1"><h2>§EDIT§</h2><p>§SAMPLE6§</p></div>
    <div class="lb q2"><h2>§EDIT§</h2><p>§SAMPLE6§</p></div>
    <div class="lb q3"><h2>§EDIT§</h2><p>§SAMPLE6§</p></div>
    <h1 class="ttl">§B_T§</h1>
    <p class="body">§B_B§</p>
  ''',
    # 9 — خطة التنفيذ
    '''
    <svg class="grid8" viewBox="0 0 1280 720" aria-hidden="true"><line x1="337" y1="0" x2="12" y2="720"/><line x1="1053.5" y1="0" x2="1053.5" y2="720"/><line x1="0" y1="468.5" x2="1280" y2="468.5"/></svg>
    <i class="vl9"></i><i class="hl9"></i>
    <svg class="snake" viewBox="0 0 1280 720" aria-hidden="true"><g>%s</g></svg>
    <p class="sn x1"><bdi dir="ltr">01</bdi></p><p class="sn x2"><bdi dir="ltr">02</bdi></p><p class="sn x3"><bdi dir="ltr">03</bdi></p>
    <div class="ck c1"><span class="cb">%s</span><p>§CK1§</p></div>
    <div class="ck c2"><span class="cb">%s</span><p>§CK2§</p></div>
    <div class="ck c3"><span class="cb">%s</span><p>§CK1§</p></div>
    <h1 class="ttl">§E_T§</h1>
    <p class="body">§E_B§</p>
    <div class="note"><p>§E_N§</p></div>
  ''' % (ARROW_PATHS, ICON_CHECK, ICON_CHECK, ICON_CHECK),
    # 10 — مؤشرات الأداء
    '''
    %s
    <h1 class="ttl">§K_T§</h1>
    <p class="wide">§LONG§</p>
    <svg class="chart" data-chart="chart-data" width="660" height="430" role="img" aria-label="§K_CHART§"></svg>
    <div class="kq">
      <svg class="qm" viewBox="0 0 44 36" aria-hidden="true"><path d="M10 0h10L10 36H0zM31 0h10L31 36H21z"/></svg>
      <h2>§EDIT§</h2><p>§K_Q§</p>
      <p class="kv"><bdi dir="ltr">+150K</bdi></p><p class="kl">§EDIT§</p>
    </div>
  ''' % dv(True),
    # 11 — خارطة الطريق
    '''
    %s
    <h1 class="ttl">§R_T§</h1>
    <p class="wide">§LONG§</p>
    <i class="tl"></i><i class="end e1"></i><i class="end e2"></i>
    <i class="nd n1"></i><i class="nd n2"></i><i class="nd n3"></i><i class="nd n4"></i><i class="nd n5"></i>
    <i class="cn u1"></i><i class="cn u3"></i><i class="cn u5"></i><i class="cn d2"></i><i class="cn d4"></i>
    <span class="bd5 g1"><bdi dir="ltr">01</bdi></span><span class="bd5 g2"><bdi dir="ltr">02</bdi></span><span class="bd5 g3"><bdi dir="ltr">03</bdi></span><span class="bd5 g4"><bdi dir="ltr">04</bdi></span><span class="bd5 g5"><bdi dir="ltr">05</bdi></span>
    <div class="rm t1"><h2>§EDIT§</h2><p>§SAMPLE5§</p></div>
    <div class="rm t3"><h2>§EDIT§</h2><p>§SAMPLE5§</p></div>
    <div class="rm t5"><h2>§EDIT§</h2><p>§SAMPLE5§</p></div>
    <div class="rm t2"><h2>§EDIT§</h2><p>§SAMPLE5§</p></div>
    <div class="rm t4"><h2>§EDIT§</h2><p>§SAMPLE5§</p></div>
  ''' % dv(True),
    # 12 — الختام والخطوات التالية
    '''
    %s
    <h1 class="ttl">§X_T§</h1>
    <p class="body">§X_B§</p>
    <img class="lead" src="%sleader.jpg" alt="§ALT_LEAD§">
    <i class="cs cs1"></i><i class="cs cs2"></i><i class="gband"></i>
    <div class="ri i1"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N01§</span></div>
    <div class="ri i2"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N02§</span></div>
    <div class="ri i3"><p>§SAMPLE5§</p><h2>§EDITY§</h2><span>§N03§</span></div>
  ''' % (dv(True), A),
]

STYLE = """  /* عناصر مشتركة: الخطان الزخرفيان، العنوان (جزء غامق وجزء خفيف .lt)، النص */
  .frame i { position: absolute; display: block; }
  .dv { top: 0; inset-inline-start: 134px; width: 2px; height: 148px; background: var(--green); }
  .dh { top: 194px; inset-inline-start: 0; width: 49px; height: 2px; background: var(--green); }
  .dv.short { height: 74px; } .dh.short { top: 107px; width: 40px; }
  .ttl { position: absolute; margin: 0; font-size: 46px; line-height: 52px; font-weight: 700; color: #000; white-space: nowrap; letter-spacing: -0.3px; }
  .ttl .lt { font-weight: 300; }
  .body, .wide { position: absolute; margin: 0; font-size: 20px; line-height: 25.5px; color: var(--ink); }
  .wide { top: %(wide)dpx; inset-inline-start: 62px; width: 1110px; }
  h2 { margin: 0; }
  .gr { background: var(--green) !important; }
  .stars { margin: 0; font-size: 19px; letter-spacing: 1px; color: var(--green); }
  .gr .stars { color: #fff; }

  /* 1 — الغلاف */
  .frame.s1 { background: var(--green); color: #fff; }
  .s1 .intro { position: absolute; top: %(c_intro)dpx; inset-inline-start: 54px; margin: 0; font-size: 20px; line-height: 25.5px; white-space: nowrap; }
  .s1 .intro span { display: block; }
  .s1 .pt { position: absolute; top: %(c_pt)dpx; inset-inline-end: 55px; margin: 0; font-size: 20px; line-height: 24px; letter-spacing: 2.9px; white-space: nowrap; }
  .s1 .vl { top: 0; inset-inline-start: 862px; width: 1px; height: 423px; background: #C9E2C4; }
  .s1 .hl { top: 514px; inset-inline-start: 0; width: 383px; height: 1px; background: #C9E2C4; }
  .s1 .fl1 { top: 657px; inset-inline-start: 921px; width: 1px; height: 63px; background: rgb(255 255 255 / .08); }
  .s1 .fl2 { top: 445px; inset-inline-start: 1232px; width: 48px; height: 1px; background: rgb(255 255 255 / .08); }
  .s1 .circ { position: absolute; top: 341px; inset-inline-start: 418px; width: 65px; height: 65px; border: 1.3px solid #fff; border-radius: 50%%; display: grid; place-items: center; }
  .s1 .circ svg { width: 36px; height: 36px; }
  html[dir="rtl"] .s1 .circ svg, html[dir="rtl"] .s1 .logo { transform: scaleX(-1); }
  .s1 .logo { position: absolute; top: 389px; inset-inline-start: 54px; width: 71px; height: 79px; }
  .s1 .lt { position: absolute; top: %(c_lt)dpx; inset-inline-start: 158px; width: 175px; margin: 0; font-size: 17px; line-height: 23px; letter-spacing: 2px; }
  .s1 .big { position: absolute; top: %(c_big)dpx; inset-inline-end: 55px; margin: 0; font-size: 86px; line-height: 95px; font-weight: 300; text-align: end; white-space: nowrap; }
  .s1 .big span { display: block; } .s1 .big .g { color: #EBD5AC; }
  html[lang="ar"] .s1 .big { font-weight: 500; font-size: 80px; }

  /* 2 — جدول الأعمال */
  .s2 .ttl, .s3 .ttl { top: %(t_long)dpx; inset-inline-start: 78px; }
  .s2 .body { top: %(a_body)dpx; inset-inline-start: 78px; width: 322px; }
  .cd { position: absolute; width: 334px; height: 133px; background: #fff; border: 2px solid #F0F0F0; box-shadow: 0 8px 18px rgb(0 0 0 / .06); }
  .cd .n { position: absolute; top: %(cd_n)dpx; inset-inline-end: 8px; font-size: 26px; line-height: 30px; font-weight: 700; color: var(--num-gray); }
  .cd h2 { position: absolute; top: %(cd_h)dpx; inset-inline-start: 16px; font-size: 19.5px; line-height: 26px; font-weight: 700; color: var(--green); white-space: nowrap; }
  .cd p { position: absolute; top: %(cd_p)dpx; inset-inline-start: 16px; margin: 0; font-size: 17.5px; line-height: 24px; color: var(--ink); white-space: nowrap; }
  .cd.gr { border-color: var(--green); } .cd.gr .n { color: var(--mint); } .cd.gr h2, .cd.gr p { color: #fff; }
  .cd.cr { background: var(--cream); border-color: var(--cream); } .cd.cr .n { color: var(--gold); }
  .c1 { top: 145px; inset-inline-start: 473px; } .c2 { top: 311px; inset-inline-start: 473px; } .c3 { top: 478px; inset-inline-start: 473px; }
  .c4 { top: 145px; inset-inline-start: 888px; } .c5 { top: 311px; inset-inline-start: 888px; } .c6 { top: 478px; inset-inline-start: 888px; }

  /* 3 — لمحة عن الشركة */
  .s3 .ph { position: absolute; top: 0; inset-inline-end: 0; width: 468px; height: 720px; object-fit: cover; }
  html[dir="rtl"] .s3 .ph { transform: scaleX(-1); }
  .s3 .body { top: %(s_body)dpx; inset-inline-start: 78px; width: 440px; }
  .s3 .ed { position: absolute; top: %(s_ed)dpx; inset-inline-start: 78px; font-size: 22px; line-height: 28px; font-weight: 700; }
  .s3 .yr { position: absolute; top: %(s_yr)dpx; inset-inline-start: 78px; margin: 0; font-size: 36px; line-height: 40px; font-weight: 700; color: var(--green-2); }
  .s3 .yd { position: absolute; top: %(s_yd)dpx; inset-inline-start: 191px; width: 345px; margin: 0; font-size: 20px; line-height: 25.5px; }
  .sc { position: absolute; inset-inline-start: 608px; width: 416px; height: 150px; background: #fff; box-shadow: 0 4px 18px rgb(0 0 0 / .12); }
  .sc.k1 { top: 96px; } .sc.k2 { top: 285px; } .sc.k3 { top: 473px; }
  .sc .ib, .vc .ib { position: absolute; display: grid; place-items: center; background: var(--cream); color: #111; }
  .sc .ib { top: 43px; inset-inline-start: 33px; width: 63px; height: 63px; }
  .sc .ib svg { width: 30px; height: 30px; }
  .sc.gr .ib, .vc.gr .ib { background: #fff; }
  .sc h2 { position: absolute; top: %(sc_h)dpx; inset-inline-start: 140px; font-size: 22px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .sc p { position: absolute; top: %(sc_p)dpx; inset-inline-start: 140px; width: 240px; margin: 0; font-size: 17.5px; line-height: 22.5px; }
  .sc.gr h2, .sc.gr p { color: #fff; }

  /* 4 — الفريق */
  .s4 .ttl, .s5 .ttl, .s7 .ttl, .s10 .ttl, .s11 .ttl, .s12 .ttl { top: %(t_short)dpx; inset-inline-start: 62px; }
  .tm { position: absolute; width: 270px; height: 384px; border-radius: 22px; background: var(--cream); text-align: center; }
  .tm.m1 { top: 258px; inset-inline-start: 55px; } .tm.m2 { top: 282px; inset-inline-start: 355px; }
  .tm.m3 { top: 258px; inset-inline-start: 655px; } .tm.m4 { top: 282px; inset-inline-start: 955px; }
  .tm img { position: absolute; top: 24px; inset-inline-start: 26px; width: 216px; height: 195px; border-radius: 20px; object-fit: cover; }
  .tm.m2 img, .tm.m4 img { top: 25px; inset-inline-start: 27px; }
  .tm h2 { position: absolute; top: %(tm_h)dpx; inset-inline: 0; font-size: 22px; line-height: 28px; font-weight: 700; color: #000; }
  .tm p { position: absolute; top: %(tm_p)dpx; inset-inline: 22px; margin: 0; font-size: 17.5px; line-height: 23px; color: #222; }
  .tm .stars { top: 343px; }
  .tm.gr h2, .tm.gr p { color: #fff; }

  /* 5 — السوق والتحديات (ويشاركها 12 في القائمة اليمنى) */
  .s5 .body { top: %(m_body)dpx; inset-inline-start: 62px; width: 560px; }
  .s5 .bn { position: absolute; inset-inline-start: 62px; margin: 0; font-size: 60px; line-height: 64px; font-weight: 700; color: var(--green-2); }
  .s5 .n1 { top: %(m_n1)dpx; } .s5 .n2 { top: %(m_n2)dpx; }
  .s5 .bl { position: absolute; inset-inline-start: 62px; margin: 0; font-size: 20px; line-height: 25px; color: #0F3A24; }
  .s5 .l1 { top: %(m_l1)dpx; } .s5 .l2 { top: %(m_l2)dpx; }
  .s5 .bd { position: absolute; inset-inline-start: 228px; width: 378px; margin: 0; font-size: 17.5px; line-height: 22.5px; }
  .s5 .d1 { top: %(m_d1)dpx; } .s5 .d2 { top: %(m_d2)dpx; }
  .s5 .sep { top: 501px; inset-inline-start: 62px; width: 545px; height: 1px; background: #233; }
  .s5 .rs { inset-inline-start: 736px; width: 484px; height: 2px; background: var(--line); }
  .s5 .r1 { top: 223px; } .s5 .r2 { top: 496px; }
  .s5 .band { top: 283px; inset-inline-start: 683px; width: 597px; height: 155px; background: var(--cream); box-shadow: 0 12px 22px rgb(0 0 0 / .07); }
  .ri { position: absolute; inset-inline-start: 683px; width: 597px; height: 154px; }
  .ri.i1 { top: 59px; } .ri.i2 { top: 283px; } .ri.i3 { top: 507px; }
  .ri p { position: absolute; top: %(ri_p)dpx; inset-inline-end: 305px; width: 240px; margin: 0; font-size: 17.5px; line-height: 22.5px; text-align: end; }
  .ri h2 { position: absolute; top: %(ri_h)dpx; inset-inline-end: 160px; width: 140px; font-size: 20px; line-height: 25px; font-weight: 700; text-align: end; }
  .ri span { position: absolute; top: %(ri_n)dpx; inset-inline-end: 74px; font-size: 32px; line-height: 36px; font-weight: 700; }

  /* 6 — عرض القيمة */
  .s6 .vl6 { top: 0; inset-inline-start: 851px; width: 2px; height: 140px; background: var(--green); }
  .s6 .hl6 { top: 196px; inset-inline-start: 998px; width: 282px; height: 2px; background: var(--green); }
  .s6 .k-l { position: absolute; top: %(v_kl)dpx; inset-inline-start: 75px; margin: 0; font-size: 17px; line-height: 22px; }
  .s6 .k-v { position: absolute; top: %(v_kv)dpx; inset-inline-start: 75px; margin: 0; font-size: 36px; line-height: 40px; font-weight: 700; color: #1B1B1B; }
  .s6 .k-d { position: absolute; top: %(v_kd)dpx; inset-inline-start: 75px; width: 300px; margin: 0; font-size: 17.5px; line-height: 23px; }
  .s6 .phone { position: absolute; top: 95px; inset-inline-start: 423px; width: 332px; height: 680px; border-radius: 46px; background: #1C1B1E; border: 5px solid #5A4859; }
  .s6 .phone .btn { width: 4px; background: #5A4859; border-radius: 2px; }
  .s6 .phone .b1 { top: 100px; inset-inline-start: -9px; height: 30px; } .s6 .phone .b2 { top: 150px; inset-inline-start: -9px; height: 55px; } .s6 .phone .b3 { top: 170px; inset-inline-end: -9px; height: 80px; }
  .s6 .scr { position: absolute; top: 11px; inset-inline-start: 11px; width: 300px; height: 700px; border-radius: 34px 34px 0 0; overflow: hidden; }
  .s6 .scr img { display: block; width: 300px; height: 609px; object-fit: cover; }
  html[dir="rtl"] .s6 .scr img { transform: scaleX(-1); }
  .vc { position: absolute; inset-inline-start: 64px; width: 430px; height: 146px; background: #fff; border: 2px solid #F0F0F0; box-shadow: 0 10px 22px rgb(0 0 0 / .08); }
  .vc.v1 { top: 316px; border-color: var(--green); } .vc.v2 { top: 489px; }
  .vc .ib { top: 42px; inset-inline-start: 24px; width: 56px; height: 56px; }
  .vc .ib svg { width: 30px; height: 30px; }
  .vc h2 { position: absolute; top: %(vc_h)dpx; inset-inline-start: 106px; font-size: 22px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .vc p { position: absolute; top: %(vc_p)dpx; inset-inline-start: 106px; width: 300px; margin: 0; font-size: 17.5px; line-height: 23px; }
  .vc.gr h2, .vc.gr p { color: #fff; }
  .s6 .ttl { top: %(v_t)dpx; inset-inline-start: 824px; }
  .s6 .body { top: %(v_b)dpx; inset-inline-start: 824px; width: 365px; }
  .s6 .bar { position: absolute; top: 554px; inset-inline-start: 821px; width: 326px; height: 8px; background: #D2FBE6; }
  .s6 .bar .on { top: 0; inset-inline-start: 0; width: 208px; height: 8px; background: #135533; }
  .s6 .bar .knob { top: -5px; inset-inline-start: 208px; width: 10px; height: 18px; background: #16623B; box-shadow: 0 2px 6px rgb(0 0 0 / .2); }
  .s6 .pct { position: absolute; top: %(v_pct)dpx; inset-inline-start: 1158px; margin: 0; font-size: 30px; line-height: 36px; }

  /* 7 — المنتجات والخدمات */
  .s7 .ttl { font-weight: 700; }
  .s7 .wide { top: %(p_wide)dpx; }
  .s7 .band7 { top: 423px; inset-inline-start: 0; width: 1280px; height: 297px; background: var(--band); }
  .pr { position: absolute; top: 303px; width: 260px; height: 380px; text-align: center; }
  .pr.p1 { inset-inline-start: 58px; } .pr.p2 { inset-inline-start: 359px; } .pr.p3 { inset-inline-start: 661px; } .pr.p4 { inset-inline-start: 962px; }
  .pr img { position: absolute; top: 0; inset-inline-start: 27px; width: 206px; height: 223px; object-fit: cover; }
  .pr h2 { position: absolute; top: %(pr_h)dpx; inset-inline: 0; font-size: 22px; line-height: 28px; font-weight: 700; }
  .pr p { position: absolute; top: %(pr_p)dpx; inset-inline: 15px; margin: 0; font-size: 17.5px; line-height: 22.5px; }

  /* 8 — نموذج العمل */
  .grid8 { position: absolute; inset: 0; width: 1280px; height: 720px; }
  .grid8 line { stroke: #D6D6D6; stroke-width: 1; }
  html[dir="rtl"] .grid8 { transform: scaleX(-1); }
  .bc { position: absolute; width: 288px; height: 288px; border-radius: 50%%; background: #fff; text-align: center; box-shadow: 0 14px 30px rgb(0 0 0 / .1); }
  .bc.b1 { top: 56px; inset-inline-start: 303px; box-shadow: 0 10px 26px rgb(0 0 0 / .18); }
  .bc.b2 { top: 209px; inset-inline-start: 586px; } .bc.b3 { top: 393px; inset-inline-start: 862px; }
  .bc .pc { position: absolute; top: %(bc_pc)dpx; inset-inline: 0; margin: 0; font-size: 49px; line-height: 56px; font-weight: 700; color: var(--green); }
  .bc .pt8 { position: absolute; top: %(bc_pt)dpx; inset-inline: 30px; margin: 0; font-size: 20px; line-height: 25.5px; color: #111; }
  .bc.gr .pc { color: #EAD6AF; } .bc.gr .pt8 { color: #fff; }
  .lb { position: absolute; width: 310px; }
  .lb h2 { font-size: 22px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .lb p { margin: 4px 0 0; font-size: 17.5px; line-height: 23px; }
  .lb.q1 { top: %(lb_1)dpx; inset-inline-start: 623px; } .lb.q2 { top: %(lb_2)dpx; inset-inline-start: 923px; }
  .lb.q3 { top: %(lb_3)dpx; inset-inline-start: 405px; text-align: end; }
  .s8 .ttl { top: %(b_t)dpx; inset-inline-start: 62px; }
  .s8 .body { top: %(b_b)dpx; inset-inline-start: 62px; width: 310px; }

  /* 9 — خطة التنفيذ */
  .s9 .vl9 { top: 0; inset-inline-start: 875px; width: 2px; height: 108px; background: var(--green); }
  .s9 .hl9 { top: 154px; inset-inline-start: 1085px; width: 195px; height: 2px; background: var(--green); }
  .snake { position: absolute; inset: 0; width: 1280px; height: 720px; filter: drop-shadow(0 6px 8px rgb(0 0 0 / .18)); }
  .snake g { fill: var(--green); }
  html[dir="rtl"] .snake { transform: scaleX(-1); }
  .sn { position: absolute; margin: 0; width: 80px; text-align: center; font-size: 43px; line-height: 48px; font-weight: 300; color: #E3CFA6; }
  .sn.x1 { top: %(sn_1)dpx; inset-inline-start: 275px; } .sn.x2 { top: %(sn_2)dpx; inset-inline-start: 523px; } .sn.x3 { top: %(sn_3)dpx; inset-inline-start: 647px; }
  .ck { position: absolute; inset-inline-start: 76px; width: 400px; }
  .ck.c1 { top: 354px; } .ck.c2 { top: 435px; } .ck.c3 { top: 521px; }
  .ck .cb { position: absolute; top: 0; inset-inline-start: 0; width: 42px; height: 42px; border-radius: 10px; background: var(--green); color: #EBD8B0; display: grid; place-items: center; box-shadow: 0 4px 8px rgb(0 0 0 / .14); }
  .ck .cb svg { width: 27px; height: 27px; }
  .ck p { position: absolute; top: %(ck_p)dpx; inset-inline-start: 73px; width: 310px; margin: 0; font-size: 22px; line-height: 29px; font-weight: 400; color: #333; }
  .s9 .ttl { top: %(e_t)dpx; inset-inline-start: 835px; }
  .s9 .body { top: %(e_b)dpx; inset-inline-start: 835px; width: 365px; }
  .s9 .note { position: absolute; top: 473px; inset-inline-start: 819px; width: 380px; height: 126px; border-radius: 20px; background: #fff; box-shadow: 0 10px 28px rgb(0 0 0 / .12); }
  .s9 .note p { position: absolute; top: %(e_n)dpx; inset-inline-start: 26px; width: 340px; margin: 0; font-size: 20px; line-height: 25.5px; }

  /* 10 — مؤشرات الأداء */
  .s10 .chart { position: absolute; top: 240px; inset-inline-start: 55px; }
  .s10 .kq { position: absolute; top: 273px; inset-inline-start: 761px; width: 468px; height: 366px; background: var(--green); color: #fff; box-shadow: 0 10px 30px rgb(0 0 0 / .14); }
  .s10 .qm { position: absolute; top: 46px; inset-inline-start: 41px; width: 44px; height: 36px; fill: #E9D5B2; filter: drop-shadow(0 0 10px rgb(150 200 160 / .35)); }
  html[dir="rtl"] .s10 .qm { transform: scaleX(-1); }
  .s10 .kq h2 { position: absolute; top: %(kq_h)dpx; inset-inline-start: 40px; font-size: 24px; line-height: 30px; font-weight: 700; }
  .s10 .kq p { margin: 0; }
  .s10 .kq > p:not(.kv):not(.kl) { position: absolute; top: %(kq_p)dpx; inset-inline-start: 40px; width: 390px; font-size: 20px; line-height: 25.5px; }
  .s10 .kv { position: absolute; top: %(kq_v)dpx; inset-inline-start: 41px; font-size: 43px; line-height: 48px; font-weight: 700; color: #EAD6AF; }
  .s10 .kl { position: absolute; top: %(kq_l)dpx; inset-inline-start: 41px; font-size: 17px; line-height: 22px; }

  /* 11 — خارطة الطريق */
  .s11 .tl { top: 475px; inset-inline-start: 27px; width: 1202px; height: 3px; background: var(--slate); }
  .s11 .end { top: 466px; width: 21px; height: 21px; border-radius: 50%%; background: radial-gradient(circle at 40%% 35%%, #6A7780, #27323A); }
  .s11 .e1 { inset-inline-start: 17px; } .s11 .e2 { inset-inline-start: 1219px; }
  .s11 .nd { top: 455px; width: 42px; height: 42px; border-radius: 50%%; background: var(--green); border: 8px solid var(--cream); }
  .s11 .n1 { inset-inline-start: 80px; } .s11 .n2 { inset-inline-start: 292px; } .s11 .n3 { inset-inline-start: 503px; } .s11 .n4 { inset-inline-start: 714px; } .s11 .n5 { inset-inline-start: 926px; }
  .s11 .cn { width: 3px; height: 73px; background: var(--slate); }
  .s11 .u1 { top: 368px; inset-inline-start: 100px; } .s11 .u3 { top: 368px; inset-inline-start: 522px; } .s11 .u5 { top: 368px; inset-inline-start: 945px; }
  .s11 .d2 { top: 512px; inset-inline-start: 312px; } .s11 .d4 { top: 512px; inset-inline-start: 734px; }
  .s11 .bd5 { position: absolute; width: 84px; height: 84px; border-radius: 50%%; background: var(--cream); border: 7px solid var(--green); box-shadow: 0 0 0 6px #fff, 0 4px 14px 6px rgb(0 0 0 / .1); display: grid; place-items: center; font-size: 30px; font-weight: 700; color: #000; }
  .s11 .bd5 { width: 72px; height: 72px; }
  .s11 .g1 { top: 279px; inset-inline-start: 65px; } .s11 .g3 { top: 279px; inset-inline-start: 487px; } .s11 .g5 { top: 279px; inset-inline-start: 910px; }
  .s11 .g2 { top: 602px; inset-inline-start: 277px; } .s11 .g4 { top: 602px; inset-inline-start: 699px; }
  .s11 .rm { position: absolute; width: 235px; }
  .s11 .rm h2 { font-size: 22px; line-height: 28px; font-weight: 700; white-space: nowrap; }
  .s11 .rm p { margin: %(rm_gap)dpx 0 0; font-size: 17.5px; line-height: 22.5px; }
  .s11 .t1 { top: %(rm_top)dpx; inset-inline-start: 175px; } .s11 .t3 { top: %(rm_top)dpx; inset-inline-start: 594px; } .s11 .t5 { top: %(rm_top)dpx; inset-inline-start: 1014px; }
  .s11 .t2 { top: %(rm_bot)dpx; inset-inline-start: 382px; } .s11 .t4 { top: %(rm_bot)dpx; inset-inline-start: 801px; }

  /* 12 — الختام والخطوات التالية */
  .s12 .body { top: %(x_b)dpx; inset-inline-start: 62px; width: 430px; }
  .s12 .lead { position: absolute; top: 347px; inset-inline-start: 62px; width: 507px; height: 315px; object-fit: cover; }
  .s12 .cs { inset-inline-start: 710px; width: 520px; height: 2px; background: var(--cream); }
  .s12 .cs1 { top: 223px; } .s12 .cs2 { top: 496px; }
  .s12 .gband { top: 283px; inset-inline-start: 683px; width: 597px; height: 155px; background: var(--green); box-shadow: 0 12px 22px rgb(0 0 0 / .12); }
  .s12 .ri p { inset-inline-end: 340px; }
  .s12 .ri h2 { inset-inline-end: 175px; font-size: 22px; line-height: 29px; top: %(xr_h)dpx; }
  .s12 .ri span { inset-inline-end: 56px; font-size: 43px; line-height: 48px; top: %(xr_n)dpx; color: var(--green); }
  .s12 .ri.i2 p, .s12 .ri.i2 h2, .s12 .ri.i2 span { color: #fff; }
""" % {
    'wide': tp(163, 20, 25.5), 'p_wide': tp(225, 20, 25.5),
    'c_intro': tp(65, 20, 25.5), 'c_pt': tp(63, 20, 24), 'c_lt': tp(413, 17, 23), 'c_big': tp(479, 86, 95),
    't_long': tp(176, 46, 52), 't_short': tp(88, 46, 52),
    'a_body': tp(247, 20, 25.5),
    'cd_n': tp(166, 26, 30) - 147, 'cd_h': tp(201, 19.5, 26) - 147, 'cd_p': tp(229, 17.5, 24) - 147,
    's_body': tp(303, 20, 25.5), 's_ed': tp(516, 22, 28), 's_yr': tp(580, 36, 40), 's_yd': tp(574, 20, 25.5),
    'sc_h': tp(125, 22, 28) - 96, 'sc_p': tp(158, 17.5, 22.5) - 96,
    'tm_h': tp(508, 22, 28) - 258, 'tm_p': tp(547, 17.5, 23) - 258,
    'm_body': tp(225, 20, 25.5), 'm_n1': tp(378, 60, 64), 'm_n2': tp(544, 60, 64), 'm_l1': tp(441, 20, 25), 'm_l2': tp(608, 20, 25),
    'm_d1': tp(387, 17.5, 22.5), 'm_d2': tp(553, 17.5, 22.5),
    'ri_p': tp(107, 17.5, 22.5) - 59, 'ri_h': tp(116, 20, 25) - 59, 'ri_n': tp(129, 32, 36) - 59,
    'v_kl': tp(155, 17, 22), 'v_kv': tp(186, 36, 40), 'v_kd': tp(242, 17.5, 23), 'v_t': tp(176, 46, 52), 'v_b': tp(324, 20, 25.5), 'v_pct': tp(544, 30, 36),
    'vc_h': tp(354, 22, 28) - 318, 'vc_p': tp(388, 17.5, 23) - 318,
    'pr_h': tp(577, 22, 28) - 303, 'pr_p': tp(610, 17.5, 22.5) - 303,
    'bc_pc': tp(117, 49, 56) - 56, 'bc_pt': tp(192, 20, 25.5) - 56,
    'lb_1': tp(64, 22, 28), 'lb_2': tp(279, 22, 28), 'lb_3': tp(526, 22, 28), 'b_t': tp(420, 46, 52), 'b_b': tp(546, 20, 25.5),
    'sn_1': tp(143, 43, 48), 'sn_2': tp(277, 43, 48), 'sn_3': tp(519, 43, 48), 'ck_p': tp(352, 22, 29) - 354,
    'e_t': tp(135, 46, 52), 'e_b': tp(260, 20, 25.5), 'e_n': tp(502, 20, 25.5) - 473,
    'kq_h': tp(387, 24, 30) - 273, 'kq_p': tp(427, 20, 25.5) - 273, 'kq_v': tp(530, 43, 48) - 273, 'kq_l': tp(583, 17, 22) - 273,
    'rm_top': tp(307, 22, 28), 'rm_bot': tp(543, 22, 28), 'rm_gap': 12,
    'x_b': tp(224, 20, 25.5), 'xr_h': tp(113, 22, 29) - 59, 'xr_n': tp(122, 43, 48) - 59,
}

# ---------- الرسم الخطي (شريحة 10): خط واحد بقيم أسبوعية + خط اتجاه منقّط + خط مرجعي عمودي ----------
JSON_BLOCKS = {'chart-data': {
    'ar': {'labels': ['الأسبوع 1', 'الأسبوع 2', 'الأسبوع 3', 'الأسبوع 4', 'الأسبوع 5', 'الأسبوع 6', 'الأسبوع 7'],
           'max': 400, 'step': 100, 'marker': 5,
           'values': [347, 363, 358, 382, 387, 150, 100, 100, 100, 100, 102, 151, 181, 177, 170, 170, 182, 201, 222, 236, 233, 197, 175, 191, 250, 281, 256, 290, 346, 348, 384, 374, 244, 239, 263, 285],
           'trend': [-26, 28, 73, 158, 196, 230, 280, 323, 345, 358, 362, 366, 366]},
    'en': {'labels': ['Week 1', 'Week 2', 'Week 3', 'Week 4', 'Week 5', 'Week 6', 'Week 7'],
           'max': 400, 'step': 100, 'marker': 5,
           'values': [347, 363, 358, 382, 387, 150, 100, 100, 100, 100, 102, 151, 181, 177, 170, 170, 182, 201, 222, 236, 233, 197, 175, 191, 250, 281, 256, 290, 346, 348, 384, 374, 244, 239, 263, 285],
           'trend': [-26, 28, 73, 158, 196, 230, 280, 323, 345, 358, 362, 366, 366]},
}}

EXTRA_SCRIPT = r"""  // ----- الرسم الخطي: يُقرأ من كتلة chart-data؛ القيم موزعة بالتساوي على عرض الرسم، والأسبوع الأول في جهة البداية -----
  (function () {
    var NS = 'http://www.w3.org/2000/svg', s = document.querySelector('svg[data-chart="chart-data"]');
    if (!s) return;
    var d = JSON.parse(document.getElementById('chart-data').textContent), W = +s.getAttribute('width');
    function E(t, a) { var e = document.createElementNS(NS, t); for (var k in a) e.setAttribute(k, a[k]); s.appendChild(e); return e; }
    function X(x) { return RTL ? W - x : x; }
    // مساحة الرسم داخل الـ SVG: x من 58 إلى 652، الصفر عند y=379، و0.8125 بكسل لكل وحدة عند الحد 400
    var x0 = 58, x1 = 652, y0 = 379, k = 325 / d.max, wk0 = 101, wk = 84;
    function Y(v) { return y0 - v * k; }
    function wx(i) { return wk0 + i * wk; }   // مركز الأسبوع i (من 0)
    E('line', { x1: X(x0), y1: 8, x2: X(x0), y2: y0 + 26, stroke: '#EDEDED', 'stroke-width': 1.5 });
    for (var v = 0; v <= d.max; v += d.step) {
      if (v) E('line', { x1: X(x0), y1: Y(v), x2: X(x1), y2: Y(v), stroke: '#EFEFEF', 'stroke-width': 1.5 });
      var t = E('text', { x: X(x0 - 12), y: Y(v), 'font-size': 17, fill: '#222', 'text-anchor': RTL ? 'start' : 'end', 'dominant-baseline': 'central' }); t.textContent = v;
    }
    d.labels.forEach(function (l, i) { var t = E('text', { x: X(wx(i)), y: y0 + 33, 'font-size': 17, fill: '#0F3A24', 'text-anchor': 'middle', 'dominant-baseline': 'central' }); t.textContent = l; });
    if (d.marker) E('line', { x1: X(wx(d.marker - 1) - 2), y1: 8, x2: X(wx(d.marker - 1) - 2), y2: y0, stroke: '#BDBDBD', 'stroke-width': 1, 'stroke-dasharray': '4 3' });
    function pts(arr, a, b) { return arr.map(function (v, i) { return [X(a + (b - a) * i / (arr.length - 1)), Y(v)]; }); }
    // منحنى ناعم أحادي الاتجاه بين النقاط (Fritsch–Carlson) فلا يتجاوز القيم المقروءة عند الهبوط الحاد
    function smooth(p) {
      var n = p.length, dx = [], m = [], t = [];
      for (var i = 0; i < n - 1; i++) { dx[i] = p[i + 1][0] - p[i][0]; m[i] = (p[i + 1][1] - p[i][1]) / dx[i]; }
      t[0] = m[0]; t[n - 1] = m[n - 2];
      for (i = 1; i < n - 1; i++) t[i] = m[i - 1] * m[i] <= 0 ? 0 : 3 * (dx[i - 1] + dx[i]) / ((2 * dx[i] + dx[i - 1]) / m[i - 1] + (dx[i] + 2 * dx[i - 1]) / m[i]);
      var dd = 'M' + p[0][0].toFixed(1) + ',' + p[0][1].toFixed(1);
      for (i = 0; i < n - 1; i++) { var h = dx[i] / 3;
        dd += ' C' + (p[i][0] + h).toFixed(1) + ',' + (p[i][1] + t[i] * h).toFixed(1) + ' ' + (p[i + 1][0] - h).toFixed(1) + ',' + (p[i + 1][1] - t[i + 1] * h).toFixed(1) + ' ' + p[i + 1][0].toFixed(1) + ',' + p[i + 1][1].toFixed(1); }
      return dd;
    }
    if (d.trend) E('path', { d: smooth(pts(d.trend, x0, x1)), fill: 'none', stroke: '#B5B5B5', 'stroke-width': 1.2, 'stroke-dasharray': '4 3' });
    E('path', { d: smooth(pts(d.values, x0, x1)), fill: 'none', stroke: '#003517', 'stroke-width': 3, 'stroke-linejoin': 'round', 'stroke-linecap': 'round' });
  })();
"""

# ---------- النصوص ----------
SAMPLE = {'ar': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'en': 'This is a sample text. Insert your desired text here.'}
ADD = {'ar': 'يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا.', 'en': 'You can add sample text. Insert your sample text here.'}
STR = {
    'ar': {
        'C_L1': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'C_L2': 'يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا.', 'C_L3': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'C_PT': 'قالب عرض تقديمي', 'C_LOGO': 'شعار شركتك هنا', 'C_T1': 'الرؤية المؤسسية', 'C_T2': 'قالب العرض التقديمي',
        'A_T': '<span class="lt">شريحة</span> جدول الأعمال',
        'A_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'N01': '<bdi dir="ltr">01.</bdi>', 'N02': '<bdi dir="ltr">02.</bdi>', 'N03': '<bdi dir="ltr">03.</bdi>',
        'N04': '<bdi dir="ltr">04.</bdi>', 'N05': '<bdi dir="ltr">05.</bdi>', 'N06': '<bdi dir="ltr">06.</bdi>',
        'EDIT': 'حرّر النص هنا', 'EDITY': 'حرّر نصك<br>هنا', 'INS': 'أضف النص المطلوب هنا.',
        'S_T': 'لمحة<br>عن الشركة <span class="lt">شريحة</span>',
        'S_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'SAMPLE3': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'SAMPLE2': 'هذا نص توضيحي. أضف النص المطلوب هنا.',
        'SAMPLE4': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'SAMPLE5': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'SAMPLE6': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'ALT_MEET': 'فريق في اجتماع عمل', 'ALT_TEAM': 'صورة عضو الفريق', 'ALT_OFFICE': 'مكتب مفتوح', 'ALT_PROD': 'صورة المنتج أو الخدمة', 'ALT_LEAD': 'قائد يتأمل من نافذة المكتب',
        'T_T': '<span class="lt">شريحة</span> فريقنا',
        'LONG': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'LONG2': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'M_T': 'سياق السوق<br>والتحديات <span class="lt">شريحة</span>',
        'M_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'V_T': 'عرض<br>القيمة <span class="lt">شريحة</span>',
        'V_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص.',
        'P_T': 'نظرة عامة على<br>المنتجات والخدمات',
        'B_T': 'نموذج<br>العمل <span class="lt">شريحة</span>',
        'B_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
        'CK1': 'هذا نص توضيحي. أضف النص المطلوب هنا.', 'CK2': 'يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا.',
        'E_T': 'خطة<br>التنفيذ <span class="lt">شريحة</span>',
        'E_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا.',
        'E_N': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك هنا.',
        'K_T': 'مؤشرات الأداء <span class="lt">شريحة</span>', 'K_CHART': 'رسم خطي للأداء الأسبوعي',
        'K_Q': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي.',
        'R_T': 'خارطة الطريق <span class="lt">شريحة عرض تقديمي</span>',
        'X_T': 'الختام<br>والخطوات التالية <span class="lt">شريحة</span>',
        'X_B': 'هذا نص توضيحي. أضف النص المطلوب هنا. يمكنك إضافة نص توضيحي. أضف نصك التوضيحي هنا. هذا نص توضيحي.',
    },
    'en': {
        'C_L1': 'This is a sample text. Insert your desired text here.', 'C_L2': 'You can add sample text. Insert your sample text here.', 'C_L3': 'This is a sample text. Insert your desired text here.',
        'C_PT': 'PRESENTATION TEMPLATE', 'C_LOGO': 'YOUR COMPANY LOGO HERE', 'C_T1': 'CORPORATE VISION', 'C_T2': 'PRESENTATION TEMPLATE',
        'A_T': 'Agenda <span class="lt">Slide</span>',
        'A_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add text.',
        'N01': '01.', 'N02': '02.', 'N03': '03.', 'N04': '04.', 'N05': '05.', 'N06': '06.',
        'EDIT': 'Edit Text Here', 'EDITY': 'Edit Your<br>Text Here', 'INS': 'Insert your desired text here.',
        'S_T': 'Company<br>Snapshot <span class="lt">Slide</span>',
        'S_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add text.',
        'SAMPLE3': 'This is a sample text. Insert your desired text here. You can add text.',
        'SAMPLE2': 'This is a sample text. Insert your desired text here.',
        'SAMPLE4': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'SAMPLE5': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'SAMPLE6': 'This is a sample text. Insert your desired text here. You can add text.',
        'ALT_MEET': 'Team in a business meeting', 'ALT_TEAM': 'Team member photo', 'ALT_OFFICE': 'Open-plan office', 'ALT_PROD': 'Product or service photo', 'ALT_LEAD': 'Leader looking out of an office window',
        'T_T': 'Our Team <span class="lt">Slide</span>',
        'LONG': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'LONG2': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'M_T': 'Market Context &amp;<br>Challenges <span class="lt">Slide</span>',
        'M_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add text.',
        'V_T': 'Value<br>Proposition <span class="lt">Slide</span>',
        'V_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text. Insert your desired text here. You can add text.',
        'P_T': 'Products &amp;<br>Services Overview',
        'B_T': 'Business<br>Model <span class="lt">Slide</span>',
        'B_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
        'CK1': 'This is a sample text. Insert your desired text here.', 'CK2': 'You can add sample text. Insert your sample text here.',
        'E_T': 'Execution<br>Plan <span class="lt">Slide</span>',
        'E_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here.',
        'E_N': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your text here.',
        'K_T': 'Performance Indicators <span class="lt">Slide</span>', 'K_CHART': 'Weekly performance line chart',
        'K_Q': 'This is a sample text. Insert your desired text here. You can add sample text.',
        'R_T': 'Roadmap <span class="lt">Presentation Slide</span>',
        'X_T': 'Closing<br>&amp; Next Steps <span class="lt">Slide</span>',
        'X_B': 'This is a sample text. Insert your desired text here. You can add sample text. Insert your sample text here. This is a sample text.',
    },
}

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'general', 'icon': '🌿',
    'name': 'الرؤية المؤسسية', 'nameEn': 'Corporate Vision',
    'description': 'اثنتا عشرة شريحة خضراء وكريمية: غلاف، أعمال، الشركة، الفريق، السوق، القيمة، المنتجات، النموذج، الخطة، الأداء، الختام',
    'descriptionEn': 'Twelve green-and-cream slides: cover, agenda, company, team, market, value, products, model, plan, KPIs, roadmap',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'لمحة عن الشركة', 'titleEn': 'Company Snapshot', 'needsData': True},
        {'title': 'فريقنا', 'titleEn': 'Our Team'},
        {'title': 'سياق السوق والتحديات', 'titleEn': 'Market Context & Challenges'},
        {'title': 'عرض القيمة', 'titleEn': 'Value Proposition', 'needsData': True},
        {'title': 'نظرة عامة على المنتجات والخدمات', 'titleEn': 'Products & Services Overview'},
        {'title': 'نموذج العمل', 'titleEn': 'Business Model', 'needsData': True},
        {'title': 'خطة التنفيذ', 'titleEn': 'Execution Plan'},
        {'title': 'مؤشرات الأداء (رسم)', 'titleEn': 'Performance Indicators (chart)', 'needsData': True},
        {'title': 'خارطة الطريق', 'titleEn': 'Roadmap'},
        {'title': 'الختام والخطوات التالية', 'titleEn': 'Closing & Next Steps'},
    ],
    'brief': ('صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والصور وغيّر النصوص والأرقام فقط؛ '
              'أرقام الرسم الخطي في شريحة مؤشرات الأداء في كتلة JSON بالمعرّف chart-data (labels وvalues وtrend وmarker).'),
}
