import base64, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from lib import Doc
import p1_css,p2_core,p3_quests,p4_notes,p5_cards,p6_settings,p7_app,p8_css,p8_notes,p8_more,p9_classes,p10_fam,p11_study,p12_docs,p13_noise,p14_mind,p15_python,p16_apps,p17_local,p18_planner,p19_mobile,p20_auth,p21_link,p22_findsignin,p23_email,p24_deskcloud,p25_emailonly,p27_autobackup,p28_nocloud
d=Doc(open(os.path.join(HERE,'original.html'),encoding='utf-8').read())
for p in (p1_css,p2_core,p3_quests,p4_notes,p5_cards,p6_settings,p7_app,p8_notes,p8_more,p9_classes,p10_fam,p11_study,p12_docs,p13_noise,p14_mind,p15_python,p16_apps,p17_local,p18_planner,p19_mobile,p20_auth,p21_link,p22_findsignin,p23_email,p24_deskcloud,p25_emailonly,p27_autobackup,p28_nocloud): p.apply(d)
F=os.path.join(HERE,'fonts')+'/'
fonts=[('CR OpenDyslexic','fontsource-opendyslexic-5.3.1','opendyslexic'),('CR Atkinson','fontsource-atkinson-hyperlegible-5.3.1','atkinson-hyperlegible'),('CR Lexend','fontsource-lexend-5.3.1','lexend')]
css=['/* Fonts embedded so they work offline. OpenDyslexic, Atkinson Hyperlegible and Lexend are all under the SIL Open Font License 1.1. */']
for fam,dirn,stem in fonts:
    for w in (400,700):
        b=base64.b64encode(open(f'{F}{stem}-latin-{w}-normal.woff2','rb').read()).decode()
        css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(data:font/woff2;base64,{b}) format('woff2')}}")
d.rep('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1">\n<meta name="color-scheme" content="dark light">')
d.rep('</style>\n</head>','</style>\n<style id="cr-fonts">\n'+'\n'.join(css)+'\n</style>\n</head>')
p8_css.apply(d)
os.makedirs(os.path.join(HERE,'dist'),exist_ok=True)
open(os.path.join(HERE,'dist','common-room.html'),'w',encoding='utf-8').write(d.t)
print('built',len(d.t))
