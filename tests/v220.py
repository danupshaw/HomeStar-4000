"""HomeStar 2.2: non-destructive migration, profile isolation, timers and dedicated views."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content('<homestar-4000></homestar-4000><homestar-4000-settings style="display:none"></homestar-4000-settings><homestar-4000-ticker-settings style="display:none"></homestar-4000-ticker-settings><homestar-4000-timers style="display:none"></homestar-4000-timers><homestar-4000-timer-settings style="display:none"></homestar-4000-timer-settings>')
    page.evaluate("""()=>{const m=new Map();Object.defineProperty(window,'localStorage',{value:{getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}});window.fetch=async()=>{throw Error('offline')};window.server={};window.calls=[];window.saved=[];}""")
    page.add_script_tag(path=str(ROOT/'homestar-4000.js'))
    page.evaluate("""()=>{const state=(id,name,s,a={})=>({entity_id:id,state:s,attributes:{friendly_name:name,...a}});const states=Object.fromEntries([state('light.room','Room lamp','on'),state('switch.hall','Hall','on'),state('switch.hall_led','Hall LED','off'),state('switch.fridge','Fridge','on'),state('switch.soft','Soft Switch','on'),state('switch.automation_lights','Automation: Outdoor Lights at Sunset','on'),state('switch.recording_light','Recording Light','on'),state('timer.active','Active Timer','active',{finishes_at:new Date(Date.now()+120000).toISOString(),duration:'00:02:00'}),state('timer.idle','Idle Timer','idle'),state('timer.paused','Paused Timer','paused',{remaining:'00:02:00'}),state('sensor.echo_next_timer','Echo Next timer',new Date(Date.now()+180000).toISOString(),{device_class:'timestamp'}),state('sensor.echo_next_timer_2','Echo second timer','unknown',{device_class:'timestamp'}),state('sensor.echo_next_alarm','Echo Next alarm',new Date(Date.now()+3600000).toISOString(),{device_class:'timestamp'}),state('media_player.echo','Echo','idle'),state('update.homestar_companion','HomeStar Companion','off',{installed_version:'v2.1.0'}),state('weather.test','Weather','sunny',{temperature:68,temperature_unit:'°F'})].map(e=>[e.entity_id,e]));
    window.base={type:'custom:homestar-4000',rooms:[{name:'Room',sensors:[]}],light_rooms:{'light.room':'Room'},light_groups:[],exclude_lights:['light.hidden'],weather:'weather.test',weather_label:'EXAMPLE',cameras:['camera.one'],hs_profile:'legacy'};window.original={title:'Original',views:[{title:'Home',path:'home',cards:[base]},{title:'Settings',path:'settings',cards:[{type:'custom:homestar-4000-settings',transition:300}]}]};
    window.h={user:{id:'owner',is_admin:true},states,entities:{'switch.hall':{device_id:'d'},'switch.hall_led':{device_id:'d',entity_category:'config'},'switch.soft':{labels:['lights']},'sensor.echo_next_timer':{device_id:'echo',platform:'alexa_media'},'sensor.echo_next_timer_2':{device_id:'echo',platform:'alexa_media'},'sensor.echo_next_alarm':{device_id:'echo',platform:'alexa_media'},'media_player.echo':{device_id:'echo',platform:'alexa_media'}},devices:{d:{area_id:'a',labels:['lights']},echo:{name:'Kitchen Echo'}},areas:{a:{name:'Hall'}},labels:{lights:{name:'Lights'}},config:{time_zone:'UTC'},services:{timer:{start:{},pause:{},cancel:{},finish:{}},media_player:{play_media:{}}},callApi:async()=>[],callService:async(...a)=>calls.push(a),callWS:async req=>{if(req.type==='frontend/get_user_data')return {value:server[req.key]??null};if(req.type==='frontend/set_user_data'){server[req.key]=JSON.parse(JSON.stringify(req.value));return {};}if(req.type==='lovelace/config')return original;if(req.type==='lovelace/dashboards/list')return [{url_path:'example-original',title:'Original'}];throw Error('Unavailable in test');}};
    server['homestar_4000.v1.cameras']={cameras:['camera.one','camera.two']};server['homestar_4000.v1.theme']={theme:'lcars'};
    window.cards=[...document.body.children].filter(x=>x.tagName.startsWith('HOMESTAR'));window.c=cards[0];window.s=cards[1];window.t=cards[2];window.timers=cards[3];window.ts=cards[4];window.show=i=>cards.forEach((x,j)=>x.style.display=i===j?'block':'none');for(const card of cards){card.setConfig({...base});card.hass=h;}}""")
    page.wait_for_function("hsSync.ready && !hsSync.loading")
    assert page.evaluate("c.prefs.theme")=='lcars'
    assert page.evaluate("c.cfg.cameras.length")==2
    assert page.evaluate("hsSelectedSwitches(h,base)")==['switch.hall']
    assert page.evaluate("hsSelectedSwitches(h,{light_switches:[]})")==[]
    assert page.evaluate("c.eligibleLights().some(x=>x.entity_id==='switch.hall')")
    assert page.evaluate("c.pageIds.includes('timers')")
    migrated=page.evaluate("""()=>{const n=hsUpgradeConfig(original,'example-original');return {paths:n.views.map(x=>x.path),preserved:hsEqual(n.views[0].cards[0].rooms,original.views[0].cards[0].rooms)&&hsEqual(n.views[0].cards[0].exclude_lights,original.views[0].cards[0].exclude_lights),transition:n.views[1].cards[0].transition,again:hsConfigEqual(n,hsUpgradeConfig(n,'example-original')),original:original.views.length}}""")
    assert migrated=={'paths':['home','settings','ticker-settings','timers','timer-settings','credits'],'preserved':True,'transition':300,'again':True,'original':2}
    assert page.evaluate("""()=>{try{hsUpgradeConfig({...original,views:[...original.views,{path:'credits',cards:[]}]},'example-original');return false;}catch{return true;}}""")
    assert page.evaluate("""async()=>{const src=await hsReadSource(h,'example-original');window.copy=hsProfileConfig('copy',src);window.link=hsProfileConfig('share',src);window.fresh=hsProfileConfig('fresh');return copy.hs_profile!=='legacy'&&link.hs_profile==='legacy'&&fresh.hs_profile!==copy.hs_profile&&copy.hs_base.rooms.length===1&&copy.hs_seed.entities.cameras.length===2&&copy.hs_seed.theme==='lcars'&&fresh.hs_seed.theme===undefined;}""")
    page.evaluate("""()=>{window.copied={...copy.hs_base,...copy};c.setConfig(copied);c.hass=h;}""")
    page.wait_for_function("hsSync.profile===copy.hs_profile && hsSync.ready && !hsSync.loading")
    assert page.evaluate("c.prefs.theme")=='lcars'
    page.evaluate("hsSave({...hsPrefs(copied),theme:'weatherstar'},copied)")
    page.wait_for_function("!hsSync.pending && !hsSync.loading")
    assert page.evaluate("server['homestar_4000.v1.theme'].theme")=='lcars'
    assert page.evaluate("server[hsRemoteKey(copy.hs_profile,'theme')].theme")=='weatherstar'
    page.evaluate("c.setConfig(base);c.hass=h")
    page.wait_for_function("hsSync.profile==='legacy' && hsSync.ready && !hsSync.loading")
    assert page.evaluate("c.prefs.theme")=='lcars'
    assert page.evaluate("""()=>{const o=hsTimerOptions({entities:['timer.active','timer.idle','timer.paused','sensor.echo_next_timer'],paused:true});const items=hsTimerItems(h,o);return items.length===3&&items.some(x=>x.paused)&&items.some(x=>!x.native)&&!items.some(x=>x.id==='timer.idle');}""")
    # Alexa's timestamp can be stale while its reported active timer queue contains a newer countdown.
    assert page.evaluate("""()=>{const now=Date.now(),e=h.states['sensor.echo_next_timer'],a=e.attributes,old=e.state;try{e.state=new Date(now-120000).toISOString();a.sorted_active=[{type:'Timer',status:'ON',triggerTime:now-60000},{type:'Timer',status:'ON',triggerTime:now+180000},{type:'Timer',status:'OFF',triggerTime:now+10000},{type:'Timer',status:'ON',triggerTime:now+60000},{type:'Timer',status:'ON',triggerTime:'invalid'}];const o=hsTimerOptions({entities:['sensor.echo_next_timer','sensor.echo_next_alarm']});const items=hsTimerItems(h,o,now),t=items.find(x=>x.kind==='timer'),alarm=items.find(x=>x.kind==='alarm');if(t?.end!==now+60000||t.remaining!==60||!alarm||alarm.end!==Date.parse(h.states['sensor.echo_next_alarm'].state)||!hsTimerExpiryMatches(e,now+60000))return false;if(hsTimerItems(h,o,now+61000).find(x=>x.kind==='timer')?.end!==now+180000)return false;if(hsTimerItems(h,o,now+181000).some(x=>x.kind==='timer'))return false;if(hsTimerExpiryMatches(e,now+10000))return false;delete a.sorted_active;e.state=new Date(now+240000).toISOString();return hsTimerItems(h,o,now).find(x=>x.kind==='timer')?.end===now+240000;}finally{delete a.sorted_active;e.state=old;}}""")
    assert page.evaluate("""()=>{
        const now=Date.now(), id='sensor.example_next_timer';
        const first={type:'Timer',id:'synthetic-a',triggerTime:now+60000,status:'ON',version:1,timerLabel:'Tea'};
        const second={...first,id:'synthetic-b',timerLabel:'Bread'};
        const attrs={sorted_all:JSON.stringify([[0,first],[1,second]]),sorted_active:[first],total_active:99};
        const entity={entity_id:id,state:new Date(now-10000).toISOString(),attributes:attrs};
        const hass={states:{[id]:entity}};
        const opts=hsTimerOptions({entities:[id],paused:true});
        let rows=hsTimerItems(hass,opts,now);
        if(rows.length!==2||new Set(rows.map(x=>x.key)).size!==2) return false;
        if(!rows.some(t=>t.name.endsWith('Tea'))||!rows.some(t=>t.name.endsWith('Bread'))) return false;
        const tea=rows.find(t=>t.notification==='synthetic-a');
        attrs.sorted_all=[{...first,status:'PAUSED',version:2,remainingTime:30000},second];
        rows=hsTimerItems(hass,opts,now);
        if(rows.length!==2||!rows.some(t=>t.key===tea.key&&t.paused&&t.remaining===30))return false;
        if(hsTimerExpiryMatches(entity,tea))return false;
        attrs.sorted_all=[];
        attrs.sorted_active=[];
        entity.state=new Date(now+60000).toISOString();
        return hsTimerItems(hass,opts,now).length===0;
    }""")
    assert page.evaluate("hsTimerPhrase(420,'Tea')")=='set a timer for 7 minutes called Tea'
    page.evaluate("""async()=>{const o=hsTimerOptions({entities:['timer.idle','sensor.echo_next_timer'],alexa:{'sensor.echo_next_timer':'media_player.echo'}});await hsTimerAction(h,o,'timer.idle','start',240);await hsTimerAction(h,o,'sensor.echo_next_timer','start',420,'Tea');}""")
    assert page.evaluate("calls[0]")==['timer','start',{'entity_id':'timer.idle','duration':'00:04:00'}]
    assert page.evaluate("calls[1]")==['media_player','play_media',{'entity_id':'media_player.echo','media_content_type':'custom','media_content_id':'set a timer for 7 minutes called Tea'}]
    page.evaluate("show(1)")
    assert 'Dashboard v2.3.1' in page.locator('homestar-4000-settings #hs-component-versions').inner_text()
    assert 'Companion v2.1.0' in page.locator('homestar-4000-settings #hs-component-versions').inner_text()
    assert page.locator('homestar-4000-settings').get_by_text('About HomeStar / Credits',exact=True).count()==0
    page.evaluate("show(2)")
    assert page.locator('homestar-4000-ticker-settings #hs-ticker-page').is_visible()
    page.evaluate("show(3)")
    assert 'Active Timer' in page.locator('homestar-4000-timers #hs-timer-rows').inner_text()
    page.evaluate("show(4)")
    assert page.locator('homestar-4000-timer-settings').get_by_role('heading',name='Timer & alarm devices').is_visible()
    assert page.locator('homestar-4000-timer-settings .timer-device-choice').filter(has_text='Kitchen Echo').count()==1
    check=page.locator('homestar-4000-timer-settings .timer-device-choice').filter(has_text='Kitchen Echo').locator('input')
    assert check.is_visible()
    check.check()
    page.wait_for_function("!hsSync.pending && !hsSync.loading")
    assert page.evaluate("hsTimerIds(h,hsPrefs(base).timer_options).includes('sensor.echo_next_timer_2')")
    assert page.evaluate("hsTimerPlayer(h,hsPrefs(base).timer_options,'sensor.echo_next_timer_2')")== 'media_player.echo'
    assert page.evaluate("hsTimerIds(h,hsPrefs(base).timer_options).includes('sensor.echo_next_alarm')")
    assert page.evaluate("hsTimerItems(h,hsPrefs(base).timer_options).some(x=>x.name==='Kitchen Echo Alarm' && x.kind==='alarm')")
    page.evaluate("ts.shadowRoot.querySelector('details[data-device=\"device:echo\"]').open=true")
    page.locator('homestar-4000-timer-settings details[data-device="device:echo"] label').filter(has_text='sensor.echo_next_alarm').locator('input').uncheck()
    page.wait_for_function("!hsSync.pending && !hsSync.loading")
    assert page.evaluate("!hsTimerIds(h,hsPrefs(base).timer_options).includes('sensor.echo_next_alarm')")
    assert check.evaluate('e=>e.indeterminate')
    assert page.locator('homestar-4000-timer-settings details[data-device="device:echo"]').evaluate('e=>e.open')
    check.check()
    page.wait_for_function("!hsSync.pending && !hsSync.loading")
    assert page.evaluate("hsAlarmPhrase('06:00')")=='set an alarm for 6:00 AM'
    page.evaluate("hsTimerAction(h,hsPrefs(base).timer_options,'sensor.echo_next_alarm','alarm-start','06:00')")
    assert page.evaluate("calls.at(-1)[2].media_content_id")=='set an alarm for 6:00 AM'
    page.evaluate("show(3)")
    page.get_by_role('button',name='Kitchen Echo Alarm',exact=True).click()
    assert page.locator('homestar-4000-timers .hs-timer-dialog').is_visible()
    page.locator('homestar-4000-timers .hs-timer-dialog').get_by_role('button',name='Close',exact=True).click()
    page.evaluate("""()=>{
        const now=Date.now(), attrs=h.states['sensor.echo_next_timer'].attributes;
        const tea={type:'Timer',id:'example-tea',timerLabel:'Tea',status:'ON',triggerTime:now+90000};
        attrs.sorted_all=[tea,{...tea,id:'example-bread',timerLabel:'Bread'}];
        timers.update();
    }""")
    page.get_by_role('button',name='Kitchen Echo Timer · Bread',exact=True).click()
    dialog=page.locator('homestar-4000-timers .hs-timer-dialog')
    assert dialog.get_by_role('heading',name='Kitchen Echo Timer · Bread').is_visible()
    assert dialog.get_by_text('Advanced timer diagnostics').is_visible()
    assert dialog.get_by_text('Individual Alexa timer controls are unavailable.',exact=False).is_visible()
    dialog.get_by_role('button',name='Close',exact=True).click()
    assert page.evaluate("""()=>{
        const host=document.createElement('div');
        host.innerHTML=c.timersScreen.call({_hass:h,prefs:hsPrefs(base),escape:v=>c.escape(v)});
        const buttons=[...host.querySelectorAll('[data-timer-key]')].filter(b=>b.textContent.includes('Kitchen Echo Timer'));
        return buttons.length===2 && buttons[0].dataset.timerKey!==buttons[1].dataset.timerKey;
    }""")
    assert page.evaluate("hsTickerConfig({pages:[]}).page_mode==='all' && hsTickerConfig({pages:['climate']}).page_mode==='selected'")
    page.set_viewport_size({'width':390,'height':844})
    page.evaluate("show(2)")
    assert page.locator('homestar-4000-ticker-settings .hs-ticker-preview #ticker_speed').is_visible()
    assert page.evaluate("t.shadowRoot.querySelector('.hs-ticker-preview').nextElementSibling.classList.contains('hs-ticker-weather')")
    assert page.evaluate("t.shadowRoot.querySelector('#hs-ticker-page').scrollWidth <= t.shadowRoot.querySelector('#hs-ticker-page').clientWidth+2")
    assert not errors,errors
    print('PASS: preserve original configuration, idempotent upgrade, source copy/share/fresh, profile isolation, lighting, timer actions/countdowns, version header and dedicated views')
    browser.close()
