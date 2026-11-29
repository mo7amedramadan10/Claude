# -*- coding: utf-8 -*-
# نموذج «خطة التوسع العالمي»: خمس عشرة شريحة بهوية زرقاء/خضراء/فيروزية، زخارف دائرية متدرّجة في الزوايا،
# وشرائح: غلاف، جدول أعمال، ملخص تنفيذي، رؤية، حجم السوق، اختيار الأسواق (خريطة نقطية)، دخول السوق، المخاطر،
# المنافسون، الشراكات، خارطة الطريق، التوقعات المالية (رسوم من كتل JSON)، الفريق، الخلاصة، وشكر وتواصل.
KEY = 'sl-global-expansion-plan'
TITLE = {'ar': 'خطة التوسع العالمي', 'en': 'Global Expansion Plan'}
COMMENT = 'نموذج «خطة التوسع العالمي»: زخارف SVG من دوائر متدرّجة (تُعكس أفقيًا في العربية)، عنوان كل شريحة بجزء غامق وجزء خفيف، خريطة عالم نقطية ثابتة الاتجاه، ورسوم بيانية من كتل JSON (chart-data وdonut-data).'
VARS = '--ink: #1A1A1A; --ink-2: #262626; --blue: #2F67BE; --green: #8DC66E; --teal: #5ECCA0; --navy: #0B2C6B; --cyan: #29C5FF; --line: #CFCFCF; --accent: #2F67BE; --bg: #FFFFFF;'
FONTS = {'en': '<link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;600;700;800&display=swap" rel="stylesheet">'}
FONT_STACK = {'en': "'Open Sans', 'Segoe UI', Tahoma, Arial, sans-serif"}

MAP_D = 'M262.5 21.4h19.1M177 24.8h39.6M245.4 24.8h46.5M163.3 28.3h149.1M440.3 28.3h2M153.1 31.7h155.9M419.8 31.7h8.8M436.9 31.7h19.1M501.9 31.7h12.3M153.1 35.1h149.1M354.8 35.1h29.4M423.2 35.1h2M440.3 35.1h2M501.9 35.1h15.7M122.3 38.5h2M136 38.5h166.2M354.8 38.5h25.9M508.7 38.5h19.1M108.6 41.9h19.1M139.4 41.9h162.7M358.3 41.9h22.5M515.6 41.9h15.7M101.8 45.4h25.9M139.4 45.4h49.9M197.5 45.4h104.6M361.7 45.4h5.4M450.6 45.4h12.3M515.6 45.4h29.4M590.8 45.4h5.4M101.8 48.8h84.1M204.4 48.8h97.8M440.3 48.8h15.7M498.5 48.8h46.5M587.4 48.8h22.5M101.8 52.2h32.8M142.8 52.2h43M224.9 52.2h73.8M436.9 52.2h8.8M495.1 52.2h49.9M594.2 52.2h5.4M607.9 52.2h2M98.3 55.6h36.2M142.8 55.6h46.5M228.3 55.6h67M433.5 55.6h8.8M464.3 55.6h5.4M484.8 55.6h90.9M594.2 55.6h15.7M98.3 59h97.8M228.3 59h67M430.1 59h12.3M460.9 59h114.9M580.6 59h5.4M590.8 59h22.5M666.1 59h2M36.8 62.5h5.4M98.3 62.5h101.2M228.3 62.5h67M382.2 62.5h2M433.5 62.5h8.8M460.9 62.5h169.6M662.6 62.5h8.8M29.9 65.9h39.6M84.7 65.9h121.7M231.7 65.9h63.6M368.5 65.9h22.5M433.5 65.9h234.6M23.1 69.3h155.9M187.3 69.3h19.1M231.7 69.3h60.1M361.7 69.3h39.6M406.1 69.3h2M419.8 69.3h2M426.7 69.3h241.4M23.1 72.7h155.9M187.3 72.7h25.9M231.7 72.7h49.9M361.7 72.7h313.2M23.1 76.1h155.9M187.3 76.1h29.4M231.7 76.1h39.6M303.5 76.1h2M358.3 76.1h320.1M19.7 79.6h159.3M187.3 79.6h29.4M231.7 79.6h36.2M289.9 79.6h19.1M354.8 79.6h323.5M23.1 83h159.3M187.3 83h25.9M235.1 83h22.5M289.9 83h15.7M351.4 83h313.2M676.3 83h2M12.8 86.4h2M23.1 86.4h138.8M173.6 86.4h8.8M187.3 86.4h25.9M235.1 86.4h19.1M296.7 86.4h5.4M348 86.4h316.6M23.1 89.8h135.4M187.3 89.8h25.9M238.6 89.8h15.7M344.6 89.8h309.8M23.1 93.2h135.4M187.3 93.2h25.9M242 93.2h12.3M344.6 93.2h12.3M368.5 93.2h2M385.6 93.2h238M631.9 93.2h19.1M26.5 96.7h25.9M67.6 96.7h90.9M187.3 96.7h29.4M320.6 96.7h5.4M354.8 96.7h2M385.6 96.7h214M618.2 96.7h5.4M631.9 96.7h5.4M29.9 100.1h15.7M74.4 100.1h87.5M187.3 100.1h29.4M320.6 100.1h8.8M354.8 100.1h2M385.6 100.1h210.6M625 100.1h12.3M29.9 103.5h8.8M77.8 103.5h94.3M183.8 103.5h36.2M320.6 103.5h8.8M354.8 103.5h2M385.6 103.5h207.2M625 103.5h12.3M26.5 106.9h8.8M81.2 106.9h87.5M173.6 106.9h49.9M313.8 106.9h19.1M354.8 106.9h2M378.8 106.9h214M625 106.9h12.3M23.1 110.3h2M81.2 110.3h149.1M313.8 110.3h22.5M348 110.3h255.1M625 110.3h8.8M81.2 113.8h149.1M313.8 113.8h289.3M625 113.8h5.4M91.5 117.2h138.8M317.2 117.2h285.9M625 117.2h2M91.5 120.6h142.2M327.5 120.6h275.6M94.9 124h118.3M224.9 124h12.3M327.5 124h275.6M94.9 127.4h142.2M327.5 127.4h275.6M98.3 130.9h125.1M327.5 130.9h275.6M98.3 134.3h121.7M317.2 134.3h272.2M597.7 134.3h12.3M98.3 137.7h104.6M317.2 137.7h22.5M365.1 137.7h214M597.7 137.7h5.4M98.3 141.1h101.2M317.2 141.1h19.1M365.1 141.1h214M597.7 141.1h5.4M101.8 144.5h94.3M313.8 144.5h22.5M365.1 144.5h210.6M597.7 144.5h5.4M101.8 148h90.9M317.2 148h19.1M375.4 148h200.4M594.2 148h5.4M101.8 151.4h90.9M317.2 151.4h43M378.8 151.4h186.7M570.3 151.4h8.8M590.8 151.4h8.8M105.2 154.8h84.1M317.2 154.8h43M399.3 154.8h166.2M573.7 154.8h25.9M108.6 158.2h80.7M317.2 158.2h43M399.3 158.2h166.2M573.7 158.2h22.5M112 161.6h73.8M313.8 161.6h49.9M375.4 161.6h5.4M399.3 161.6h166.2M580.6 161.6h15.7M112 165.1h70.4M313.8 165.1h251.7M115.4 168.5h67M310.4 168.5h255.1M118.9 171.9h36.2M177 171.9h5.4M303.5 171.9h261.9M129.1 175.3h19.1M177 175.3h5.4M303.5 175.3h261.9M129.1 178.7h15.7M177 178.7h5.4M300.1 178.7h265.3M132.5 182.2h12.3M177 182.2h5.4M300.1 182.2h149.1M464.3 182.2h101.2M132.5 185.6h12.3M177 185.6h12.3M300.1 185.6h149.1M467.7 185.6h77.2M563.5 185.6h2M132.5 189h15.7M183.8 189h8.8M300.1 189h149.1M471.1 189h29.4M512.2 189h32.8M563.5 189h2M36.8 192.4h5.4M132.5 192.4h36.2M187.3 192.4h15.7M300.1 192.4h145.6M474.5 192.4h22.5M515.6 192.4h29.4M563.5 192.4h2M36.8 195.8h5.4M142.8 195.8h25.9M300.1 195.8h142.2M474.5 195.8h19.1M519 195.8h22.5M563.5 195.8h2M146.2 199.3h25.9M300.1 199.3h138.8M474.5 199.3h15.7M522.4 199.3h19.1M563.5 199.3h2M159.9 202.7h19.1M300.1 202.7h135.4M474.5 202.7h15.7M522.4 202.7h19.1M566.9 202.7h2M166.7 206.1h12.3M300.1 206.1h135.4M478 206.1h12.3M522.4 206.1h19.1M566.9 206.1h2M170.2 209.5h8.8M190.7 209.5h19.1M303.5 209.5h132M478 209.5h12.3M522.4 209.5h15.7M566.9 209.5h2M173.6 212.9h46.5M303.5 212.9h132M481.4 212.9h8.8M522.4 212.9h8.8M566.9 212.9h2M177 216.4h43M307 216.4h128.5M484.8 216.4h5.4M522.4 216.4h8.8M566.9 216.4h8.8M187.3 219.8h36.2M310.4 219.8h121.7M488.2 219.8h2M515.6 219.8h15.7M553.2 219.8h5.4M187.3 223.2h46.5M313.8 223.2h19.1M344.6 223.2h87.5M519 223.2h12.3M549.8 223.2h8.8M187.3 226.6h49.9M351.4 226.6h77.2M522.4 226.6h8.8M546.4 226.6h12.3M577.1 226.6h2M183.8 230h53.3M351.4 230h73.8M522.4 230h8.8M542.9 230h22.5M584 230h2M159.9 233.5h2M183.8 233.5h60.1M351.4 233.5h70.4M525.8 233.5h5.4M542.9 233.5h22.5M584 233.5h12.3M180.4 236.9h70.4M351.4 236.9h67M525.8 236.9h39.6M587.4 236.9h19.1M180.4 240.3h80.7M351.4 240.3h63.6M529.3 240.3h22.5M563.5 240.3h2M590.8 240.3h32.8M180.4 243.7h90.9M354.8 243.7h60.1M532.7 243.7h19.1M597.7 243.7h19.1M180.4 247.1h90.9M358.3 247.1h53.3M536.1 247.1h15.7M597.7 247.1h19.1M628.4 247.1h8.8M183.8 250.6h87.5M358.3 250.6h53.3M604.5 250.6h12.3M183.8 254h87.5M358.3 254h56.7M584 254h8.8M604.5 254h5.4M187.3 257.4h80.7M358.3 257.4h56.7M580.6 257.4h12.3M604.5 257.4h5.4M187.3 260.8h77.2M358.3 260.8h56.7M430.1 260.8h2M573.7 260.8h19.1M604.5 260.8h5.4M649 260.8h2M190.7 264.2h70.4M358.3 264.2h56.7M430.1 264.2h5.4M570.3 264.2h39.6M649 264.2h2M194.1 267.7h67M358.3 267.7h56.7M426.7 267.7h8.8M563.5 267.7h49.9M669.5 267.7h5.4M197.5 271.1h63.6M358.3 271.1h53.3M419.8 271.1h12.3M563.5 271.1h49.9M197.5 274.5h63.6M358.3 274.5h49.9M419.8 274.5h12.3M556.6 274.5h60.1M642.1 274.5h5.4M197.5 277.9h63.6M358.3 277.9h46.5M419.8 277.9h12.3M549.8 277.9h70.4M645.5 277.9h2M197.5 281.3h60.1M361.7 281.3h43M419.8 281.3h12.3M549.8 281.3h70.4M194.1 284.8h63.6M361.7 284.8h43M419.8 284.8h8.8M549.8 284.8h73.8M194.1 288.2h53.3M361.7 288.2h43M419.8 288.2h8.8M549.8 288.2h73.8M197.5 291.6h46.5M361.7 291.6h39.6M549.8 291.6h73.8M197.5 295h46.5M365.1 295h36.2M549.8 295h73.8M197.5 298.4h43M365.1 298.4h32.8M549.8 298.4h73.8M194.1 301.9h43M368.5 301.9h25.9M549.8 301.9h25.9M587.4 301.9h36.2M194.1 305.3h43M368.5 305.3h25.9M549.8 305.3h19.1M587.4 305.3h32.8M194.1 308.7h39.6M368.5 308.7h19.1M590.8 308.7h29.4M659.2 308.7h5.4M194.1 312.1h36.2M597.7 312.1h19.1M662.6 312.1h8.8M190.7 315.5h32.8M601.1 315.5h15.7M662.6 315.5h5.4M190.7 319h32.8M607.9 319h8.8M659.2 319h8.8M190.7 322.4h32.8M607.9 322.4h8.8M655.8 322.4h8.8M190.7 325.8h22.5M607.9 325.8h5.4M652.4 325.8h8.8M190.7 329.2h19.1M611.3 329.2h2M649 329.2h8.8M190.7 332.6h19.1M649 332.6h5.4M190.7 336.1h15.7M187.3 339.5h19.1M187.3 342.9h19.1M187.3 346.3h15.7M467.7 346.3h2M187.3 349.7h12.3M218 349.7h2M190.7 353.2h8.8M214.6 353.2h5.4M190.7 356.6h15.7M194.1 360h12.3'

