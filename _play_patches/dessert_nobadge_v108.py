"""디저트풍: 디저트 그림 위 단계 숫자 배지 없애기 (12-02 대표 '디저트에 숫자 안 들어가도 될 것 같음', NOBADGE_V108).
단계 구분은 그림 + 뒤의 단계 색 동그라미(HALO_V3)로. 사용: python3 dessert_nobadge_v108.py <index.html> [<index.html> ...]"""
import sys, pathlib
A = "    if (lv > 0) { // 단계 숫자 배지는 그대로"
B = "    if (false && lv > 0) { // NOBADGE_V108: 디저트풍은 단계 숫자 배지 없음"
for p in sys.argv[1:]:
    f = pathlib.Path(p); s = f.read_text(encoding='utf-8')
    if 'NOBADGE_V108' in s: print('ok(이미)', f); continue
    assert s.count(A) == 1, (f, s.count(A)); f.write_text(s.replace(A, B), encoding='utf-8'); print('ok', f)
