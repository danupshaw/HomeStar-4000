"""HomeStar 2.1: ticker preferences and shared renderer, switch-light selection."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<homestar-4000></homestar-4000><homestar-4000-settings style="display:none"></homestar-4000-settings><homestar-4000-entities style="display:none"></homestar-4000-entities>')
    page.evaluate("""()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});window.fetch=async()=>{throw Error('offline test')};}""")
    page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
    page.evaluate("""()=>{window.calls=[];const state=(id,name,s,attrs={})=>({entity_id:id,state:s,attributes:{friendly_name:name,...attrs}});const states=Object.fromEntries([state('light.room','Room lamp','on'),state('switch.hall','Hall Lights','on'),state('switch.portal','Entry lights','off'),state('switch.fridge','Refrigerator','on'),state('switch.hall_led','Hall LED','on'),state('timer.active','Kitchen Timer','active',{finishes_at:new Date(Date.now()+120000).toISOString()}),state('timer.idle','Idle Timer','idle'),state('sensor.power','Power','12',{unit_of_measurement:'W'}),state('binary_sensor.door','Door','on',{device_class:'door'}),state('weather.test','sunny',{temperature:68,temperature_unit:'°F'})].map(e=>[e.entity_id,e]));window.h={states,entities:{'switch.hall':{area_id:'hall',labels:['lights']},'switch.portal':{area_id:'entry',labels:['lights']},'switch.hall_led':{entity_category:'config'}},areas:{hall:{name:'Hall'},entry:{name:'Entry'}},labels:{lights:{name:'Lights'}},config:{time_zone:'UTC'},callApi:async()=>[],callService:async(...a)=>calls.push(a)};window.base={rooms:[],weather:'weather.test',weather_label:'TEST WEATHER',selected_lights:['light.room'],shortcut_path:'/example-dashboard'};window.c=document.querySelector('homestar-4000');window.s=document.querySelector('homestar-4000-settings');window.e=document.querySelector('homestar-4000-entities');for(const card of [c,s,e]){card.setConfig(base);card.hass=h;}window.patch=(changes)=>hsSave({...hsPrefs(base),...changes});}""")
    assert set(page.evaluate("c.eligibleLights().map(x=>x.entity_id)")) == {'light.room','switch.hall','switch.portal'}
    assert page.evaluate("hsSwitchLightSuggested(h,h.states['switch.hall']) && !hsSwitchLightSuggested(h,h.states['switch.fridge']) && !hsSwitchLightCandidate(h,h.states['switch.hall_led'])")
    page.evaluate("""()=>patch({ticker_text:'Legacy text',ticker_entities:['sensor.power'],ticker_options:{enabled:true,mode:'scroll',enabled_sources:['weather','custom','entities','timers','security'],order:['custom','timers','entities','security','weather'],source_entities:{security:['binary_sensor.door']},messages:[{text:'Priority announcement',priority:true},{text:'Conditional hidden',condition:'binary_sensor.door',equals:'off'},{text:'Scheduled out',expires:'2000-01-01'}]},entities:{...hsPrefs(base).entities,light_switches:['switch.hall','switch.portal']}})""")
    assert set(page.evaluate("c.eligibleLights().map(x=>x.entity_id)"))=={'light.room','switch.hall','switch.portal'}
    assert page.evaluate("c.lightRoom('switch.hall')")=='Hall'
    assert page.evaluate("c.tickerRows[0].text")=='Priority announcement'
    text=page.evaluate("c.ticker()")
    assert 'Legacy text' in text and 'Kitchen Timer:' in text and 'Power: 12 W' in text and 'Door: OPEN' in text
    assert 'Idle Timer' not in text and 'Conditional hidden' not in text and 'Scheduled out' not in text
    page.evaluate("c.deviceToggle(['light.room','switch.hall'])")
    assert page.evaluate("calls[0]")==['homeassistant','turn_off',{'entity_id':['light.room','switch.hall']}]
    assert page.evaluate("""()=>{const rows=[{text:'first'},{text:'second'}];const o=hsTickerConfig({mode:'rotate',interval:4});return hsTickerDisplay(rows,o,4000,0)==='second'&&hsTickerDisplay(rows,{...o,mode:'static'},4000,0).includes('first')}""")
    page.evaluate("patch({shortcut_enabled:false,ticker_options:{...hsPrefs(base).ticker_options,enabled:false}})")
    assert page.evaluate("c.screen.dataset.tickerVisible")== 'false'
    assert page.evaluate("c.shadowRoot.querySelector('.hs-shortcut').hidden")
    assert page.evaluate("c.prefs.shortcut_path")=='/example-dashboard'
    page.evaluate("c.style.display='none';s.style.display='block'")
    page.evaluate("s.shadowRoot.querySelectorAll('.hs-settings-fold').forEach(x=>x.open=true)")
    page.locator('homestar-4000-settings #hs-open-ticker').click()
    page.wait_for_function("!s.shadowRoot.querySelector('#hs-ticker-page').hidden")
    assert 'Ticker disabled' in page.locator('homestar-4000-settings .hs-preview-status').inner_text()
    overview=page.locator('homestar-4000-settings .hs-ticker-overview').inner_text()
    assert 'Priority announcement' in overview and 'Kitchen Timer:' in overview and 'Power: 12 W' in overview
    page.evaluate("s.shadowRoot.querySelector('.hs-ticker-preview details').open=true")
    page.locator('homestar-4000-settings article[data-row-key="entities:sensor.power"]').get_by_role('button',name='↑',exact=True).click()
    assert page.evaluate("hsPrefs(base).ticker_options.row_order.includes('entities:sensor.power')")
    assert page.evaluate("c.tickerRows[0].priority")
    page.get_by_role('button',name='Next ›').click()
    assert page.get_by_role('button',name='Play',exact=True).is_visible()
    page.get_by_role('button',name='Replay',exact=True).click()
    page.locator('homestar-4000-settings #hs-ticker-back').click()
    assert page.locator('homestar-4000-settings #hs-ticker-page').is_hidden()
    page.evaluate("s.style.display='none';e.style.display='block'")
    assert page.get_by_role('heading',name='Switch-controlled lights',exact=True).is_visible()
    assert page.evaluate("e.candidates('lightswitch').some(x=>x.entity_id==='switch.hall') && !e.candidates('lightswitch').some(x=>x.entity_id==='switch.hall_led')")
    assert not errors,errors
    print('PASS: ticker migration, sources, schedules, priority, active timers, modes, full preview, shortcut toggle, explicit switch selection, area inheritance and mixed lighting action')
    browser.close()
