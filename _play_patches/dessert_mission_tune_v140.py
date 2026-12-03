"""v140 디저트풍 미션 난이도 올림 (12/03 대표 "너무 쉬움, 광고 없이 11판")
- 떨어뜨리기 여유 배수: Lv1 1.3 → 레벨마다 0.05씩 줄어 Lv11부터 0.8(자동 플레이 기준값 대비)
- 목표도 더 빨리 커짐: 디저트 단계 한 칸씩 더 빨리, 합체 +5씩, 점수 기준 떨어뜨리기 +6씩
- 광고 보고 +5번: 무제한(대표 "광고보기 이어하기도 무제한으로")
- 레벨 사이 전면광고: 2개 깰 때마다, 간격 45초(최고 점수 모드 2분과 별도)
※ 웹에서는 전면광고가 안 보임(앱에서만 실제로 나옴). 보상형(+5번 등)은 웹에서도 연습 광고로 보임"""
import sys, pathlib, re
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else 'play/dessertpung/index.html')
t = p.read_text(encoding='utf-8')
if 'MSTUNE_V140' in t: print('이미 적용'); sys.exit()
i = t.find('function msGoal(n) {'); j = t.find('\n}\n', i) + 3
assert i > 0
NEW = '''function msGoal(n) { /*MSTUNE_V140*/
  const k = (n - 1) % 3, i = Math.floor((n - 1) / 3), f = Math.max(0.8, 1.3 - 0.05 * (n - 1));
  if (k === 0) { const T = Math.min(10, 4 + Math.floor((i + 1) / 2)); return { type: 'tier', T, limit: Math.ceil(MS_BASE[T] * f) }; }
  if (k === 1) { const M = 8 + i * 5; return { type: 'merge', M, limit: Math.ceil(M / 0.75 * f) }; }
  const D = 15 + i * 6; return { type: 'score', S: Math.round(8 * D * D / 100) * 100, limit: Math.ceil(D * f) };
}
'''
t = t[:i] + NEW + t[j:]
a = "const due = MS.clears % 2 === 0 && (Date.now() - K.ad.lastInter) / 1000 >= K.AD.MIN_GAP;"
assert t.count(a) == 1
t = t.replace(a, "const due = MS.clears % 2 === 0 && (Date.now() - K.ad.lastInter) / 1000 >= 45;")
a2 = "    else if (!MS.adUsed) btns.push({ label: '광고 보고 +5번',"
assert t.count(a2) == 1
t = t.replace(a2, "    else btns.push({ label: '광고 보고 +5번',")
p.write_text(t, encoding='utf-8'); print('ok', p)