# ---------- تدرّجات مشتركة (إحداثيات الإطار نفسها، userSpaceOnUse) ----------
def _lg(id_, x1, y1, x2, y2, stops):
    return ('<linearGradient id="%s" gradientUnits="userSpaceOnUse" x1="%s" y1="%s" x2="%s" y2="%s">' % (id_, x1, y1, x2, y2)
            + ''.join('<stop offset="%s" stop-color="%s"/>' % s for s in stops) + '</linearGradient>')

GLOBAL_DEFS = ('<defs>'
    + _lg('g1band', 0, 0, 1280, 0, [(0, '#5FCDA0'), (.39, '#51AD94'), (.55, '#418E86'), (.70, '#2E697B'), (.86, '#1A4673'), (1, '#022F70')])
    + _lg('g1sw', 215, 0, 1280, 0, [(0, '#8CC769'), (.27, '#8AC978'), (.46, '#7ECB85'), (.64, '#71CB95'), (.83, '#63CD9D'), (1, '#5FCDA0')])
    + _lg('g1nav', 0, 402, 0, 720, [(0, '#0E356F'), (.15, '#1C4973'), (.31, '#316C7C'), (.46, '#449189'), (.62, '#52B095'), (.78, '#5AC39B'), (.94, '#60CB9F'), (1, '#5FCDA0')])
    + _lg('g1grn', 770, 0, 1137, 0, [(0, '#8ECA6C'), (1, '#6BCC97')])
    + _lg('g2nav', 0, 430, 0, 720, [(0, '#0E2F6B'), (.24, '#285B78'), (.45, '#408D85'), (.66, '#54B596'), (.86, '#5EC99F'), (1, '#5FCDA0')])
    + _lg('g2grn', 128, 0, 465, 0, [(0, '#60CB9F'), (1, '#90C871')])
    + _lg('gcnav', 0, 0, 0, 126, [(0, '#61CCA0'), (.48, '#489C8C'), (.88, '#184272'), (1, '#0A3269')])
    + _lg('gcgrn', 1078, 0, 1222, 0, [(0, '#95C474'), (1, '#6BCC97')])
    + _lg('g15o', 0, 0, 0, 407, [(0, '#5FCDA0'), (.3, '#57BB97'), (.49, '#47998B'), (.74, '#2A607A'), (.93, '#113A70'), (1, '#0D336F')])
    + _lg('g15i', 628, 0, 1098, 0, [(0, '#8EC86E'), (1, '#5FCDA0')])
    + _lg('g15sw', 548, 0, 1280, 0, [(0, '#8EC86E'), (1, '#5FCDA0')])
    + _lg('g15b', 780, 0, 1250, 0, [(0, '#0E3270'), (.255, '#265C78'), (.47, '#408D85'), (.68, '#54B395'), (.89, '#5DC89E'), (1, '#5FCDA0')])
    + '<linearGradient id="gblob" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5ECCA0"/><stop offset=".45" stop-color="#4EA58F"/><stop offset="1" stop-color="#0F3B6E"/></linearGradient>'
    + '<linearGradient id="gring" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9DB7E8"/><stop offset="1" stop-color="#EEF2FB"/></linearGradient>'
    + '<linearGradient id="gbar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DC66E" stop-opacity="0"/><stop offset="1" stop-color="#8DC66E" stop-opacity=".95"/></linearGradient>'
    + '<linearGradient id="gstem" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DC66E"/><stop offset="1" stop-color="#5ECCA0"/></linearGradient>'
    + '<linearGradient id="gm1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".5" stop-color="#E9EEFB"/><stop offset="1" stop-color="#7EA8F6"/></linearGradient>'
    + '<linearGradient id="gm2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#E6F6EE"/><stop offset="1" stop-color="#9ADFC6"/></linearGradient>'
    + '<linearGradient id="gm3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".55" stop-color="#EEF6E9"/><stop offset="1" stop-color="#C6E2AE"/></linearGradient>'
    + '<linearGradient id="gm4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".45" stop-color="#E3EAF8"/><stop offset="1" stop-color="#A8C0EE"/></linearGradient>'
    + '<linearGradient id="gm1s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#C7DAF5"/><stop offset="1" stop-color="#2F67BE"/></linearGradient>'
    + '<linearGradient id="gpill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DC66E"/><stop offset="1" stop-color="#2F67BE"/></linearGradient>'
    + '<linearGradient id="gpillh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2F67BE"/><stop offset="1" stop-color="#8DC66E"/></linearGradient>'
    + '<clipPath id="c1big"><circle cx="1115" cy="748.5" r="346.7"/></clipPath>'
    + '<clipPath id="c2big"><circle cx="148.7" cy="745.7" r="316.1"/></clipPath>'
    + '<clipPath id="ccor"><circle cx="1214.5" cy="-12.1" r="137.6"/></clipPath>'
    + '<clipPath id="c15o"><circle cx="1070.2" cy="-37.4" r="444.2"/></clipPath>'
    + '<clipPath id="c1sw"><rect x="205" y="0" width="1100" height="720"/></clipPath>'
    + '</defs>')

# ---------- الزخارف (رسم للإنجليزية، ويُعكس أفقيًا في العربية) ----------
def deco(inner):
    return '<svg class="deco" viewBox="0 0 1280 720" aria-hidden="true">' + inner + '</svg>'

# زخرفة الزاوية العلوية + الدائرة الزرقاء أسفل البداية (الشرائح 3–14)
CORNER = deco('<circle cx="1214.5" cy="-12.1" r="137.6" fill="url(#gcnav)"/>'
              '<circle cx="1057.8" cy="23.6" r="165.4" fill="url(#gcgrn)" clip-path="url(#ccor)"/>'
              '<circle cx="-5" cy="712" r="70" fill="#3068BB"/>')

def _circle_d(cx, cy, r):
    return 'M%s %sa%s %s 0 1 0 %s 0a%s %s 0 1 0 %s 0Z' % (cx - r, cy, r, r, 2 * r, r, r, -2 * r)

DECO1 = deco('<rect width="1280" height="720" fill="url(#g1band)"/>'
             '<ellipse cx="513.5" cy="2347.2" rx="1670.4" ry="2298.1" fill="#FFFFFF"/>'
             '<path fill="url(#g1sw)" fill-rule="evenodd" clip-path="url(#c1sw)" d="' + _circle_d(436.3, 1520.9, 1437.6)
             + 'M-461.1 657a799.5 560.7 0 1 0 1599 0a799.5 560.7 0 1 0 -1599 0Z"/>'
             '<circle cx="1115" cy="748.5" r="346.7" fill="url(#g1nav)"/>'
             '<circle cx="721" cy="657" r="416" fill="url(#g1grn)" clip-path="url(#c1big)"/>')

DECO2 = deco('<circle cx="148.7" cy="745.7" r="316.1" fill="url(#g2nav)"/>'
             '<circle cx="505.7" cy="662.7" r="378" fill="url(#g2grn)" clip-path="url(#c2big)"/>')

DECO15 = deco('<path fill="url(#g15sw)" fill-rule="evenodd" d="M0 0H1280V720H0Z' + _circle_d(261, -169.2, 928.5) + '"/>'
              '<path fill="url(#g15b)" fill-rule="evenodd" d="M0 0H1280V720H0Z' + _circle_d(255.8, -924.6, 1723.7) + '"/>'
              '<circle cx="255.8" cy="-924.6" r="1723.7" fill="none" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="1.2"/>'
              '<circle cx="1070.2" cy="-37.4" r="444.2" fill="url(#g15o)"/>'
              '<circle cx="564.4" cy="78.1" r="534" fill="url(#g15i)" clip-path="url(#c15o)"/>')

