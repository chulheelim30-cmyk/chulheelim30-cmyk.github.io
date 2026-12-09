p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'CLEAN_V14' not in s
css='''<style id="CLEAN_V14">
#bp-home .bh-chip,#bp-home .pr-homecta,#bp-home .pk-note{display:none!important}
#bp-home .bh-mid{justify-content:flex-end;padding-bottom:18px}
#bp-home .bh-sub{margin:2px 0 0;font-size:13px;opacity:.8}
#bp-home .bh-act{flex-direction:row;flex-wrap:wrap;gap:12px;width:84%;margin:0 auto;padding-bottom:26px}
#bp-home .bh-act>button.bh-go,#bp-home .bh-act>button.bh-go2{flex:0 0 100%;border-radius:20px;padding:16px 10px;font-size:21px;font-weight:900;border:0;text-align:center;box-shadow:0 5px 0 rgba(0,0,0,.28),inset 0 2px 0 rgba(255,255,255,.35)}
#bp-home button.bh-go2{background:linear-gradient(#5ce0b0,#2fb88a);color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.2)}
#bp-home button.bh-go{box-shadow:0 5px 0 #b97800,inset 0 2px 0 rgba(255,255,255,.6)}
#bp-home .bh-ms{box-shadow:0 5px 0 #5f3bc4,inset 0 2px 0 rgba(255,255,255,.35)!important}
#bp-home .bh-act .pk-row{flex:1 1 40%;margin:2px 0 0}
#bp-home .bh-act .pk-row button{min-height:46px;padding:8px 10px!important;font-size:13px!important;text-align:center;border-radius:14px!important}
#bp-home .bh-act .pk-row b{display:inline;font-size:13px}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s)
