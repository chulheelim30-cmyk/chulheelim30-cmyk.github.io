CSS='<style id="CDC_V1">.je-cd b{display:flex!important;align-items:center;justify-content:center;line-height:1!important;padding:0!important;box-sizing:border-box;flex-direction:column}.je-cd b::before{content:"";display:block;height:6px}</style>'
for g in ['blockpung','dessertpung','stonetower','hapchyeoten']:
    p=f'play/{g}/index.html'; s=open(p,encoding='utf-8').read()
    if 'CDC_V1' in s: continue
    assert s.count('</head>')==1
    open(p,'w',encoding='utf-8').write(s.replace('</head>',CSS+'</head>'))