# شعار عام محايد (مربّع مدوّر مفرّغ)
LOGO = ('<svg class="logo-mark" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="'
        'M4.6 2.6C9.4 1.4 16.6 1.3 21.1 2.9C23.2 7.3 23.1 15.4 21 19.9C16.4 22.3 8.8 23 4.7 21.6C2.2 16 2.1 8.3 4.6 2.6Z'
        'M8.2 7.1C11.3 6.3 15.3 6.3 18 7.2C19 10.2 19 14 17.9 16.9C14.9 17.9 11 18.2 8.3 17.6C7.2 14.3 7.2 10.3 8.2 7.1Z"/></svg>')

ICON = {
    'check': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="currentColor"/><path d="M6.6 12.4l3.6 3.5 7.2-7.6" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'arrow': '<svg class="flip" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#fff" stroke="currentColor" stroke-width="1.6"/><circle cx="16" cy="16" r="11.5" fill="currentColor"/><path d="M10.5 16h10.5M16.8 11.6l4.4 4.4-4.4 4.4" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'mail': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><path d="M2.5 9.5L12 2.8l9.5 6.7V21.5h-19z"/><path d="M5.5 11.6V5.5h13v6.1"/><path d="M8 8h8M8 10.5h8"/><path d="M2.5 9.5l9.5 7 9.5-7M2.5 21.5l7.2-6.6M21.5 21.5l-7.2-6.6"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5.6 3.2l2.6-.9 2.6 5-1.9 1.6c.9 2.3 2.7 4.3 4.9 5.6l1.7-1.8 5 2.7-.9 2.6c-.3.9-1.2 1.5-2.2 1.4C9.9 18.9 4.7 13.4 4.2 5.4c-.1-1 .5-1.9 1.4-2.2z"/><path d="M14 6.4a4 4 0 0 1 3.6 3.6M14.3 3.4a7 7 0 0 1 6.3 6.3M14.6.6a9.8 9.8 0 0 1 8.8 8.8" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    'city': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="M2 22V11h6v11zM9 22V3h7v19zM17 22V8h5v14zM3.4 13h1.4v1.6H3.4zM5.6 13H7v1.6H5.6zM3.4 16h1.4v1.6H3.4zM5.6 16H7v1.6H5.6zM10.5 5h1.5v1.8h-1.5zM13 5h1.5v1.8H13zM10.5 8.5h1.5v1.8h-1.5zM13 8.5h1.5v1.8H13zM10.5 12h1.5v1.8h-1.5zM13 12h1.5v1.8H13zM10.5 15.5h1.5v1.8h-1.5zM13 15.5h1.5v1.8H13zM18.3 10h1.2v1.6h-1.2zM20 10h1.2v1.6H20zM18.3 13.4h1.2v1.6h-1.2zM20 13.4h1.2v1.6H20zM18.3 16.8h1.2v1.6h-1.2zM20 16.8h1.2v1.6H20zM12 19.5h1.5V22H12z"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4.3" ry="10"/><path d="M2 12h20M3.5 7h17M3.5 17h17"/></svg>',
    'growth': '<svg viewBox="0 0 48 48" aria-hidden="true" fill="currentColor"><circle cx="10" cy="7" r="3.2"/><circle cx="19" cy="7" r="3.2"/><circle cx="28" cy="7" r="3.2"/><path d="M6.5 11.5h7l2.6 9h-3.2v9h-4.6v-9H5.5zM15.5 11.5h7l1 9.5-2.4 2.5v6.5h-4.2v-6.5l-2.6-2.5zM24.6 11.5h6.8l1 9-3 3.5v5.5h-4.1v-6z"/><path d="M4 41l11-11 7 6 12-13" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linejoin="round"/><path d="M29 20h10v10z"/></svg>',
    'inbox': '<svg viewBox="0 0 48 48" aria-hidden="true" fill="currentColor"><path d="M4 26l5-10h9v4H11.6L9 26h8.5l2.2 4h8.6l2.2-4H39l-2.6-6H32v-4h7l5 10v14H4z"/><circle cx="35" cy="11" r="9"/><path d="M30.6 11.2l3 3 5.4-5.8" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'team': '<svg viewBox="0 0 48 48" aria-hidden="true" fill="currentColor"><path d="M24 3.5a6 6 0 0 1 3.6 10.8v2.4h-7.2v-2.4A6 6 0 0 1 24 3.5z"/><path d="M21 18h6v1.8h-6z" /><path d="M25.2 6.5l-3.4 4.8h3l-2 4" fill="none" stroke="#fff" stroke-width="1.3" stroke-linejoin="round"/><circle cx="24" cy="27" r="4.6"/><circle cx="12" cy="30" r="4"/><circle cx="36" cy="30" r="4"/><path d="M15.4 44c0-5.6 3.8-9.4 8.6-9.4s8.6 3.8 8.6 9.4z"/><path d="M3.8 44c0-4.6 3.4-8.2 8.2-8.2 1.6 0 3 .4 4.3 1.2-1.6 2-2.4 4.4-2.6 7zM44.2 44c0-4.6-3.4-8.2-8.2-8.2-1.6 0-3 .4-4.3 1.2 1.6 2 2.4 4.4 2.6 7z"/></svg>',
    'avatar': '<svg viewBox="0 0 96 96" aria-hidden="true"><circle cx="48" cy="48" r="48" fill="#D8DBE8"/><circle cx="48" cy="38" r="17" fill="#fff"/><path d="M14 82c6-14 19-22 34-22s28 8 34 22a48 48 0 0 1-68 0z" fill="#fff"/></svg>',
}

