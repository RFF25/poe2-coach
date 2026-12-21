"""Headless integration check in an isolated browser profile and temporary journal."""
from pathlib import Path
import tempfile
import threading
import time
import socket
from playwright.sync_api import sync_playwright
import uvicorn
import advisor
from trials import Trial

class MockTrial(Trial):
    def start(self):
        self.press(1,self.armed)
        self.press(1,self.armed+3.0)

def run():
    with tempfile.TemporaryDirectory() as tmp, socket.socket() as sock, sync_playwright() as p:
        tmp = Path(tmp)
        advisor.DATA.mkdir(exist_ok=True)
        original=advisor.DATA
        advisor.DATA=tmp
        advisor.Trial=MockTrial
        sock.bind(('127.0.0.1',0))
        url='http://127.0.0.1:'+str(sock.getsockname()[1])
        srv=uvicorn.Server(uvicorn.Config(advisor.app, log_level='warning'))
        thread=threading.Thread(target=srv.run,kwargs={'sockets':[sock]},daemon=True)
        thread.start()
        for _ in range(100):
            if srv.started:break
            time.sleep(.05)
        browser=p.chromium.launch(channel='msedge',headless=True)
        try:
            page=browser.new_page(viewport={'width':1440,'height':900})
            page.set_default_timeout(7000)
            errors=[]
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.on('console',lambda m:print(m.type,m.text) if m.type=='error' else None)
            # Legacy data lives only in this browser. Confirm it reaches the shared journal.
            page.add_init_script("""localStorage.setItem('advisor.experiments.v1.Mithrilborne',
                JSON.stringify({pair:[null,null],seconds:10,target:'Legacy boss',trials:[]}))""")
            page.goto(url+'/#play')
            page.locator('#play').wait_for()
            page.locator('#survival').filter(has_text='weakest defence').wait_for(timeout=65000)
            assert 'Level 23 (' in page.locator('#survival').inner_text()
            page.screenshot(path=original/'play.png',full_page=True)
            page.click('#buildNav')
            page.locator('#nextUnlock h2').wait_for(timeout=120000)
            page.click('#older')
            page.locator('#buildPassives').wait_for(timeout=240000)
            text=page.locator('#build').inner_text()
            assert 'Boss · Level 23' in text and 'After a successful parry' in text and 'NaN' not in text and 'undefined' not in text
            page.screenshot(path=original/'build.png',full_page=True)
            page.click('[data-goal="safe"]')
            assert page.locator('[data-goal="safe"]').get_attribute('aria-pressed')=='true'
            for width in (1440,1280,800,390):
                page.set_viewport_size({'width':width,'height':900})
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
                if width==390:page.screenshot(path=original/'build-390.png',full_page=True)
            page.set_viewport_size({'width':1440,'height':900})
            page.click('#whatNav')
            page.locator('#plan [data-group="1"]').wait_for(timeout=90000)
            assert 'Strength' in page.locator('#plan').inner_text()
            page.locator('#scoredAgainst').filter(has_text='Boss · Level 23').wait_for(timeout=65000)
            page.select_option('#enemy','pob')
            page.locator('#scoredAgainst').filter(has_text='Level 82').wait_for(timeout=65000)
            page.select_option('#enemy','boss')
            page.locator('#scoredAgainst').filter(has_text='Boss · Level 23').wait_for(timeout=65000)
            page.locator('#plan [data-group="1"]').wait_for(timeout=90000)
            page.screenshot(path=original/'batch.png',full_page=True)
            page.select_option('#snapshot',value='')
            page.click('#demoSwap')
            page.locator('#results').wait_for(timeout=65000)
            page.fill('#filterGems','Fire Attunement')
            page.locator('[data-pin]').first.click()
            assert '18.74' in page.locator('.pinned').inner_text()
            page.screenshot(path=original/'whatif.png',full_page=True)
            page.select_option('#activeSkill','2')
            page.locator('#results').wait_for(timeout=65000)
            assert 'Empty slot' in page.locator('.baseline').inner_text()
            page.click('#labNav')
            page.locator('#saved').filter(has_text='Saved locally').wait_for()
            assert advisor.journal.profile('Mithrilborne')['profile']['target']=='Legacy boss'
            for width,height in [(1440,900),(1920,1080),(1280,720),(800,1100),(390,844)]:
                page.set_viewport_size({'width':width,'height':height})
                print(width, page.locator('#lab').bounding_box(),flush=True)
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                if width in (1440,1280,390):page.screenshot(path=original/f'preview-{width}.png',full_page=True)
            page.set_viewport_size({'width':1440,'height':900})
            page.click('#insightsNav')
            page.screenshot(path=original/'insights.png',full_page=True)
            page.click('#writeNote')
            page.fill('#memo','Try shorter attacks next time.')
            page.click('#takeaway button')
            page.click('#labNav')
            assert '12% more' in page.locator('.insight').inner_text()
            page.click('[data-seconds="3"]')
            assert 'A deals' in page.locator('.insight').inner_text()
            page.click('#edit0')
            page.fill('#seqName','Custom A')
            page.click('#editor .primary')
            page.click('#copy1')
            page.fill('#seqName','Custom B')
            page.click('#addStep')
            page.locator('#blocks [data-field="name"]').last.fill('Dodge')
            page.locator('#blocks [data-field="hit"]').first.fill('150')
            page.click('#editor .primary')
            page.click('#test0')
            page.fill('#target','Test boss')
            page.click('#arm')
            page.locator('#elapsed').evaluate('el=>el.focus()')
            from playwright.sync_api import expect
            expect(page.locator('#elapsed')).to_have_value('3')
            page.fill('#endValue','540')
            page.click('#trialForm summary')
            page.fill('#completed','6')
            assert '-10%' in page.locator('#preview').inner_text()
            page.click('#record')
            page.click('#run1')
            page.fill('#startValue','800')
            page.fill('#endValue','700')
            page.fill('#elapsed','3')
            page.click('#record')
            assert 'reset' in page.locator('#preview').inner_text()
            page.fill('#endValue','1530')
            page.click('#record')
            page.click('#scenario')
            page.fill('#change','Change timing')
            page.fill('#price','5')
            page.fill('#budget','4')
            page.click('#scenarioForm button')
            page.locator('#saved').filter(has_text='Saved locally').wait_for()
            page.reload()
            page.click('#labNav')
            page.locator('#history').filter(has_text='(2)').wait_for()
            assert 'A · 1' in page.locator('.field').inner_text()
            page.click('#insightsNav')
            assert 'Over budget' in page.locator('#insights .advice').inner_text()
            assert 'Try shorter attacks' in page.locator('#insights .advice').inner_text()
            page.screenshot(path=original/'insights-trials.png',full_page=True)
            page.click('[data-evidence="0"]')
            assert '180 DPS' in page.locator('#content').inner_text()
            page.click('#close')
            page.click('#labNav')
            page.screenshot(path=original/'test-run.png',full_page=True)
            page.click('#edit0')
            page.select_option('#sample',index=1)
            assert page.locator('#blocks [data-field="hit"]').last.input_value()=='90'
            page.fill('#seqName','New setup')
            page.click('#editor .primary')
            assert 'A · 0' in page.locator('.field').inner_text()
            page.click('#history')
            page.once('dialog',lambda d:d.accept())
            page.click('[data-restore="1"][data-slot="0"]')
            assert 'A · 1' in page.locator('.field').inner_text()
            page.click('#journalNav')
            page.click('#guide')
            page.click('#close')
            page.click('#key')
            assert not page.locator('#feed .area').count()
            page.click('#all')
            page.select_option('#period',index=1)
            page.click('#gear')
            page.click('#skills')
            page.click('#config')
            assert page.locator('#players option').count()>1
            page.select_option('#builds',index=2)
            page.click('#apply')
            page.get_by_text('Unscheduled build').wait_for()
            page.click('#config')
            page.select_option('#builds',index=1)
            page.click('#apply')
            page.locator('#mark').wait_for()
            first=page.locator('#focus h2').inner_text()
            page.click('#mark')
            page.reload()
            page.click('#journalNav')
            page.locator('#mark').wait_for()
            assert page.locator('#focus h2').inner_text()!=first
            # Simulate new data on a disposable file, never append to the installed game log.
            fake=tmp/'Client.txt'
            previous_level=page.locator('.badge strong').inner_text()
            fake.write_text('2099/12/14 10:00:00 ***** LOG FILE OPENING *****\n')
            with advisor.lock:advisor.journal.path=fake
            page.click('#labNav')
            page.locator('#connection').filter(has_text='Log active').wait_for()
            with fake.open('a') as f:
                f.write('2099/12/14 10:01:01 1 123 [INFO Client 101] : Mithrilborne (Duelist) is now level 26\n')
                f.write('2099/12/14 10:01:02 1 123 [INFO Client 101] : PartyMember (Witch) is now level 77\n')
            page.locator('.badge strong').filter(has_text='26').wait_for()
            assert 'A · 0' in page.locator('.field').inner_text()
            page.click('#journalNav')
            assert 'Combat Frenzy' in page.locator('#focus').inner_text()
            page.click('#insightsNav')
            assert 'Lv. '+previous_level in page.locator('.library').inner_text()
            # Check a fresh profile reads the same database without copying browser storage.
            other=browser.new_page()
            other.goto(url+'/#play')
            other.locator('#play').wait_for(timeout=5000)
            other.click('#insightsNav')
            assert 'Over budget' in other.locator('.library').inner_text()
            other.close()
            page.set_viewport_size({'width':390,'height':844})
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert not errors,errors
            print('UI and live replay passed')
        finally:
            browser.close()
            srv.should_exit=True
            thread.join(5)
            if advisor.journal:advisor.journal.db.close()

if __name__=='__main__':
    run()
