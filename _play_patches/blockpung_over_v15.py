p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'OVER_V15' not in s
css='''<style id="OVER_V15">
body.dk .je-card>img[src*="pungi_"]{height:92px!important;width:92px!important;max-width:none!important;padding:8px;box-sizing:border-box;border-radius:50%;object-fit:contain;background:radial-gradient(circle at 50% 35%,#4a3a82,#241b45);border:3px solid rgba(255,210,63,.85);box-shadow:0 0 22px rgba(150,110,255,.4);margin:0 auto 8px!important}
body.dk .je-card h2{font-size:21px!important;margin:4px 0 2px!important}
body.dk .je-card .je-big{color:#ffd23f!important;font-size:46px!important;text-shadow:0 3px 0 rgba(0,0,0,.35)!important}
body.dk .je-card .pg-stats span{font-size:12px!important;background:rgba(255,255,255,.08)!important;border:1px solid rgba(255,255,255,.14)!important;border-radius:999px!important;padding:5px 10px!important}
body.dk .je-card p{font-size:13px!important;line-height:1.45!important}
body.dk .je-card .je-btn{width:84%!important;margin:9px auto 0!important;padding:12px 8px!important;font-size:17px!important;font-weight:900!important;border-radius:16px!important;border:0!important;color:#2a1a00!important;background:linear-gradient(#58e39a,#2cb872)!important;box-shadow:0 4px 0 #1b7f4e!important;text-shadow:none!important;animation:none!important}
body.dk .je-card .je-btn.ad{background:linear-gradient(#ffe680,#ffc21f)!important;box-shadow:0 4px 0 #b97800!important;font-size:18px!important}
body.dk .je-card .je-btn.alt{background:linear-gradient(#b98cff,#8a5bff)!important;box-shadow:0 4px 0 #5f3bc4!important;color:#fff!important}
body.dk .je-card .je-btn.ghost{background:rgba(255,255,255,.08)!important;box-shadow:none!important;color:#e9e0ff!important;font-size:14px!important;padding:9px 8px!important;font-weight:700!important}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s)