STYLE = """  .deco { position: absolute; inset: 0; width: 1280px; height: 720px; pointer-events: none; }
  html[dir="rtl"] .deco, html[dir="rtl"] .flip { transform: scaleX(-1); }
  .frame > *:not(.deco) { z-index: 1; }
  .co { position: absolute; top: 73px; inset-inline-start: 42px; margin: 0; font-size: 16px; line-height: 20px; letter-spacing: 3.3px; color: #111; white-space: nowrap; }
  html[lang="ar"] .co { letter-spacing: 0; font-size: 18px; font-weight: 500; }
  .ttl { position: absolute; top: 109px; inset-inline-start: 35px; margin: 0; font-size: 42px; line-height: 56px; font-weight: 400; color: var(--blue); white-space: nowrap; letter-spacing: -.2px; }
  .ttl b { font-weight: 700; }
  html[lang="ar"] .ttl { font-size: 44px; }
  .lead { position: absolute; margin: 0; font-size: 24px; line-height: 32px; color: var(--ink); }
  .p { margin: 0; font-size: 18.5px; line-height: 25px; color: var(--ink); }
  .ab { position: absolute; }
  html[lang="ar"] .p { font-size: 20px; line-height: 27px; }
  html[lang="ar"] .lead { font-size: 25px; line-height: 34px; }
  .num { margin: 0; font-weight: 300; line-height: 1; }
  .logo-mark { color: #fff; }
  /* 1: الغلاف */
  .s1 .logo { position: absolute; top: 46px; inset-inline-start: 984px; display: flex; align-items: center; gap: 26px; color: #fff; }
  .s1 .logo .logo-mark { width: 70px; height: 70px; }
  .s1 .logo p, .s15 .logo p { margin: 0; font-size: 15px; line-height: 20px; letter-spacing: 2.4px; color: #fff; }
  html[lang="ar"] .s1 .logo p, html[lang="ar"] .s15 .logo p { letter-spacing: 0; font-size: 16px; }
  .s1 h1 { position: absolute; top: 250px; inset-inline-start: 40px; margin: 0; font-size: 72px; line-height: 86px; font-weight: 700; color: var(--blue); letter-spacing: -.5px; }
  .s1 .sub { position: absolute; top: 436px; inset-inline-start: 42px; margin: 0; font-size: 31px; line-height: 40px; font-weight: 400; letter-spacing: 2.2px; color: var(--green); }
  html[lang="ar"] .s1 .sub, html[lang="ar"] .s1 h1 { letter-spacing: 0; }
  .s1 .who { position: absolute; top: 551px; margin: 0; }
  .s1 .who h2 { margin: 0 0 14px; font-size: 20px; line-height: 26px; font-weight: 700; color: #000; }
  .s1 .who1 { inset-inline-start: 42px; } .s1 .who2 { inset-inline-start: 342px; }
  /* 2: جدول الأعمال */
  .s2 .lead { top: 212px; inset-inline-start: 40px; width: 394px; }
  .s2 .ag { position: absolute; width: 348px; height: 140px; }
  .s2 .ag .n { margin: 0; font-size: 24px; line-height: 30px; font-weight: 300; color: var(--green); }
  .s2 .ag h2 { margin: 18px 0 0; font-size: 24px; line-height: 30px; font-weight: 700; color: var(--blue); }
  .s2 .ag.bl { border-bottom: 1px solid var(--line); }
  .s2 .ag > * { margin-inline-start: 9px; }
  /* 3: الملخص التنفيذي */
  .s3 .lead { top: 212px; inset-inline-start: 40px; width: 580px; }
  .s3 .card { position: absolute; top: 310px; width: 380px; height: 330px; border-radius: 40px; padding: 2px; background: linear-gradient(#F4F5F8, #EFF2F8 55%, #B6C9EA); }
  .s3 .card > div { position: relative; width: 100%; height: 100%; border-radius: 38px; background: #fff; padding: 88px 0 0 38px; padding-inline: 38px 52px; }
  .s3 .card .dot { position: absolute; top: 12px; inset-inline-end: 16px; width: 60px; height: 60px; border-radius: 50%; }
  .s3 .card .num { font-size: 44px; line-height: 50px; }
  .s3 .card h2 { margin: 21px 0 20px; font-size: 24px; line-height: 30px; font-weight: 700; color: #000; }
  .s3 .c1 { inset-inline-start: 36px; } .s3 .c2 { inset-inline-start: 436px; } .s3 .c3 { inset-inline-start: 835px; }
  /* 4: الرؤية */
  .s4 .lead { top: 206px; inset-inline-start: 34px; width: 330px; font-size: 22.5px; line-height: 29px; }
  .s4 .arcs { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s4 .vc { position: absolute; width: 226px; height: 226px; border-radius: 50%; border: 2.5px solid var(--blue); background: #fff; box-shadow: 0 10px 26px rgb(70 80 120 / .16); display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 0 26px; }
  .s4 .vc h2 { margin: 6px 0 12px; font-size: 21px; line-height: 27px; font-weight: 700; color: #000; }
  .s4 .vc .p { font-size: 19px; }
  .s4 .v1 { top: 368px; inset-inline-start: 152px; } .s4 .v2 { top: 209px; inset-inline-start: 401px; } .s4 .v3 { top: 368px; inset-inline-start: 649px; }
  .s4 .st { position: absolute; inset-inline-start: 954px; width: 290px; }
  .s4 .st .num { font-size: 44px; line-height: 50px; font-weight: 700; }
  .s4 .st h2 { margin: 24px 0 20px; font-size: 24px; line-height: 30px; font-weight: 700; color: #000; }
  .s4 .st1 { top: 199px; } .s4 .st2 { top: 455px; }
  .s4 .sep { position: absolute; top: 426px; inset-inline-start: 958px; width: 266px; border-top: 1px solid var(--line); }
  /* 5: حجم السوق */
  .s5 .rings { position: absolute; top: 180px; inset-inline-start: 33px; width: 504px; height: 504px; }
  .s5 .rl { position: absolute; inset-inline-start: 33px; width: 504px; text-align: center; }
  .s5 .rl h3 { margin: 0; font-size: 17px; line-height: 22px; font-weight: 700; color: #000; }
  .s5 .rl p { margin: 4px 0 0; font-size: 30px; line-height: 36px; font-weight: 700; }
  .s5 .rl1 { top: 209px; } .s5 .rl2 { top: 322px; } .s5 .rl3 { top: 426px; } .s5 .rl4 { top: 549px; }
  .s5 .mk { position: absolute; width: 258px; }
  .s5 .mk h2 { margin: 0 0 12px; font-size: 24px; line-height: 30px; font-weight: 700; }
  .s5 .m1 { top: 269px; inset-inline-start: 584px; } .s5 .m2 { top: 269px; inset-inline-start: 930px; }
  .s5 .m3 { top: 497px; inset-inline-start: 584px; } .s5 .m4 { top: 497px; inset-inline-start: 930px; }
  .s5 .sep { position: absolute; top: 423px; width: 285px; border-top: 1px solid var(--line); }
  /* 6: اختيار الأسواق */
  .s6 .map { position: absolute; top: 200px; inset-inline-start: 10px; width: 700px; height: 380px; }
  .s6 .map > div, .s10 .dg > div { position: absolute; inset: 0; direction: ltr; }
  .s6 .map svg { position: absolute; top: 0; inset-inline-start: 0; }
  .s6 .tier { position: absolute; border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; color: #fff; text-align: center; }
  .s6 .tier span { font-size: 16px; line-height: 20px; font-weight: 700; letter-spacing: 5px; margin-inline-end: -5px; }
  .s6 .tier b { font-size: 30px; line-height: 36px; font-weight: 700; }
  html[lang="ar"] .s6 .tier span { letter-spacing: 0; margin: 0; font-size: 18px; }
  .s6 .t1 { top: 107px; inset-inline-start: 55px; width: 190px; height: 190px; background: rgb(47 103 190 / .72); padding-top: 4px; }
  .s6 .t2 { top: 54px; inset-inline-start: 290px; width: 138px; height: 138px; background: rgb(141 198 110 / .82); }
  .s6 .t3 { top: 158px; inset-inline-start: 510px; width: 126px; height: 126px; background: rgb(41 197 255 / .72); }
  .s6 .lead { top: 557px; inset-inline-start: 253px; font-size: 19px; line-height: 25px; width: 350px; }
  .s6 .pc { position: absolute; top: 197px; height: 420px; border-radius: 30px 30px 0 0; padding: 36px 24px 0; padding-inline-end: 66px; }
  .s6 .pc1 { inset-inline-start: 708px; width: 272px; background: linear-gradient(#BCD0EE, #DDE6F7 50%, rgb(255 255 255 / 0)); }
  .s6 .pc2 { inset-inline-start: 1000px; width: 247px; top: 194px; height: 470px; background: linear-gradient(#D2EAC4, #EEF7E9 50%, rgb(255 255 255 / 0)); padding-inline: 22px 40px; }
  .s6 .pc h2 { margin: 0; margin-inline-end: -42px; font-size: 23px; line-height: 28px; font-weight: 700; padding-bottom: 14px; }
  .s6 .pc1 h2 { color: var(--blue); border-bottom: 1px solid var(--blue); }
  .s6 .pc2 h2 { margin-inline-end: -15px; color: #5FAE45; border-bottom: 1px solid #9ACF80; }
  .s6 .pc .num { margin-top: 26px; font-size: 42px; line-height: 48px; }
  .s6 .pc .p { margin-top: 12px; }
  .s6 .pc .dash { margin: 32px 0 0; margin-inline-end: -42px; border-top: 1px dashed var(--blue); }
  .s6 .ck { display: block; width: 26px; height: 26px; color: var(--green); margin: 30px 0 12px; }
  .s6 .ck:first-of-type { margin-top: 18px; }
  /* 7: استراتيجية دخول السوق */
  .s7 .ph { position: absolute; top: 205px; margin: 0; font-size: 17px; line-height: 24px; letter-spacing: 4.4px; color: #222; }
  html[lang="ar"] .s7 .ph { letter-spacing: 0; font-size: 19px; }
  .s7 .bn { position: absolute; top: 0; inset-inline-start: 0; width: 1280px; height: 720px; }
  .s7 .bh { position: absolute; top: 258px; margin: 0; font-size: 22px; line-height: 29px; font-weight: 700; letter-spacing: 3px; color: #fff; }
  html[lang="ar"] .s7 .bh { letter-spacing: 0; font-size: 24px; }
  .s7 .bi { position: absolute; display: flex; align-items: flex-start; gap: 20px; }
  .s7 .bi svg { flex: none; width: 32px; height: 32px; margin-top: -4px; }
  .s7 .bi .p { width: 250px; font-size: 18px; line-height: 23px; }
  /* 8: المخاطر */
  .s8 .band { position: absolute; inset-inline-start: 0; width: 1280px; height: 77px; background: linear-gradient(#FFFFFF, #D3E1F7); }
  .s8 .vl { position: absolute; top: 220px; height: 420px; border-inline-start: 1.2px solid var(--blue); }
  .s8 .th { position: absolute; top: 224px; margin: 0; font-size: 20px; line-height: 26px; font-weight: 700; color: #333; }
  .s8 .rk { position: absolute; inset-inline-start: 38px; width: 262px; font-size: 17.5px; line-height: 22px; }
  .s8 .pl { position: absolute; width: 121px; height: 45px; border-radius: 23px; display: grid; place-items: center; font-size: 22px; color: #fff; }
  .s8 .pl.g { background: #00B050; } .s8 .pl.y { background: #FFC000; color: #262626; } .s8 .pl.r { background: #C00000; }
  .s8 .ra { position: absolute; inset-inline-start: 815px; display: flex; align-items: center; gap: 26px; }
  .s8 .ra svg { flex: none; width: 26px; height: 26px; color: #8DC66E; }
  .s8 .ra .p { width: 262px; font-size: 17.5px; line-height: 23px; }
  /* 9: المنافسون */
  .s9 .lead { top: 207px; inset-inline-start: 34px; font-size: 19px; line-height: 25px; width: 340px; }
  .s9 .num { position: absolute; inset-inline-start: 35px; font-size: 40px; }
  .s9 .p.ab { inset-inline-start: 35px; width: 200px; }
  .s9 .dash { position: absolute; top: 446px; inset-inline-start: 33px; width: 318px; border-top: 1px dashed #3B5E96; }
  .s9 .q { position: absolute; width: 355px; height: 195px; }
  .s9 .qs { background: linear-gradient(90deg, #FFFFFF, #D8DAE7); }
  .s9 .qe { background: linear-gradient(270deg, #FFFFFF, #D8DAE7); }
  html[dir="rtl"] .s9 .qs { background: linear-gradient(270deg, #FFFFFF, #D8DAE7); }
  html[dir="rtl"] .s9 .qe { background: linear-gradient(90deg, #FFFFFF, #D8DAE7); }
  .s9 .axes { position: absolute; top: 176px; inset-inline-start: 405px; width: 812px; height: 470px; }
  .s9 .cp { position: absolute; border-radius: 50%; display: grid; place-items: center; color: #fff; font-weight: 700; }
  .s9 .cl { position: absolute; margin: 0; width: 160px; font-size: 16px; line-height: 20px; color: #111; text-align: center; }
  /* 10: الشراكات */
  .s10 .ttl { line-height: 50px; white-space: normal; width: 470px; }
  .s10 .lead { top: 240px; inset-inline-start: 40px; width: 440px; }
  .s10 .num { position: absolute; top: 500px; font-size: 40px; color: var(--teal); }
  .s10 .p.ab { width: 200px; top: 562px; }
  .s10 .vl { position: absolute; top: 485px; inset-inline-start: 269px; height: 146px; border-inline-start: 1.5px solid #2D6E7E; }
  .s10 .dg { position: absolute; top: 120px; inset-inline-start: 520px; width: 530px; height: 530px; }
  .s10 .lg { position: absolute; width: 152px; height: 152px; border-radius: 50%; background: #fff; display: grid; place-items: center; font-size: 16.5px; letter-spacing: 4px; color: #222; }
  html[lang="ar"] .s10 .lg { letter-spacing: 0; font-size: 19px; }
  .s10 .cm { position: absolute; color: #fff; }
  .s10 .tx { position: absolute; margin: 0; width: 240px; padding: 0 24px; text-align: center; }
  /* 11: خارطة الطريق */
  .s11 .lead { top: 192px; inset-inline-start: 40px; width: 300px; font-size: 23px; line-height: 29px; }
  .s11 .ms { position: absolute; top: 247px; display: flex; align-items: center; gap: 9px; }
  .s11 .ms svg { width: 26px; height: 26px; color: var(--green); }
  .s11 .ms b { font-size: 18px; line-height: 24px; }
  .s11 .stem { position: absolute; top: 273px; height: 72px; border-inline-start: 3px solid var(--green); }
  .s11 .tab { position: absolute; top: 345px; height: 84px; }
  .s11 .tab .ln { position: absolute; border-top: 1px solid #D9D9D9; }
  .s11 .tab .cap { position: absolute; top: 0; width: 42px; height: 84px; border: 1px solid #D9D9D9; border-inline-start: 0; border-radius: 0 42px 42px 0; }
  html[dir="rtl"] .s11 .tab .cap { border-radius: 42px 0 0 42px; }
  .s11 .mo { position: absolute; top: 375px; margin: 0; font-size: 17px; line-height: 24px; letter-spacing: 4.4px; color: #222; }
  html[lang="ar"] .s11 .mo { letter-spacing: 0; font-size: 19px; }
  .s11 .mn { position: absolute; top: 357px; width: 60px; height: 60px; border-radius: 50%; display: grid; place-items: center; color: #fff; font-size: 28px; font-weight: 700; }
  .s11 .rt { position: absolute; width: 250px; }
  html[lang="en"] .s11 .rt .p { letter-spacing: -.25px; }
  .s11 .rt .p { font-size: 18px; line-height: 23px; }
  .s11 .rt hr { margin: 16px 0 16px; width: 240px; border: 0; border-top: 1px solid #D9D9D9; }
  /* 12: التوقعات المالية */
  .s12 .ttl { z-index: 2; }
  .s12 .lead { top: 192px; inset-inline-start: 40px; width: 520px; font-size: 23px; line-height: 29px; }
  .s12 .ch-t { position: absolute; top: 356px; inset-inline-start: 44px; margin: 0; font-size: 18px; line-height: 24px; font-weight: 700; }
  .s12 .chart { position: absolute; top: 395px; inset-inline-start: 30px; width: 520px; height: 255px; }
  .s12 .donut { position: absolute; }
  .s12 .dl { position: absolute; margin: 0; text-align: center; font-size: 18px; line-height: 23px; font-weight: 700; display: grid; place-items: center; padding: 0 30px; }
  html[lang="ar"] .s12 .dl { font-size: 20px; }
  .s12 .kpi { position: absolute; top: 429px; inset-inline-start: 608px; width: 603px; height: 192px; border-radius: 22px; background: #fff; box-shadow: 0 3px 14px rgb(30 40 70 / .16); display: grid; grid-template-columns: 1fr 1fr 1fr; padding: 26px 0; }
  .s12 .kpi > div { text-align: center; border-inline-start: 1px solid #DADADA; }
  .s12 .kpi > div:first-child { border: 0; }
  .s12 .kpi h3 { margin: 6px auto 0; font-size: 18px; line-height: 23px; font-weight: 400; width: 104px; }
  html[lang="ar"] .s12 .kpi h3 { width: 140px; font-size: 19px; }
  .s12 .kpi i { display: block; width: 72px; height: 3px; background: var(--green); margin: 10px auto 14px; }
  .s12 .kpi b { font-size: 36px; line-height: 44px; font-weight: 700; color: #000; }
  .s12 .kpi b small { font-size: 26px; }
  /* 13: الفريق */
  .s13 .tm { position: absolute; top: 246px; width: 281px; height: 395px; border: 3px solid; border-radius: 32px; padding: 98px 22px 0 24px; padding-inline: 24px 22px; }
  .s13 .tm h2 { margin: 0 0 22px; font-size: 24px; line-height: 32px; font-weight: 700; }
  .s13 .tm .p { font-size: 19px; }
  .s13 .av { position: absolute; top: 189px; width: 122px; height: 122px; border-radius: 50%; border: 3px solid; background: #fff; padding: 9px; }
  .s13 .av svg { width: 98px; height: 98px; }
  .s13 .rl { position: absolute; inset-inline-start: 958px; width: 280px; height: 125px; border-radius: 22px 0 0 22px; padding: 33px 32px 0; }
  .s13 .rl { background: linear-gradient(90deg, #BCD0EE, #D3DEF2 55%, #FFFFFF); }
  html[dir="rtl"] .s13 .rl { border-radius: 0 22px 22px 0; background: linear-gradient(270deg, #BCD0EE, #D3DEF2 55%, #FFFFFF); }
  .s13 .rl h3 { margin: 0 0 8px; font-size: 19px; line-height: 25px; font-weight: 700; color: var(--blue); }
  .s13 .rl p { margin: 0; font-size: 17px; line-height: 22px; }
  /* 14: الخلاصة والخطوات التالية */
  .s14 .ttl { line-height: 50px; }
  .s14 .lead { top: 233px; inset-inline-start: 35px; width: 430px; }
  .s14 .nc { position: absolute; width: 322px; height: 229px; border: 3px solid #DCDEE7; border-radius: 22px; background: #fff; box-shadow: -8px 18px 22px rgb(60 70 90 / .14); padding: 48px 30px 0 32px; padding-inline: 32px 30px; }
  html[dir="rtl"] .s14 .nc { box-shadow: 8px 18px 22px rgb(60 70 90 / .14); }
  .s14 .nc h2 { margin: 0 0 30px; font-size: 25px; line-height: 32px; font-weight: 700; color: var(--blue); width: 150px; }
  .s14 .nc .p { font-size: 19px; width: 240px; }
  .s14 .ring { position: absolute; width: 174px; height: 174px; border-radius: 50%; background: conic-gradient(#3B7468, #2B5B6C 50deg, #3F7A72 95deg, #8DC66E 145deg, #3A71B9 190deg, #2F67BE 225deg, #4C8BA8 270deg, #8DC66E 305deg, #3B7468 360deg); padding: 19px; }
  .s14 .ring > div { width: 100%; height: 100%; border-radius: 50%; background: #fff; display: grid; place-items: center; color: var(--blue); }
  .s14 .ring svg { width: 60px; height: 60px; }
  .s14 .pv { position: absolute; width: 25px; height: 53px; border-radius: 13px; background: linear-gradient(#8DC66E, #2F67BE); }
  .s14 .ph { position: absolute; width: 52px; height: 25px; border-radius: 13px; background: linear-gradient(90deg, #2F67BE, #8DC66E); }
  html[dir="rtl"] .s14 .ph { background: linear-gradient(270deg, #2F67BE, #8DC66E); }
  /* 15: الشكر والتواصل */
  .s15 .h1a, .s15 .h1b { position: absolute; inset-inline-start: 35px; margin: 0; font-size: 56px; line-height: 70px; color: var(--blue); }
  .s15 .h1a { top: 112px; font-weight: 700; letter-spacing: -.5px; }
  .s15 .h1b { top: 182px; font-weight: 400; color: var(--green); }
  .s15 .lead { top: 286px; inset-inline-start: 42px; width: 640px; font-size: 22px; line-height: 29px; }
  .s15 .ct { position: absolute; width: 330px; }
  .s15 .ct svg { display: block; width: 38px; height: 38px; color: var(--blue); margin-bottom: 14px; margin-inline-start: 0; }
  .s15 .ct .p { font-size: 19.5px; }
  .s15 .logo { position: absolute; top: 122px; inset-inline-start: 752px; display: flex; align-items: center; gap: 28px; }
  .s15 .logo .logo-mark { width: 66px; height: 66px; }"""

