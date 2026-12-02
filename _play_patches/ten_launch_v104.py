"""10종 출시 준비 패치 v104 (12-02). 사용: python3 ten_launch_v104.py <웹 저장소 또는 pung-apps 저장소 경로>
앱에는 native-bridge.js 가 엔진보다 먼저 __AIT__(애드몹)를 넣으므로 1)은 아무것도 바꾸지 않음(안전장치로만 남음).
표시 문자열: ADS_BRIDGE_V104 / TRACK_V104 / INVITE_V104 / WAITAD_V104. 여러 번 돌려도 한 번만 들어감.

1) 광고 연결(ADS_BRIDGE_V104): 엔진보다 먼저 window.__AIT__ 에 광고 함수만 채워 넣음(이미 있으면 건드리지 않음).
   - 앱: 풍년이의 모험과 같은 window.PA_ADS(애드몹) 사용. 보상형 'ok'·'nofill' = 보상, 중간에 닫으면 보상 없음
   - 웹: 보상형은 3초 '잠깐만요' 뒤 보상(풍년이의 모험 웹과 같음), 전면은 없음, 배너 자리 표시 숨김
2) 기록(TRACK_V104): 판 시작에 PungRank.start() 호출(→ 통계 start, 판 시간), 0점 판도 end 기록
3) 랭킹 초대(INVITE_V104): 첫 판 끝나자마자 뜨던 닉네임 창을 3판째부터(3·6·14·22…)
4) 웹 목업 문구(WAITAD_V104): '광고 목업/실제 앱에서는…' → '잠깐만요'
"""
import sys, re, pathlib

root = pathlib.Path(sys.argv[1])
GAMES = 'jellystack blockpung hapchyeoten ddeokpung dotpung bangulpung taengtaengpung jumppung miklpung omokpung'.split()

BRIDGE = r"""<script>/*ADS_BRIDGE_V104*/(function(){var w=window,A=w.__AIT__=w.__AIT__||{};
function pa(){var p=w.PA_ADS;return p&&p.hasReward&&p.hasReward()?p:null}
if(!A.showRewardedAd)A.showRewardedAd=function(id){var p=pa();if(p)return Promise.resolve(p.rewarded()).then(function(r){return r==='ok'||r==='nofill'},function(){return true});return w.JE&&JE.ui&&JE.ui.mockAd?JE.ui.mockAd(id):Promise.resolve(true)};
if(!A.showInterstitialAd)A.showInterstitialAd=function(){var p=w.PA_ADS;try{if(p&&p.interstitial)return Promise.resolve(p.interstitial()).catch(function(){})}catch(e){}return Promise.resolve()};
if(!A.showBanner){A.showBanner=function(){};A.hideBanner=function(){}}
})();</script>"""

WAIT_OLD = re.compile(r"const m = this\.modal\(`<span class=\"je-tag\">광고 목업</span><h2>보상형 광고</h2><p>실제 앱에서는 여기서 광고가 재생돼요\.<br>\(\$\{placement\}\)</p><div class=\"je-big\" id=\"je-ad-c\">3</div>`,\s*\[\{ label: '닫기 \(보상 없음\)'")
WAIT_NEW = "const m = this.modal(`<!--WAITAD_V104--><h2>잠깐만요</h2><p>곧 이어서 할 수 있어요</p><div class=\"je-big\" id=\"je-ad-c\">3</div>`,\n          [{ label: '그만할래요'"

TRACK_START = "try{window.PungRank&&PungRank.start()}catch(e){} /*TRACK_V104*/ "
CUSTOM_START = {  # K.flow 를 안 쓰는 세 게임의 판 시작 함수
    'blockpung': 'function start(resume) {',
    'jellystack': 'async function start(mode) {',
    'hapchyeoten': 'async function start(mode) {',
}

for g in GAMES:
    f = root / 'play' / g / 'index.html'
    if not f.exists(): f = root / g / 'www' / 'index.html'  # 앱 저장소(pung-apps) 구조
    if not f.exists(): print('skip', g); continue
    s = f.read_text(encoding='utf-8')
    done = []
    # 1) 광고 연결: 엔진 스크립트 바로 앞
    if 'ADS_BRIDGE_V104' not in s:
        i = s.find('JellyEngine v0.1'); assert i > 0, g
        j = s.rfind('<script>', 0, i); assert j > 0, g
        s = s[:j] + BRIDGE + s[j:]; done.append('ads')
    # 4) 웹 대기 문구
    if 'WAITAD_V104' not in s:
        s, n = WAIT_OLD.subn(WAIT_NEW, s, count=1); assert n == 1, (g, 'waitad'); done.append('wait')
    # 2) 판 시작 기록
    if 'TRACK_V104' not in s:
        a = 'K.clearFx(); JE.sfx.ready(); o.onStart(arg);'
        assert s.count(a) == 1, (g, 'flow')
        s = s.replace(a, TRACK_START + a); done.append('start-flow')
        if g in CUSTOM_START:
            k = CUSTOM_START[g]; i = s.rfind(k); assert i > 0, (g, 'custom')
            s = s[:i + len(k)] + ' ' + TRACK_START + s[i + len(k):]; done.append('start-custom')
        # 0점 판 끝 기록 (점수 > 0 은 PungRank.submit 경로로 이미 기록됨)
        b = '  M.endRun = function (stats, score) {'
        assert s.count(b) == 1, (g, 'endRun')
        s = s.replace(b, b + "\n    if (!(score > 0)) { try { window.__PE && __PE.send('end', { s: 0, dur: null }); } catch (e) {} } /*TRACK_V104*/")
        done.append('end0')
    # 3) 랭킹 초대: 첫 판 제외
    if 'INVITE_V104' not in s:
        c = 'if (!(n === 1 || n === 3 || n === 6 || (n > 6 && (n - 6) % 8 === 0))) return false;'
        assert s.count(c) == 1, (g, 'invite')
        s = s.replace(c, 'if (!(n === 3 || n === 6 || (n > 6 && (n - 6) % 8 === 0))) return false; /*INVITE_V104*/'); done.append('invite')
    f.write_text(s, encoding='utf-8')
    print('ok', g, ','.join(done) or '(이미 적용)')
