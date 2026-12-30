import subprocess,time,json,os,re,requests,websocket,traceback
O='_emu/out'; os.makedirs(O,exist_ok=True); L=open(O+'/log.txt','w')
def log(*a): print(*a,flush=True); print(*a,file=L,flush=True)
def adb(*a): return subprocess.run(['adb',*a],capture_output=True,text=True).stdout
def shot(n): open(f'{O}/{n}.png','wb').write(subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True).stdout)
def top(): return re.findall(r'topResumedActivity=.*',adb('shell','dumpsys','activity','activities'))[:1]
def ui():
    adb('shell','uiautomator','dump','/sdcard/u.xml'); return adb('shell','cat','/sdcard/u.xml')
def tap(pat):
    x=ui()
    for n in re.findall(r'<node[^>]*>',x):
        if re.search(pat,n):
            b=list(map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups())); adb('shell','input','tap',str((b[0]+b[2])//2),str((b[1]+b[3])//2)); return True
    log('못 찾음',pat,re.findall(r'text="([^"]+)"',x)[:40]); return False
P='kr.pungnyeon.sujiq'
class C:
    def __init__(s):
        pid=adb('shell','pidof',P).strip(); adb('forward','tcp:9222',f'localabstract:webview_devtools_remote_{pid}')
        t=[x for x in requests.get('http://127.0.0.1:9222/json').json() if 'suji' in x['url']][0]; log('페이지',t['url'])
        s.w=websocket.create_connection(t['webSocketDebuggerUrl'],suppress_origin=True,timeout=90); s.i=0
    def call(s,m,**p):
        s.i+=1; s.w.send(json.dumps({'id':s.i,'method':m,'params':p}))
        while True:
            r=json.loads(s.w.recv())
            if r.get('id')==s.i: return r
    def js(s,e):
        r=s.call('Runtime.evaluate',expression=e,awaitPromise=True,returnByValue=True,userGesture=True)['result']; return r.get('exceptionDetails') or r['result'].get('value')
B=lambda t:f"[...document.querySelectorAll('button')].filter(b=>b.checkVisibility()&&b.textContent.includes('{t}')).pop()"

R='/sdcard/Android/data/kr.test.recv/files/'
def pull(n,to): 
    b=subprocess.run(['adb','exec-out','cat',R+n],capture_output=True).stdout; open(f'{O}/{to}','wb').write(b); return b
def clip(tag):
    adb('shell','am','start','-n','kr.test.recv/.Recv','-a','android.intent.action.MAIN','-f','0x10008000'); time.sleep(3)
    t=pull('clip.txt',tag+'.txt').decode('utf8','replace'); h=pull('clip.html',tag+'.html').decode('utf8','replace')
    adb('shell','am','force-stop','kr.test.recv'); adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(2); return t,h
def take(tag):
    adb('shell','rm','-f',R+'got.txt',R+'got.bin'); log(tag,'공유 창',top()); shot(tag+'_1')
    ok=tap(r'text="FakeTalk"')
    if not ok: adb('shell','input','swipe','540','1900','540','700'); time.sleep(2); ok=tap(r'text="FakeTalk"')
    time.sleep(4); log(tag,'받은 앱',pull('got.txt',tag+'.txt').decode('utf8','replace')[:300]); pull('got.bin',tag+'.bin'); shot(tag+'_2')
    adb('shell','am','force-stop','kr.test.recv'); time.sleep(1); adb('shell','input','keyevent','4') if 'kr.pungnyeon.sujiq/.MainActivity' not in str(top()) else None; adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(2); log(tag,'돌아옴',top())
def ttap(c,sel):
    wv=[list(map(int,re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',n).groups())) for n in re.findall(r'<node[^>]*class="android.webkit.WebView"[^>]*>',ui())][:1]
    r=json.loads(c.js(f"(()=>{{const e={sel};e.scrollIntoView({{block:'center'}});const b=e.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2,devicePixelRatio])}})()")); time.sleep(.5)
    r=json.loads(c.js(f"(()=>{{const b={sel}.getBoundingClientRect();return JSON.stringify([b.x+b.width/2,b.y+b.height/2,devicePixelRatio])}})()"))
    o=wv[0] if wv else [0,0]; adb('shell','input','tap',str(int(o[0]+r[0]*r[2])),str(int(o[1]+r[1]*r[2])))
NAV=lambda t:f"[...document.querySelectorAll('.sj-nav button')].find(b=>b.textContent.trim()==='{t}')"
LAB=lambda t:f"[...document.querySelectorAll('label')].filter(l=>l.checkVisibility()&&l.textContent.includes('{t}')&&l.querySelector('input'))[0].querySelector('input')"
def step(n,f):
    try: f()
    except Exception: log('!! 실패',n,traceback.format_exc()[-600:]); shot('err_'+n)
adb('logcat','-G','16M'); adb('logcat','-c'); adb('shell','settings','put','secure','show_ime_with_hard_keyboard','1')
try:
    subprocess.Popen(['python3','-m','http.server','8000'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(2)
    log(adb('shell','getprop','ro.build.version.release').strip(),adb('install','-r','_suji_app/android/app/build/outputs/apk/debug/app-debug.apk'),adb('install','-r','_emu/recv/app/build/outputs/apk/debug/app-debug.apk'))
    adb('push','_emu/test_parcels.pdf','/sdcard/Download/test_parcels.pdf')
    adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(25); shot('01_home'); c=C()
    log('기능',c.js("JSON.stringify([sjAppHas('sharePdf'),sjAppHas('copy'),sjAppHas('share'),sjAppHas('print')])"))
    def kb():
        c.js(B('2 상품')+'.click()'); time.sleep(1); shot('02_step2'); q="JSON.stringify([innerHeight,visualViewport.height|0,document.documentElement.className,document.activeElement.value,document.activeElement.getBoundingClientRect().top|0,!!document.querySelector('.sj-next')?.checkVisibility()])"
        ttap(c,LAB('연면적 (비우면')); time.sleep(3); log('키보드 뜸',c.js(q)); shot('03_kb')
        for ch in '5000': adb('shell','input','text',ch); time.sleep(.6)
        log('5000 입력',c.js(q)); shot('04_kb5000'); adb('shell','input','keyevent','4'); time.sleep(2); log('키보드 닫음',c.js(q),top()); shot('05_kbclose')
        ttap(c,LAB('연면적 (비우면')); time.sleep(1); adb('shell','input','keyevent','KEYCODE_MOVE_END'); [adb('shell','input','keyevent','67') for _ in range(5)]; adb('shell','input','keyevent','66'); time.sleep(1); log('지움',c.js(q))
        ttap(c,B('공사비 직접 입력')); time.sleep(1); ttap(c,LAB('평당 공사비 (연면적')); time.sleep(2); adb('shell','input','keyevent','KEYCODE_MOVE_END'); [adb('shell','input','keyevent','67') for _ in range(5)]; adb('shell','input','text','600'); time.sleep(1); shot('06_cost'); adb('shell','input','keyevent','66'); time.sleep(1); log('공사비',c.js("document.body.innerText.split('\\n').filter(l=>/공사비 직접 입력/.test(l)).join()"))
        c.js(B('1 토지')+'.click()'); time.sleep(1)
    step('kb',kb)
    def pdf():
        c.js(B('필지가 여러 개면')+'.click()'); time.sleep(1); c.js("document.querySelector('input[accept*=\"pdf\"][multiple]').click()"); time.sleep(5)
        if not tap(r'text="test_parcels\.pdf"'): tap(r'content-desc="Show roots"'); time.sleep(2); tap(r'text="Downloads"'); time.sleep(3); tap(r'text="test_parcels\.pdf"')
        time.sleep(15); shot('07_read'); log('필지',c.js("[...document.querySelectorAll('p,button')].map(p=>p.textContent).filter(t=>/필지 ·|못했|찾지|반영됨/.test(t)).join(' / ')"))
        c.js(B('지번 목록 복사')+'.click()'); time.sleep(1); log('지번 복사',c.js(B('복사')+'?.textContent')); log('클립보드',clip('clip_addr')[0][:200])
        e=LAB('토지비'); c.js(f"(()=>{{const l={e};l.focus();Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(l,'30');l.dispatchEvent(new Event('input',{{bubbles:true}}));l.blur()}})()")
    step('pdf',pdf)
    def pf():
        c.js(NAV('사업수지')+'.click()'); time.sleep(2); c.js(B('엑셀로 복사')+".scrollIntoView({block:'center'})"); time.sleep(1); shot('08_pf')
        ttap(c,B('엑셀로 복사')); time.sleep(1); log('엑셀 복사 버튼',c.js(B('복사')+'?.textContent')); shot('09_copied'); t,h=clip('clip_table'); log('클립보드 줄',t.count('\n')+1,'html 행',h.count('<tr>'),t.split('\n')[6:9])
        ttap(c,B('카톡·문자 보내기')); time.sleep(5); take('share_xlsx')
        ttap(c,B('보고서 만들기')); time.sleep(6); shot('10_report'); t0=time.time(); ttap(c,B('카톡·메일로 보내기'))
        for _ in range(20):
            time.sleep(1)
            if 'sujiq/.MainActivity' not in str(top()): break
        log('PDF 걸린 시간',round(time.time()-t0,1)); time.sleep(2); take('share_pdf'); log('보고서 버튼',c.js(B('보내기')+'?.textContent'))
        c.js(B('PDF 저장')+'.click()'); time.sleep(7); log('인쇄 창',top()); shot('11_print'); adb('shell','input','keyevent','4'); time.sleep(3); adb('shell','input','keyevent','4'); time.sleep(2); log('뒤로→보고서 닫힘',c.js("document.querySelectorAll('iframe').length"),top())
    step('pf',pf)
    def tabs():
        for t in ['민감도','물가변동','조례','FAQ']:
            c.js(NAV(t)+'.click()'); time.sleep(1); shot('t_'+{'민감도':'sens','물가변동':'esc','조례':'rule','FAQ':'faq'}[t]); log(t,c.js("JSON.stringify([/NaN|undefined|Infinity/.test(document.body.innerText),document.documentElement.scrollWidth-innerWidth])"))
        adb('shell','input','keyevent','4'); time.sleep(1); log('뒤로',c.js("document.querySelector('.sj-nav [class*=sel-tab]')?.textContent"),top())
    step('tabs',tabs)
    def save():
        c.js(NAV('사업개요')+'.click()'); time.sleep(1); c.js(B('1 토지')+'.click()'); time.sleep(.5); c.js("window.confirm=()=>true;"+B('이 사업지 저장')+'.click()'); time.sleep(1); adb('shell','am','force-stop',P); time.sleep(2); adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(12); globals()['c']=C(); c2=globals()['c']; log('껐다 켠 뒤',c2.js("JSON.stringify([JSON.parse(localStorage.suji_form_v1||'{}').sitePy,JSON.parse(localStorage.suji_form_v1||'{}').costManual,"+B('검토한 사업지')+"?.textContent])"))
    step('save',save)
    def links():
        c=globals()['c']; c.js(NAV('FAQ')+'.click()'); time.sleep(1)
        for n,sel in (('약관','a[href*="terms"]'),('처리방침','a[href*="privacy"]')):
            c.js(f"document.querySelector('{sel}').click()"); time.sleep(6); log(n,top()); shot('l_'+('t' if n=='약관' else 'p')); adb('shell','input','keyevent','4'); time.sleep(4); adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(2); c=C(); log(n,'뒤로',c.js("location.href"),top())
        c.js(NAV('조례')+'.click()'); time.sleep(1); c.js("document.querySelector('a[href*=\"eum.go.kr\"],a[href*=\"law.go.kr\"]')?.click()"); time.sleep(6); log('바깥 링크',top()); shot('l_out'); adb('shell','am','start','-n',P+'/.MainActivity'); time.sleep(2)
    step('links',links)
    def cam():
        c=C(); c.js(NAV('사업개요')+'.click()'); time.sleep(1); c.js(B('1 토지')+'.click()'); time.sleep(1); c.js(B('필지가 여러 개면')+'?.click()'); time.sleep(1); c.js("document.querySelector('input[capture]').click()"); time.sleep(6); log('카메라',top()); shot('12_cam')
    step('cam',cam)
except Exception: log(traceback.format_exc()); shot('err')
full=adb('logcat','-d'); open(O+'/logcat.txt','w').write('\n'.join(l for l in full.splitlines() if re.search(r'sujiq|SujiNative|Capacitor|RECV|AndroidRuntime|hiddenapi',l))[-400000:])
log('\n'.join(l for l in full.splitlines() if re.search(r'AndroidRuntime|has died.*sujiq|F DEBUG|IllegalAccess|Accessing hidden.*print|Render process',l))[-6000:])