# ---------- الشرائح ----------
HEAD = '<p class="co">§CO§</p>'

S1 = (DECO1
      + '<div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
      + '<h1>§S1T1§<br>§S1T2§</h1><p class="sub">§S1SUB§</p>'
      + '<div class="who who1"><h2>§S1BY§</h2><p class="p">§S1BYT§</p></div>'
      + '<div class="who who2"><h2>§S1DATE§</h2><p class="p">§S1DATET§</p></div>')

def _ag(n, top, left, line):
    return '<div class="ag%s" style="top:%dpx;inset-inline-start:%dpx"><p class="n">0%d</p><h2>§TP§</h2></div>' % (' bl' if line else '', top, left, n)

S2 = (DECO2 + HEAD + '<h1 class="ttl">§T2§</h1><p class="lead">§S2LEAD§</p>'
      + _ag(1, 219, 507, True) + _ag(2, 360, 507, True) + _ag(3, 508, 507, False)
      + _ag(4, 219, 897, True) + _ag(5, 360, 897, True) + _ag(6, 508, 897, False))

def _card(n, color, val):
    return ('<div class="card c%d"><div><span class="dot" style="background:%s"></span><p class="num" style="color:%s">%s</p>'
            '<h2>§TP§</h2><p class="p">§S3P§</p></div></div>' % (n, color, color, val))

S3 = (CORNER + HEAD + '<h1 class="ttl">§T3§</h1><p class="lead">§S3LEAD§</p>'
      + _card(1, 'var(--blue)', '§S3V1§') + _card(2, 'var(--green)', '§S3V2§') + _card(3, 'var(--teal)', '§S3V3§'))

S4 = (CORNER + HEAD + '<h1 class="ttl">§T4§</h1><p class="lead">§S4LEAD§</p>'
      + '<svg class="arcs deco" viewBox="0 0 1280 720" aria-hidden="true">'
      + '<path d="M300 372A305 305 0 0 1 712 378" fill="none" stroke="#8DC66E" stroke-width="4"/>'
      + '<rect x="231" y="595" width="67" height="125" fill="url(#gbar)"/><rect x="478" y="436" width="67" height="284" fill="url(#gbar)"/><rect x="727" y="595" width="67" height="125" fill="url(#gbar)"/>'
      + '<rect x="263.5" y="595" width="3" height="125" fill="url(#gstem)"/><rect x="510.5" y="436" width="3" height="284" fill="url(#gstem)"/><rect x="759.5" y="595" width="3" height="125" fill="url(#gstem)"/>'
      + '</svg>'
      + ''.join('<div class="vc v%d"><h2>§HH§</h2><p class="p">§S4C§</p></div>' % i for i in (1, 2, 3))
      + '<div class="st st1"><p class="num" style="color:var(--green)">§S4V1§</p><h2>§TP§</h2><p class="p">§S3P§</p></div>'
      + '<div class="sep"></div>'
      + '<div class="st st2"><p class="num" style="color:var(--blue)">§S4V2§</p><h2>§TP§</h2><p class="p">§S3P§</p></div>')

S5 = (CORNER + HEAD + '<h1 class="ttl">§T5§</h1>'
      + '<svg class="rings" viewBox="0 0 504 504" aria-hidden="true">'
      + '<circle cx="252" cy="252" r="250" fill="url(#gm1)" stroke="url(#gm1s)" stroke-width="2.5"/>'
      + '<circle cx="252" cy="308" r="193" fill="url(#gm2)" stroke="#B9E5CE" stroke-width="2"/>'
      + '<circle cx="252" cy="362" r="137" fill="url(#gm3)" stroke="#A8D58C" stroke-width="2"/>'
      + '<circle cx="252" cy="407" r="92" fill="url(#gm4)" stroke="#B6CAF0" stroke-width="2"/>'
      + '</svg>'
      + '<div class="rl rl1"><h3>§HH§</h3><p style="color:var(--navy)">§S5V1§</p></div>'
      + '<div class="rl rl2"><h3>§HH§</h3><p style="color:var(--teal)">§S5V2§</p></div>'
      + '<div class="rl rl3"><h3>§HH§</h3><p style="color:var(--green)">§S5V3§</p></div>'
      + '<div class="rl rl4"><h3>§HH§</h3><p style="color:var(--blue)">§S5V4§</p></div>'
      + '<div class="mk m1"><h2 style="color:var(--blue)">§HH§</h2><p class="p">§S5P§</p></div>'
      + '<div class="mk m2"><h2 style="color:var(--green)">§HH§</h2><p class="p">§S5P§</p></div>'
      + '<div class="sep" style="inset-inline-start:583px"></div><div class="sep" style="inset-inline-start:929px"></div>'
      + '<div class="mk m3"><h2 style="color:var(--teal)">§HH§</h2><p class="p">§S5P§</p></div>'
      + '<div class="mk m4"><h2 style="color:var(--navy)">§HH§</h2><p class="p">§S5P§</p></div>')

