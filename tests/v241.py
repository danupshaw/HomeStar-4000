"""Verify actual dashboard output during legacy and affected 2.4.0 upgrades."""
import os
from pathlib import Path
import subprocess
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
scripts = {v:subprocess.check_output(['git','show',v+':homestar-4000.js'],cwd=root).decode()
           for v in ['v2.3.1','v2.4.0']}
scripts['candidate'] = (root/'homestar-4000.js').read_text()
fixture = """mode=>{
 window.cfg={rooms:[{name:'North',sensors:[{temperature:'sensor.temp',humidity:'sensor.rh'}]}],
  climate:'climate.primary',secondary_climate:'climate.secondary',climate_label:'Custom heat',
  fans:[{entity:'fan.test',name:'Custom fan'}],weather:'weather.test',weather_sensors:{humidity:'sensor.rh'},
  selected_lights:['light.a'],exclude_lights:['light.b'],light_rooms:{'light.a':'North'},
  light_names:{'light.a':'Reading lamp'},light_groups:[{name:'Pair',entity:'light.group',members:['light.a','light.b']}],
  selected_security:['binary_sensor.entry'],calendars:['calendar.test'],cameras:['camera.test']};
 const states={},entities={},devices={box:{id:'box',name:'Example'}};
 let i=0;
 const add=(id,state,attrs={},meta={})=>{
  states[id]={entity_id:id,state,attributes:{friendly_name:id,...attrs}};
  entities[id]={id:'k'+(++i),entity_id:id,...meta};
 };
 add('climate.primary','heat',{current_temperature:72,hvac_action:'heating'});
 add('climate.secondary','cool',{current_temperature:68});
 add('sensor.temp','73');add('sensor.rh','49');
 add('fan.test','on',{percentage:66});add('weather.test','sunny',{temperature:83,temperature_unit:'°F'});
 add('light.a','on');add('light.b','off');add('light.group','on',{entity_id:['light.a','light.b']});
 add('binary_sensor.entry','on',{device_class:'door',friendly_name:'Test entry'});
 add('calendar.test','on');add('camera.test','idle',{friendly_name:'Test camera'});
 add('media_player.music','playing',{friendly_name:'Test player',media_title:'Test recording'});
 add('sensor.power','417',{unit_of_measurement:'W'});
 for(const k of ['timer','alarm'])add('sensor.next_'+k,new Date(Date.now()+600000).toISOString(),{device_class:'timestamp'},{platform:'alexa_media',device_id:'box'});
 window.edits=0;window.writes=0;window.tries=0;window.mode=mode;
 window.h={states,entities,devices,areas:{},connection:{connected:true},user:{id:'sample'},config:{time_zone:'UTC'},
 callApi:async(method,path)=>path.startsWith('calendars/calendar.test?')?[{summary:'Test visit',start:{dateTime:new Date().toISOString()},end:{dateTime:new Date(Date.now()+60000).toISOString()}}]:[],
 callWS:async({type,key,value})=>{
 if(type==='frontend/get_user_data')return {value:JSON.parse(localStorage.getItem(key))};
 if(type==='frontend/set_user_data'){writes++;
 const prefs=v=>{const {_hs,hs_base_links,...rest}=v||{};return JSON.stringify(rest);};
 if(prefs(value)!==prefs(JSON.parse(localStorage.getItem(key))))edits++;
 localStorage.setItem(key,JSON.stringify(value));return {};}
 if(type==='config/entity_registry/list'){
  tries++;
  if(window.mode==='delay')await new Promise(ok=>window.release=ok);
  if(window.mode==='fail'&&tries===1)throw Error('temporary outage');
  return Object.values(h.entities);
 }
 if(type==='config/device_registry/list')return Object.values(devices);
 return [];
 }};
 window.mount=tag=>{const c=document.createElement('homestar-4000'+tag);c.setConfig(cfg);document.body.append(c);c.hass=h;return c};
 window.c=mount('');
}"""
check="""async()=>{
 const verify=(ok,msg)=>{if(!ok)throw Error(msg)};
 const a=c.cfg;
 verify(c.climateRow(a.climate,a.climate_label).includes('HEATING')&&c.secondaryClimate().includes('68')&&a.climate_label==='Custom heat','thermostats');
 verify(c.room(a.rooms[0]).temp===73&&c.room(a.rooms[0]).hum===49,'room readings');
 verify(c.currentWeather().includes('83')&&c.currentWeather().includes('49%'),'weather');
 verify(c.fansScreen().includes('66%')&&c.fansScreen().includes('Custom fan'),'fan');
 verify(c.lightName('light.a')==='Reading lamp'&&c.lightRoom('light.a')==='North'&&a.exclude_lights[0]==='light.b'&&a.light_groups[0].members.join()==='light.a,light.b','light bindings');
 verify(c.lightsScreen().includes('Reading lamp')||c.lightsScreen().includes('Pair'),'lights');
 verify(c.securityScreen().includes('Test entry'),'security');
 verify(c.cameraScreen().includes('Test camera')&&c.cameraScreen().includes('LIVE'),'camera');
 await c.refreshCalendar();verify(c.calendarEvents?.[0]?.summary==='Test visit','calendar');
 verify(c.activeMediaScreen().includes('Test recording')&&!c.mediaScreen().includes('!unresolved'),'media');
 verify(hsTickerRows(c,[]).some(x=>x.text.includes('417')),'ticker');
 const timers=hsTimerItems(h,c.prefs.timer_options);
 verify(timers.length===2&&timers.some(x=>x.kind==='alarm')&&timers.some(x=>x.kind==='timer'),'timers and alarms');
 verify(!c.timersScreen().includes(HS_TIMER_MONITORING_NOTICE),'rotating disclaimer');
 verify(!edits&&writes>0&&localStorage.getItem('unchanged')==='original','destructive upgrade');
}"""
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    for affected in [False,True]:
        page=browser.new_page()
        page.set_default_timeout(6000)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.route('**/*',lambda r:r.fulfill(status=200,content_type='text/html',body='<body></body>'))
        def boot(version,mode='normal'):
            page.goto('https://example.test/display/home')
            page.add_script_tag(content=scripts[version])
            page.evaluate(fixture,mode)
            page.wait_for_function('hsSync.ready&&!hsSync.loading')
        boot('v2.3.1')
        page.evaluate("""async()=>{
         localStorage.setItem('unchanged','original');
         hsSetScope('media','device',cfg);
         hsSave({...hsPrefs(cfg),entities:{media_players:['media_player.music','media_player.absent']},
           ticker_entities:['sensor.power'],ticker_options:hsTickerConfig({enabled_sources:['entities'],row_order:['entities:sensor.power']}),
           timer_options:hsTimerOptions({devices:['device:box'],alerts:true})},cfg);
         await hsSync.queue;
        }""")
        if affected:
            boot('v2.4.0')
            assert page.evaluate("c.cfg.climate.startsWith('!unresolved:')&&c.mediaScreen().includes('!unresolved:')")
        boot('candidate','delay' if affected else 'fail')
        assert page.evaluate("!c.mediaScreen().includes('!unresolved:')&&!writes")
        if affected:
            page.evaluate("window.late=h.states['sensor.temp'];delete h.states['sensor.temp'];window.mode='normal';release()")
        page.wait_for_function("hsSync.registry?.complete&&c.cfg.climate==='climate.primary'")
        if affected:
            assert page.evaluate("hsSync.waitingStates.has('sensor.temp')")
            page.evaluate("h.states={...h.states,'sensor.temp':late};c.hass=h")
            page.wait_for_function("c.room(c.cfg.rooms[0]).temp===73")
        page.wait_for_function('!hsSync.pending&&!hsSync.loading')
        page.evaluate(check)
        page.evaluate("""async()=>{
         for(const [old,id] of [['sensor.temp','sensor.second'],['sensor.second','sensor.third']]){
          h.entities[id]={...h.entities[old],entity_id:id};h.states[id]={...h.states[old],entity_id:id};
          h.entities[old]={entity_id:old,id:'replacement'+old};h.states[old]={entity_id:old,state:'15',attributes:{}};
          await hsLoadRegistry(h,hsSync.generation);
          if(c.room(c.cfg.rooms[0]).temp!==73)throw Error('rename/reuse');
         }
         delete h.entities['sensor.third'];await hsLoadRegistry(h,hsSync.generation);
         if(c.room(c.cfg.rooms[0]).temp!==null)throw Error('removed reference reused');
         window.settings=mount('-timer-settings');c.style.display='none';
        }""")
        section=page.locator('#hs-monitor')
        for width in (390,768,1280):
            page.set_viewport_size({'width':width,'height':844})
            assert section.get_by_text('Timer Monitor',exact=True).is_visible()
            assert section.locator('small').is_visible()
            assert '2 selected sources' in section.inner_text(),section.inner_text()
            assert page.locator('#hs-alert-queue').is_hidden()
            assert page.evaluate("settings.shadowRoot.querySelector('article').scrollWidth<=settings.shadowRoot.querySelector('article').clientWidth+1")
            section.locator('summary').click()
            page.evaluate("settings.render(true)")
            assert section.locator('small').is_hidden()
            section.locator('summary').click()
            assert section.locator('small').is_visible()
        assert page.evaluate("settings.shadowRoot.textContent.split(HS_TIMER_MONITORING_NOTICE).length===2")
        page.evaluate("hsMonitor.alerts.push({reason:'expected',name:'Example'});settings.update()")
        assert page.locator('#hs-alert-queue').is_visible()
        page.evaluate("hsMonitor.ack();settings.update()")
        assert page.locator('#hs-alert-queue').is_hidden()
        assert not errors,errors
        page.close()
    browser.close()
    print('PASS: rendered readings through direct and 2.4.0 upgrades, retry, reuse, Timer Monitor and alert layout')
