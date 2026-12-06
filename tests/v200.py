"""Marketplace strategy, empty home, discovery, and Companion relay compatibility."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<homestar-4000></homestar-4000>')
    page.evaluate("""()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});window.fetch=async()=>{throw Error('no external network')};}""")
    page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
    page.evaluate("""()=>{window.h={states:{},config:{time_zone:'UTC'},callApi:async()=>[],callService:async()=>{}};window.card=document.querySelector('homestar-4000');window.strategy=customElements.get('ll-strategy-dashboard-homestar-4000');}""")
    assert page.evaluate("window.customStrategies.some(x=>x.type==='homestar-4000'&&x.strategyType==='dashboard')")
    result=page.evaluate("""async()=>{const a=await strategy.generate(strategy.getStubConfig(),h);card.setConfig(a.views[0].cards[0]);card.hass=h;return a;}""")
    assert len(result['views'])==7 and result['views'][-1]['path']=='credits' and result['views'][0]['cards'][0]['climate']==''
    page.wait_for_timeout(150)
    assert 'NO THERMOSTAT SELECTED' in page.locator('homestar-4000 .body').inner_text()
    result=page.evaluate("""async()=>{const state=(id,dc)=>({entity_id:id,state:'on',attributes:{device_class:dc,friendly_name:id}});const ids=['sensor.temp','sensor.humidity','climate.demo','camera.demo','media_player.demo','calendar.demo','light.demo','light.hidden','fan.demo','weather.demo'];const home={states:Object.fromEntries(ids.map((x,i)=>[x,state(x,['temperature','humidity'][i])])),entities:{'sensor.temp':{device_id:'d'},'sensor.humidity':{area_id:'a'},'light.hidden':{hidden_by:'user'}},devices:{d:{area_id:'a'}},areas:{a:{name:'Kitchen'}}};return [await strategy.generate(strategy.getStubConfig(),home),await strategy.generate({media:true,cameras:true,calendars:true},home)];}""")
    a,b=[x['views'][0]['cards'][0] for x in result]; assert a['rooms']==[{'name':'Kitchen','sensors':[{'humidity':'sensor.humidity'},{'temperature':'sensor.temp'}]}]
    assert a['selected_lights']==['light.demo'] and a['climate']=='climate.demo' and not a['cameras'] and not a['media_players'] and not a['calendars']
    assert b['cameras']==['camera.demo'] and b['media_players']==['media_player.demo'] and b['calendars']==['calendar.demo']
    relay=page.evaluate("""async()=>{let calls=[];let fail=false;let h={services:{homestar_companion:{espn_request:{}},rest_command:{homestar_espn:{}}},callWS:async r=>{calls.push(r.domain);if(fail&&r.domain==='homestar_companion')throw Error('down');return {response:{status:200,content:{events:[]}}};}};await hsESPN('football/nfl/teams/1/schedule',h,'relay');fail=true;await hsESPN('football/nfl/teams/1/schedule',h,'relay');return calls;}""")
    assert relay==['homestar_companion','homestar_companion','rest_command'],relay
    assert not errors,errors
    print('PASS: strategy registration, seven views, empty home, area discovery, hidden entities, private-content opt-in, Companion priority and legacy relay fallback')
    browser.close()