S6 = (CORNER + HEAD + '<h1 class="ttl">§T6§</h1>'
      + '<div class="map"><div><svg viewBox="0 0 700 380" width="700" height="380" aria-hidden="true"><path d="' + MAP_D
      + '" fill="none" stroke="#A7AFC4" stroke-width="2.2" stroke-dasharray="2.2 1.22"/></svg>'
      + '<div class="tier t1"><span>§TIER§</span><b>1</b></div><div class="tier t2"><span>§TIER§</span><b>2</b></div><div class="tier t3"><span>§TIER§</span><b>3</b></div></div></div>'
      + '<p class="lead">§S6LEAD§</p>'
      + '<div class="pc pc1"><h2>§HP§</h2><p class="num" style="color:#2FB7F2">§S3V2§</p><p class="p">§S6P§</p><div class="dash"></div>'
      + '<p class="num" style="color:var(--blue);margin-top:26px">§S3V3§</p><p class="p">§S6P§</p></div>'
      + '<div class="pc pc2"><h2>§HP§</h2>' + ''.join('<span class="ck">' + ICON['check'] + '</span><p class="p">§S6P§</p>' for _ in range(3)) + '</div>')

def _phase(n, color, ph_left, txt_left, line_x):
    items = ''.join('<div class="bi" style="top:%dpx;inset-inline-start:%dpx"><span style="color:%s">%s</span><p class="p">§S5P§</p></div>'
                    % (t, line_x - 16, color, ICON['arrow']) for t in (373, 456, 539))
    return ('<p class="ph" style="inset-inline-start:%dpx">§PHASE§ %d</p><h2 class="bh" style="inset-inline-start:%dpx;width:%dpx">§HHU§</h2>' % (ph_left, n, txt_left, 160)
            + items)

S7 = (CORNER + HEAD + '<h1 class="ttl">§T7§</h1>'
      + '<svg class="bn deco" viewBox="0 0 1280 720" aria-hidden="true">'
      # شرائط المراحل: طرف مدوّر للبداية، وتجويف دائري يحتضن الشريط التالي، والأخير برأس سهم
      + '<path fill="#2F67BE" d="M80 241H392A68 68 0 0 0 392 331H80A45 45 0 0 1 80 241Z"/>'
      + '<path fill="#8DC66E" d="M439 241H747A68 68 0 0 0 747 331H439A45 45 0 0 1 439 241Z"/>'
      + '<path fill="#5ECCA0" d="M798 241H1179L1215 286L1179 331H798A45 45 0 0 1 798 241Z"/>'
      # خطوط المسار بأسهم
      + '<path d="M80 331V590A38 38 0 0 0 118 628H372M366 623.5L372 628L366 632.5" fill="none" stroke="#2F67BE" stroke-width="1.3"/>'
      + '<path d="M443 331V590A38 38 0 0 0 481 628H736M730 623.5L736 628L730 632.5" fill="none" stroke="#8DC66E" stroke-width="1.3"/>'
      + '<path d="M799 331V590A38 38 0 0 0 837 628H1177M1171 623.5L1177 628L1171 632.5" fill="none" stroke="#5ECCA0" stroke-width="1.3"/>'
      + '</svg>'
      + _phase(1, '#2F67BE', 119, 120, 80) + _phase(2, '#8DC66E', 477, 477, 443) + _phase(3, '#5ECCA0', 828, 828, 799))

def _pill(cls, left, top, v):
    return '<div class="pl %s" style="inset-inline-start:%dpx;top:%dpx">%s</div>' % (cls, left, top, v)

_RISK = [(306, 'g', '3', 'g', '4', 'r', '14'), (401, 'g', '1', 'y', '5', 'y', '5'), (495, 'g', '2', 'g', '3', 'y', '8'), (590, 'g', '3', 'y', '5', 'r', '10')]
S8 = (CORNER + HEAD + '<h1 class="ttl">§T8§</h1>'
      + '<div class="band" style="top:270px"></div><div class="band" style="top:457px"></div>'
      + ''.join('<div class="vl" style="inset-inline-start:%dpx"></div>' % x for x in (340, 490, 641, 792))
      + '<p class="th" style="inset-inline-start:38px">§RISK§</p><p class="th" style="inset-inline-start:358px">§LIKE§</p>'
      + '<p class="th" style="inset-inline-start:526px">§IMPACT§</p><p class="th" style="inset-inline-start:658px">§RATING§</p>'
      + '<p class="th" style="inset-inline-start:867px">§RESP§</p>'
      + ''.join('<p class="p rk" style="top:%dpx">§S8P§</p>' % (c - 22) + _pill(a, 354, c - 22, av) + _pill(b, 505, c - 22, bv) + _pill(d, 656, c - 22, dv)
                + '<div class="ra" style="top:%dpx">%s<p class="p">§S8P§</p></div>' % (c - 22, ICON['check']) for c, a, av, b, bv, d, dv in _RISK))

def _cp(letter, x, y, r, color, fs):
    # المواضع داخل حاوية المحاور (يسارها عند 405 وأعلاها 176 في الأصل)
    return ('<p class="cl" style="inset-inline-start:%dpx;top:%dpx">§COMP§</p>' % (x - 405 - 80, y - 176 - r - 32)
            + '<div class="cp" style="inset-inline-start:%dpx;top:%dpx;width:%dpx;height:%dpx;background:%s;font-size:%dpx">%s</div>'
            % (x - 405 - r, y - 176 - r, 2 * r, 2 * r, color, fs, letter))

S9 = (CORNER + HEAD + '<h1 class="ttl">§T9§</h1><p class="lead">§S6LEAD§</p>'
      + '<p class="num" style="top:306px;color:#2FB7F2">§S3V2§</p><p class="p ab" style="top:366px">§S6P§</p><div class="dash"></div>'
      + '<p class="num" style="top:470px;color:var(--blue)">§S3V3§</p><p class="p ab" style="top:529px">§S6P§</p>'
      + '<div class="axes">'
      + '<div class="q qs" style="top:40px;inset-inline-start:25px"></div><div class="q qe" style="top:40px;inset-inline-start:402px"></div>'
      + '<div class="q qs" style="top:252px;inset-inline-start:25px"></div><div class="q qe" style="top:252px;inset-inline-start:402px"></div>'
      + '<svg class="flip" viewBox="0 0 812 470" width="812" height="470" style="position:absolute;inset:0" aria-hidden="true">'
      + '<path d="M8 461V5M3 12L8 5L13 12M8 461H800M793 456L800 461L793 466" fill="none" stroke="#2F67BE" stroke-width="2.6"/></svg>'
      + _cp('A', 1148, 234, 56, 'var(--blue)', 40) + _cp('C', 718, 348, 33, 'var(--teal)', 26) + _cp('B', 945, 431, 40, 'var(--green)', 28)
      + _cp('E', 546, 498, 28, 'var(--cyan)', 26) + _cp('D', 798, 554, 34, 'var(--navy)', 28)
      + '</div>')

# مخطط الشراكات داخل حاوية (520، 120) بعرض 530: المركز (261، 247)
_DG_C = (261, 247)
_LOGOS = [(143, 125), (378, 125), (415, 301), (262, 412), (106, 301)]
S10 = (CORNER + HEAD + '<h1 class="ttl">§T10§</h1><p class="lead">§S10LEAD§</p>'
       + '<p class="num" style="inset-inline-start:50px">§S10V1§</p><p class="p ab" style="inset-inline-start:50px">§S6P§</p><div class="vl"></div>'
       + '<p class="num" style="inset-inline-start:312px">§S10V2§</p><p class="p ab" style="inset-inline-start:312px">§S6P§</p>'
       + '<div class="dg"><div><svg viewBox="0 0 530 530" width="530" height="530" style="position:absolute;inset:0" aria-hidden="true">'
       + '<circle cx="265" cy="60" r="46" fill="#2A6178"/><circle cx="450" cy="200" r="46" fill="#4FB894"/><circle cx="380" cy="415" r="46" fill="#5FC7A0"/>'
       + '<circle cx="150" cy="415" r="46" fill="#4E9F8C"/><circle cx="80" cy="200" r="46" fill="#255778"/>'
       + '<circle cx="261" cy="247" r="173" fill="url(#gblob)"/>'
       + ''.join('<circle cx="%d" cy="%d" r="87" fill="none" stroke="url(#gring)" stroke-width="20"/>' % p for p in _LOGOS)
       + '</svg>'
       + ''.join('<div class="lg" style="inset-inline-start:%dpx;top:%dpx">§LOGO§ %d</div>' % (x - 76, y - 76, i + 1) for i, (x, y) in enumerate(_LOGOS))
       + '<svg class="cm logo-mark" viewBox="0 0 24 24" style="inset-inline-start:218px;top:203px;width:86px;height:86px" aria-hidden="true">' + LOGO[LOGO.index('<path'):]
       + '</div></div>'
       + '<p class="p tx" style="top:62px;inset-inline-start:533px">§S6P§</p><p class="p tx" style="top:62px;inset-inline-start:794px">§S6P§</p>'
       + '<p class="p tx" style="top:383px;inset-inline-start:1030px">§S6P§</p><p class="p tx" style="top:383px;inset-inline-start:286px">§S6P§</p>'
       + '<p class="p tx" style="top:645px;inset-inline-start:597px;width:360px">§S5P1§</p>')

def _tab(top_l, bot_l, cap_x):
    return ('<div class="tab" style="inset-inline-start:0;width:1280px">'
            '<div class="ln" style="top:0;inset-inline-start:%dpx;width:%dpx"></div>'
            '<div class="ln" style="top:83px;inset-inline-start:%dpx;width:%dpx"></div>'
            '<div class="cap" style="inset-inline-start:%dpx"></div></div>' % (top_l, cap_x - top_l, bot_l, cap_x - bot_l, cap_x))

