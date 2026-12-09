p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'RANK_V16' not in s
css='''<style id="RANK_V16">
body.dk .pr-card{width:min(340px,100%)!important;padding:20px 16px 16px!important}
body.dk .pr-card::before{display:none!important}
body.dk .pr-h{font-size:22px!important;color:#ffd23f!important;margin:0 0 8px!important}
body.dk .pr-tag{background:rgba(255,255,255,.1)!important;color:#e9e0ff!important;border:1px solid rgba(255,255,255,.2)!important;border-radius:999px!important;font-size:12px!important}
body.dk .pr-tabs{background:rgba(255,255,255,.08);border-radius:999px;padding:3px;gap:0!important}
body.dk .pr-tabs button{background:none!important;border:0!important;color:#cfc3ee!important;font-size:14px!important;border-radius:999px!important;padding:6px 0!important;box-shadow:none!important}
body.dk .pr-tabs button.on{background:#ffd23f!important;color:#2a1a00!important}
body.dk .pr-list li{font-size:14px!important;padding:8px 10px!important;border-radius:12px!important;background:rgba(255,255,255,.05)!important;color:#f4effb!important;margin-bottom:6px;border:1px solid rgba(255,255,255,.08)}
body.dk .pr-list li:nth-child(odd){background:rgba(255,255,255,.05)!important}
body.dk .pr-list li:nth-child(1){border-color:rgba(255,210,63,.7)}
body.dk .pr-list .r{color:#cfc3ee!important;font-size:15px!important}
body.dk .pr-list li:nth-child(-n+3) .r{color:#ffd23f!important;font-size:17px!important}
body.dk .pr-list .s{color:#ffd23f}
body.dk .pr-list li.me{background:rgba(138,91,255,.35)!important;outline:1.5px solid #b98cff!important}
body.dk .pr-list li.msg{color:#cfc3ee!important;font-size:13px!important}
body.dk .pr-mine,body.dk .pr-me{color:#cfc3ee!important;font-size:13px!important}
body.dk .pr-join{background:rgba(255,255,255,.06)!important;border:1px dashed rgba(255,210,63,.55)!important;border-radius:14px!important}
body.dk .pr-join p{color:#e9e0ff!important;font-size:13px!important}
body.dk .pr-join input{background:#1b1433!important;color:#fff!important;border:1.5px solid rgba(255,255,255,.25)!important;border-radius:12px!important;font-size:17px!important}
body.dk .pr-btn{font-size:16px!important;padding:11px 8px!important;border:0!important;border-radius:16px!important;color:#2a1a00!important;background:linear-gradient(#ffe680,#ffc21f)!important;box-shadow:0 4px 0 #b97800!important}
body.dk .pr-btn.g{background:rgba(255,255,255,.1)!important;color:#e9e0ff!important;box-shadow:none!important;font-size:14px!important}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s)
