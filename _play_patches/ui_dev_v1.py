#!/usr/bin/env python3
"""돌탑·디저트풍·텐풍 둘러싼 화면(이어하기·결과·랭킹 카드) 디벨롭 v1 (플레이 화면은 건드리지 않음).
사용: python3 ui_dev_v1.py <game>   (idempotent, 마커 UI_DEV_V1)"""
import sys, re
PAL = {
 'stonetower': dict(P1='#e2b655', P2='#c99a3d', PS='#9b7424', S1='#ff9d78', S2='#ff7f55', SS='#c95f38', INK='#4a3328', INK2='#7a6455', CARD='#fffaf2', BEIGE='#f3ebdf', LINE='#e8d9bd', PT='#ffffff'),
 'dessertpung': dict(P1='#ff8fae', P2='#f2668f', PS='#c4426a', S1='#8fe3c4', S2='#52c9a0', SS='#2f9a77', INK='#5a3a28', INK2='#8a6a58', CARD='#fffaf3', BEIGE='#f7eee2', LINE='#f0d9cf', PT='#ffffff'),
 'hapchyeoten': dict(P1='#ffb25c', P2='#f79a3a', PS='#c46f14', S1='#8fe3c4', S2='#4fc9a0', SS='#2f9a77', INK='#3a2a5c', INK2='#6f6290', CARD='#fffaf0', BEIGE='#f4ecdf', LINE='#ecd9b8', PT='#ffffff'),
}
def css(c):
    return f'''
html body .je-card{{background:{c['CARD']}!important;border:0!important;border-radius:28px!important;box-shadow:0 18px 50px rgba(0,0,0,.28)!important;color:{c['INK']}!important}}
html body .je-card h2{{font-size:22px!important;color:{c['INK']}!important;margin:6px 0 2px!important}}
html body .je-card .je-big{{font-size:52px!important;color:{c['INK']}!important;text-shadow:none!important}}
html body .je-card p{{font-size:13px!important;line-height:1.5!important;color:{c['INK2']}!important}}
html body .je-card.je-card .je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn{{border:0!important;border-radius:18px!important;padding:14px 10px!important;font-size:17px!important;font-weight:900!important;color:{c['PT']}!important;background:linear-gradient({c['P1']},{c['P2']})!important;box-shadow:0 4px 0 {c['PS']}!important;text-shadow:none!important}}
html body .je-card.je-card .je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.ad{{background:linear-gradient({c['P1']},{c['P2']})!important;box-shadow:0 4px 0 {c['PS']}!important;font-size:19px!important}}
html body .je-card.je-card .je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.ad::before{{content:'AD';display:inline-block;font-size:10px;font-weight:900;color:#fff;background:{c['INK']};border-radius:6px;padding:2px 6px;margin-right:8px;vertical-align:3px}}
html body .je-card.je-card .je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.alt{{background:linear-gradient({c['S1']},{c['S2']})!important;box-shadow:0 4px 0 {c['SS']}!important;font-size:16px!important}}
html body .je-card.je-card .je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.je-btn.ghost{{background:{c['BEIGE']}!important;color:{c['INK']}!important;box-shadow:none!important;font-size:15px!important;font-weight:800!important}}
html body .je-cd b{{background:{c['CARD']}!important;color:{c['P2']}!important;border:5px solid {c['P1']}!important;box-shadow:none!important}}
html body .je-card .je-tag{{background:{c['P1']}!important;color:#fff!important;border-radius:999px!important;padding:4px 10px!important}}
html body .je-card .pg-stats span{{background:{c['BEIGE']}!important;color:{c['INK']}!important;border:1px solid {c['LINE']}!important;border-radius:999px!important;font-weight:800!important}}
html body .je-card .pg-stats b{{color:{c['P2']}!important}}
html body .pr-card{{background:{c['CARD']}!important;border:0!important;border-radius:28px!important;box-shadow:0 18px 50px rgba(0,0,0,.28)!important;color:{c['INK']}!important;padding:20px 16px 16px!important}}
html body .pr-card::before,html body .pr-card::after{{display:none!important}}
html body .pr-tag{{background:{c['BEIGE']}!important;color:{c['INK2']}!important;border:0!important;border-radius:999px!important;font-size:12px!important;padding:3px 12px!important;box-shadow:none!important}}
html body .pr-h{{font-size:22px!important;color:{c['INK']}!important;margin:6px 0 10px!important}}
html body .pr-tabs{{background:{c['BEIGE']}!important;border-radius:999px!important;padding:3px!important;gap:0!important;border:0!important}}
html body .pr-tabs button{{background:none!important;border:0!important;box-shadow:none!important;color:{c['INK2']}!important;font-size:14px!important;font-weight:800!important;border-radius:999px!important;padding:8px 0!important}}
html body .pr-tabs button.on{{background:linear-gradient({c['P1']},{c['P2']})!important;color:#fff!important}}
html body .pr-list li{{background:{c['BEIGE']}!important;color:{c['INK']}!important;border:1px solid {c['LINE']}!important;border-radius:14px!important;font-size:14px!important;padding:9px 12px!important;margin-bottom:6px!important}}
html body .pr-list li.msg{{background:none!important;border:0!important;color:{c['INK2']}!important}}
html body .pr-list li.me{{background:{c['P1']}33!important;outline:1.5px solid {c['P2']}!important}}
html body .pr-list li:nth-child(-n+3) .r{{color:{c['P2']}!important;font-size:17px!important}}
html body .pr-list .s{{color:{c['P2']}!important}}
html body .pr-btn{{border:0!important;border-radius:18px!important;font-size:16px!important;font-weight:900!important;padding:13px 8px!important;color:#fff!important;background:linear-gradient({c['P1']},{c['P2']})!important;box-shadow:0 4px 0 {c['PS']}!important}}
html body .pr-btn.g{{background:{c['BEIGE']}!important;color:{c['INK']}!important;box-shadow:none!important;font-size:15px!important}}
html body .pr-join{{background:{c['BEIGE']}!important;border:1px dashed {c['P2']}!important;border-radius:14px!important}}
html body .pr-join input{{background:#fff!important;color:{c['INK']}!important;border:1.5px solid {c['LINE']}!important;border-radius:12px!important}}
'''
def apply(g):
    p = f'/home/user/chulheelim30-cmyk.github.io/play/{g}/index.html'
    s = open(p).read()
    s = re.sub(r'<style id="UI_DEV_V1">.*?</style>', '', s, flags=re.S)
    assert s.count('</head>') >= 1
    s = s.replace('</head>', f'<style id="UI_DEV_V1">{css(PAL[g])}</style></head>', 1)
    open(p, 'w').write(s)
    print('ok', g)
if __name__ == '__main__':
    apply(sys.argv[1])
