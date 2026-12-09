p='play/blockpung/index.html'; s=open(p,encoding='utf-8').read()
assert 'GUIDE_V18' not in s
old="JE.ui.modal('<h2>특수 젤리가 나왔어요!</h2><p>반짝이는 칸이 줄과 함께 지워지면 펑!</p>' + rows.map(r => `<div class=\"bp-sp\"><img src=\"${spIcon(r[0])}\"><div><b>${r[1]}</b><span>${r[2]}</span></div></div>`).join(''), [{ label: '알겠어요'"
assert s.count(old)==1
new="JE.ui.modal(pimg('wow', 84) + '<h2>특수 젤리가 나왔어요!</h2><p>반짝이는 칸이 줄과 함께 지워지면 펑!</p>' + rows.map(r => `<div class=\"bp-sp bp-sp-${r[0]}\"><img src=\"${spIcon(r[0])}\"><div><b>${r[1]}</b><span>${r[2]}</span></div></div>`).join(''), [{ label: '알겠어요'"  # GUIDE_V18
s=s.replace(old,new)
css='''<style id="GUIDE_V18">
.bp-sp{border-left:4px solid #ffd23f!important;border-radius:14px!important;padding:9px 12px!important;margin:7px 0!important}
.bp-sp-bomb{border-left-color:#ff9a3d!important}.bp-sp-line{border-left-color:#4db8ff!important}.bp-sp-rainbow{border-left-color:#c58bff!important}
.bp-sp b{font-size:15px!important}.bp-sp span{font-size:12px!important;line-height:1.35}
</style>'''
s=s.replace('</head>',css+'</head>',1)
open(p,'w',encoding='utf-8').write(s)
