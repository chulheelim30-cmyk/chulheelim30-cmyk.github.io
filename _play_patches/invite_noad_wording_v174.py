"""친구 초대 문구에서 '광고 없이' 빼기 (12-08 대표). 사용: python3 invite_noad_wording_v174.py <저장소 또는 앱 www 경로>
- 버튼 '👥 친구 초대하면 광고 없이 이어하기' → '👥 친구 초대하면 이어하기'
- 안내 '…닉네임을 만들면 광고 없이 이어하기가 생겨요!' → '…닉네임을 만들면 이어하기가 생겨요!'
- 이벤트 카드 '⏩ 광고 없이 바로 이어하기!' → '⏩ 바로 이어하기!'
여러 번 돌려도 같음(바꿀 문구가 없으면 그대로).
"""
import pathlib, sys

root = pathlib.Path(sys.argv[1])
pairs = [
    ('친구 초대하면 광고 없이 이어하기', '친구 초대하면 이어하기'),
    ('만들면 광고 없이 이어하기가 생겨요', '만들면 이어하기가 생겨요'),
    ('⏩ 광고 없이 바로 이어하기!', '⏩ 바로 이어하기!'),
    ("받은 '광고 없이 이어하기'", "받은 '이어하기'"),
]
for f in sorted(root.glob('play/*/index.html')) + sorted(root.glob('*/index.html')):
    s = f.read_text(encoding='utf-8')
    t = s
    for a, b in pairs:
        t = t.replace(a, b)
    if t != s:
        f.write_text(t, encoding='utf-8')
        print('고침', f)
