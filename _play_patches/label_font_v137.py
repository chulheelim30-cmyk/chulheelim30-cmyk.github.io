"""v137 1차 3종 창(홈·결과·일시정지 등) 글씨체를 모두 '오늘의 미션'과 같은 고딕(Pretendard 계열)으로 (12/03 대표)
- 손그림 테마가 버튼(.je-btn)·'의견 보내기'에 손글씨(Gaegu)를 덮어쓰던 것을, 더 강한 규칙으로 고딕 고정
- 사용: python3 label_font_v137.py play/dessertpung/index.html play/stonetower/index.html play/hapchyeoten/index.html"""
import sys, pathlib
F = '"Pretendard","Apple SD Gothic Neo","Noto Sans KR","Noto Sans CJK KR","Malgun Gothic",system-ui,sans-serif'
CSS = ('<style id="lbfont-v137">html body .je-ov *,html body .je-card *,html body .je-btn,html body .lb-fb,'
       'html body .je-toast,html body .je-rank *{font-family:%s!important}</style>' % F)
for a in sys.argv[1:]:
    p = pathlib.Path(a); t = p.read_text(encoding='utf-8')
    if 'lbfont-v137' in t: print('이미', a); continue
    assert t.count('</body>') == 1, a
    t = t.replace('</body>', CSS + '</body>'); p.write_text(t, encoding='utf-8'); print('ok', a)