_MO = [(118, 30, 275, 124, 243, 'var(--blue)', '1'), (315, 383, 565, 416, 535, 'var(--green)', '3'),
       (696, 607, 850, 701, 820, 'var(--teal)', '5'), (902, 969, 1152, 1003, 1122, 'var(--navy)', '7')]
S11 = (CORNER + HEAD + '<h1 class="ttl">§T11§</h1><p class="lead">§S11LEAD§</p>'
       + ''.join('<div class="ms" style="inset-inline-start:%dpx">%s<b>§MS§ %d</b></div><div class="stem" style="inset-inline-start:%dpx"></div>'
                 % (x - 13, ICON['check'], i + 1, x - 1) for i, x in enumerate((405, 735, 1078)))
       + ''.join(_tab(a, b, c) + '<p class="mo" style="inset-inline-start:%dpx">§MONTH§</p><div class="mn" style="inset-inline-start:%dpx;background:%s">%s</div>'
                 % (m, n, col, num) for a, b, c, m, n, col, num in _MO)
       + ''.join('<div class="rt" style="top:461px;inset-inline-start:%dpx"><p class="p">§S5P§</p><hr><p class="p">§S5P§</p></div>' % x for x in (54, 342, 631, 933)))

S12 = (CORNER + HEAD + '<h1 class="ttl">§T12§</h1><p class="lead">§S3LEAD§</p>'
       + '<p class="ch-t">§HTH1§</p><svg class="chart" id="bar-chart" viewBox="0 0 520 255" aria-label="§CHARTLBL§" role="img"></svg>'
       + '<svg class="donut" id="donut-1" style="top:113px;inset-inline-start:686px;width:286px;height:286px" viewBox="0 0 286 286" aria-hidden="true"></svg>'
       + '<p class="dl" style="top:178px;inset-inline-start:752px;width:154px;height:154px">§HTH§</p>'
       + '<svg class="donut" id="donut-2" style="top:170px;inset-inline-start:999px;width:226px;height:226px" viewBox="0 0 226 226" aria-hidden="true"></svg>'
       + '<p class="dl" style="top:221px;inset-inline-start:1050px;width:124px;height:124px;padding:0 12px">§HTH§</p>'
       + '<div class="kpi"><div><h3>§HTH§</h3><i></i><b>46<small>%</small></b></div><div><h3>§HTH§</h3><i></i><b>125<small>K</small></b></div><div><h3>§HTH§</h3><i></i><b>23</b></div></div>')

def _tm(left, color):
    return ('<div class="tm" style="inset-inline-start:%dpx;border-color:%s"><h2 style="color:%s">§NAME§<br>§SURNAME§</h2><p class="p">§S13P§</p></div>'
            '<div class="av" style="inset-inline-start:%dpx;border-color:%s">%s</div>' % (left, color, color, left + 25, color, ICON['avatar']))

S13 = (CORNER + HEAD + '<h1 class="ttl">§T13§</h1>'
       + _tm(35, 'var(--blue)') + _tm(337, 'var(--green)') + _tm(639, 'var(--teal)')
       + ''.join('<div class="rl" style="top:%dpx"><h3>§NP§</h3><p>§ROLE§</p></div>' % t for t in (247, 381, 516)))

def _nc(left, top, ring_l, ring_t, pill, icon):
    return ('<div class="nc" style="inset-inline-start:%dpx;top:%dpx"><h2>§HHERE§</h2><p class="p">§S13P§</p></div>' % (left, top)
            + '<div class="ring" style="inset-inline-start:%dpx;top:%dpx"><div>%s</div></div>' % (ring_l, ring_t, ICON[icon])
            + pill)

S14 = (CORNER + HEAD + '<h1 class="ttl">§T14§</h1><p class="lead">§S14LEAD§</p>'
       + _nc(86, 426, 270, 366, '<div class="pv" style="inset-inline-start:396px;top:550px"></div>', 'growth')
       + _nc(474, 323, 658, 264, '<div class="pv" style="inset-inline-start:782px;top:479px"></div>', 'inbox')
       + _nc(859, 214, 1043, 155, '<div class="ph" style="inset-inline-start:1097px;top:427px"></div>', 'team'))

S15 = (DECO15 + '<p class="co">§CO15§</p><h1 class="h1a">§S15A§</h1><p class="h1b">§S15B§</p><p class="lead">§S15LEAD§</p>'
       + '<div class="logo">' + LOGO + '<p>§LOGO1§<br>§LOGO2§</p></div>'
       + '<div class="ct" style="top:386px;inset-inline-start:49px">' + ICON['mail'] + '<p class="p">§S15P§</p></div>'
       + '<div class="ct" style="top:386px;inset-inline-start:420px">' + ICON['phone'] + '<p class="p">§S15P§</p></div>'
       + '<div class="ct" style="top:540px;inset-inline-start:49px">' + ICON['city'] + '<p class="p">§S15P§</p></div>'
       + '<div class="ct" style="top:540px;inset-inline-start:418px">' + ICON['globe'] + '<p class="p">§S15P§</p></div>')

SLIDES = [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12, S13, S14, S15]

STR = {
    'en': {
        'T2': '<b>AGENDA</b> SLIDE', 'T3': '<b>EXECUTIVE SUMMARY</b> SLIDE', 'T4': '<b>OUR VISION</b> PRESENTATION SLIDE', 'T5': '<b>THE GLOBAL OPPORTUNITY</b> – MARKET SIZE SLIDE', 'T6': '<b>MARKET SELECTION &amp; PRIORITIZATION</b> SLIDE', 'T7': '<b>GO-TO-MARKET STRATEGY</b> SLIDE', 'T8': '<b>RISK MITIGATION &amp; CONTINGENCY PLANNING</b>', 'T9': '<b>COMPETITIVE LANDSCAPE</b> – LOCAL vs. GLOBAL', 'T10': '<b>STRATEGIC</b><br><b>PARTNERSHIPS</b> SLIDE', 'T11': '<b>OPERATIONAL &amp; REGULATORY ROADMAP</b>', 'T12': '<b>FINANCIAL PROJECTIONS &amp; ROI</b>', 'T13': '<b>THE GLOBAL-READY TEAM</b>', 'T14': '<b>SUMMARY &amp; NEXT STEPS</b><br>PRESENTATION SLIDE',
        'CO': 'YOUR COMPANY NAME HERE', 'CO15': 'YOUR BUSINESS NAME HERE', 'LOGO1': 'YOUR COMPANY', 'LOGO2': 'LOGO HERE',
        'S1T1': 'GLOBAL', 'S1T2': 'EXPANSION PLAN', 'S1SUB': 'PRESENTATION TEMPLATE',
        'S1BY': 'PRESENTED BY', 'S1BYT': 'You can add your name here.', 'S1DATE': 'DATE', 'S1DATET': 'Enter date here.',
        'S2LEAD': 'Insert your desired statement here. Insert your desired text here. This is a sample text.',
        'TP': 'Title Placeholder',
        'S3LEAD': 'Insert your desired statement here. Insert your desired text here. This is a sample text.',
        'S3P': 'Insert your desired text here. This is a sample text.', 'S3V1': '120+', 'S3V2': '12.5B', 'S3V3': '85%',
        'S4LEAD': 'Insert your desired statement here. Insert your desired text here. This is a sample text.',
        'HH': 'Heading Here', 'S4C': 'Insert your<br>desired text here.', 'S4V1': '120+', 'S4V2': '97%',
        'S5V1': '$10T+', 'S5V2': '$7.3T+', 'S5V3': '$4.3T+', 'S5V4': '$1.3T',
        'S5P': 'Insert your desired text here. A sample text.',
        'TIER': 'TIER', 'S6LEAD': 'Insert your desired statement here. Insert your desired text here.',
        'HP': 'Heading Placeholder', 'S6P': 'Insert your desired text here.',
        'PHASE': 'PHASE', 'HHU': 'HEADING HERE',
        'RISK': 'Risk', 'LIKE': 'Likelihood', 'IMPACT': 'Impact', 'RATING': 'Risk Rating',
        'RESP': 'Response Action', 'S8P': 'Insert your desired text here. This is a sample text.',
        'COMP': 'COMPANY',
        'S10LEAD': 'Insert your desired statement here. Insert your desired text here.',
        'S10V1': '60%', 'S10V2': '90%', 'LOGO': 'LOGO', 'S5P1': 'Insert your desired text here.',
        'S11LEAD': 'Insert your desired statement here. Insert your desired text here.',
        'MS': 'MILESTONE', 'MONTH': 'MONTH',
        'HTH1': 'Heading Title Here', 'HTH': 'Heading Title Here', 'CHARTLBL': 'Bar chart',
        'NAME': 'Name', 'SURNAME': 'Surname', 'S13P': 'Insert your desired text here. A sample text.',
        'NP': 'Name Placeholder', 'ROLE': 'Role Description',
        
        'S14LEAD': 'Insert your desired statement here. Insert your desired text here. This is a sample text.', 'HHERE': 'Heading Here',
        'S15A': 'Thank You', 'S15B': 'Connect With Us',
        'S15LEAD': 'Insert your desired text here. This is a sample text. A brief statement about your topic. This is a sample text.',
        'S15P': 'Insert your desired text here.',
    },
    'ar': {
        'T2': 'شريحة <b>جدول الأعمال</b>', 'T3': 'شريحة <b>الملخص التنفيذي</b>', 'T4': 'شريحة عرض <b>رؤيتنا</b>', 'T5': '<b>الفرصة العالمية</b> – شريحة حجم السوق', 'T6': 'شريحة <b>اختيار الأسواق وترتيب أولوياتها</b>', 'T7': 'شريحة <b>استراتيجية دخول السوق</b>', 'T8': '<b>الحدّ من المخاطر والتخطيط للطوارئ</b>', 'T9': '<b>المشهد التنافسي</b> – محلي مقابل عالمي', 'T10': 'شريحة <b>الشراكات</b><br><b>الاستراتيجية</b>', 'T11': '<b>خارطة الطريق التشغيلية والتنظيمية</b>', 'T12': '<b>التوقعات المالية وعائد الاستثمار</b>', 'T13': '<b>فريق جاهز للعالمية</b>', 'T14': '<b>الخلاصة والخطوات التالية</b><br>شريحة العرض',
        'CO': 'اسم شركتك هنا', 'CO15': 'اسم مؤسستك هنا', 'LOGO1': 'شعار', 'LOGO2': 'شركتك هنا',
        'S1T1': 'خطة', 'S1T2': 'التوسع العالمي', 'S1SUB': 'قالب عرض تقديمي',
        'S1BY': 'تقديم', 'S1BYT': 'يمكنك إضافة اسمك هنا.', 'S1DATE': 'التاريخ', 'S1DATET': 'أدخل التاريخ هنا.',
        'S2LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'TP': 'عنوان نائب',
        'S3LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'S3P': 'أدخل النص المطلوب هنا. هذا نص توضيحي.', 'S3V1': '<bdi dir="ltr">120+</bdi>', 'S3V2': '<bdi dir="ltr">12.5B</bdi>', 'S3V3': '<bdi dir="ltr">85%</bdi>',
        'S4LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'HH': 'العنوان هنا', 'S4C': 'أدخل النص المطلوب هنا.', 'S4V1': '<bdi dir="ltr">120+</bdi>', 'S4V2': '<bdi dir="ltr">97%</bdi>',
        'S5V1': '<bdi dir="ltr">$10T+</bdi>', 'S5V2': '<bdi dir="ltr">$7.3T+</bdi>',
        'S5V3': '<bdi dir="ltr">$4.3T+</bdi>', 'S5V4': '<bdi dir="ltr">$1.3T</bdi>',
        'S5P': 'أدخل النص المطلوب هنا. نص توضيحي.',
        'TIER': 'الفئة', 'S6LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا.',
        'HP': 'عنوان نائب', 'S6P': 'أدخل النص المطلوب هنا.',
        'PHASE': 'المرحلة', 'HHU': 'العنوان هنا',
        'RISK': 'الخطر', 'LIKE': 'الاحتمالية', 'IMPACT': 'الأثر', 'RATING': 'تصنيف الخطر',
        'RESP': 'إجراء الاستجابة', 'S8P': 'أدخل النص المطلوب هنا. هذا نص توضيحي.',
        'COMP': 'شركة',
        'S10LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا.',
        'S10V1': '<bdi dir="ltr">60%</bdi>', 'S10V2': '<bdi dir="ltr">90%</bdi>', 'LOGO': 'الشعار', 'S5P1': 'أدخل النص المطلوب هنا.',
        'S11LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا.',
        'MS': 'المحطة', 'MONTH': 'الشهر',
        'HTH1': 'عنوان الرسم هنا', 'HTH': 'العنوان هنا', 'CHARTLBL': 'رسم أعمدة',
        'NAME': 'الاسم', 'SURNAME': 'اسم العائلة', 'S13P': 'أدخل النص المطلوب هنا. نص توضيحي.',
        'NP': 'اسم نائب', 'ROLE': 'وصف الدور',
        
        'S14LEAD': 'أدخل العبارة المطلوبة هنا. أدخل النص المطلوب هنا. هذا نص توضيحي.', 'HHERE': 'العنوان هنا',
        'S15A': 'شكرًا لكم', 'S15B': 'تواصلوا معنا',
        'S15LEAD': 'أدخل النص المطلوب هنا. هذا نص توضيحي. عبارة موجزة عن موضوعك. هذا نص توضيحي.',
        'S15P': 'أدخل النص المطلوب هنا.',
    },
}

