CSS={'blockpung':'#bp-home{zoom:.86}#bp-home button.bh-go{font-size:21px!important;padding:14px!important}',
 'dessertpung':'.je-card{zoom:.86}','stonetower':'.je-card{zoom:.86}','hapchyeoten':'.je-card{zoom:.86}'}
for g,c in CSS.items():
    p=f'play/{g}/index.html'; s=open(p,encoding='utf-8').read()
    if 'SMALL_V1' in s: continue
    assert s.count('</head>')==1,g
    open(p,'w',encoding='utf-8').write(s.replace('</head>',f'<style id="SMALL_V1">{c}</style></head>'))