JSON_BLOCKS = {
    'chart-data': {
        'ar': {'max': 6, 'step': 2, 'categories': ['البند 1', 'البند 2', 'البند 3', 'البند 4'],
               'series': [{'name': 'السلسلة 1', 'color': '#2F67BE', 'values': [4.3, 2.5, 3.5, 4.5]},
                          {'name': 'السلسلة 2', 'color': '#8DC66E', 'values': [2.4, 4.4, 1.8, 2.8]},
                          {'name': 'السلسلة 3', 'color': '#5ECCA0', 'values': [2.0, 2.0, 3.0, 5.0]}]},
        'en': {'max': 6, 'step': 2, 'categories': ['Item 1', 'Item 2', 'Item 3', 'Item 4'],
               'series': [{'name': 'Series 1', 'color': '#2F67BE', 'values': [4.3, 2.5, 3.5, 4.5]},
                          {'name': 'Series 2', 'color': '#8DC66E', 'values': [2.4, 4.4, 1.8, 2.8]},
                          {'name': 'Series 3', 'color': '#5ECCA0', 'values': [2.0, 2.0, 3.0, 5.0]}]},
    },
    'donut-data': {'donuts': [{'id': 'donut-1', 'values': [64, 25, 11], 'colors': ['#2F67BE', '#8DC66E', '#5ECCA0']},
                              {'id': 'donut-2', 'values': [72, 28], 'colors': ['#082F6E', '#29C5FF']}]},
}

EXTRA_SCRIPT = """  var NS = 'http://www.w3.org/2000/svg';
  function el(tag, attrs, parent) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (parent) parent.appendChild(e); return e; }
  // رسم الأعمدة المجمّعة من chart-data؛ الفئة الأولى في جهة البداية
  (function () {
    var d = JSON.parse(document.getElementById('chart-data').textContent), svg = document.getElementById('bar-chart');
    var W = 520, x0 = 36, x1 = 512, yTop = 17, yBot = 218, n = d.categories.length, gw = (x1 - x0) / n;
    var X = function (x) { return RTL ? W - x : x; };
    for (var v = 0; v <= d.max; v += d.step) {
      var y = yBot - (yBot - yTop) * v / d.max;
      el('line', { x1: X(x0), x2: X(x1), y1: y, y2: y, stroke: '#D9D9D9', 'stroke-width': 1 }, svg);
      var t = el('text', { x: X(18), y: y + 5, 'text-anchor': 'middle', 'font-size': 14, fill: '#595959' }, svg); t.textContent = v;
    }
    var bw = 20, gap = 6, sN = d.series.length, tot = sN * bw + (sN - 1) * gap;
    d.categories.forEach(function (c, i) {
      var cx = x0 + gw * (i + .5) - 1;
      d.series.forEach(function (s, j) {
        var h = (yBot - yTop) * s.values[i] / d.max, x = cx - tot / 2 + j * (bw + gap);
        el('rect', { x: RTL ? W - x - bw : x, y: yBot - h, width: bw, height: h, fill: s.color }, svg);
      });
      var t = el('text', { x: X(cx), y: yBot + 27, 'text-anchor': 'middle', 'font-size': 14, fill: '#595959' }, svg); t.textContent = c;
    });
  })();
  // الحلقات من كتلة donut-data، وتبدأ من الأعلى مع اتجاه القراءة
  (function () {
    var d = JSON.parse(document.getElementById('donut-data').textContent);
    d.donuts.forEach(function (o, k) {
      var svg = document.getElementById(o.id), S = +svg.getAttribute('viewBox').split(' ')[2], c = S / 2, R = S / 2, r = k === 0 ? 93 : 73;
      var sum = o.values.reduce(function (a, b) { return a + b; }, 0), a0 = 0;
      o.values.forEach(function (v, i) {
        var a1 = a0 + v / sum * Math.PI * 2, dir = RTL ? -1 : 1;
        var p = function (rad, a) { return [c + dir * rad * Math.sin(a), c - rad * Math.cos(a)]; };
        var A = p(R, a0), B = p(R, a1), C = p(r, a1), D = p(r, a0), lg = a1 - a0 > Math.PI ? 1 : 0, sw = RTL ? 0 : 1;
        el('path', { d: 'M' + A + 'A' + R + ' ' + R + ' 0 ' + lg + ' ' + sw + ' ' + B + 'L' + C + 'A' + r + ' ' + r + ' 0 ' + lg + ' ' + (1 - sw) + ' ' + D + 'Z', fill: o.colors[i] }, svg);
        a0 = a1;
      });
      el('circle', { cx: c, cy: c, r: r - 16, fill: 'none', stroke: '#DCDCDC', 'stroke-width': 1 }, svg);
    });
  })();"""

TEMPLATE = {
    'key': KEY, 'kind': 'slides', 'category': 'mgmt', 'icon': '🌍',
    'name': 'خطة التوسع العالمي', 'nameEn': 'Global Expansion Plan',
    'description': 'خمس عشرة شريحة لخطة توسع عالمي: السوق والأولويات ودخول السوق والمخاطر والمنافسون والتوقعات المالية والفريق',
    'descriptionEn': '15 slides for a global expansion plan: market, priorities, go-to-market, risks, competitors, financials, team',
    'sections': [
        {'title': 'الغلاف', 'titleEn': 'Cover'},
        {'title': 'جدول الأعمال', 'titleEn': 'Agenda'},
        {'title': 'الملخص التنفيذي', 'titleEn': 'Executive Summary', 'needsData': True},
        {'title': 'رؤيتنا', 'titleEn': 'Our Vision', 'needsData': True},
        {'title': 'الفرصة العالمية – حجم السوق', 'titleEn': 'The Global Opportunity – Market Size', 'needsData': True},
        {'title': 'اختيار الأسواق وترتيب أولوياتها', 'titleEn': 'Market Selection & Prioritization', 'needsData': True},
        {'title': 'استراتيجية دخول السوق', 'titleEn': 'Go-to-Market Strategy'},
        {'title': 'الحدّ من المخاطر والتخطيط للطوارئ', 'titleEn': 'Risk Mitigation & Contingency Planning', 'needsData': True},
        {'title': 'المشهد التنافسي – محلي مقابل عالمي', 'titleEn': 'Competitive Landscape – Local vs. Global', 'needsData': True},
        {'title': 'الشراكات الاستراتيجية', 'titleEn': 'Strategic Partnerships', 'needsData': True},
        {'title': 'خارطة الطريق التشغيلية والتنظيمية', 'titleEn': 'Operational & Regulatory Roadmap'},
        {'title': 'التوقعات المالية والعائد على الاستثمار', 'titleEn': 'Financial Projections & ROI', 'needsData': True},
        {'title': 'فريق جاهز للعالمية', 'titleEn': 'The Global-Ready Team'},
        {'title': 'الخلاصة والخطوات التالية', 'titleEn': 'Summary & Next Steps'},
        {'title': 'شكرًا وتواصلوا معنا', 'titleEn': 'Thank You – Connect With Us'},
    ],
    'brief': 'صفحة جاهزة بتصميم ثابت: عند أي تعديل أعد الصفحة كاملة محافظًا على البنية والأنماط والزخارف وغيّر النصوص والأرقام فقط؛ أرقام رسم الأعمدة في كتلة chart-data ونِسب الحلقتين في كتلة donut-data (من query_data عند طلب بيانات).',
}
